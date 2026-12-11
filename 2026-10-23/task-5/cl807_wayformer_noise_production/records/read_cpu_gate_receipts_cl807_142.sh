#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

root = Path('/tmp3/thsxw_wf/cl807/r4_20261130_a01')
expected_wave = '7f386439d2a860f411686b9c66eca46e391aab066d387a40ed069bb4e146edb1'
gates = ('P', 'T', 'U', 'K', 'PREFIX', 'PSEUDO', 'CONSTRUCTED_LOCAL', 'ZERO_RS', 'RECON')
raw = (root/'WAVE.json').read_bytes()
if sha256(raw).hexdigest() != expected_wave:
    raise ValueError('rehearsal wave changed')
wave = json.loads(raw)
window_sha = sha256(json.dumps(wave['windows'], ensure_ascii=False, sort_keys=True,
                                separators=(',', ':')).encode()).hexdigest()
for gate in gates:
    path = root/f'records/rehearsal_{gate}.json'
    original = path.read_bytes()
    doc = json.loads(original)
    expected = (gate, 'pass', 'rehearsal', window_sha, 20261006, wave['code_manifest_sha256'],
                wave['formal']['sha256'], wave['cache']['sha256'], wave['checkpoint']['sha256'])
    binding = doc['binding']
    got = (doc['gate'],doc['status'],doc['scope'],doc['window_set_sha256'],binding['seed'],binding['code_sha256'],
           binding['formal_sha256'],binding['cache_sha256'],binding['checkpoint_sha256'])
    if got != expected:
        raise ValueError('unexpected scope or identity for ' + gate)
    print('CL807_CPU_REHEARSAL_GATE', json.dumps(dict(gate=gate, sha256=sha256(original).hexdigest(),
           evidence=doc['evidence']), sort_keys=True), flush=True)
trace = root/'records/cpu_exec_01'
by_scope = {}
for row in (trace/'stdout.txt').read_bytes().split(b'\n')[:-1]:
    if row.startswith(b'CL807_CPU_WINDOW '):
        info = json.loads(row.split(b' ',1)[1])
        by_scope[info['scope']] = info
done = trace/'exit.txt'
print('CL807_CPU_RECEIPTS', json.dumps(dict(at=datetime.now().astimezone().isoformat(timespec='seconds'), gates=9,
      latest=by_scope, terminal_exit=int(done.read_text()) if done.is_file() else None), sort_keys=True), flush=True)
CL807_PY
