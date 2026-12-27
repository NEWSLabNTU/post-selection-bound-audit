"""The copier on a small made-up file: equal copy, new job and weights file differ only in the two paths, a wrong digest and an existing target are refused."""
import hashlib, json, subprocess, sys, tempfile
from pathlib import Path
import os
prog = Path(__file__).with_name('prep_local.py')
ok = []
with tempfile.TemporaryDirectory(dir=str(Path(__file__).parent)) as t:
    t = Path(t); data = os.urandom((4 << 20) * 3 + 12345); (t / 'src').write_bytes(data)
    def case(name, digest):
        d = t / name; d.mkdir()
        (d / 'W.json').write_text(json.dumps(dict(weights=str(t / 'src'), weights_sha256=digest, epoch=40, run_id='x')))
        raw = json.dumps(dict(lineage=str(d / 'W.json'), checkpoint_sha256=digest, other=1)).encode(); (d / 'J.json').write_bytes(raw)
        return d, [sys.executable, '-B', str(prog), '06', str(d / 'J.json'), hashlib.sha256(raw).hexdigest(), str(d)]
    good = hashlib.sha256(data).hexdigest()
    d, cmd = case('good', good); r = subprocess.run(cmd, capture_output=True, text=True)
    job, spec = json.loads((d / 'job_s06.json').read_text()), json.loads((d / 'WEIGHTS_06.json').read_text())
    ok.append(('copy equal', r.returncode == 0 and (d / 'w06.ckpt').read_bytes() == data))
    ok.append(('only paths differ', job == dict(lineage=str(d / 'WEIGHTS_06.json'), checkpoint_sha256=good, other=1) and spec == dict(weights=str(d / 'w06.ckpt'), weights_sha256=good, epoch=40, run_id='x')))
    ok.append(('job digest written', (d / 'job_s06.sha').read_text().strip() == hashlib.sha256((d / 'job_s06.json').read_bytes()).hexdigest()))
    ok.append(('second run refused', subprocess.run(cmd, capture_output=True).returncode != 0))
    d, cmd = case('bad', '0' * 64); r = subprocess.run(cmd, capture_output=True, text=True)
    ok.append(('wrong digest refused, no job written', r.returncode != 0 and not (d / 'job_s06.json').exists()))
for n, v in ok: print('PASS' if v else 'FAIL', n)
print('PREP_TEST', 'PASS' if all(v for _, v in ok) else 'FAIL')
