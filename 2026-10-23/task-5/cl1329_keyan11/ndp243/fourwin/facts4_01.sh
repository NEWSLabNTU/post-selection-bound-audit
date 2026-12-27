# Research 11, read-only step 1 of SUPP_KEYAN11_243_NDPNET_FOURWIN_20261219 (aab9520c): where the formal NDPNet ledgers of 06 and 08 came from.
# Opens nothing outside the access block; prints names, sizes, digests, metadata. No labels.
set -u
E=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
S8=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
date -Is
for d in $E $S8 $J; do echo "#### $d"; find $d -maxdepth 2 -not -path '*/venv/*' -not -path '*/sources/*' -not -path '*/native_v1/*' -not -path '*/runs/*' -printf '%y %s %TY-%Tm-%Td %TH:%TM %P -> %l\n' | sort -k5 | head -150; done
echo "#### entry digests"; find $E/entry $S8/entry -maxdepth 1 -type f -exec sha256sum {} + 2>/dev/null
echo "#### checkpoints anywhere in the block"; find $E $S8 $J \( -name '*.ckpt' -o -name 'training_config.json' \) -not -path '*/venv/*' -printf '%s %TY-%Tm-%Td %p -> %l\n' 2>/dev/null
echo "#### ledger metadata"
for l in $(find $E $S8 -maxdepth 4 -name 'predictions.sqlite' -not -path '*/venv/*' 2>/dev/null); do
  echo "== $l $(stat -c '%s %y' $l)"; ls -la $(dirname $l)
  $E/venv/bin/python -I -B - "$l" <<'PY'
import json, sqlite3, sys
db = sqlite3.connect('file:%s?mode=ro&immutable=1' % sys.argv[1], uri=True)
for (s,) in db.execute('SELECT sql FROM sqlite_master'): print('SQL', s)
tabs = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")]
for t in tabs:
    if t in ('metadata', 'meta'):
        for r in db.execute('SELECT * FROM %s' % t): print('META', str(r)[:700])
for w in ('f9ddd18263a72c3b', '6e4a69d991da93d6', '76f1bc45d2c38b32', 'c48b35425cee5aa6'):
    if 'predictions' in tabs: print('ROWS', w, db.execute('SELECT COUNT(*) FROM predictions WHERE window_id=?', (w,)).fetchone()[0])
PY
done
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
date -Is
