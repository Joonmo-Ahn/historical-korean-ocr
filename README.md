# historical-korean-ocr

OCR for Korean historical documents in which Chinese characters (Hanja), Hangul and archaic Hangul stand on the
same page (Kuk-Hanmun mixed script).

This repository accompanies the article "Development of Multilingual Mixed-Script OCR for Modern Documents in Korea
in the 1900s and Its Application to Honglou Meng" (*Publications*, MDPI, Special Issue "Digital Humanities and
Ancient Manuscripts"; under review).

## Contents

| Folder | Content | Status |
|---|---|---|
| `paper_mdpi_2026/hongloumeng_ocr_eval/` | Character-level annotation of 23 pages of a Korean manuscript translation of *Honglou Meng* (Jangseogak Archives, shelf mark K4-6864; volume 1: 10 pages, volumes 2–6: 13 pages), the evaluation script, the outputs of our pipeline and of four public systems on these pages, and the commands that recompute every score | available |
| `paper_mdpi_2026/hongloumeng_ocr_eval_first_set/` | The first set (10 pages of volume 1) with everything above and, in addition, the outputs of the variants of the pipeline (one model replaced); the detailed analyses of the article were made on this set | available |
| `paper_mdpi_2026/hongloumeng_ocr_eval_upper_register/` | The upper register of the 23 pages (Chinese characters with their Hangul readings): annotation above the cut, outputs and scores | available |
| `paper_mdpi_2026/hongloumeng_new_transcription/` | Two further pages (volume 2, page 0034; volume 4, page 0035), upper register: a new transcription typed without sight of any transcription, the label it is compared with, the output of the pipeline, and the scores (Section 4.7 of the article) | available |
| `paper_mdpi_2026/EXTENDED_RESULTS.md` | Values of the article for all 23 pages, by imaging group, by volume and for the upper register | available |
| `paper_mdpi_2026/control_runs/` | Training scripts and results of the two control runs (`RESULTS.md`: one epoch; `RESULTS_4_PASSES.md`: recognizer, four passes) of the article (detector without inserted Hangul; recognizer without the copies that equalize the Hangul classes) | available |
| `code/` | Training and inference code of the pipeline: synthesis of the training pages, detectors (Cascade R-CNN with HRNet), recognizers (ResNet-50, DenseNet-121), inference with the merge rule. `code/README.md` lists the origin of every file, what was changed, and the code that is not preserved | available |
| model weights | the four deployed models | to be deposited at https://doi.org/10.5281/zenodo.25085438 under CC BY-NC 4.0 before the article is published |

Start with `paper_mdpi_2026/hongloumeng_ocr_eval/README.md`.

## What is not here

- The page images of the manuscript. The annotation refers to them by their identifiers.
- The training material. It was built from datasets of AI-Hub (www.aihub.or.kr), which were produced in projects of
  the National Information Society Agency (NIA) of Korea; the terms of use of AI-Hub do not allow redistribution.
  The article names the datasets.

## License

MIT (file `LICENSE`). The model weights on Zenodo are licensed separately under CC BY-NC 4.0 and are not covered by
the MIT license. `paper_mdpi_2026/hongloumeng_ocr_eval/resources/variants_unihan18.tsv` is derived from the
Unicode Han Database and is distributed under the Unicode license. The configuration files of the detectors are derived
from MMDetection (Apache License 2.0); `THIRD_PARTY_LICENSES.md` lists the third-party material.
