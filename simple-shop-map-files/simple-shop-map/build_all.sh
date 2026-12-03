#!/bin/sh
# One command after ANY change to the shop generator or to the translations:
# rebuilds the English and Vietnamese simple-shop maps from maps/*_en.w3x and maps/*_vi.w3x and runs the static checks on both.
# (Rebuild the plain translated maps first with tools/rebuild_all.sh if work/out changed.)
# Only the shop texts in the VI dict at the top of build_shop_map.py need a Vietnamese line when you add a new text.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$HERE; while [ ! -f "$ROOT/tools/mpq.py" ] && [ "$ROOT" != / ]; do ROOT=$(dirname "$ROOT"); done
for L in en vi; do
  python3 -I "$HERE/build_shop_map.py" "$ROOT/maps/AkatsukiDefense_2_13_$L.w3x"
  python3 -I "$HERE/validate_shop_map.py" "$ROOT/maps/AkatsukiDefense_2_13_$L.w3x" "$ROOT/maps/AkatsukiDefense_2_13_${L}_simpleshop.w3x" | tail -1
done
