# Akatsuki Defense (疾风拂晓) v2.13 – English & Vietnamese translation

**Status: work in progress, about 80% done.** 6,693 of 8,340 unique text segments are translated.
Every hero, unit, ability, item and buff name is translated. Some long tooltips and script messages are still in Chinese.

- `maps/AkatsukiDefense_2_13_en.w3x`: English build (WC3 TFT, made for 1.27b)
- `maps/AkatsukiDefense_2_13_vi.w3x`: Vietnamese build

## How it was made
The map is w3x2lni "slk"-optimised and protected (no listfile, sector-size trick), but its files are not encrypted.
`tools/` contains a small MPQ reader and repacker. All translatable strings come from:
`war3map.j`, `Units/*Func.txt`, `Units/CommandStrings.txt`, `war3mapSkin.txt`, `war3mapMisc.txt`, `war3map.w3i`, `war3map.w3d`, and the destructable names in `Units/DestructableData.slk`.

The text is split into lines with numbers masked (`{0}`), then deduplicated, so each phrase is translated once and names stay consistent.
These are deliberately left untouched: model and texture paths, chat-command aliases, and VIP player-name checks.

- `work/glossary_seed.tsv`: core CN→EN→VI glossary (attributes 体/技/术 = Body/Tech/Jutsu = Thể/Kỹ/Thuật, etc.)
- `work/batches/*.jsonl`: source segments; `work/out/*.jsonl`: finished translations (n00–n04 names, t00–t12 text)
- `work/table.json`: merged translation table

To rebuild after more batches finish, extract the original map's files to `work/raw` with `tools/extract.py`, then run `tools/rebuild_all.sh` (adjust the paths at the top).

## Known caveat
Vietnamese diacritics depend on the font in your WC3 client. If you see boxes, the font lacks those glyphs.
