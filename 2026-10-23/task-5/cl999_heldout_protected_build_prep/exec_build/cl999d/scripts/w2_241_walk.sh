#!/bin/bash
# CL999D step 1, walk part 2 (read-only on 241): the commands that built the dev formal cache and the three ledgers,
# the cache and ledger headers one field per line (the key "split" renamed to SPLIT_KEY so the name filter keeps the
# line; a value holding a protected word is still dropped), digests of the formal code copies and the v5 frozen copy,
# and the key structure (names and counts only, no values) of the production manifest, provenance, safe keys and the
# build receipt. Writes nothing. Output passes the name filter.
set -u
export LC_ALL=C
R=/home/thsxw/cl999_heldout_build
B=/home/thsxw/cl131
F7=$B/formal_s20261007
fm() { sed "s#$R#<ROOT>#g" | awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test (synthetic token); abort unless masked"
ST=$(printf "x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\n$R/run/x\n" | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'<ROOT>/run/x'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
hdr() { sed 's/"split":/"SPLIT_KEY":/' "$1" | tr ',' '\n'; echo; }
{
echo "== clock $(date '+%F %T %z')"
echo "== cache_v2_run.sh"; cat "$F7/cache_v2_run.sh"
echo "== cache_v2.rc $(cat "$F7/cache_v2.rc")"; echo "== cache_v2.time"; cat "$F7/cache_v2.time"
echo "== cache_v2.log: lines $(wc -l < "$F7/cache_v2.log"); first 3 and last 4"; head -3 "$F7/cache_v2.log"; tail -4 "$F7/cache_v2.log"
echo "== cache_v2 HEADER fields"; hdr "$F7/cache_v2/HEADER.json"
for s in 20261006 20261007 20261008; do
  echo "== formal_s$s/ledger_run.sh"; cat "$B/formal_s$s/ledger_run.sh"
  echo "== ledger $s HEADER fields"; hdr "$B/formal_s$s/ledger/HEADER.json"
  for g in "$B/formal_s$s/out/"s*_ledger_run2.log; do echo "-- $g"; cat "$g"; done
  for g in "$B/formal_s$s/out/"s*_ledger_run1.log; do echo "-- $g lines $(wc -l < "$g"); last 2"; tail -2 "$g"; done
  echo "-- code copy digests"; ( cd "$B/formal_s$s/code" && sha256sum cl131/*.py bound_seed2.json autobot_read_config.json base_dataset_provenance.py base_dataset_provenance_cl133.py )
  echo "-- ckpt dir"; ls -la "$B/formal_s$s/ckpt"
done
echo "== v5 frozen cl131 digests (cl965_apply_entry/cl449_v5_frozen)"
( cd "$B/cl965_apply_entry/cl449_v5_frozen/frozen/cl131/cl131" && sha256sum *.py )
echo "== production files: digests"
( cd "$R" && sha256sum h5/provenance.jsonl safe/safe_keys.json receipt/build_receipt_cl999b.json h5/writer_identity.json 2>&1 )
echo "== inputs/plan"; ls -la "$R/inputs/plan"; ( cd "$R/inputs/plan" && sha256sum * )
echo "== writer identity fields"; hdr "$R/h5/writer_identity.json"
echo "== structure probe (key names and counts only)"
python3 - "$R" <<'PY'
import json, sys, os, collections
R = sys.argv[1]
def shape(o, depth=0):
    if isinstance(o, dict):
        return '{' + ', '.join('%s:%s' % (k, shape(v, depth + 1) if depth < 1 else type(v).__name__) for k, v in sorted(o.items())) + '}'
    if isinstance(o, list):
        return 'list[%d] of %s' % (len(o), shape(o[0], depth + 1) if o else '-')
    return type(o).__name__
for rel in sorted(os.listdir(os.path.join(R, 'inputs/plan'))):
    p = os.path.join(R, 'inputs/plan', rel)
    if rel.endswith('.json'):
        with open(p, encoding='utf-8') as f:
            o = json.load(f)
        print('plan/%s: %s' % (rel, shape(o) if not isinstance(o, dict) else '{' + ', '.join('%s:%s' % (k, shape(v, 1)) for k, v in sorted(o.items())) + '}'))
    else:
        print('plan/%s: not json, bytes %d' % (rel, os.path.getsize(p)))
with open(os.path.join(R, 'safe/safe_keys.json'), encoding='utf-8') as f:
    o = json.load(f)
print('safe_keys.json:', shape(o))
if isinstance(o, list):
    print('  qualified counts', dict(collections.Counter(str(r.get('qualified')) for r in o)))
n = 0; keys = collections.Counter()
with open(os.path.join(R, 'h5/provenance.jsonl'), encoding='utf-8') as f:
    for line in f:
        r = json.loads(line); n += 1; keys[tuple(sorted(r))] += 1
print('provenance.jsonl lines', n, 'key sets', [(list(k), c) for k, c in keys.items()])
with open(os.path.join(R, 'receipt/build_receipt_cl999b.json'), encoding='utf-8') as f:
    o = json.load(f)
print('build_receipt keys', sorted(o))
PY
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
