#!/usr/bin/env bash
# run in this folder; recomputes the score of the deployed pipeline on the upper register
set -e
python3 ../hongloumeng_ocr_eval/code/evaluate_hongloumeng.py char --gt annotation --pred system_outputs/ours_deployed --name 'Deployed pipeline (ours), upper register' --variants unihan=../hongloumeng_ocr_eval/resources/variants_unihan18.tsv --out-md results/ours_deployed.md --out-json results/ours_deployed.json
