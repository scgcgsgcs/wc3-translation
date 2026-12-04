# Simple Shop map variant: handoff

**State in one line:** the generator and validators are written and the modded map builds, passes the static checks and a pjass type check of the whole script; it has NOT been run in game (no Warcraft III client in the sandbox), so the next real step is a playtest by the user.

Rules from the user for this repo: do tasks ONE AT A TIME (never in parallel, to avoid running out of tokens) and post an update after every task. Never modify the translated maps in `maps/`; build a new file instead.

## 1. What the user asked for
- Two shops, the two on the right of the base: the flag (Challenge Room, `n00O`) and the purple one (Combine One, `n00P`).
- Purple shop = the completed ultimate items. Click an item icon to open a view listing its components with a Back button (like the hero ability-learn menu); a crafted component is clickable and opens another view, with no depth limit. Items that must be fought for (the four Sacred Beasts, Rogue Ninja, Akatsuki) stay fight-only, and the fight button is offered right inside the item's view.
- Flag shop = the full challenge room in one place (gold farm, self-challenge clone fights, beasts, Rogue Ninja, Akatsuki, ...). The user also mentioned "awakening": NOTHING with that name exists in the English map (only stock engine fields contain the word), so ask the user what it is called in game.
- Not League-style pay-the-difference: recipes still consume components and charge the same fees.
- Own folder (this one). 6 inventory slots (engine limit). The user pushed 11 stock-art icons as `icons/*.webp` (Ominous Chakra Stone uses `BTNMoonStone.webp` because no mana-stone image was found); those are for the guide web pages, the map itself keeps pointing at the stock game art.

## 2. Status
- [x] Research and data (`data/recipes.json`, section 3).
- [x] `build_shop_map.py`: builds `maps/Akatsuki_2_13_en_shop.w3x` (about 37 MB) from `maps/AkatsukiDefense_2_13_en.w3x`.
- [x] `validate_shop_map.py`: static checks (all pass).
- [x] `check_jass.sh`: pjass type/syntax check of the whole script (passes, 0 errors; a deliberately broken copy was rejected, so the check is real).
- [ ] In-game test by the user. Expect fixes. See the checklist in section 6.
- [x] Decided with the user: leave the old Combine buttons in other shops for now; keep beast-fight components as drop views; "awakening" needs no feature (not in the map).

## 3. Verified facts about the map
Line numbers refer to `war3map.j` extracted from the English 2.13 map.

### Tooling
- `tools/extract.py MAP OUTDIR` extracts text files; `tools/mpq.py` reads the archive (only ~335 of 2966 entries have names; any file can still be read by exact path with `MPQ.read`). `tools/build.py` shows the repack method, copied into `build_shop_map.py`: whole existing files are replaced inside the archive; no new entries can be added.
- Object data is in slk-optimised form: `Units/Unit{Data,Balance,UI,Abilities,Weapons}.slk`, `Units/HumanUnitFunc.txt` (unit names, tips, icons, `Sellunits`/`Sellitems`, `Buttonpos`), `Units/ItemFunc.txt`, `Units/ItemData.slk`. SLK rows: `C;X1;Y<n>;K"id"` then `C;X<col>;K<value>`; header `B;X..;Y<rows>`. `Buttonpos=x,y` (x 0-3, y 0-2, missing parts mean 0). Buttons with no `Buttonpos` at all are auto-placed by the engine (the original `h000` shop relies on it).
- Unit ids `Z000`-`Z999` were free.

### The item system (3 triggers, all untouched by this project)
1. `Trig_ti02____________uActions` (11855-12897): a shop SELLS A UNIT (each Combine button is a dummy unit; its `goldcost` is the fee). Removes the sold unit inside its own branches only (never unconditionally) and crafts, or refunds.
2. `Trig_ti01____________uActions` (11090-11642): a shop SELLS AN ITEM. Handles the Treasure-paid Sage recipes (`phea`, `desc`, `tstr`, `rnec`; real costs 5, 25, 20, 12 Treasure = lumber) AND all Challenge Room purchases.
3. `Trig_ti05____________uActions` (13725-14018): hero PICKS UP an item; 10 recipes auto-combine free.
- `Trig_sz17____________uActions` (4382-4458) hooks ti01/ti02 onto every unit with ability `Apit` that enters rect 72 (the whole map), so shops created at runtime are hooked automatically. NEVER register ti01/ti02 on new shops yourself (each recipe would fire twice and refund the fee).
- Never `RemoveUnit` a sold Combine dummy from our own trigger (ti02 reads the sold unit's type; a removed unit reports 0).
- Shops are created at RUNTIME, stacked on one point: `Trig_Re05_____________________uActions` (15700+; n00Q, n00P, n02W at 8770,10560) and `Trig_rw26_____________________uActions` (17171+; second base at 6387,-8430). The existing `ncpn` "Back" button works by `SelectUnitForPlayerSingle`-ing another stacked shop: per-player, no stock changes, already proven in this game. Our views reuse that.
- Challenge Room items are agnostic of the shop: each checks `GetBuyingUnit()` is the player's hero (not the shop type) then teleports the hero and spawns a boss. `mcou` Seiryu (boss `n00V`), `dsum` Byakko (`n00M`), `kpin` Suzaku (`n00T`), `rde1` Genbu (`n00U`), `rat6` Become Rogue Ninja (hero `Hblm` Kage), `rag1` Join Akatsuki (`N01L` Masked Man), `lgdh` Gold Farm Room, `ssil`/`rhe1`/`rhe2` Self Challenge x6/x4/x15. `tdx2` "Training Room" only selects a per-hero sub-shop (`n01A`) that sells nothing but `rhe1`.
- Drops (boss-death trigger `Trig_fj10________________uActions`, lines ~9576-9631): Seiryu Scale / Byakko Claw / Suzaku Feather / Genbu Armor 75% each plus Sacred Beast Heart 35% from the same boss; Rogue Ninja Proof always and Rogue Ninja Headband 65% from Kage; Akatsuki Proof always and Akatsuki Ring 65% from Masked Man. Ominous Chakra Stone: reward for the 10th quest turn-in (`Trig_Re09____________uActions`, which also gives 5000 gold and 800 EXP per turn-in and 3 Treasure on the 15th).
- Old shops still sell their own Combine buttons (Orochimaru `n014`, Kabuto `n03G`, Equipment Shop `n00Q`, `n02W`, ...); only `n00P` changed.

## 4. What the generator does
Run: `python3 simple-shop-map-files/simple-shop-map/build_shop_map.py` (from the repo root; reads `maps/AkatsukiDefense_2_13_en.w3x` and `data/recipes.json`). Constants at the top: `INCLUDE_TREASURE_BUILD` (put the 4 Treasure-paid Sage recipes in the shop; may bypass whatever unlocks the Sage shop in the real game, unverified), `STACK_OFFSET`, `MAIN1`/`MAIN2` page contents, `DROPS`.
- **Purple shop `n00P`** is renamed "Ultimate Items" and now sells page 1: 10 end-game items + Next + the original `ncpn` Back (to the Equipment Shop). Its old Combine buttons are gone from it (they appear inside the item views).
- **View shops** (42 new shop unit types `Z300`-`Z341`, cloned from `n00P`): page 2 (3 items + Previous), one view per crafted item (34), and 7 drop-source views. Each view is a shop with a static sell list and is created at runtime stacked 250 units south of the cluster, by `ISH_Spawn(x,y)`, called right after the `n02W` creation lines at both cluster spawns.
- **Buttons**: 59 item node units `Z000`-`Z058` (cloned from the `owtw` dummy, price 0, only `Aloc`), each with the item's own icon, name and a "how to get" tooltip and ONE fixed slot 0-9 chosen by a constraint solver (children of a view never share a slot and never sit on that view's Combine button). Back `Z200` (slot 11) / `Z201` (slot 10, used where a Combine button sits on 11), Next `Z210`, Previous `Z211`.
- **Item view** = component buttons + the item's ORIGINAL Combine button (unit dummy or Treasure item), so ti02/ti01 do the real crafting. Auto-combine-only items show the components and a chat line saying they merge by themselves. Opening a view prints a one-line recipe in chat (with the fee). Quantities show as a chat line plus a best-effort stock badge.
- **Click logic** (`ISH_OnSell`, one trigger registered per view shop): crafted node opens its view (pushes the current view on a per-player stack kept in a hashtable); a drop-only node opens its drop view, which sells the Challenge button(s) that produce it (Seiryu Scale -> `mcou`, Sacred Beast Heart -> all four beasts, Rogue Ninja items -> `rat6`, Akatsuki items -> `rag1`); a shop-bought base item prints where to buy it; Back pops the stack; the stack is cleared whenever the player clicks on page 1.
- **Flag shop** (`n00O`, and `h000` Asano): NOT changed. The `tdx2` Training Room tab stays (it opens the per-hero sub-shop with Self Challenge x4 and the fight for the level limit / new forms), as in the normal map. (An earlier version replaced it with `rhe1` Self Challenge x4; reverted at the user's request.)
- The script change is pure insertion (globals before `endglobals`, 8 functions after it, 2 call lines). Strings are ASCII with no double quotes.

## 4b. Changes after the first user feedback (2026-12-03)
- No chat messages at all any more (`ISH_Say`/`ISH_Info` removed). The recipe summary is in the hover tooltip of a crafted item node and in the view's shop name (so quantities stay visible).
- Page 1 order: the 5 final items in usual build order (Hiten, Shigure, Chakra Fruit [Fake], Sage Robe, Tailed Beast Sage Orb) pinned to slots 0-4, then 5 more; page 2 has Amaterasu, Calamity Tachi, True.Raijin Sword. Change `MAIN1`/`MAIN2` at the top of `build_shop_map.py` to reorder (they are pinned by list position).
- Base items that an original shop sells (Ninja Sword, souls, Tachi, Uchigatana, Straw Hat, Greaves, Gauntlets, Heavenly Plain Mirror, Soul Guard Orb, Ninja Robe, ...) are now sold as the REAL item inside the recipe view (`REAL` list), so they are bought there directly, at their normal price, with the original stock rules (1 in stock, regen 1-10 s). They keep their native Buttonpos, so the slot solver works around them; quantities >1 appear only in the view name. Drop-only parts still open a drop view; Ominous Chakra Stone (quest reward) is a tooltip-only button.
- The only original-shop layout change: `hcun` (Ninja Sword.Body Soul) now has `Buttonpos=0,2` in `ItemFunc.txt` (it had none and collided with the Chakra Blade Combine button).

## 4c. Vietnamese variant
**After any feature change run `sh simple-shop-map-files/simple-shop-map/build_all.sh`: it rebuilds and validates BOTH the English and Vietnamese shop maps. Only a new UI text needs a line in the `VI` dict.**
`python3 simple-shop-map-files/simple-shop-map/build_shop_map.py maps/AkatsukiDefense_2_13_vi.w3x` builds `maps/Akatsuki_2_13_vi_shop.w3x` (language chosen from the source file name; layout in `data/layout_vi.json`). Item and shop names come from the Vietnamese map; the generator's own UI texts are in the `VI` dict at the top (`T()` asserts if one is missing). Validate with `validate_shop_map.py maps/..._vi.w3x maps/..._vi_simpleshop.w3x`.

## 5. Checks that pass today
- `python3 simple-shop-map-files/simple-shop-map/validate_shop_map.py`: 105 new unit ids present in all five SLKs with contiguous rows and a correct header; every Func section exists; every sell-list id exists; no slot collisions in `n00P`, `n00O`, `h000` or any new shop; the script diff is insertions only; function/if/loop balance; every `ISH_` function defined before use; locals first; ASCII only.
- `sh simple-shop-map-files/simple-shop-map/check_jass.sh`: pjass against the 1.27.1 `Common.j`/`Blizzard.j` (downloaded from `sumneko/w3x2lni`): original script and generated script both "Parse successful", 0 errors. Setup needs `apt-get update && apt-get install -y flex bison` (gcc/make present).

## 6. In-game test checklist (what could still be wrong)
1. Purple shop shows 10 items + Next + Back; Next opens page 2; Previous returns.
2. Clicking an item opens a different shop panel (the `SelectUnitForPlayerSingle` switch) with components, the Combine button and Back; chat prints the recipe.
3. Clicking a crafted component goes one level deeper; Back returns one level at a time, also from page 2.
4. Combine buttons still craft (fee charged, parts consumed) and refund on missing parts; auto-combine items still merge on pickup.
5. Drop-only component opens a view whose Challenge button teleports the hero and starts the fight.
6. Flag shop is identical to the normal map (Training Room tab opens both Self Challenge x4 and the unlock fight).
7. Possible failure points: view-shop selection hijacking by clicks on the stack (increase `STACK_OFFSET`); hero out of buy range of the offset stack; Next/Previous icons (`BTNReplay-SpeedUp`/`SpeedDown` names are a guess; Back uses the map's own `BTNCancel`); stock badge for quantities; `AddUnitToStock` on units already in a static sell list; the 1-second restock after a click on an info-only button.
8. If selection switching misbehaves, the fallback is per-player shops swapping stock with `AddUnitToStock/RemoveUnitFromStock` (stock is shared by all players, so one shop per player slot).

## 7. Repo notes
- The generated map is ~37 MB. The GitHub connector used in the Claude sessions has NO write access to this repo (403), so changes were delivered to the user as a patch/zip. Check `.gitattributes` (LFS) before committing the map.
- `data/layout.json` is regenerated by every build (view contents, ids, slots).
- Other deliverables, in the user's Claude chat: item guide page https://claude.ai/artifact/7Q7HxkALWoTGK4rLpDx1Zc and endgame build page https://claude.ai/artifact/7o35SbAfjGkmq98LR99HRo (regenerated from scripts that live only in that session; the data they use is `data/recipes.json`).
- Translation inconsistencies seen earlier are now fixed in `work/out` (Akatsuki Cloak, Heavenly Plain Mirror, Ninja Robe).
