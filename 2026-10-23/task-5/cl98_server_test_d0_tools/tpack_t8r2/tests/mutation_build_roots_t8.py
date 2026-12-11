# -*- coding: utf-8 -*-
"""CL v0.98 T8 r1 mutation check of the roots table, the one tool file this revision changes in substance.  Each mutation goes into a private copy beside the tool, removed afterwards.  Run: python -B tests/mutation_build_roots_t8.py <out-json>"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
FILES = ('build_t8_roots.py', 'run_t8.py', 'job_t8.py', 'remote_t8_start.py', 't8_readback.py')
MUTATIONS = [
    ('a group that did not pass gives digests', "    if summary.get('group_passed') is not True or summary.get('terminal_state') != 'completed':\n", "    if False:\n"),
    ('rows not against the targets', "    if [(r.get('path'), r.get('bytes_read')) for r in results] != [(t['path'], t['size']) for t in targets]:\n", "    if False:\n"),
    ('a row that is no digest taken', "    if any(r.get('conclusion') != 'read' or not r.get('sha256') for r in results):\n", "    if False:\n"),
    ('an earlier file list read not compared', "        if row['file_list_sha256'] and got != row['file_list_sha256']:\n", "        if False:\n"),
    ('file list digests not taken', "        row.update(file_list_sha256=got, file_list_sha_label=by_path[row['h5_dir'] + '/file_list.pkl']['label'])\n", "        row.update(file_list_sha_label=by_path[row['h5_dir'] + '/file_list.pkl']['label'])\n"),
    ('no label on the file lists', "        row.update(file_list_sha256=got, file_list_sha_label=by_path[row['h5_dir'] + '/file_list.pkl']['label'])\n", "        row.update(file_list_sha256=got)\n"),
    ('0008 earlier read dropped', ", '0008': '8fd43d5523e986687188b2a57f837668a7b0e2687e387a5174dba4c250b49ace'}", "}"),
    ('a final table with materials missing', "    if not all((args.csha, args.csha_results, args.freeze, args.basis_table)):\n", "    if not args.csha:\n"),
    ('bases not taken from the bound table', "    take_bases(rows, json.loads(Path(args.basis_table).read_bytes().decode('utf-8')))\n", ""),
    ('a basis that differs passes', "            if other.get(key) != row.get(key):\n", "            if False:\n"),
    ('a table with problems written', "    if problems:\n        raise SystemExit('refused, nothing written: %s' % json.dumps(problems, ensure_ascii=False))\n", ""),
]


def run(under):
    env = dict(os.environ, CL98_T8_UNDER_TEST=str(under))
    with tempfile.TemporaryDirectory() as tmp:
        with open(tmp + '/out.txt', 'wb') as out:
            return subprocess.run([sys.executable, '-B', '-W', 'ignore', str(REAL / 'tests' / 'test_build_roots.py')], stdin=subprocess.DEVNULL, stdout=out, stderr=out, env=env, timeout=300).returncode


def main():
    base = REAL.parent  # the copy sits beside the tool: it finds the runner core and the CSHA table the same way the tool does
    made = []
    results = []
    try:
        control = base / '_mut_t8r1_control'
        made.append(control)
        control.mkdir()
        for f in FILES:
            shutil.copy(REAL / f, control / f)
        control_rc = run(control)
        print('control', control_rc, flush=True)
        for i, (name, old, new) in enumerate(MUTATIONS):
            under = base / ('_mut_t8r1_m%d' % i)
            made.append(under)
            under.mkdir()
            for f in FILES:
                shutil.copy(REAL / f, under / f)
            src = (under / 'build_t8_roots.py').read_bytes().decode('utf-8')
            if old not in src:
                results.append({'name': name, 'caught': False, 'state': 'did not apply'})
                print('NOT APPLIED', name, flush=True)
                continue
            (under / 'build_t8_roots.py').write_bytes(src.replace(old, new).encode('utf-8'))
            rc = run(under)
            results.append({'name': name, 'caught': rc != 0, 'exit': rc})
            print('caught' if rc != 0 else 'SURVIVED', name, flush=True)
    finally:
        for path in made:
            shutil.rmtree(path, ignore_errors=True)
    Path(sys.argv[1]).write_text(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']], 'results': results}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']]}))
    return 0 if control_rc == 0 and all(r['caught'] for r in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
