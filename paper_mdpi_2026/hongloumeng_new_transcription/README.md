# New transcription of the upper register of two further pages

Material of Section 4.7 and Table 14 of the article: a new transcription of the upper register of two pages of the
*Honglou Meng* manuscript that are not among the 23 annotated pages, the label it is compared with, the output of the
deployed pipeline on these pages, the scores, and the commands that recompute them.

| Page | Identifier of the image | Characters of the upper register |
|---|---|---|
| volume 2, page 0034 | `K4-6864_002_紅樓夢_홍루몽(40)_0034` | 298 |
| volume 4, page 0035 | `K4-6864_004_紅樓夢_홍루몽(41)_0035` | 295 |

The upper register holds the Chinese text with its Hangul readings. The lower register of the two pages was not
transcribed again and is not part of this folder. The page images are not included (see the README at the root of the
repository).

## How the new transcription was made

- For each page the annotator received the scan and a sheet that lists the boxes of the page: number of the box,
  register, column counted from the right, and position in the column (`annotation_sheets/`). The sheet shows no
  transcription, neither the label nor the output of the pipeline. The annotator typed the character of every box of
  the upper register.
- The boxes are those of the compared label. Only the characters are new.
- The transcription was typed by the annotator who had earlier corrected part of the compared label. It was made
  without sight of any transcription, but it is not the work of a second person; this folder therefore calls it a new
  transcription.
- The compared label (`annotation_compared_label/`) is the label of the same boxes made in the way of the reference of
  the 23 pages.

## Eight shifted entries, kept as typed

On page 0035 of volume 4, the box with sheet number 157 lies in the gutter between the two leaves and encloses no
character. The annotator typed there the first character of the following column, so the seven entries of that column
(sheet numbers 158–164) stand one box too early. These eight entries are not corrected: `annotation_new/` holds them as
they were typed, and the values of the article are computed from them. The folders `*_without_shifted8/` hold copies in
which the transcription of these eight boxes is empty, so that the evaluation script ignores them; they show how much
the eight entries change the scores (end-to-end F1 of the pipeline 0.8464 instead of 0.8349; agreement of the two
transcriptions 555/585 = 0.9487 instead of 555/593 = 0.9359).

## Scores

Matching one to one at IoU ≥ 0.5, exact match of the characters after NFC, micro average over the two pages; the
script and the definitions are those of `../hongloumeng_ocr_eval/` (`README.md`, `doc/EVALUATION_PROTOCOL.md`).

As typed (values of the article):

| Comparison | Reference characters | Compared characters | Detection F1 | E2E precision | E2E recall | E2E F1 | E2E F1, Unihan variants accepted | E2E recall, Chinese characters | E2E recall, Hangul | E2E recall, old Hangul | File |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Deployed pipeline vs. new transcription | 593 | 588 | 0.9822 | 0.8384 | 0.8314 | 0.8349 | 0.8434 | 0.7138 (212/297) | 0.9858 (208/211) | 0.8588 (73/85) | `results/pipeline_vs_new_transcription.md` |
| Deployed pipeline vs. compared label | 593 | 588 | 0.9822 | 0.8776 | 0.8702 | 0.8738 | 0.8857 | 0.7432 (220/296) | 0.9955 (220/221) | 1.0000 (76/76) | `results/pipeline_vs_compared_label.md` |
| Compared label vs. new transcription (agreement) | 593 | 593 | 1.0000 | 0.9359 | 0.9359 | 0.9359 | 0.9545 | 0.9226 (274/297) | 0.9858 (208/211) | 0.8588 (73/85) | `results/compared_label_vs_new_transcription.md` |

Without the eight shifted entries:

| Comparison | Reference characters | Compared characters | Detection F1 | E2E precision | E2E recall | E2E F1 | E2E F1, Unihan variants accepted | E2E recall, Chinese characters | E2E recall, Hangul | E2E recall, old Hangul | File |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Deployed pipeline vs. new transcription | 585 | 580 | 0.9820 | 0.8500 | 0.8427 | 0.8464 | 0.8549 | 0.7336 (212/289) | 0.9858 (208/211) | 0.8588 (73/85) | `results/pipeline_vs_new_transcription_without_shifted8.md` |
| Deployed pipeline vs. compared label | 585 | 580 | 0.9820 | 0.8776 | 0.8701 | 0.8738 | 0.8858 | 0.7396 (213/288) | 0.9955 (220/221) | 1.0000 (76/76) | `results/pipeline_vs_compared_label_without_shifted8.md` |
| Compared label vs. new transcription (agreement) | 585 | 585 | 1.0000 | 0.9487 | 0.9487 | 0.9487 | 0.9675 | 0.9481 (274/289) | 0.9858 (208/211) | 0.8588 (73/85) | `results/compared_label_vs_new_transcription_without_shifted8.md` |

How to read the tables: each row scores the first item against the second; in the third row the compared label is
scored as if it were a system output, so its end-to-end recall is the share of the boxes on which the two
transcriptions give the same character. `sheet_to_box/` lists both transcriptions box by box.

## Limits

- Two pages, one annotator, upper register only. No confidence intervals are given: with one page per volume the
  page-level bootstrap of the other packages has no spread.
- The boxes come from the compared label. The detection scores therefore do not measure the detectors against boxes
  drawn anew; only the characters are new.
- The output of the pipeline for the upper register (`system_outputs/ours_deployed/`) is the part of its output on the
  whole page whose box overlaps a box of the upper register more than any box of the lower register.

## Files

| Path | Content |
|---|---|
| `annotation_sheets/sheet_vol2_0034.csv`, `sheet_vol4_0035.csv` | the sheets as the annotator returned them. Columns (headers in Korean): number of the box, register (상단 = upper, 하단 = lower), column from the right, position in the column, character typed, remarks |
| `sheet_to_box/<page>.json` | for every box of the upper register: sheet number, column, position, box `[x1, y1, x2, y2]` in pixels of the scan, new transcription, compared label |
| `annotation_new/<page>.json` | the new transcription in the format of the annotation of the other packages (`labels[].comment`, `labels[].mark`) |
| `annotation_compared_label/<page>.json` | the compared label, same format |
| `annotation_new_without_shifted8/`, `annotation_compared_label_without_shifted8/` | copies with the eight boxes left without transcription |
| `system_outputs/ours_deployed/<page>.json` | output of the deployed pipeline, upper register |
| `system_outputs/compared_label/<page>.json` | the compared label written in the format of a system output, for the agreement |
| `results/*.md`, `results/*.json` | the scores |
| `REPRODUCE.sh` | recomputes every file of `results/` |

```bash
cd paper_mdpi_2026/hongloumeng_new_transcription
bash REPRODUCE.sh
```
