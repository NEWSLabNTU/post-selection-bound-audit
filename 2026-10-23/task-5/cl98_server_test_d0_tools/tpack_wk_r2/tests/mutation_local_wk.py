# -*- coding: utf-8 -*-
"""CL v0.98 WK mutation check, Windows side: the parts that need real numpy and torch or the real rev9 config checks.  Each mutation is one defect in a private copy; test_run_wk.py or a class of test_wk_entry.py must catch it.  The control copy must pass.
Run: python -B tests/mutation_local_wk.py <out-json> [name part ...]"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
FILES = ('APPROVAL_NOTE_CL_v0_98_WK_r2_local.md', 'job_wk.py', 'remote_wk_start.py', 'run_wk.py', 'run_wk_status.py', 'wk_cpu.py', 'make_wk_window.py', 'job_rb.py', 'remote_rb_start.py', 'run_rb.py', 'run_rb_status.py', 'make_rb_inputs.py')
J, W, R = 'job_wk.py', 'wk_cpu.py', 'run_wk.py'
RUN = ('run', None)
LEAVES, CONSUMER, WINDOW, VERIFY, READBACK = ('entry', 'TheLeaves'), ('entry', 'TheCpuConsumer.test_digest_every_leaf_on_the_entry_path'), ('entry', 'TheWindowSegment'), ('entry', 'TheVerificationRuns'), ('entry', 'TheReadBack')
MUTATIONS = [
    # the rule, exactly
    ('one segment counted twice', J, "        seconds = sum(t['timed_s'] for t in timed) if len(timed) == 2 else None\n", "        seconds = timed[0]['timed_s'] * 2 if timed else None\n", [RUN]),
    ('throughput in floats', J, "        rate = {w: Fraction(rows[w]['timed_samples']) / Fraction(rows[w]['timed_s']) for w in left}\n", "        rate = {w: rows[w]['timed_samples'] / rows[w]['timed_s'] for w in left}\n", [RUN]),
    ('M reached is over', J, "        elif 2 * peak > m_twice:\n", "        elif 2 * peak >= m_twice:\n", [RUN]),
    ('a tier without B2a kept', J, "        if w not in ctx['digests']:\n", "        if False:\n", [RUN]),
    ('a tier with one segment kept', J, "        if len(segs) != 2:\n", "        if False:\n", [RUN]),
    ('no peak kept', J, "        if peak is None:\n            problems.append('no host memory peak')\n", "        if False:\n            problems.append('no host memory peak')\n", [RUN]),
    ('B2a leaves by count only', J, "        if a.get('leaves') != b.get('leaves'):\n", "        if len(a.get('leaves')) != len(b.get('leaves')):\n", [RUN]),
    ('B2a positions not compared', J, "        if a.get('indices') != b.get('indices'):\n            return 'batch %r: other positions' % a.get('batch_idx')\n", "", [RUN]),
    ('a zombie read as missing', J, "            if row['rss_kib'] is None and proc_kib_state(pid) == 'Z':\n", "            if False:\n", [RUN]),
    # the config rule
    ('workers not in the config', J, "load_num_workers=workers_of(run, ctx),", "load_num_workers=0,", [RUN]),
    ('one list for every run', J, "    indices = PAYLOAD['indices'][run['indices']]\n", "    indices = PAYLOAD['indices']['t7']\n", [RUN]),
    ('another exp_name', R, "EXP_NAME = 'cl98-wk'", "EXP_NAME = 'cl98-t7'", [RUN]),
    ('shuffle on', R, "'train_shuffle': False", "'train_shuffle': True", [RUN]),
    ('a scaled rate', R, "'lr_scale_with_batch': False", "'lr_scale_with_batch': True", [RUN]),
    ('another precision', R, "'float32_matmul_precision': 'medium'", "'float32_matmul_precision': 'high'", [RUN]),
    # the job readers on what the entry writes
    ('window warm-up kept in the timing', J, "    timed = rows[PAYLOAD['window']['warmup']:]\n", "    timed = rows\n", [WINDOW]),
    ('the window read as a set', J, "        if seen != order:\n", "        if sorted(seen) != sorted(order):\n", [WINDOW]),
    ('persistent workers not read', J, " or sampler.get('persistent_workers') is not False", "", [WINDOW]),
    ('the resumed run read from epoch 1', J, "    first = 2 if step.get('parent') else 1\n", "    first = 1\n", [VERIFY]),
    # the CPU consumer
    ('object arrays by their bytes', W, "        if value.dtype.kind == 'O':  # its bytes would be pointers: each element instead\n", "        if False:\n", [LEAVES]),
    ('floats rounded', W, "        out.append([path, 'float', None, None, sha(value.hex().encode('ascii'))])\n", "        out.append([path, 'float', None, None, sha(repr(round(value, 3)).encode('ascii'))])\n", [LEAVES]),
    ('an unknown type skipped', W, "        raise UnknownLeaf('%s: type %s.%s is not read' % (path, type(value).__module__, type(value).__qualname__))\n", "        pass\n", [LEAVES]),
    ('a tensor numpy cannot hold skipped', W, "            raise UnknownLeaf('%s: tensor of %s: %r' % (path, data.dtype, exc))\n", "            return out\n", [LEAVES]),
    ('keys that are not strings taken', W, "        if not all(isinstance(k, str) for k in keys):\n", "        if False:\n", [LEAVES]),
    ('no row for a dict', W, "        out.append([path, 'dict', None, [len(keys)], sha(json.dumps(sorted(keys)).encode('utf-8'))])\n", "", [LEAVES]),
    ('the dtype left out', W, "        out.append([path, 'tensor', str(data.dtype), list(data.shape), sha(raw)])\n", "        out.append([path, 'tensor', None, list(data.shape), sha(raw)])\n", [LEAVES]),
    ('the fit-time worker init left out', W, "    _auto_add_worker_init_fn(loader, 0)\n", "", [CONSUMER]),
    ('the manifest not compared', W, "    if args.expect_manifest and facts['manifest_sha256'] != args.expect_manifest:\n", "    if False:\n", [CONSUMER]),
    ('the config SHA not compared', W, "    if got != config_sha:\n", "    if False:\n", [CONSUMER]),
    ('the seed not set', W, "    seeded = entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)\n", "    seeded = {}\n", [CONSUMER]),
    # A on a real read-back
    ('rb: the replay not checked', 'job_rb.py', "    if order.get('replayed') is not True or order.get('order_equal') is not True or order.get('samples') != INPUTS['samples'] or order.get('roots') != len(INPUTS['roots']):\n", "    if False:\n", [READBACK]),
]


def run_tests(under, targets):
    env = dict(os.environ, CL98_WK_UNDER_TEST=str(under), PYTHONIOENCODING='utf-8')
    for kind, name in targets:
        with tempfile.TemporaryDirectory() as tmp:
            if kind == 'run':
                argv = [sys.executable, '-B', str(REAL / 'tests' / 'test_run_wk.py'), tmp + '/o.json']
            else:
                argv = [sys.executable, '-B', '-W', 'ignore', str(REAL / 'tests' / 'test_wk_entry.py'), name]
            with open(tmp + '/out.txt', 'wb') as out:
                proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=out, env=env, cwd=str(under))
                try:
                    code = proc.wait(timeout=1200)
                except subprocess.TimeoutExpired:
                    code = 'timeout'
                    proc.kill()  # this run's own test process
                    proc.wait()
            if code != 0:
                return code
    return 0


def main():
    out = Path(sys.argv[1])
    wanted = sys.argv[2:]
    base = Path(tempfile.mkdtemp(prefix='wkmut'))
    results = []
    control = base / 'control'
    control.mkdir()
    for f in FILES:
        shutil.copy(REAL / f, control / f)
    t0 = time.time()
    control_rc = run_tests(control, [RUN, LEAVES, CONSUMER, WINDOW, VERIFY, READBACK])
    print('control', control_rc, round(time.time() - t0, 1), flush=True)
    for i, (name, fname, old, new, targets) in enumerate(MUTATIONS):
        if wanted and not any(w in name for w in wanted):
            continue
        under = base / ('m%03d' % i)
        under.mkdir()
        for f in FILES:
            shutil.copy(REAL / f, under / f)
        src = (under / fname).read_bytes().decode('utf-8')
        if src.count(old) != 1:
            results.append({'name': name, 'file': fname, 'caught': False, 'state': 'did not apply: %d matches' % src.count(old)})
            print('NOT APPLIED', name, src.count(old), flush=True)
            continue
        (under / fname).write_bytes(src.replace(old, new).encode('utf-8'))
        t1 = time.time()
        rc = run_tests(under, targets)
        results.append({'name': name, 'file': fname, 'targets': targets, 'caught': rc != 0, 'exit': rc, 'seconds': round(time.time() - t1, 1)})
        print('caught' if rc != 0 else 'SURVIVED', name, rc, round(time.time() - t1, 1), flush=True)
        out.write_text(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']], 'results': results}, ensure_ascii=False, indent=1), encoding='utf-8')
        shutil.rmtree(under, ignore_errors=True)
    out.write_text(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']], 'seconds': round(time.time() - t0, 1), 'results': results}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']]}, ensure_ascii=False))
    shutil.rmtree(base, ignore_errors=True)
    return 0 if control_rc == 0 and all(r['caught'] for r in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
