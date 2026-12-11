"""Local fixture test of tools/verify_cl137wf_copies.py (own tool). Synthetic files only.
Cases: V1 matching copies, optional file absent on both sides -> exit 0; V2 one copy with a changed byte -> exit 1;
V3 an optional file present on 142 but not copied -> exit 1.
Usage: test_verify_cl137wf_copies.py <scratch_dir>
"""
from pathlib import Path
from hashlib import sha256
import json, subprocess, sys

TOOL = Path(__file__).resolve().with_name('verify_cl137wf_copies.py')
scratch = Path(sys.argv[1]); scratch.mkdir(parents=True, exist_ok=False)
R = '/tmp3/x/cl137wf'
results = []
for case, want in (('V1', 0), ('V2', 1), ('V3', 1)):
    d = scratch / case; (d / 'pc' / 'run').mkdir(parents=True)
    files = {'run/A.jsonl': b'{"a": 1}\n', 'run/R.json': b'{"r": 2}\n'}
    if case == 'V3':
        files['run/ERROR.json'] = b'{"e": 3}\n'
    inv = [dict(path='%s/%s' % (R, k), bytes=len(v), sha256=sha256(v).hexdigest()) for k, v in files.items()]
    inv.append(dict(path=R + '/run/outputs/w.npz', bytes=10, sha256='n' * 64))
    for k, v in files.items():
        if k == 'run/ERROR.json':
            continue
        (d / 'pc' / k).write_bytes(v if not (case == 'V2' and k == 'run/R.json') else b'{"r": 3}\n')
    (d / 'raw.txt').write_text('noise\nCL137WF_READBACK ' + json.dumps(dict(at='t', inventory=inv, metadata={}, line_counts={})) + '\nrc=0\n', encoding='utf-8')
    (d / 'batch.sftp').write_text(''.join('get %s/%s %s\n' % (R, k, (d / 'pc' / k).as_posix()) for k in ('run/A.jsonl', 'run/R.json'))
                                  + '-get %s/run/ERROR.json %s\n' % (R, (d / 'pc' / 'run/ERROR.json').as_posix()), encoding='utf-8')
    p = subprocess.run([sys.executable, '-I', '-B', str(TOOL), str(d / 'raw.txt'), str(d / 'batch.sftp'), str(d / 'VERIFY.json')], capture_output=True, text=True)
    ok = p.returncode == want
    results.append(ok)
    print('PASS' if ok else 'FAIL', case, 'rc', p.returncode, p.stdout.strip().splitlines()[-1:] , p.stderr.strip()[-200:], flush=True)
print('SUMMARY %d/%d' % (sum(results), len(results)))
sys.exit(0 if all(results) else 1)
