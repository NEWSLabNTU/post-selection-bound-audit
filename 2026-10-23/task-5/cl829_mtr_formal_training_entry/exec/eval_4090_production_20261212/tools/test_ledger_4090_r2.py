"""Local rehearsal of ledger_4090_r2.py and compare_ledgers.py with the synthetic stand-in on CPU.  usage: python -B test_ledger_4090_r2.py OUT_DIR
Windows: four derived from the accepted a1 input (full; 7 candidates; no candidate; 9 occupied slots).  Expected outcomes are in CASES below,
recorded by this file's digest before the first run."""
import copy
import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EX = HERE.parents[1]
TREE = EX / 'label_free_throughput_20261206/nuplan/rehearsal_4/tree'
R4 = TREE / 'label_free_entry/throughput'
OUT = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(R4))
import entry_tp as E
sys.path.insert(0, str(HERE))
import compare_ledgers as C
import ledger_4090_r2 as L

sha = lambda b: hashlib.sha256(b).hexdigest()
RES = []


def check(tag, ok, note=''):
    RES.append((tag, bool(ok)))
    print('%s %s %s' % ('PASS' if ok else 'FAIL', tag, note), flush=True)


def windows():
    _, w = E.load_input(TREE / 'input/INPUT.json', '4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e')
    meta, arrays, _ = w[0]
    rows = []
    for i, (nc, ns) in enumerate(((104, 32), (7, 32), (0, 32), (0, 9))):
        m, a = copy.deepcopy(meta), {k: v.copy() for k, v in arrays.items()}
        m['window_id'] = sha(b'test-window-%d' % i)
        m['cand_ids'] = m['cand_ids'][:nc]
        m['slot_ids'] = m['slot_ids'][:ns] + [None] * (32 - ns)
        for f in E.AGENT_FIELDS:
            a['cand_' + f] = a['cand_' + f][:nc]
            a['s0_' + f][ns:] = 0
        d = OUT / 'inputs' / m['window_id']
        d.mkdir(parents=True)
        np.savez(d / 'history.npz', **a)
        h = sha((d / 'history.npz').read_bytes())
        (d / 'INPUT.json').write_text(json.dumps({'version': 'mtr-history-membership-1', 'producer': 'test', 'windows': [{'file': 'history.npz', 'sha256': h, 'meta': m}]}), encoding='utf-8')
        rows.append(dict(index=i, window_id=m['window_id'], input_sha256=sha((d / 'INPUT.json').read_bytes()), history_sha256=h, all_equal=True, n_slots=ns, n_candidates=nc))
    (OUT / 'WINDOWS.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows), encoding='utf-8')
    return rows


def job(name, **kw):
    j = dict(schema='cl829-mtr-ledger-job-v1', name=name, kind='ledger', purpose='rehearsal', mode='synthetic', seed=20261006, strict=False, packing='formal', batch=128, order='natural', selection='all',
             workers=2, windows_jsonl=str(OUT / 'WINDOWS.jsonl'), windows_jsonl_sha256=sha((OUT / 'WINDOWS.jsonl').read_bytes()), windows_total=4, inputs_root=str(OUT / 'inputs'), input_producer='test',
             r4_dir=str(R4), out=str(OUT / 'ledgers' / name), ctl=str(OUT / 'ctl' / name), spool=str(OUT / 'spool' / name), local_free_min=1, out_free_min=1, lab_drive_wait_s=60, lab_drive_retry_s=1, status_s=5)
    j.update(kw)
    p = OUT / (name + '.json')
    p.write_text(json.dumps(j), encoding='utf-8')
    return p, sha(p.read_bytes()), j


def sup(p, h, **kw):
    return subprocess.Popen([sys.executable, '-B', str(HERE / 'ledger_4090_r2.py'), 'supervise', '--job', str(p), '--job-sha256', h], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, **kw)


def run(p, h):
    q = sup(p, h)
    o, _ = q.communicate(timeout=900)
    return q.returncode, o


def main():
    OUT.mkdir(parents=True)
    (OUT / 'spool').mkdir()
    (OUT / 'ledgers').mkdir()
    W = windows()
    N = 3256 + (1 + 31 + 31 * 7) + 32 + 9
    led = lambda n: OUT / 'ledgers' / n
    for name, kw in (('formal', {}), ('formal_w1', dict(workers=1)), ('cert', dict(packing='certificate', batch=1, workers=3)), ('permuted', dict(order='permuted')), ('batch64', dict(batch=64))):
        rc, o = run(*job(name, **kw)[:2])
        back = E.readback(led(name)) if rc == 0 else {'windows': []}
        check('T1.' + name, rc == 0 and len(back['windows']) == 4 and sum(w['actions'] for w in back['windows']) == N and '"complete": true' in o, 'actions %d' % sum(w['actions'] for w in back['windows']))
    for a, b, same in (('formal', 'formal_w1', True), ('formal', 'cert', True), ('formal', 'permuted', True), ('formal', 'batch64', True)):
        r = C.pair(led(a), led(b), a + '/' + b)
        check('T2.%s_%s' % (a, b), r['comparable'] and r['actions'] == N and r['max_xy_gap_m'] < 1e-3, 'equal %d of %d gap %.2g' % (r['bitwise_equal_actions'], r['actions'], r['max_xy_gap_m']))
    for kind in ('originals', 'future'):
        rc, o = run(*job(kind, kind=kind)[:2])
        check('T3.' + kind, rc == 0 and ('"future_pass": 4' in o if kind == 'future' else C.originals(led(kind), 'o')['comparisons']['first_vs_last_in_batch']['actions'] == 4))
    # comparator must see one changed element, a changed key and a changed shard
    def altered(fn):
        d = OUT / 'altered'
        shutil.rmtree(d, ignore_errors=True)
        shutil.copytree(led('formal'), d)
        rows = [json.loads(x) for x in (d / 'LEDGER.jsonl').read_text().splitlines()]
        z = dict(np.load(d / rows[0]['file']))
        relist = fn(z)
        np.savez(d / rows[0]['file'], **z)
        if relist:
            rows[0]['sha256'] = sha((d / rows[0]['file']).read_bytes())
            data = ''.join(json.dumps(r) + '\n' for r in rows).encode()
            (d / 'LEDGER.jsonl').write_bytes(data)
            head = json.loads((d / 'HEADER.json').read_text())
            (d / 'HEADER.json').write_text(json.dumps(dict(head, ledger_jsonl_sha256=sha(data))))
        return d
    def bit(z):
        z['traj'] = z['traj'].copy()
        z['traj'][5, 3, 2, 1] += 0.002
        return True
    r = C.pair(led('formal'), altered(bit), 'x')
    check('T4.one_value', r['comparable'] and not r['all_equal'] and r['actions'] - r['bitwise_equal_actions'] == 1 and r['above_1mm'] == 1 and r['per_field_equal']['probs'] == N)
    def key(z):
        z['i_index'] = z['i_index'][::-1].copy()
        return True
    check('T4.action_key', not C.pair(led('formal'), altered(key), 'x')['comparable'])
    try:
        C.pair(led('formal'), altered(lambda z: (bit(z), False)[1]), 'x')
        check('T4.shard_digest', False)
    except ValueError as e:
        check('T4.shard_digest', 'shard digest' in str(e))
    # refusals
    rc, o = run(OUT / 'formal.json', sha((OUT / 'formal.json').read_bytes()))
    check('T5.complete_not_rerun', rc == 2 and 'REFUSED' in o)
    rc, o = run(OUT / 'formal.json', '0' * 64)
    check('T5.job_digest', rc != 0 and 'REFUSED: job digest' in o)
    p, h, j = job('prod', purpose='production')
    rc, o = run(p, h)
    check('T5.no_release', rc != 0 and 'no release file naming this job' in o and not led('prod').exists())
    rel = OUT / 'release.json'
    p, h, j = job('prod2', purpose='production', release=str(rel))
    rel.write_text(json.dumps({'schema': 'cl829-mtr-ledger-release-v1', 'seed': 20261006, 'job_core_sha256': L.core_sha(j), 'release_doc_sha256': 'a' * 64}))
    check('T5.release_named', L.load_job(p, h)['name'] == 'prod2')
    rel.write_text(json.dumps({'schema': 'cl829-mtr-ledger-release-v1', 'seed': 20261007, 'job_core_sha256': L.core_sha(j), 'release_doc_sha256': 'a' * 64}))
    try:
        L.load_job(p, h)
        check('T5.release_other_seed', False)
    except SystemExit as e:
        check('T5.release_other_seed', 'no release' in str(e))
    p, h, j = job('prod3', purpose='production', batch=64, release=str(rel))
    rc, o = run(p, h)
    check('T5.production_batch', rc != 0 and 'registered batch' in o)
    # a bad input digest stops the job
    rows = [dict(r) for r in W]
    rows[1]['input_sha256'] = '0' * 64
    (OUT / 'BAD.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows))
    rc, o = run(*job('badinput', windows_jsonl=str(OUT / 'BAD.jsonl'), windows_jsonl_sha256=sha((OUT / 'BAD.jsonl').read_bytes()))[:2])
    check('T6.bad_input', rc == 3 and '"complete": false' in o and not (led('badinput') / 'LEDGER.jsonl').exists())
    # stop after the first shard, damage it, continue: same ledger as the uninterrupted one
    p, h, j = job('cont', packing='certificate', batch=1, workers=1)
    q = sup(p, h)
    while not list((OUT / 'ctl' / 'cont').glob('rows_*.jsonl')) and q.poll() is None:
        time.sleep(0.05)
    (OUT / 'ctl' / 'cont' / 'STOP').write_text('test')
    o, _ = q.communicate(timeout=900)
    kept = [json.loads(x) for f in (OUT / 'ctl' / 'cont').glob('rows_*.jsonl') for x in f.read_text().splitlines()]
    check('T7.stopped', q.returncode == 3 and 1 <= len(kept) < 4, 'kept %d' % len(kept))
    f = led('cont') / kept[0]['file']
    data = bytearray(f.read_bytes())
    data[len(data) // 2] ^= 1
    f.write_bytes(bytes(data))
    rc, o = run(p, h)
    check('T7.continued', rc == 0 and '"kept_from_before": %d' % (len(kept) - 1) in o and (led('cont') / 'LEDGER.jsonl').read_bytes() == (led('cert') / 'LEDGER.jsonl').read_bytes())
    # the lab drive refuses a shard for some seconds
    p, h, j = job('drive', workers=1)
    name = led('drive') / 'w' / (E.shard_key(W[0]['window_id']) + '.npz')
    def block():
        while not name.parent.is_dir():
            time.sleep(0.005)
        name.mkdir()
        while not list((OUT / 'spool' / 'drive').glob('*.npz')):
            time.sleep(0.05)
        time.sleep(2)
        name.rmdir()
    t = threading.Thread(target=block)
    t.start()
    rc, o = run(p, h)
    t.join()
    said = ''.join(x.read_text() for x in (OUT / 'ctl' / 'drive').glob('worker_*.out'))
    check('T8.drive_back', rc == 0 and 'lab_drive_wait' in said and not list((OUT / 'spool' / 'drive').glob('*')) and (led('drive') / 'LEDGER.jsonl').read_bytes() == (led('formal') / 'LEDGER.jsonl').read_bytes())
    p, h, j = job('drive2', workers=1, lab_drive_wait_s=2)
    name = led('drive2') / 'w' / (E.shard_key(W[0]['window_id']) + '.npz')
    def stay():
        while not name.parent.is_dir():
            time.sleep(0.005)
        name.mkdir()
    t = threading.Thread(target=stay)
    t.start()
    rc, o = run(p, h)
    t.join()
    check('T8.drive_gone', rc == 3 and '"complete": false' in o)
    # T9: the real list and the real first window written on 241 (the producer's own format), model still the stand-in
    real = EX / 'mtr_dev_input_20261212/runs'
    lst = real / 'from_241_all_01/all_01/WINDOWS.jsonl'
    rc, o = run(*job('real_a1', windows_jsonl=str(lst), windows_jsonl_sha256='9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931', windows_total=2915,
                     inputs_root=str(real / 'from_241_a1_01/a1_01/windows'), selection=[0], workers=1)[:2])
    check('T9.real_input', rc == 0 and '"actions": 3256' in o)
    heads = json.loads((led('formal') / 'HEADER.json').read_text())
    check('T10.per_process_timing_not_in_identity', 'checkpoint_hash_seconds' not in heads['model'] and all(json.loads(p.read_text())['checkpoint_hash_s'] for p in (OUT / 'ctl' / 'formal').glob('ready_*.json')))
    bad = [t for t, ok in RES if not ok]
    print('LOCAL_LEDGER %s %d/%d' % ('PASS' if not bad else 'FAIL', len(RES) - len(bad), len(RES)), bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
