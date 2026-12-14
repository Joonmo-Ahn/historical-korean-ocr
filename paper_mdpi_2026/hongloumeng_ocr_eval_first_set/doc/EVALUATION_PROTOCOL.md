# Evaluation protocol on the annotated Honglou Meng pages

The protocol is implemented in `evaluate_hongloumeng.py`, which is released with the annotation.

- **Reference.** One record per character: box, transcription and reading index (the `index` field of the
  annotation file, which gives the reference reading order). Text is compared after Unicode NFC normalization and
  the removal of white space, one extended grapheme cluster per character (an archaic syllable written with
  conjoining jamo counts as one character). Scripts: Chinese characters, Hangul syllables (precomposed,
  U+AC00–U+D7A3), archaic Hangul (conjoining jamo sequences); the script of an output character is determined from
  its code points in the same way. Records whose transcription is empty or an illegibility mark are *ignored
  records* (11 on the present pages): they take part in the matching, they are not counted as reference characters,
  and a predicted box matched to one of them is removed from the predictions.
- **Matching.** Predicted and reference boxes are matched one to one by the Hungarian algorithm (SciPy
  `linear_sum_assignment`) with the cost −(1 + IoU) for a pair with IoU ≥ 0.5 and 0 for every other pair; pairs
  below 0.5 are not matched. The assignment maximizes the sum of 1 + IoU over the matched pairs. Every admissible
  pair contributes between 1.5 and 2, so the assignment has the largest possible number of pairs whenever fewer
  than four pairs compete for the same boxes, which is the case for character boxes, and among such assignments
  the largest total overlap. Transcriptions play no part in the matching. When two predicted boxes overlap one reference box at
  IoU ≥ 0.5 and nothing else, the one with the larger IoU is matched and the other is an unmatched prediction.
- **Detection precision, recall, F1.** A predicted box is correct when it is matched. Precision = matched boxes /
  predicted boxes; recall = matched boxes / reference characters.
- **End-to-end precision, recall, F1.** A predicted character is correct when its box is matched *and* its
  transcription equals the reference. By script, recall is taken over the reference characters of the script and
  precision over the predicted characters whose output character belongs to the script. *Accuracy on detected
  characters* = correctly read characters / matched reference characters.
- **Box-aligned character error rate** (in the result files, `cer_aligned`). (Substitutions + deletions +
  insertions) /
  reference characters, where a substitution is a matched pair with different transcriptions, a deletion an
  unmatched reference character, and an insertion an unmatched prediction. It does not depend on the reading
  order, so it is not the character error rate of a transcription.
- **Reading order.** Order agreement = length of the longest strictly increasing subsequence of the predicted
  global order, taken over the matched reference characters in reference order, divided by the number of matched
  characters.
- **Character error rate of the serialized output** (in the result files, `cer_seq`). The edit distance between
  the reference characters in reference order and all output characters in the order given by the system, divided
  by the number of reference characters. This is the character error rate in the usual sense of the term. On the
  annotated pages it is 0.9715 (95% CI 0.9665–0.9760) for our pipeline, whose box-aligned character error rate is
  0.0869: the characters are read, but they are not output in the reading order of these pages (Section
  4.3.2 of the article). The value can exceed 1 when a system outputs more characters than the page has.
- **Order-free score for systems that output lines or text.** The output is normalized like the reference (NFC,
  white space removed, one extended grapheme cluster per character); every remaining character counts as an output
  character, punctuation marks, digits and Latin letters included, and nothing else is removed.
  Bag-of-characters precision, recall and F1: per page, the multiset of output characters is intersected with the
  multiset of reference characters; precision = intersection / output characters, recall = intersection / reference
  characters. The same score is computed for our pipeline. A stricter variant exists for systems that return line
  regions with boxes: a reference character is assigned to the region that contains its center (the smallest one
  if several do) and can be matched only by an output character of that region; a reference character whose center
  lies in no region is missed.
- **Variant-tolerant scores.** The end-to-end and order-free scores, recomputed so that a substitution between two
  variant forms of one character counts as correct. The variant pairs are taken from two public tables, each
  applied separately, symmetrically and without transitive closure: the Unihan database of Unicode 18.0 (fields
  kSemanticVariant, kZVariant, kSimplifiedVariant, kTraditionalVariant, kJapaneseOldVariant and
  kJapaneseNewVariant; 9,144 pairs) and the variant dictionary of the Ministry of Education of Taiwan (24,227
  pairs). The variant-tolerant scores are reported next to the strict scores and do not replace them. On the
  annotated pages, the end-to-end recall of Chinese characters of our pipeline is 0.7403 strict, 0.7614 with the
  pairs of the first table and 0.7735 with those of the second.
- **Uncertainty.** 95% confidence intervals are percentile intervals of a bootstrap over pages (10,000 resamples
  with replacement within each volume, seed 20261214); in each resample the measure is recomputed from the pooled
  counts of the drawn pages. Two systems are compared on the same resamples (paired bootstrap): reported are the
  percentile interval of the difference and the two-sided p-value 2 · min(P(d ≤ 0), P(d ≥ 0)), together with the
  two-sided Wilcoxon signed-rank test on the per-page values of the measure (pages with equal values are left
  out). While all annotated pages come from one volume, the stratification by volume has no effect.
- **Aggregation.** Micro (the counts of all pages pooled before any division) for every value in the article; the
  means over pages and over volumes are also written to the result files.

Note on this package. The second variant table (Ministry of Education, Taiwan) is not redistributed here, so the result files of `results/` hold the variant-tolerant scores for the Unihan table only (keys ending in `@unihan`).

The file formats of the reference and of the system outputs, and the exact definition of each key of the result files, are in the header of `code/evaluate_hongloumeng.py`.
