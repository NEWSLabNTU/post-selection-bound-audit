"""Freeze everything that must not change before any model forward.

Writes FREEZE.json once: SHA256 of registration/prompt, forward and analysis code, H reference copies,
server test output, the bootstrap tables of every model x role and (r3) the four CPU dry-run records.
Refuses if any verify/formal output exists, if a dry run is missing or did not pass, or if the code that ran a
dry run differs from the code being frozen. Records (never gates on) how the frozen files compare with the
FREEZE.json of the stopped composition_run_v2, which is only read.
"""
import hashlib, json, os, sys, time
from pathlib import Path

R = Path('/root/autodl-tmp/composition_run_v3')
V2 = Path('/root/autodl-tmp/composition_run_v2')
FROZEN_DIRS = ['protocol', 'code', 'reference', 'analysis_code', 'analysis_prepared', 'dryrun']
REF = {'reference/hcommon.py': '/root/autodl-tmp/h_run_v1/code/hcommon.py',
       'reference/h_data.py': '/root/autodl-tmp/h_run_v1/code/h_data.py'}
COMBOS = [(m, r) for m in ['SF', 'WF'] for r in ['main', 'swap']]
PREPARED = [f'analysis_prepared/{k}_{m}_{r}.{e}' for m, r in COMBOS for k, e in [('bootstrap', 'npz'), ('prepare', 'json')]]
PAIRS = {('SF', 'main'): 28458, ('SF', 'swap'): 27972, ('WF', 'main'): 28804, ('WF', 'swap'): 27056}


def check(c, m):
    if not c:
        raise SystemExit('CHECK FAILED: ' + m)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def compare_v2(files):
    """Information only: which frozen files equal composition_run_v2's frozen files (bootstrap arrays compared by value)."""
    try:
        old = json.loads((V2 / 'FREEZE.json').read_text(encoding='utf-8'))['files']
    except Exception as e:  # noqa: BLE001 - information only, never blocks the freeze
        return dict(available=False, reason=repr(e))
    out = dict(available=True, v2_freeze_sha256=sha(V2 / 'FREEZE.json'), identical=[], changed=[], new=[], only_in_v2=[], bootstrap_arrays_equal={})
    for rel, h in sorted(files.items()):
        if rel not in old:
            out['new'].append(rel)
        else:
            out['identical' if old[rel] == h else 'changed'].append(rel)
    out['only_in_v2'] = sorted(set(old) - set(files))
    try:
        import numpy as np
        for m, r in COMBOS:
            rel = f'analysis_prepared/bootstrap_{m}_{r}.npz'
            with np.load(R / rel, allow_pickle=False) as a, np.load(V2 / rel, allow_pickle=False) as b:
                out['bootstrap_arrays_equal'][rel] = sorted(a.files) == sorted(b.files) and all(np.array_equal(a[k], b[k]) for k in a.files)
    except Exception as e:  # noqa: BLE001
        out['bootstrap_arrays_equal'] = 'not compared: ' + repr(e)
    return out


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
    for m, r in COMBOS:  # r3: the dry runs passed with exactly the code that is being frozen
        p = R / 'dryrun' / f'dryrun_{m}_{r}.json'
        check(p.is_file(), 'missing dry run ' + p.name)
        d = json.loads(p.read_text(encoding='utf-8'))
        check(d.get('passed') is True and d.get('forwards') == 0 and d.get('pairs') == PAIRS[(m, r)] == d.get('tensor_checks'), 'dry run did not pass ' + p.name)
        check(all(sha(R / rel) == h for rel, h in d['code_sha256'].items()) and len(d['code_sha256']) == 4, 'code changed after dry run ' + p.name)
    files = {}
    for d in FROZEN_DIRS:
        for p in sorted((R / d).rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts:
                files[str(p.relative_to(R))] = sha(p)
    for need in ['protocol/registration_v11_main_swap.md', 'protocol/registration_v12_restart.md', 'protocol/composition_run_v3_prompt.txt',
                 'code/forward.py', 'code/run_common.py', 'code/driver.sh', 'code/analysis.sh',
                 'analysis_code/analyze.py', 'analysis_code/cstats.py', 'analysis_code/test_analysis.py',
                 'analysis_code/test_output_server.txt'] + [f'dryrun/dryrun_{m}_{r}.json' for m, r in COMBOS]:
        check(need in files, 'not frozen: ' + need)
    out = dict(utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), forwards_before_freeze=0,
               registration=['protocol/registration_v11_main_swap.md', 'protocol/registration_v12_restart.md'],
               files=files, compared_with_v2_information_only=compare_v2(files))
    tmp = target.with_suffix('.json.partial')
    tmp.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8'); tmp.replace(target)
    c = out['compared_with_v2_information_only']
    print('FREEZE', len(files), 'files', sha(target), 'v2 comparison:',
          {k: (len(v) if isinstance(v, list) else v) for k, v in c.items() if k in ('available', 'identical', 'changed', 'new', 'bootstrap_arrays_equal')})


if __name__ == '__main__':
    main()
