# Akatsuki Defense (疾风拂晓) v2.13 – English & Vietnamese translation

**Status: translation complete.** 8,340 of 8,340 unique text segments are translated (0 untranslated).
Every hero, unit, ability, item and buff name, every tooltip and every script message is in English and Vietnamese.

- `maps/AkatsukiDefense_2_13_en.w3x`: English build (WC3 TFT, made for 1.27b)
- `maps/AkatsukiDefense_2_13_vi.w3x`: Vietnamese build
- `maps/AkatsukiDefense_2_13_en_simpleshop.w3x` and `maps/AkatsukiDefense_2_13_vi_simpleshop.w3x`: English / Vietnamese builds with the simplified item shop (see `simple-shop-map-files/simple-shop-map/README.md`; not yet tested in game)
- `maps/疾风拂晓2.19.w3x`: a newer original (v2.19), untouched and untranslated

## Fixing translation inconsistencies
All translation files are kept on purpose. To fix a wrong or inconsistent term:
1. Find the segment in `work/out/*.jsonl` (`{"id","en","vi"}` per line; source text is in the same-named file in `work/batches/`). Edit `en` / `vi`.
2. Validate: `python3 -I tools/validate.py work/batches/tNN.jsonl work/out/tNN.jsonl` (must print `OK`).
3. Rebuild: `bash tools/rebuild_all.sh [path/to/AkatsukiDefens_2_13fix1.w3x]`. The original Chinese 2.13 map is needed only if `work/raw` is missing and is not stored in this repo (it lives in the old repo, `Kitchen-Chaos-Experiment`, branch `wc3-translation`, at `Assets/Etc/AkatsukiDefens_2_13fix1.w3x`).
4. If you changed anything the shop map depends on, run `sh simple-shop-map-files/simple-shop-map/build_all.sh` (builds + checks both languages), or individually: `python3 simple-shop-map-files/simple-shop-map/build_shop_map.py` (English) and `... build_shop_map.py maps/AkatsukiDefense_2_13_vi.w3x` (Vietnamese; the language follows the source map's file name).

Already unified: "Akatsuki Cloak" (was also "Robe"), "Heavenly Plain Mirror" (was also "Amahara Mirror"), "Ninja Robe" (was also "Ninja Garb").

## How it was made
The map is w3x2lni "slk"-optimised and protected (no listfile, sector-size trick), but its files are not encrypted.
`tools/` contains a small MPQ reader and repacker. All translatable strings come from:
`war3map.j`, `Units/*Func.txt`, `Units/CommandStrings.txt`, `war3mapSkin.txt`, `war3mapMisc.txt`, `war3map.w3i`, `war3map.w3d`, and the destructable names in `Units/DestructableData.slk`.

The text is split into lines with numbers masked (`{0}`), then deduplicated, so each phrase is translated once and names stay consistent.
These are deliberately left untouched: model and texture paths, chat-command aliases, and VIP player-name checks.

- `work/glossary_seed.tsv`: core CN→EN→VI glossary (attributes 体/技/术 = Body/Tech/Jutsu = Thể/Kỹ/Thuật, etc.)
- `work/batches/*.jsonl`: source segments; `work/out/*.jsonl`: finished translations (n00–n04 names, t00–t12 text)
- `work/table.json`: merged translation table

## Known caveat
Vietnamese diacritics depend on the font in your WC3 client. If you see boxes, the font lacks those glyphs.
