#!/usr/bin/env python3
"""Class-balancing ablation for the Kuk-Hanmun recognizer (ResNet-50, 12,839 classes).

Two arms, trained by this same script from random initialization for the same number of optimizer steps:

  as_deployed : the training list of the deployed recognizer (6,800,000 files). Its printed-Hangul part was equalized
                by writing the same crops again until every class holds 1,490 files (supplement, Section S2).
  no_copies   : the same list after removing the copies, i.e. one file per distinct printed-Hangul crop. The
                Chinese-character part is identical in both arms.

Configuration, copied from the folder of the deployed run (config_resnet50.py, modules.py, readme.md): ResNet-50 with a
12,839-way linear layer, random initialization, cross-entropy, AdamW, learning rate 4e-5 constant (the rate that was
actually applied, supplement Table S2) with betas (0.95, 0.999) as stored in the deployed checkpoints, weight decay
0.01, batch 64, input 128 x 128 in BGR order, mean 0.5 and std 0.5, augmentation ToGray(p=0.5), Rotate(limit=35,
p=0.5), RandomBrightnessContrast(p=0.5).

The data loader of the 2024 run is not preserved; the one below is written from the readme of that run. For that reason
BOTH arms are trained with this script, instead of comparing one new run with the stored checkpoints.

Modes
  lists : no GPU work. Builds the two lists and prints their composition (files, classes, files per class by script).
  smoke : a few hundred steps of one arm, no checkpoint; prints images per second.
  train : one arm. Refuses to start if the output folder already holds a checkpoint. Nothing is deleted.

Checkpoints have the layout of the deployed ones ({'model_state_dict', 'class', ...}), so the evaluation scripts of
this revision read them directly (eval_recognizer_heldout.py --rec-kuk, recog_gt_boxes.py --rec-kuk).
"""
import argparse
import collections
import json
import os
import pickle
import random
import re
import sys
import time

import numpy as np

V = os.environ.get("OCR_DATA_ROOT", "data")   # root of the training material (not part of this repository)
DEF = dict(
    train_list=f"{V}/data/haser_hangle_combine/total_haser_hangle_printed/selected_imgpaths_from_classes_v0.p",
    class_map=f"{V}/data/haser_hangle_combine/total_haser_hangle_printed/combined_haser_hangle_classes_v0.p",
)
HANGUL_DIR = "images_haser_hangle_chars"
RE_DOC = re.compile(r"^(\d+)_doc_(?:(add\d+)_)?(.+)_(\d+)_(\d+)$")      # code point, add tag, document, character index, copy number
RE_OLD = re.compile(r"^(\d+)_old_(.+)_(\d+)$")                          # symbol classes: code point, source name, copy number


def container_path(p):
    """The list stores the paths of the 2024 container; only the mount point differs."""
    return V + "/" + "/".join(p.split("/")[5:])


def original_id(stem):
    """Identity of the crop a printed-Hangul file is a copy of (None if the name does not follow either pattern)."""
    m = RE_DOC.match(stem)
    if m:
        return (m.group(1), m.group(3), m.group(4))
    m = RE_OLD.match(stem)
    if m:
        return (m.group(1), m.group(2), "")
    return None


def script_of(ch):
    o = ord(ch)
    if 0xAC00 <= o <= 0xD7A3:
        return "hangul"
    if 0x3400 <= o <= 0x9FFF or 0xF900 <= o <= 0xFAFF or 0x20000 <= o <= 0x3FFFF:
        return "hanja"
    return "other"


def build_lists(args):
    t0 = time.time()
    lists = pickle.load(open(args.train_list, "rb"))
    classes = pickle.load(open(args.class_map, "rb"))                    # {index: character}
    index_of = {c: i for i, c in classes.items()}
    train = lists["train_img_paths"]
    paths, labels, is_hangul_dir, orig = [], [], [], []
    skipped = 0
    for p in train:
        d, base = os.path.split(p)
        stem = base[:-4]
        ch = chr(int(stem.split("_", 1)[0]))
        if ch not in index_of:
            skipped += 1
            continue
        h = d.endswith(HANGUL_DIR)
        paths.append(container_path(p)); labels.append(index_of[ch]); is_hangul_dir.append(h)
        orig.append(original_id(stem) if h else None)
    labels = np.array(labels, dtype=np.int32)
    keep_all = np.arange(len(paths))
    # no_copies: among the files of the printed-Hangul folder keep the first file (in sorted order) of every original crop
    first = {}
    for i in sorted((i for i in keep_all if is_hangul_dir[i]), key=lambda i: paths[i]):
        key = orig[i] if orig[i] is not None else ("?", paths[i])
        first.setdefault(key, i)
    keep_no_copies = np.array(sorted([i for i in keep_all if not is_hangul_dir[i]] + list(first.values())))
    if getattr(args, "read_originals", False):
        # A copy holds the same bytes as the first file of its crop (checked on a sample, see the runbook), so the
        # copy can be read from that file: both arms then open the same 4.2 million files, which fit in memory.
        for i in keep_all:
            if is_hangul_dir[i]:
                paths[i] = paths[first[orig[i] if orig[i] is not None else ("?", paths[i])]]
    arms = {"as_deployed": keep_all, "no_copies": keep_no_copies}
    summary = {"train_list": args.train_list, "files_in_list": len(train), "label_not_in_class_map": skipped, "classes": len(classes), "arms": {}}
    for name, keep in arms.items():
        per = collections.Counter(labels[keep].tolist())
        by_script = collections.defaultdict(list)
        for idx, n in per.items():
            by_script[script_of(classes[idx])].append(n)
        summary["arms"][name] = {
            "files": int(len(keep)), "classes_with_files": len(per),
            "by_script": {s: {"files": int(sum(v)), "classes": len(v), "min": int(min(v)), "median": float(np.median(v)), "max": int(max(v))}
                          for s, v in sorted(by_script.items())}}
    print(f"lists built in {time.time() - t0:.0f} s")
    return paths, labels, arms, classes, summary


class Crops:
    """Paths are kept in one bytes array so that the worker processes do not copy millions of Python strings."""

    def __init__(self, paths, labels, keep, train=True):
        import albumentations as A
        from albumentations.pytorch import ToTensorV2
        self.paths = np.array([paths[i].encode("utf-8") for i in keep])
        self.labels = labels[keep].astype(np.int64)
        aug = [A.ToGray(p=0.5), A.Resize(height=128, width=128), A.Rotate(limit=35, p=0.5), A.RandomBrightnessContrast(p=0.5)] if train \
            else [A.Resize(height=128, width=128)]
        self.tf = A.Compose(aug + [A.Normalize(mean=(0.5, 0.5, 0.5), std=(0.5, 0.5, 0.5)), ToTensorV2()])

    def __len__(self):
        return len(self.paths)

    def __getitem__(self, i):
        import cv2
        img = cv2.imread(self.paths[i].decode("utf-8"))          # BGR, as in the 2024 run
        if img is None:                                           # unreadable file: a white crop keeps the batch size constant
            img = np.full((128, 128, 3), 255, np.uint8)
        return self.tf(image=img)["image"], int(self.labels[i])


def make_model(n_classes):
    import torch
    import torchvision

    class ResnetCNN(torch.nn.Module):          # same attribute name as the 2024 model, so the state dict keys are the same
        def __init__(self):
            super().__init__()
            self.resnet = torchvision.models.resnet50()
            self.resnet.fc = torch.nn.Linear(2048, n_classes)

        def forward(self, x):
            return self.resnet(x)

    return ResnetCNN()


def run(args, smoke=False):
    import torch
    out = args.out or f"runs/ablation_train/rec_{args.arm}"
    if smoke:
        out = out.rstrip("/") + "_smoke"
    elif os.path.isdir(out) and any(f.endswith(".pth") for f in os.listdir(out)):
        sys.exit(f"output folder already holds a checkpoint, nothing was started: {out}")
    os.makedirs(out, exist_ok=True)
    random.seed(args.seed); np.random.seed(args.seed); torch.manual_seed(args.seed); torch.cuda.manual_seed_all(args.seed)
    paths, labels, arms, classes, summary = build_lists(args)
    json.dump(summary, open(os.path.join(out, "lists_summary.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ds = Crops(paths, labels, arms[args.arm], train=True)
    del paths
    steps = args.smoke_steps if smoke else args.steps
    g = torch.Generator(); g.manual_seed(args.seed)
    sampler = torch.utils.data.RandomSampler(ds, replacement=False, generator=g)
    loader = torch.utils.data.DataLoader(ds, batch_size=args.batch, sampler=sampler, num_workers=args.workers, drop_last=True,
                                         pin_memory=True, persistent_workers=True,
                                         worker_init_fn=lambda w: (random.seed(args.seed + w), np.random.seed(args.seed + w)))
    model = make_model(len(classes)).cuda()
    opt = torch.optim.AdamW(model.parameters(), lr=args.lr, betas=(0.95, 0.999), weight_decay=0.01)
    loss_fn = torch.nn.CrossEntropyLoss()
    save_at = set() if smoke else {int(s) for s in args.save_steps.split(",") if s} | {steps}
    print(f"arm {args.arm}: {len(ds):,} files, {steps:,} steps of {args.batch} = {steps * args.batch / len(ds):.2f} passes; output {out}", flush=True)
    log = open(os.path.join(out, "train_log.jsonl"), "a", encoding="utf-8")
    step, t0, seen, acc_sum, loss_sum, n_log = 0, time.time(), 0, 0.0, 0.0, 0
    model.train()
    while step < steps:
        for x, y in loader:
            x = x.cuda(non_blocking=True); y = y.cuda(non_blocking=True)
            logits = model(x)
            loss = loss_fn(logits, y)
            opt.zero_grad(); loss.backward(); opt.step()
            step += 1; seen += len(y)
            acc_sum += (logits.argmax(1) == y).float().mean().item(); loss_sum += loss.item(); n_log += 1
            if step % args.log_every == 0 or step == steps:
                row = {"step": step, "loss": loss_sum / n_log, "acc": acc_sum / n_log, "images_per_s": seen / (time.time() - t0),
                       "hours": (time.time() - t0) / 3600}
                log.write(json.dumps(row) + "\n"); log.flush(); print(row, flush=True)
                acc_sum = loss_sum = 0.0; n_log = 0
            if step in save_at:
                torch.save({"epoch": step * args.batch / 6_800_000, "step": step, "model_state_dict": model.state_dict(), "class": classes,
                            "arm": args.arm, "args": vars(args)}, os.path.join(out, f"step_{step}.pth"))
                print(f"saved {out}/step_{step}.pth", flush=True)
            if step >= steps:
                break
    print(f"done: {step} steps in {(time.time() - t0) / 3600:.2f} h")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mode", choices=["lists", "smoke", "train"], required=True)
    ap.add_argument("--arm", choices=["as_deployed", "no_copies"], default="as_deployed")
    ap.add_argument("--steps", type=int, default=106250, help="106,250 steps of 64 = one pass over the 6,800,000 files of the deployed list")
    ap.add_argument("--save-steps", default="53125", help="extra steps at which a checkpoint is written (the last step always is)")
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--lr", type=float, default=4e-5)
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--log-every", type=int, default=100)
    ap.add_argument("--smoke-steps", type=int, default=200)
    ap.add_argument("--out", default=None)
    ap.add_argument("--read-originals", action="store_true",
                    help="read every copy of a printed-Hangul crop from the first file of that crop (same bytes); "
                         "the lists and the number of samples per class do not change")
    for k, v in DEF.items():
        ap.add_argument("--" + k.replace("_", "-"), default=v)
    args = ap.parse_args()
    if args.mode == "lists":
        _, _, _, _, summary = build_lists(args)
        out = args.out or "runs/ablation_train"
        os.makedirs(out, exist_ok=True)
        json.dump(summary, open(os.path.join(out, "rec_lists_summary.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(json.dumps(summary, ensure_ascii=False, indent=1))
    else:
        run(args, smoke=(args.mode == "smoke"))


if __name__ == "__main__":
    main()
