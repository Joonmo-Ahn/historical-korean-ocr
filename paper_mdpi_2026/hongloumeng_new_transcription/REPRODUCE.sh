#!/usr/bin/env bash
# Run in this folder. Recomputes every file of results/ with the evaluation script of ../hongloumeng_ocr_eval.
# No bootstrap intervals are computed (--boot 0): the set has two pages, one per volume.
set -e
EVAL="python3 ../hongloumeng_ocr_eval/code/evaluate_hongloumeng.py char --boot 0 --variants unihan=../hongloumeng_ocr_eval/resources/variants_unihan18.tsv"
mkdir -p results
run() {   # <annotation folder> <output folder> <name of the result files> <title>
  $EVAL --gt "$1" --pred "$2" --name "$4" --out-md "results/$3.md" --out-json "results/$3.json"
}
# the entries of the annotator as typed (the values of the article)
run annotation_new            system_outputs/ours_deployed  pipeline_vs_new_transcription  'Deployed pipeline vs. new transcription'
run annotation_compared_label system_outputs/ours_deployed  pipeline_vs_compared_label     'Deployed pipeline vs. compared label'
run annotation_new            system_outputs/compared_label compared_label_vs_new_transcription 'Compared label vs. new transcription'
# the same three comparisons without the eight shifted records of volume 4, page 0035
run annotation_new_without_shifted8            system_outputs/ours_deployed  pipeline_vs_new_transcription_without_shifted8  'Deployed pipeline vs. new transcription, without the eight shifted records'
run annotation_compared_label_without_shifted8 system_outputs/ours_deployed  pipeline_vs_compared_label_without_shifted8     'Deployed pipeline vs. compared label, without the eight shifted records'
run annotation_new_without_shifted8            system_outputs/compared_label compared_label_vs_new_transcription_without_shifted8 'Compared label vs. new transcription, without the eight shifted records'
