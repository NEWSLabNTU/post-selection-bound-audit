set -euo pipefail
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
N=/var/tmp/thsxw_dense08_root_20261211
cd "$W"
date -Is
cat "$N/runtime/full_densetnt_20261008/launch.json"
echo
cat "$N/runtime/full_densetnt_20261008/supervise.sh"
ls -ld venv/bin/python* runtime/dense06_np1264/numpy
find venv/lib/python3.10/site-packages runtime/dense06_np1264 -type l -printf 'LINK %p -> %l\n' | head -40
find entry_s08 sources/densetnt/formal -type f -printf '%p\n'
grep -nE 'import |yaml|seed|device|path|dtype|argmax|sort|sum\(' sources/densetnt/formal/womd_dense.py | head -60
sha256sum venv/bin/python venv/pyvenv.cfg "$N/runtime/full_densetnt_20261008/launch.json" "$N/runtime/full_densetnt_20261008/supervise.sh" "$N/checkpoints/densetnt/20261008/formal_20261008.complete.json"
find venv/lib/python3.10/site-packages runtime/dense06_np1264 -type f -print0 | nice -n 19 xargs -0 sha256sum
date -Is
