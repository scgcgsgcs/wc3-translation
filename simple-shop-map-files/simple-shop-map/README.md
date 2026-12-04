# Simple Shop map variant

A copy of the English *Akatsuki Defense 2.13* map with two simplified shops on the right of the base:
- **Purple shop ("Ultimate Items")**: the 13 end-game items. Click one to see its components (a Back button returns); click a crafted component to go deeper. Parts an original shop sells are bought right inside the view. Drop-only parts open a view with the Challenge fight button that drops them. No chat messages. The 5 final items (Hiten, Shigure, Chakra Fruit, Sage Robe, Tailed Beast Sage Orb) are first. Crafting rules and fees are unchanged.
- **Flag shop (Challenge Room)**: unchanged from the normal map (the Training Room tab still opens Self Challenge x4 and the level-limit / new-form fight).

Files: `HANDOFF.md` (everything an agent needs; start here), `build_shop_map.py` (builds `maps/Akatsuki_2_13_en_shop.w3x`), `validate_shop_map.py` (static checks), `check_jass.sh` (pjass type check), `data/recipes.json` (recipe graph and item sources), `analysis/` (scripts used for the original research).

Status (pjass was run in an earlier session; it could not be rerun after the last small edit): builds and passes all static checks; not yet tested in game.
