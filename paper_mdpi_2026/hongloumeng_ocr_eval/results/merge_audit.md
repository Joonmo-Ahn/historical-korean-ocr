# Merge-rule audit

- pages: 23; reference characters: 11,651; matching IoU >= 0.5
- candidate boxes: old Hangul detector 9,317; Kuk-Hanmun detector 11,750, of which 9,383 were discarded by the merge rule. Of the discarded boxes, 792 overlap no old Hangul box at IoU >= 0.5 (0 overlap none at all), and 46 have their center outside every old Hangul box. 0 Kuk-Hanmun boxes were kept although an old Hangul box overlaps them at IoU >= 0.5.

## Situation of every reference character

The boxes of each detector are matched to the reference boxes separately, so the two lost situations (E, F) can differ by a few characters from the deletions of the end-to-end evaluation, in which the final output is matched as a whole.

| Situation | Chinese | correct | Hangul | correct | Archaic Hangul | correct | All | Share |
|---|---|---|---|---|---|---|---|---|
| A. Kuk-Hanmun box only (kept) | 2,365 | 2,072 | 0 | 0 | 0 | 0 | 2,365 | 0.2030 |
| B. Old Hangul box only | 10 | 0 | 385 | 384 | 117 | 115 | 512 | 0.0439 |
| C. Both boxes; Kuk-Hanmun box discarded by merge | 419 | 0 | 6,409 | 6,357 | 1,760 | 1,644 | 8,588 | 0.7371 |
| D. Both boxes kept (duplicate output) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0000 |
| E. Kuk-Hanmun box only; discarded by merge (false suppression) | 108 | 0 | 0 | 0 | 0 | 0 | 108 | 0.0093 |
| F. No box from either detector | 78 | 0 | 0 | 0 | 0 | 0 | 78 | 0.0067 |

## Failure rates of the merge rule

| Quantity | Count | Rate |
|---|---|---|
| Misrouting: Chinese characters read by the old Hangul recognizer because the merge discarded their Kuk-Hanmun box (C) | 419 | 0.1406 of 2,980 Chinese characters |
| … of which the discarded box had been read correctly by the Kuk-Hanmun recognizer | 369 | 0.1238 |
| False suppression: Chinese characters whose only box was discarded because of a neighboring old Hangul box (E) | 108 | 0.0362 of Chinese characters; 0.0093 of all characters (108) |
| … of which the discarded box had been read correctly by the Kuk-Hanmun recognizer | 82 | 0.0275 |
| Merge-rule failures on Chinese characters, total (C + E) | 527 | 0.1768 of Chinese characters; 0.0452 of all characters |
| Chinese characters found by the old Hangul detector only (B; a detection effect, not a merge effect) | 10 | 0.0034 |
| Chinese characters found by neither detector (F; a detection effect) | 78 | 0.0262 |
| Characters output twice (D, all scripts) | 0 | 0.0000 |
| Hangul and archaic-Hangul characters found by both detectors (C): the kept old Hangul reading is correct | 8,001 of 8,169 | 0.9794 |
| … of which the discarded Kuk-Hanmun reading was wrong (the rule prevented an error) | 6,555 | 0.8024 |

## What the Kuk-Hanmun recognizer reads on characters found by both detectors (C and D)

Rows: script of the reference character. Columns: script of the Kuk-Hanmun recognizer's top-1 reading. This shows how far that recognizer could serve as a script vote.

| Reference script | N | reads Chinese | reads Hangul syllable | reads archaic Hangul | reads other |
|---|---|---|---|---|---|
| Chinese characters | 419 | 419 (1.0000) | 0 (0.0000) | 0 (0.0000) | 0 (0.0000) |
| Hangul syllables (precomposed) | 6,409 | 3,661 (0.5712) | 2,404 (0.3751) | 0 (0.0000) | 344 (0.0537) |
| Archaic Hangul (conjoining jamo) | 1,760 | 1,355 (0.7699) | 333 (0.1892) | 0 (0.0000) | 72 (0.0409) |

## Upper bound and alternative merge policies (same pages; analysis only)

Oracle = a reference character counts as correct if either recognizer reads it correctly on any box that matches it: 11,056 / 11,651 = 0.9489 (Chinese 0.8513, Hangul 0.9943, archaic Hangul 0.9398).

| Policy | Predictions | E2E precision | E2E recall | E2E F1 | CER aligned | Chinese recall | Hangul recall | Archaic-Hangul recall | Insertions |
|---|---|---|---|---|---|---|---|---|---|
| Deployed: Kuk-Hanmun box discarded if its center is within the half-diagonal of an old Hangul box | 11,684 | 0.9048 | 0.9074 | 0.9061 | 0.1114 | 0.6953 | 0.9922 | 0.9371 | 219 |
| Kuk-Hanmun box discarded only if its center lies inside an old Hangul box | 11,730 | 0.9036 | 0.9097 | 0.9066 | 0.1099 | 0.7044 | 0.9922 | 0.9371 | 228 |
| As above, and a character found by both detectors is given to the Kuk-Hanmun recognizer when that recognizer reads a Chinese character | 11,730 | 0.5118 | 0.5153 | 0.5136 | 0.5039 | 0.8107 | 0.4576 | 0.2552 | 224 |
| Deployed rule, and a character found by both detectors is given to the Kuk-Hanmun recognizer when that recognizer reads a Chinese character | 11,684 | 0.5116 | 0.5130 | 0.5123 | 0.5055 | 0.8017 | 0.4576 | 0.2552 | 215 |
| Kuk-Hanmun box discarded only if IoU >= 0.5 with an old Hangul box | 12,476 | 0.8575 | 0.9182 | 0.8868 | 0.1596 | 0.7376 | 0.9922 | 0.9371 | 907 |
| IoU >= 0.5 pairs: keep the branch whose recognizer is more confident | 12,479 | 0.8423 | 0.9022 | 0.8712 | 0.1756 | 0.8399 | 0.9427 | 0.8540 | 906 |

## Examples of misrouted Chinese characters (reference / deployed output / discarded reading)

日 / 비 / 日 (p. 0003), 日 / 비 / 日 (p. 0003), 負 / 녯 / 負 (p. 0003), 訓 / ᄎᆐ / 訓 (p. 0003), 日 / 너 / 日 (p. 0003), 告 / 솜 / 告 (p. 0004), 負 / 녯 / 負 (p. 0004), 閨 / 니 / 閨 (p. 0004), 中 / 나 / 中 (p. 0004), 并 / 쥬 / 并 (p. 0004), 對 / 밝 / 對 (p. 0004), 十 / 구 / 十 (p. 0005), 下 / ᅟᅮ / 下 (p. 0005), 且 / 브 / 且 (p. 0006), 畢 / 과 / 畢 (p. 0007), 世 / 간 / 世 (p. 0008), 倒 / ᄒᆞᆫ / 倒 (p. 0008), 年 / 부 / 年 (p. 0008), 年 / 뇨 / 年 (p. 0009), 傳 / 부 / 傳 (p. 0009), 頭 / 텻 / 頭 (p. 0009), 世 / 브 / 世 (p. 0009), 第 / 슈 / 第 (p. 0009), 件 / ᄯᅡ / 件 (p. 0009)
