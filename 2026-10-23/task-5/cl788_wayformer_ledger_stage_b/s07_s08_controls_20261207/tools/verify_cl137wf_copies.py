"""Verify the PC copies of the CL137 port run against the readback inventory taken on 142.

Usage: verify_cl137wf_copies.py <readback_raw.txt> <sftp_batch> <output_json>
<readback_raw.txt> is the saved ssh142 output of read_cl137wf_outputs_142.sh (one CL137WF_READBACK line).
Every non-optional `get` of the batch must exist on the PC with the bytes and sha256 the 142 inventory lists; an optional
`-get` must either be absent on both sides or match. Also lists the outputs/*.npz kept on 142 (path, bytes, sha256).
Exits 0 only if every copy matches. Writes <output_json> (exclusive).
"""
from pathlib import Path
from hashlib import sha256
import json, sys

raw, batch, outp = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
lines = [x for x in raw.read_text(encoding='utf-8', errors='replace').splitlines() if x.startswith('CL137WF_READBACK ')]
if len(lines) != 1:
    raise SystemExit('expected one CL137WF_READBACK line, found %d' % len(lines))
rb = json.loads(lines[0][len('CL137WF_READBACK '):])
inv = {r['path']: r for r in rb['inventory']}
rows, ok_all = [], True
for line in batch.read_text(encoding='utf-8').splitlines():
    if not line.strip():
        continue
    verb, remote, local = line.split()
    optional = verb == '-get'
    lp = Path(local)
    r = inv.get(remote)
    if r is None:
        ok = optional and not lp.exists()
        rows.append(dict(remote=remote, local=local, on_142=False, on_pc=lp.exists(), ok=ok))
    else:
        h = sha256(lp.read_bytes()).hexdigest() if lp.is_file() else None
        ok = h == r['sha256'] and lp.stat().st_size == r['bytes']
        rows.append(dict(remote=remote, local=local, on_142=True, bytes=r['bytes'], sha256_142=r['sha256'], sha256_pc=h, ok=ok))
    ok_all &= ok
    print('PASS' if ok else 'FAIL', remote, flush=True)
kept = [r for r in rb['inventory'] if '/run/outputs/' in r['path']]
record = dict(readback_at=rb['at'], readback_raw=str(raw), readback_raw_sha256=sha256(raw.read_bytes()).hexdigest(),
              batch=str(batch), batch_sha256=sha256(batch.read_bytes()).hexdigest(), copies=rows, all_match=ok_all,
              kept_on_142=dict(count=len(kept), bytes=sum(r['bytes'] for r in kept), files=kept), line_counts=rb.get('line_counts'))
with outp.open('x', encoding='utf-8', newline='\n') as f:
    json.dump(record, f, indent=1, sort_keys=True); f.write('\n')
print('VERIFY_CL137WF_COPIES', 'all_match' if ok_all else 'MISMATCH', len(rows), 'copies;', len(kept), 'npz kept on 142; output', outp,
      sha256(outp.read_bytes()).hexdigest())
sys.exit(0 if ok_all else 1)
