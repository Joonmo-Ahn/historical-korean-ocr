# How the reference annotation was made

## Procedure

1. **Pre-annotation.** Each page image was processed by the OCR pipeline of the article. Its output — one box and
   one character per detected character — was loaded into a labeling tool.
2. **Correction.** The annotator, one of the authors, compared the boxes and the characters with the page image and corrected them in the
   tool. The files show three kinds of correction: boxes moved or resized, boxes drawn for characters that had not
   been detected, and characters retyped (counts in the next section).
   No page was annotated a second time.
3. **Records without a transcription.** 11 of the 11,662 records of this version have a box but no transcription. The evaluation script removes such a record from the
   reference. It treats the marks □ ■ 〓 ▨ ? ？ * in the same way; none of these marks occurs in this version.
4. **Reading order.** The `index` field numbers the characters of a page in reading order. In the files of this
   version the order is: columns from right to left, from top to bottom inside a column, and the upper register
   before the lower register. Checked on the files: in 11,586 of the 11,639 pairs of consecutive characters the next character is below the previous one in the same column (10,517) or in a column further to the left (1,069); the other 53 pairs include the change from the upper to the lower register, one on each page.

## What the files show about the corrections

The labeling tool keeps, in the field `code`, a trace of how a record was edited. The quality report
(`results/annotation_qa.md`) counts these traces. They are indications of human edits, not a complete record of
them.

| Records | Box added | Transcription typed | Transcription changed | Box adjusted | Without transcription |
|---|---|---|---|---|---|
| 11,662 | 41 | 331 | 710 | 462 | 11 |

How to read the table. *Box added* is a record without `code`: the annotator drew the box. *Transcription typed* is
a record whose `code` is the hexadecimal code point of the transcription: the annotator typed the character.
*Transcription changed* is a record whose `code` still holds an earlier value that differs from the transcription.
*Box adjusted* is a record with non-integer coordinates: the box was moved or resized by hand. A box that the
annotator removed leaves no trace, so removals cannot be counted.

## What this means for the scores

A reference made by correcting the output of a system can favor that system. Four effects should be kept in mind.

- **Box geometry.** Most reference boxes are boxes that the pipeline proposed. The pipeline's boxes therefore match
  the reference boxes more closely than the boxes of an independent system would. The box-matched scores, and the
  detection scores in particular, are favorable to the pipeline of the article. The bag-of-characters scores do not
  use the boxes.
- **Characters that nobody added.** A character that the pipeline missed is in the reference only if the annotator
  noticed the gap and drew a box. The files cannot show how many such characters remain.
- **Errors that nobody corrected.** A wrong character of the pre-annotation that the annotator did not correct is
  counted as correct for the pipeline and as an error for a system that read the character correctly.
- **More than one defensible transcription.** Where a character can be transcribed in more than one way (variant
  forms of a Chinese character, for example), the form that the pipeline output stands in the reference unless the
  annotator changed it. The variant-tolerant scores of the evaluation script reduce this effect for the variants
  listed in the table of `resources/`.

The scores of the pipeline of the article are therefore biased upward. The bag-of-characters scores remove the first
effect and not the others.

An independent second annotation of a sample of pages would measure the last three effects.
No second annotation exists for this version.

## Known issues of this version

A check of the ink color of every reference character (on these pages the Chinese text is written in red and the
Hangul in black) flagged two records as uncorrected errors of the pre-annotation: record 147 of page image 0004 (a
stain transcribed as a Chinese character) and record 165 of page image 0010 (a red Chinese character transcribed as
an archaic Hangul syllable). A comparison of the Chinese reference characters with public transcriptions of two
printed editions points to 15 further labels that we judge to be errors (Supplementary Table S15 of the article).
The files of this version are unchanged; the article states the effect on the scores (Section 4.3.1).
