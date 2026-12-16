# Where the text in hexagrams.json comes from

| Fields | What it is | Basis |
|---|---|---|
| `guaci`, `lines[i][0]`, `yong[0]` | 卦辭 and 爻辭 of the 周易 | Ancient text, public domain |
| `daxiang` | 大象傳 | Ancient text, public domain |
| `name`, `upper`, `lower`, `number` | Traditional names and King Wen order | Public domain |
| `en` | Short English glosses of the names | Written for this project |
| `keyword`, `summary`, `advice`, `lines[i][1]`, `yong[1]` | Modern Traditional Chinese explanations | Written for the author's own LiuYao app; its source records no external source |
| `en_text` (source: `en.json`) | English version of the modern explanations and line meanings | Written for this skill |

The author publishes the modern layers, with the rest of this repository, under MIT-0.

## Regenerating

`node scripts/gen.mjs` rebuilds `hexagrams.json` and `assets/oracle-app.html`. English texts live in `en.json`. The Chinese layer comes from the private LiuYao source tree (`server/src/lib/yijing`); without it the script keeps the Chinese text already in `hexagrams.json`, so edit it there.

The classical text has been checked for completeness and spot-checked, not collated against a reference edition of the 周易.
