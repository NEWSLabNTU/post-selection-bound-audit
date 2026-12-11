#!/usr/bin/env bash
# CL807 seed 07, dispatch 46d78c38 section 9 ("a gate receipt whose status is not pass"): read-only check of the eight GPU
# gate receipts the chain wrote (rehearsal/production x R, V, B10, RANK) in s07_gates_r1/records. Prints, per receipt, its
# sha256, bytes and the top-level fields status, scope and gate only (no other values); then the count of receipts whose
# status is not "pass". Does not read the window .jsonl evidence, the *_detail.json or *.gpu.json files. Writes nothing.
set -u
echo "=== date"; date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL807_PY'
from hashlib import sha256
import json
from pathlib import Path
rec = Path('/tmp3/thsxw_wf/cl807/s07_gates_r1/records')
bad = 0
for scope in ('rehearsal', 'production'):
    for gate in ('R', 'V', 'B10', 'RANK'):
        p = rec / f'{scope}_{gate}.json'
        raw = p.read_bytes()
        doc = json.loads(raw)
        row = dict(file=p.name, sha256=sha256(raw).hexdigest(), bytes=len(raw), status=doc.get('status'),
                   scope=doc.get('scope'), gate=doc.get('gate'))
        ok = (row['status'], row['scope'], row['gate']) == ('pass', scope, gate)
        bad += not ok
        print('CL807_S07_GPU_RECEIPT', 'OK' if ok else 'DIFFERS', json.dumps(row, sort_keys=True), flush=True)
print('CL807_S07_GPU_RECEIPTS total=8 not_pass_or_mismatch=%d' % bad, flush=True)
CL807_PY
