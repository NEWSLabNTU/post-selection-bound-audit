"""Extract the saved read-only observation without recomputing a comparison.

Plan: require one identity receipt and one count receipt; preserve all threshold
and flip rows, require four flips, and keep any reader error as a tooling error.
All writes are new local artifacts; original server data remain untouched.
"""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
raw = HERE / 'S07_PACKING_INVESTIGATION_20261206_01_RAW.txt'
prefix = 'CL788_S07_INVESTIGATION '
rows = [json.loads(line[len(prefix):]) for line in raw.read_text(encoding='utf-8-sig').splitlines()
        if line.startswith(prefix)]
by_kind = {}
for row in rows:
    by_kind.setdefault(row['kind'], []).append(row['value'])
for kind in ('identities_verified_before_rows', 'counts'):
    if len(by_kind.get(kind, [])) != 1:
        raise ValueError('missing/nonunique '+kind)
if len(by_kind.get('top1_flip_action', [])) != 4:
    raise ValueError('expected four existing flip records')
summary = dict(raw_sha256=hashlib.sha256(raw.read_bytes()).hexdigest(), **by_kind)
out = HERE / 'S07_PACKING_INVESTIGATION_20261206_01_EXTRACT.json'
with out.open('x', encoding='utf-8') as stream:
    json.dump(summary, stream, indent=2, sort_keys=True)
    stream.write('\n')
print(json.dumps(dict(kinds={k:len(v) for k,v in by_kind.items()},
    counts=by_kind['counts'][0], flips=by_kind['top1_flip_action']), indent=2))
