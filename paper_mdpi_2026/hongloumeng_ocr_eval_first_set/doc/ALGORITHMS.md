# Algorithms of the article

Pseudocode of the two procedures, as given in the Supplementary Materials of the article. "Section S…" and "Table S…" refer to that supplement, "Section 3.x" and "Section 4.x" to the article. The names in `code font` inside the text are function names of the deployed code, which is to be added to this repository before the article is published.

## Algorithm 1 — Synthesis of mixed-script pages for the Kuk-Hanmun detector

On a real regular-script page, half of the Chinese characters are erased and a printed character from the Hangul
pool of Section S2 is pasted into each erased position. The layout of the page, its columns and the remaining
Chinese characters are real; the Hangul characters are inserted.

```
Algorithm 1  Synthesis of two mixed-script pages from one regular-script page

Input   P       regular-script page image with N annotated characters (c_i, b_i, l_i):
                c_i = character, b_i = (x_i, y_i, w_i, h_i) = box,
                l_i = line and position indices
        H       character pool of Section S2 (step 5): files (g, k) = image g of one
                character with label k; 1,490 files for each Hangul syllable
        rho     share of positions that keep their Chinese character
                in the first page (0.5)
        lambda  largest width of an inserted glyph relative to the box
                it replaces (1.2 *)
        tau     binarization threshold, or none (192 *)
Output  two pages (S_1, L_1) and (S_2, L_2);
        L = list of (character, box, line and position indices)

 1  G <- grayscale(P)
 2  if tau is set:  G <- 255 where G > tau, 0 elsewhere
 3  A <- random subset of {1..N} with round(rho * N) elements
        (a half is rounded to the even integer);   B <- {1..N} \ A
 4  pi <- random permutation of the files of H   # a new one for every source page
 5  for (K, E) in ((A, B), (B, A)):      # K keeps its Chinese character, E is replaced
 6      S <- copy of G;   for i in E: fill box b_i of S with white
 7      L <- [(c_i, b_i, l_i) for i in K]
 8      for i in E:
 9          (g, k) <- next file of pi    # no file is used twice on the two pages
10          g <- grayscale(g);   if tau is set:  g <- 255 where g > tau, 0 elsewhere
11          g <- resize g to height h_i, aspect ratio kept
12          if width(g) > lambda * w_i:
                g <- resize g to width lambda * w_i, height unchanged
13          paste g into S, centered on the center of b_i (size and upper-left
            corner truncated to whole pixels; g replaces the pixels under it);
            b' <- the pasted rectangle
14          L <- L + [(k, b', l_i)]
15      sort L by line and position indices;   output (S, L)

* Values of the run that produced the training pages of the detector. The run that
  produced its validation pages used lambda = 1.4, no binarization, and the pool
  before the selection of step 5 of Section S2.
```

Properties that follow from the procedure:

- The two output pages are complementary: a position that is Chinese in one page is Hangul in the other, so each
  page is close to half Chinese and half Hangul (measured share of Hangul boxes 0.497; about 181 boxes per page).
- An inserted glyph takes the height of the erased character and is centered on it; step 12 compresses a wide glyph
  horizontally only. With lambda = 1.2 a glyph can reach up to a tenth of the box width beyond each side of the
  erased box and then replaces what is there. A glyph whose rectangle would extend beyond the page is not pasted:
  its position stays white and has no label. The page size is that of the source page (median 1,200 × 1,677
  pixels).
- The pasted characters are *printed* glyphs in several typefaces, drawn at random from the pool, in which every
  Hangul syllable has the same number of files; 0.6% of the files of the pool are digits and punctuation marks,
  which are pasted in the same way. The inserted text is therefore a random sequence of syllables; it is not Korean
  text and not a reading gloss of the neighboring Chinese characters. The frame lines of the source page remain.
- The files of the pool are in part identical copies of one another (Section S2), so step 9 excludes the repetition
  of a file on the two pages, not the repetition of an image.
- No noise, blur, rotation, skew or background texture is added at this stage.
- Interpolation: area interpolation when a glyph is reduced, bicubic when it is enlarged.

## Algorithm 2 — The deployed inference pipeline

The steps, in the order in which they are executed (duplicate suppression, item 3, runs directly after each
detector call of items 1 and 2):

1. **Old Hangul detection.** The old Hangul detector is applied to the page image as scanned (color).
2. **Kuk-Hanmun detection, two passes.** The Kuk-Hanmun detector is applied to the same image and, if this pass
   returns at least one box, to a copy binarized with Otsu's threshold; the pass with more boxes after duplicate
   suppression (item 3) is kept, and a tie keeps the first pass.
3. **Duplicate suppression** within the output of each detector call, applied directly after that call.
4. **Merge** of the two outputs, with priority for the old Hangul boxes.
5. **Recognition.** Each remaining box is read by exactly one recognizer, on a crop of the original color image.
6. **Reading order.**

```
Algorithm 2  Inference on one page image I (whole-page mode, as used for all results in Section 4.3)

Models     D_old, D_kuk  single-class character detectors
                         (old Hangul branch, Kuk-Hanmun branch)
           R_old, R_kuk  character classifiers (5,279 classes; 12,839 classes)
Constants  delta = 0.1 (duplicate suppression), alpha = 0.5 (reading-order tolerance)
Detector   D(I) returns the boxes with a score of at least 0.05 after non-maximum
output     suppression at IoU 0.5 (at most 3,000); the pipeline applies no other
           score threshold

 1  O  <- Dedup(D_old(I), delta)
 2  K  <- Dedup(D_kuk(I), delta)
 3  if K is not empty:
 4      K_b <- Dedup(D_kuk(OtsuBinarize(I)), delta)
 5      if |K_b| > |K|:  K <- K_b         # a tie keeps the pass on the original image
 6  K' <- { k in K : for every o in O,
            ||center(k) - center(o)||^2 >= (w_o / 2)^2 + (h_o / 2)^2 }
 7  for o in O:    char(o) <- R_old(crop(I, o))
 8  for k in K':   char(k) <- R_kuk(crop(I, k))
        # crop: box corners truncated to integers, no margin, resized to 128 x 128,
        #       BGR channel order
 9  return ReadingOrder(O + K', alpha)        # + : the two lists joined

function Dedup(B, delta)                  # B: boxes with detector scores
10  out <- empty list
11  for p in B:
12      N(p) <- { q in B : |x_c(p) - x_c(q)| <= delta * w_p
                           and |y_c(p) - y_c(q)| <= delta * h_p }
13      q* <- box of N(p) with the highest score (the first one in B if scores are equal)
14      if q* is not yet in out:  append q* to out
15  return out

function ReadingOrder(B, alpha)
        # vertical text: columns from right to left, top to bottom inside a column
16  t_x <- alpha * mean box width of B;   t_y <- alpha * mean box height of B
17  col(b) <- index of the group of b when the x-centers of all boxes are sorted
              and a new group starts wherever two consecutive values differ
              by more than t_x
18  row(b) <- the same grouping applied to the y-centers of all boxes, with t_y
19  sort B by (col descending, row ascending); the sort is stable, so boxes with the
    same (col, row) keep their order in O + K';  number the boxes 1, 2, ... in this order
20  return B with, for each box: character, box, detector score, global order (from 1),
           line index (0 = rightmost column), order in line (0 = first box of its
           column in the sorted order)
```

Points that are easy to misread (step numbers refer to Algorithm 2, not to the list above):

- **Step 6 is not an IoU test and does not compare scores.** A Kuk-Hanmun box is discarded when its center lies
  inside the circle that is centered on an old Hangul box and whose radius is the half-diagonal of that box. The recognizers are not consulted: the
  assignment of a box to a recognizer is fixed before recognition. Section 4.3.3 of the article reports how often
  this rule fails (Tables 9 and 10 of the article).
- **Steps 7–8 read the original color image** even when the binarized pass was selected in step 5; binarization
  affects only where the Kuk-Hanmun boxes are.
- **Detector input and output.** Each detector call uses test-time augmentation over five input sizes,
  (1333, 800), (1280, 1280), (1280, 800), (1152, 1152), (1024, 1024), with the aspect ratio kept and without
  flipping; score threshold 0.05, non-maximum suppression at IoU 0.5, at most 3,000 boxes per image. The score that
  the deployed pipeline returns with each character is this detector score; the probability of the classifier is
  not returned.
- **The row grouping of step 18 is global** (all boxes of the page), not per column. On pages with two registers
  whose rows are not aligned this gives a wrong order inside a column; Section 4.3.2 of the article reports the
  measured agreement with the reference reading order (order agreement, Section S6).
- **Tiled mode.** The deployed code has a second mode for very large scans (windows of 800 pixels that overlap by 300
  pixels, the same duplicate suppression applied across windows). It was not used for any result of the article.
- **Input normalization of the recognizers in the deployed pipeline.** Both recognizers receive crops normalized
  with the ImageNet mean and standard deviation. The Kuk-Hanmun recognizer was trained with a mean and a standard
  deviation of 0.5 (Table S2). All results of Section 4.3 of the article are those of the pipeline as deployed; the
  effect of the difference is given in the last row of Table 12 of the article and in Table S4.
