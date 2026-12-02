# Handoff: how to continue this translation in a new session

Everything needed is on this branch (`wc3-translation`). The original map is `Assets/Etc/AkatsukiDefens_2_13fix1.w3x`.

## Status
- Done and validated: `work/out/n00`–`n04` (all names) and `t00`–`t08` (tooltips and script text).
- Left: `t09` (partly done, see `work/partial/t09_partial.py`), `t10`, `t11`, `t12`.

## For each remaining batch tNN (do them ONE AT A TIME, no parallel agents)
1. Read `work/INSTRUCTIONS.md`, `work/glossary_seed.tsv`, `work/gloss/tNN.tsv`.
2. Translate `work/batches/tNN.jsonl` into `work/out/tNN.jsonl` (`{"id","en","vi"}` per line, json.dumps ensure_ascii=False).
   Save progress in chunks to `work/partial/tNN_partial.py`, and resume from it if it exists.
3. Validate: `python3 -I tools/validate.py work/batches/tNN.jsonl work/out/tNN.jsonl` and fix until it prints `OK`.
4. Commit and push `work/out/tNN.jsonl` straight away.

## When all batches are done
`bash wc3-translation/tools/rebuild_all.sh` rebuilds `maps/AkatsukiDefense_2_13_{en,vi}.w3x`. It extracts the original map to `work/raw` the first time.
The build log reports how many segments are still untranslated; aim for 0. Then commit the maps.

## Separate project: "Simple Shop" map variant (in progress)
A modded copy of the English map with a simpler item shop lives in its own folder, `simple-shop-map/`.
Read `simple-shop-map/HANDOFF.md` first. Status: research and data are done, the generator script is NOT written yet, nothing is built or tested.
It never modifies the translated maps in `maps/`; it builds a new file from `maps/AkatsukiDefense_2_13_en.w3x`.
