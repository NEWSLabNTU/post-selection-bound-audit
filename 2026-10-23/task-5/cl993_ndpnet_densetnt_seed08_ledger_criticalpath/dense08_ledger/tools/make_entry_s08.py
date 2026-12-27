"""Make the seed-08 copies of the two 133 ledger entry files that name seeds, and record the diff.

Usage: python -B make_entry_s08.py <T5 root> <out dir> <diff record>

Why: the bound entry accepts only seeds 20261006 and 20261007 (run_ledger_133.sh case line; predict_ledger_133.py
expected_order dict), so DenseTNT 20261008 cannot run through it unchanged. The copies differ from the bound files in
these places only, and nothing else:
  predict_ledger_133.py  expected_order gains 20261008 with the order digest read from census/coverage_total.json
  run_ledger_133.sh      the seed case admits 20261008; cd goes to $W/entry_s08 (the copies live there, so the
                         bound $W/entry files used by 06 and 07 stay untouched)
Each source is checked against the digest the 133 manifest records before anything is written; each substitution
must match once; outputs are never overwritten.
"""
import difflib
import hashlib
import json
import sys
from pathlib import Path

t5, out_dir, diff_path = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
prep = t5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133'
census = t5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/census/coverage_total.json'
manifest = json.loads((prep / 'manifest.txt').read_text(encoding='utf-8').splitlines()[0])['files']


def sha(b):
    return hashlib.sha256(b).hexdigest()


predict = (prep / 'predict_ledger_133.py').read_bytes()
assert sha(predict) == manifest['entry/predict_ledger_133.py'], 'predict source differs from the 133 manifest'
adapt = (prep / 'adapt.sh').read_text(encoding='utf-8').split('\n')
start = adapt.index('cat > "$W/entry/run_ledger_133.sh" <<\'SH\'') + 1
end = adapt.index('SH', start)
run = ('\n'.join(adapt[start:end]) + '\n').encode('utf-8')
assert sha(run) == manifest['entry/run_ledger_133.sh'], 'run_ledger source differs from the 133 manifest'

orders = json.loads(census.read_text(encoding='utf-8'))
found = []


def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'order_20261008.jsonl' and isinstance(v, dict) and 'sha256' in v:
                found.append((v['rows'], v['sha256']))
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)


walk(orders)
assert len(set(found)) == 1, found
rows08, order08 = found[0]
assert rows08 == 387903

edits = {
    'predict_ledger_133.py': (predict, [
        ("20261007:'2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611'}",
         "20261007:'2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611',20261008:'%s'}" % order08)]),
    'run_ledger_133.sh': (run, [
        ('case "$SEED" in 20261006|20261007) ;; *) exit 2;; esac',
         'case "$SEED" in 20261006|20261007|20261008) ;; *) exit 2;; esac'),
        ('cd "$W/entry"\n', 'cd "$W/entry_s08"\n')]),
}
out_dir.mkdir(parents=True, exist_ok=True)
lines = [f'census {census} sha256 {sha(census.read_bytes())}', f'order_20261008.jsonl rows {rows08} sha256 {order08}']
for name, (src, subs) in edits.items():
    text = src.decode('utf-8')
    for old, new in subs:
        assert text.count(old) == 1, (name, old)
        text = text.replace(old, new)
    data = text.encode('utf-8')
    with (out_dir / name).open('xb') as f:
        f.write(data)
    diff = list(difflib.unified_diff(src.decode('utf-8').split('\n'), text.split('\n'), f'bound/{name}', f'entry_s08/{name}', n=0, lineterm=''))
    changed = sum(1 for d in diff if d.startswith('+') and not d.startswith('+++'))
    lines += [f'{name} bound sha256 {sha(src)} copy sha256 {sha(data)} changed lines {changed}'] + diff
with diff_path.open('x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
print('\n'.join(lines))
