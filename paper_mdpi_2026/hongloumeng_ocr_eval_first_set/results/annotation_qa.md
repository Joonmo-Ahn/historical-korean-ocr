# Ground-truth quality report

- folder: annotation
- pages: 10

Label provenance is read from the `code` field of the labeling tool: *box added* = no code (box drawn by the annotator); *label typed* = code is the hexadecimal form of the comment; *label changed* = code still holds an earlier value; *box adjusted* = non-integer coordinates. These are proxies of human edits, not an audit trail.

| Page | Vol. | Records | Ignored | Chinese | Hangul | Archaic Hangul | Other | Box added | Label typed | Label changed | Box adjusted | >1 grapheme | Index is 1..N | Overlapping pairs (IoU>0.8) | Box <10 px | Out of image |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0003 | 001 | 517 | 1 | 128 | 307 | 81 | 0 | 7 | 7 | 26 | 20 | 0 | yes | 0 | 1 | 0 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0004 | 001 | 490 | 1 | 120 | 296 | 73 | 0 | 6 | 10 | 22 | 26 | 0 | yes | 0 | 1 | 0 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0005 | 001 | 518 | 1 | 134 | 309 | 74 | 0 | 0 | 44 | 0 | 16 | 0 | yes | 0 | 1 | 0 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0006 | 001 | 518 | 2 | 136 | 296 | 84 | 0 | 0 | 31 | 0 | 11 | 0 | yes | 0 | 2 | 0 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0007 | 001 | 507 | 1 | 130 | 291 | 85 | 0 | 0 | 36 | 0 | 16 | 0 | yes | 0 | 1 | 0 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0008 | 001 | 457 | 2 | 115 | 272 | 68 | 0 | 0 | 32 | 0 | 13 | 0 | yes | 0 | 2 | 0 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0009 | 001 | 424 | 0 | 107 | 248 | 69 | 0 | 0 | 46 | 0 | 19 | 0 | yes | 0 | 0 | 0 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0010 | 001 | 501 | 1 | 122 | 300 | 78 | 0 | 0 | 40 | 0 | 20 | 0 | yes | 0 | 1 | 0 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0011 | 001 | 498 | 0 | 116 | 297 | 85 | 0 | 0 | 40 | 0 | 16 | 0 | yes | 0 | 0 | 0 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0012 | 001 | 496 | 2 | 124 | 292 | 78 | 0 | 0 | 44 | 0 | 30 | 0 | yes | 0 | 2 | 0 |
| **total** | | 4926 | 11 | 1232 | 2908 | 775 | 0 | 13 | 330 | 48 | 187 | 0 | | 0 | 11 | 0 |
