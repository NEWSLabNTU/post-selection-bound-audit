# -*- coding: utf-8 -*-
"""CL v0.98 T8 mutation check of the read-back step and of what the job reads from the real entry: needs real numpy and torch, so this one runs on the Windows side.  Run: python -B tests/mutation_readback_t8.py <out-json>"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
FILES = ('job_t8.py', 'remote_t8_start.py', 'run_t8.py', 'run_t8_status.py', 't8_readback.py', 'RUN_CONFIG_TEMPLATE_T8.json')
READBACK = 'TheSegmentPathExpressesOneWholeEpoch.test_the_read_back_step_on_what_the_entry_wrote'
READERS = 'TheSegmentPathExpressesOneWholeEpoch.test_the_job_readers_pass_on_what_the_entry_wrote'
B, J = 't8_readback.py', 'job_t8.py'
MUTATIONS = [
    ('recovery check not run', B, "    problems = list(entry_checkpoint.recovery_state_problems(load)(row['checkpoint_path'], row, expected))\n", "    load(row['checkpoint_path'])\n    problems = []\n", READBACK),
    ('checkpoint SHA not read', B, "    if lineage_check.sha256_file(row['checkpoint_path']) != row['checkpoint_sha256']:\n", "    if False:\n", READBACK),
    ('RNG sources not read', B, "    if not isinstance(rng, dict) or set(rng) != want:\n", "    if False:\n", READBACK),
    ('saved step not read', B, "    if meta.get('global_step') != row['global_step'] or state.get('global_step') != row['global_step']:\n", "    if False:\n", READBACK),
    ('saved identity not read', B, "    if meta.get('run_id') != row['run_id'] or meta.get('root_id') != row['root_id']:\n", "    if False:\n", READBACK),
    ('replay goes on after another seed state', B, "    if entry_determinism.numpy_state_sha(np) != trace['numpy_state_before_build']:\n", "    if False:\n", READBACK),
    ('call count not read', B, "    if len(calls) != len(spec['roots']):\n", "    if False:\n", READBACK),
    ('state before not read', B, "        if entry_determinism.numpy_state_sha(np) != calls[i]['state_before']:\n", "        if False:\n", READBACK),
    ('state after not read', B, "        if entry_determinism.numpy_state_sha(np) != calls[i]['state_after']:\n", "        if False:\n", READBACK),
    ('no shuffle in the replay', B, "        np.random.shuffle(items)  # the same call on the same kind of list, base_dataset.py lines 527-528\n", "", READBACK),
    ('order not compared', B, "    if order != manifest:\n", "    if False:\n", READBACK),
    ('job: settlement read as a state again', J, "if not settlement.get('artifact_id') or type(settlement.get('committed_bytes')) is not int or settlement['committed_bytes'] > run['reservation']:", "if settlement.get('state') != 'COMMITTED':", READERS),
    ('job: exposure field names', J, "seen = [i for r in rows for i in (r.get('indices') or [])]", "seen = [i for r in rows for i in (r.get('samples') or [])]", READERS),
    ('job: step field names', J, "if [r.get('indices_count') for r in steps] != [batch] * (per_epoch - 1) + [tail or batch]:", "if [r.get('count') for r in steps] != [batch] * (per_epoch - 1) + [tail or batch]:", READERS),
    ('job: manifest key name', J, "root = json.loads(line)['root_id']", "root = json.loads(line)['root']", READERS),
    ('job: timing field names', J, "first = rows[0]['end_s'] - rows[0]['batch_s'] - rows[0]['before_batch_s']", "first = rows[0]['end'] - rows[0]['batch_s'] - rows[0]['before_batch_s']", READERS),
    ('job: events kind', J, "sampler = (by.get('sampler_record') or [{}])[0]", "sampler = (by.get('sampler') or [{}])[0]", READERS),
]


def run_test(under, name):
    env = dict(os.environ)
    env['CL98_T8_UNDER_TEST'] = str(under)
    with tempfile.TemporaryDirectory() as tmp:
        with open(tmp + '/out.txt', 'wb') as out:
            return subprocess.run([sys.executable, '-B', '-W', 'ignore', str(REAL / 'tests' / 'test_t8_entry.py'), name], stdin=subprocess.DEVNULL, stdout=out, stderr=out, env=env, cwd=str(REAL), timeout=600).returncode


def main():
    out = Path(sys.argv[1])
    base = Path(tempfile.mkdtemp())
    results = []
    control = base / 'control'
    control.mkdir()
    for f in FILES:
        shutil.copy(REAL / f, control / f)
    t0 = time.time()
    control_rc = max(run_test(control, READBACK), run_test(control, READERS))
    print('control', control_rc, flush=True)
    for i, (name, fname, old, new, test) in enumerate(MUTATIONS):
        under = base / ('m%03d' % i)
        under.mkdir()
        for f in FILES:
            shutil.copy(REAL / f, under / f)
        src = (under / fname).read_bytes().decode('utf-8')
        if old not in src:
            results.append({'name': name, 'caught': False, 'state': 'did not apply'})
            print('NOT APPLIED', name, flush=True)
            continue
        (under / fname).write_bytes(src.replace(old, new).encode('utf-8'))
        rc = run_test(under, test)
        results.append({'name': name, 'file': fname, 'caught': rc != 0, 'exit': rc})
        print('caught' if rc != 0 else 'SURVIVED', name, flush=True)
        shutil.rmtree(under, ignore_errors=True)
    out.write_text(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']], 'seconds': round(time.time() - t0, 1), 'results': results}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']]}, ensure_ascii=False))
    return 0 if control_rc == 0 and all(r['caught'] for r in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
