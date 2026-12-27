"""Rehearse write_rate1h08.sh on 133 in dryrun/rate1h_rehearsal_01 (never the real RATE_1H.json path).
Usage: <python> -B rehearse_write_rate1h08.py <out (new)>
Builds a five-field document from the 23:25 poll and synthetic points (rate1h08.build), writes it once (must succeed, the
remote SHA-256 must equal the local one), then writes again to the same folder (must be refused: no overwrite)."""
import base64, datetime, hashlib, json, subprocess, sys
from pathlib import Path

D = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(D / 'tools'))
import rate1h08  # noqa: E402

real = (D.parent / 'n0_entry/records/poll133_08_r2_01.txt').read_text(encoding='utf-8')
solo, _ = rate1h08.solo_basis()
t0 = datetime.datetime.fromisoformat('2026-12-11T23:00:00+08:00')
doc = rate1h08.build((t0, 1000, 4), (t0 + datetime.timedelta(seconds=3600), 37000, 100), solo, rate1h08.gpu_processes(real))
data = json.dumps(doc, indent=2).encode('utf-8')
sha = hashlib.sha256(data).hexdigest()
target = rate1h08.ROOT + '/dryrun/rate1h_rehearsal_01'
out = [f'LOCAL_SHA256 {sha} target {target}']
for i, want in ((1, 'written'), (2, 'refused')):
    name = f'rate1h08_write_rehearsal_0{i}.txt'
    subprocess.run([sys.executable, '-B', str(rate1h08.N133), 'run', name, str(D / 'scripts_r2/write_rate1h08.sh'), target,
                    base64.b64encode(data).decode('ascii')], capture_output=True, timeout=300)
    text = (rate1h08.REC / name).read_text(encoding='utf-8', errors='replace')
    exit0 = text.rstrip().endswith('EXIT 0')
    if want == 'written':
        good = exit0 and f'WROTE {target}/RATE_1H.json {len(data)} {sha}' in text
    else:
        good = (not exit0) and 'RATE_1H.json exists, not written' in text
    out.append(f'{"PASS" if good else "FAIL"} call {i} expected {want}: exit0={exit0} record {name}')
out.append('RESULT ' + ('PASS' if all(x.startswith('PASS') for x in out[1:]) else 'FAIL'))
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
