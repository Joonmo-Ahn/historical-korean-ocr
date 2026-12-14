# Merge-rule audit

- pages: 10; reference characters: 4,915; matching IoU >= 0.5
- candidate boxes: old Hangul detector 3,791; Kuk-Hanmun detector 4,832, of which 3,744 were discarded by the merge rule. Of the discarded boxes, 312 overlap no old Hangul box at IoU >= 0.5 (0 overlap none at all), and 11 have their center outside every old Hangul box. 0 Kuk-Hanmun boxes were kept although an old Hangul box overlaps them at IoU >= 0.5.

## Situation of every reference character

The boxes of each detector are matched to the reference boxes separately, so the two lost situations (E, F) can differ by a few characters from the deletions of the end-to-end evaluation, in which the final output is matched as a whole.

| Situation | Chinese | correct | Hangul | correct | Archaic Hangul | correct | All | Share |
|---|---|---|---|---|---|---|---|---|
| A. Kuk-Hanmun box only (kept) | 1,087 | 912 | 0 | 0 | 0 | 0 | 1,087 | 0.2212 |
| B. Old Hangul box only | 3 | 0 | 249 | 248 | 76 | 75 | 328 | 0.0667 |
| C. Both boxes; Kuk-Hanmun box discarded by merge | 67 | 0 | 2,659 | 2,641 | 699 | 651 | 3,425 | 0.6968 |
| D. Both boxes kept (duplicate output) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0000 |
| E. Kuk-Hanmun box only; discarded by merge (false suppression) | 25 | 0 | 0 | 0 | 0 | 0 | 25 | 0.0051 |
| F. No box from either detector | 50 | 0 | 0 | 0 | 0 | 0 | 50 | 0.0102 |

## Failure rates of the merge rule

| Quantity | Count | Rate |
|---|---|---|
| Misrouting: Chinese characters read by the old Hangul recognizer because the merge discarded their Kuk-Hanmun box (C) | 67 | 0.0544 of 1,232 Chinese characters |
| … of which the discarded box had been read correctly by the Kuk-Hanmun recognizer | 64 | 0.0519 |
| False suppression: Chinese characters whose only box was discarded because of a neighboring old Hangul box (E) | 25 | 0.0203 of Chinese characters; 0.0051 of all characters (25) |
| … of which the discarded box had been read correctly by the Kuk-Hanmun recognizer | 21 | 0.0170 |
| Merge-rule failures on Chinese characters, total (C + E) | 92 | 0.0747 of Chinese characters; 0.0187 of all characters |
| Chinese characters found by the old Hangul detector only (B; a detection effect, not a merge effect) | 3 | 0.0024 |
| Chinese characters found by neither detector (F; a detection effect) | 50 | 0.0406 |
| Characters output twice (D, all scripts) | 0 | 0.0000 |
| Hangul and archaic-Hangul characters found by both detectors (C): the kept old Hangul reading is correct | 3,292 of 3,358 | 0.9803 |
| … of which the discarded Kuk-Hanmun reading was wrong (the rule prevented an error) | 2,781 | 0.8282 |

## What the Kuk-Hanmun recognizer reads on characters found by both detectors (C and D)

Rows: script of the reference character. Columns: script of the Kuk-Hanmun recognizer's top-1 reading. This shows how far that recognizer could serve as a script vote.

| Reference script | N | reads Chinese | reads Hangul syllable | reads archaic Hangul | reads other |
|---|---|---|---|---|---|
| Chinese characters | 67 | 67 (1.0000) | 0 (0.0000) | 0 (0.0000) | 0 (0.0000) |
| Hangul syllables (precomposed) | 2,659 | 1,649 (0.6202) | 888 (0.3340) | 0 (0.0000) | 122 (0.0459) |
| Archaic Hangul (conjoining jamo) | 699 | 577 (0.8255) | 104 (0.1488) | 0 (0.0000) | 18 (0.0258) |

## Upper bound and alternative merge policies (same pages; analysis only)

Oracle = a reference character counts as correct if either recognizer reads it correctly on any box that matches it: 4,616 / 4,915 = 0.9392 (Chinese 0.8109, Hangul 0.9938, archaic Hangul 0.9381).

| Policy | Predictions | E2E precision | E2E recall | E2E F1 | CER aligned | Chinese recall | Hangul recall | Archaic-Hangul recall | Insertions |
|---|---|---|---|---|---|---|---|---|---|
| Deployed: Kuk-Hanmun box discarded if its center is within the half-diagonal of an old Hangul box | 4,879 | 0.9279 | 0.9211 | 0.9244 | 0.0869 | 0.7403 | 0.9935 | 0.9368 | 39 |
| Kuk-Hanmun box discarded only if its center lies inside an old Hangul box | 4,890 | 0.9270 | 0.9223 | 0.9246 | 0.0863 | 0.7451 | 0.9935 | 0.9368 | 42 |
| As above, and a character found by both detectors is given to the Kuk-Hanmun recognizer when that recognizer reads a Chinese character | 4,890 | 0.4928 | 0.4903 | 0.4916 | 0.5176 | 0.7930 | 0.4298 | 0.2361 | 39 |
| Deployed rule, and a character found by both detectors is given to the Kuk-Hanmun recognizer when that recognizer reads a Chinese character | 4,879 | 0.4927 | 0.4891 | 0.4909 | 0.5182 | 0.7881 | 0.4298 | 0.2361 | 36 |
| Kuk-Hanmun box discarded only if IoU >= 0.5 with an old Hangul box | 5,191 | 0.8771 | 0.9263 | 0.9010 | 0.1406 | 0.7614 | 0.9935 | 0.9368 | 329 |
| IoU >= 0.5 pairs: keep the branch whose recognizer is more confident | 5,193 | 0.8427 | 0.8903 | 0.8658 | 0.1764 | 0.8076 | 0.9391 | 0.8387 | 328 |

## Examples of misrouted Chinese characters (reference / deployed output / discarded reading)

日 / 비 / 日 (p. 0003), 日 / 비 / 日 (p. 0003), 負 / 녯 / 負 (p. 0003), 訓 / ᄎᆐ / 訓 (p. 0003), 日 / 너 / 日 (p. 0003), 告 / 솜 / 告 (p. 0004), 負 / 녯 / 負 (p. 0004), 閨 / 니 / 閨 (p. 0004), 中 / 나 / 中 (p. 0004), 并 / 쥬 / 并 (p. 0004), 對 / 밝 / 對 (p. 0004), 十 / 구 / 十 (p. 0005), 下 / ᅟᅮ / 下 (p. 0005), 且 / 브 / 且 (p. 0006), 畢 / 과 / 畢 (p. 0007), 世 / 간 / 世 (p. 0008), 倒 / ᄒᆞᆫ / 倒 (p. 0008), 年 / 부 / 年 (p. 0008), 年 / 뇨 / 年 (p. 0009), 傳 / 부 / 傳 (p. 0009), 頭 / 텻 / 頭 (p. 0009), 世 / 브 / 世 (p. 0009), 第 / 슈 / 第 (p. 0009), 件 / ᄯᅡ / 件 (p. 0009)
