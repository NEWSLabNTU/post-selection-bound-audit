#!/bin/bash
set -eu
cd /var/tmp/thsxw_mtr08_move_133_20261214
date -Is
for f in nas_box.py move_133.py move_s08.py move_count.py reserve_rows.py read_move_133.sh read_move_139.sh read_move_241.sh CONF_133.json CONF_133_DRY.json;do
if test -L "$f";then echo "LINK $f";elif test -f "$f";then sha256sum "$f";else echo "MISSING $f";fi
done
find . -maxdepth 1 -type f \( -name '*.py' -o -name '*.json' -o -name '*.sh' \) -printf '%f\n'
grep -E 'M3_LOOK MOVE|M3_FAILED|M3_END' move.log |head -n3
tail -n 1 move.log
