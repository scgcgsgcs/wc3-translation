# Handoff

## Translation: DONE (8,340 / 8,340 segments, 0 untranslated)
All batches `n00`–`n04` and `t00`–`t12` are in `work/out/`, validated, and built into `maps/AkatsukiDefense_2_13_{en,vi}.w3x`.
Files are kept so inconsistencies can be fixed later: see "Fixing translation inconsistencies" in `README.md`
(edit `work/out/*.jsonl` -> `tools/validate.py` -> `tools/rebuild_all.sh`). The original Chinese map must be supplied
to `rebuild_all.sh` only if `work/raw` is missing.

## Simple Shop map variant: built, not tested in game
Read `simple-shop-map-files/simple-shop-map/HANDOFF.md` first. Next real step: playtest `maps/AkatsukiDefense_2_13_en_simpleshop.w3x`
using the checklist in its section 6. Decisions from the user: keep beast-fight components as they are (they open a drop view holding the Challenge button); keep the old Combine buttons in other shops for now; "awakening" is not a separate shop feature (no such text in the map; the in-map term is the Training/"修炼" room), so nothing to add.

Rules from the user: do tasks ONE AT A TIME (never parallel agents), post an update after every task, never modify the translated maps in `maps/`; build a new file instead.
