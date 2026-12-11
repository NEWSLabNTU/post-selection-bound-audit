"""Freeze everything that must not change before any model forward.

Writes FREEZE.json once: SHA256 of registration/prompt, forward and analysis code, H reference copies,
server test output and the bootstrap tables of every model x role. Refuses if any verify/formal output exists.
"""
import hashlib, json, os, sys, time
from pathlib import Path

R = Path('/root/autodl-tmp/composition_run_v2')
FROZEN_DIRS = ['protocol', 'code', 'reference', 'analysis_code', 'analysis_prepared']
REF = {'reference/hcommon.py': '/root/autodl-tmp/h_run_v1/code/hcommon.py',
       'reference/h_data.py': '/root/autodl-tmp/h_run_v1/code/h_data.py'}
PREPARED = [f'analysis_prepared/{k}_{m}_{r}.{e}' for m in ['SF', 'WF'] for r in ['main', 'swap']
            for k, e in [('bootstrap', 'npz'), ('prepare', 'json')]]


def check(c, m):
    if not c:
        raise SystemExit('CHECK FAILED: ' + m)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    target = R / 'FREEZE.json'
    check(not target.exists(), 'FREEZE.json already exists')
    for d in ['verify', 'formal', 'diagnostics']:
        check(not (R / d).exists() or not any((R / d).iterdir()), 'forward outputs exist in ' + d)
    check(not list(R.glob('STOPPED_*.json')), 'a STOPPED file exists')
    for rel, src in REF.items():
        check((R / rel).is_file() and sha(R / rel) == sha(src), 'reference copy differs from H original: ' + rel)
    for rel in PREPARED:
        check((R / rel).is_file(), 'missing prepared file ' + rel)
    t = (R / 'analysis_code' / 'test_output_server.txt').read_text(encoding='utf-8', errors='replace')
    check(t.rstrip().endswith('OK') and 'FAILED' not in t, 'server test output is not a clean pass')
    files = {}
    for d in FROZEN_DIRS:
        for p in sorted((R / d).rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts:
                files[str(p.relative_to(R))] = sha(p)
    for need in ['protocol/registration_v11_main_swap.md', 'protocol/composition_run_v2_prompt.txt',
                 'code/forward.py', 'code/run_common.py', 'code/driver.sh', 'code/analysis.sh',
                 'analysis_code/analyze.py', 'analysis_code/cstats.py', 'analysis_code/test_analysis.py',
                 'analysis_code/test_output_server.txt']:
        check(need in files, 'not frozen: ' + need)
    out = dict(utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), forwards_before_freeze=0,
               registration='protocol/registration_v11_main_swap.md', files=files)
    tmp = target.with_suffix('.json.partial')
    tmp.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8'); tmp.replace(target)
    print('FREEZE', len(files), 'files', sha(target))


if __name__ == '__main__':
    main()
