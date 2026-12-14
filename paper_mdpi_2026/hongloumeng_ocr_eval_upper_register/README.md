# Upper register of the annotated Honglou Meng pages

The annotated pages have two registers: an upper register in which Chinese characters and their Hangul readings
are written in small double lines, and a lower register with the Korean translation in large Hangul. On every
annotated page a horizontal band without reference boxes separates the two. This folder holds the part of the
material that lies above that band (Section 4.3.2, Table 8, Section 4.4 and Supplementary Table S16 of the article).

| Path | Content |
|---|---|
| `register_split.json` | per page: the height of the cut (`split_y`), the width of the band, and the number of reference characters and of output characters above it |
| `annotation/` | the records of `../hongloumeng_ocr_eval/annotation/` that lie above the cut (23 files) |
| `system_outputs/ours_deployed/` | the output of the deployed pipeline on the whole page, restricted to the boxes above the cut |
| `system_outputs/<other system>/` | the output of the public systems on the page image cut at `split_y` |
| `results/` | the scores, written by `../hongloumeng_ocr_eval/code/evaluate_hongloumeng.py` |
| `make_register_subset.py` | the script that makes the cut from the annotation and the output of the pipeline |

The page images are not part of this repository. The values of the article are collected in `../EXTENDED_RESULTS.md`.
