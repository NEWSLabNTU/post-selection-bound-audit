"""Local stand-in rehearsal of the CL788 seed 20261008 Part A reader (plan rows A1-A6, must-pass and must-fail).
r4 (r1 0bb9dbff; r2 62582929 added only a docstring line, its code edit was refused; r3 3a7c79bc printed the P0 A6/finished
events and showed the attempt folder entry changing on NTFS right after the build): waits until the stand-in tree is still.

A small stand-in tree with the 142 layout is built under a new scratch folder (argument 1): two ledgers
(3 windows, 162 actions) validated by the real wfledger.Ledger, and DIFFERENCES.jsonl / RECEIPT.json
written by the real wfledger.packing.compare_ledgers (PC copy, C24). The certificate copy carries
xy noise below 0.03 mm, four planted coordinate changes above 0.1 mm (one unique maximum), two
reachable Top-1 flips (one an exact certificate tie resolved by the first maximum), and a 1 m change in
frames 30-59 and channels 2-4 that the registered metrics must ignore.

Each must-fail case copies the base tree, changes one field, re-binds every digest that binds that field
(except the check under test), runs the reader file unchanged, and requires the named failure.
Nothing outside the scratch folder is written; this script prints its results to stdout.

usage: python -I -B test_s08_reader_standin_20261206_01.py SCRATCH_FOLDER_THAT_DOES_NOT_EXIST
"""
import importlib.util
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import time
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
sys.path.insert(0, str(T5 / 'cl471_wayformer_training/cl787_stage_a'))
from wfledger.history import K, SLOTS, actions_for  # noqa: E402
from wfledger.ledger import PACKINGS, Ledger, batch_slices  # noqa: E402
from wfledger.packing import compare_ledgers  # noqa: E402
from wfledger.storage import canonical, digest, file_sha, json_new  # noqa: E402

READER = HERE / 's08_packing_reader_20261206_01.py'
BUILDER = HERE / 'build_s08_reader_script_20261206_01.py'
SCANNER = HERE / 'scan_s08_reader_writes_20261206_01.py'
CLOSEOUT = HERE / 'S08_CLOSEOUT_20261206_03_JSON.txt'
PREFIX = 'CL788_S08_INVESTIGATION'
BUNDLE_FILES = ('cl471_wayformer_training/cl787_stage_a/wfledger/packing.py',
                'cl788_wayformer_ledger_stage_b/code/packing_gate.py')
SEED_DIR, ATTEMPT = 'seed_20261008', 'certificate_r7_a01'
WINDOWS, ACTIONS = 3, 162
RESULTS = []


def record(case, expected, ok, detail):
    RESULTS.append((case, ok))
    print(f'CASE {case} expected={expected} result={"PASS" if ok else "UNEXPECTED"} {detail}', flush=True)


def paths(top):
    root = top / 'root'
    work = root / SEED_DIR
    attempt = work / ATTEMPT
    return root, work, attempt


def build_base(top):
    root, work, attempt = paths(top)
    for name in BUNDLE_FILES:
        dst = root / 'bundle' / name
        dst.parent.mkdir(parents=True)
        shutil.copyfile(T5 / name, dst)
    rng = np.random.default_rng(20261206)
    specs = [(32, ['c0a', 'c0b']), (5, []), (32, ['c2a'])]
    windows = []
    for w, (occupied, candidates) in enumerate(specs):
        slots = [f's{w}_{i:02d}' for i in range(occupied)] + [None] * (SLOTS - occupied)
        acts = actions_for(slots, candidates)
        actions = [dict(kind=a.kind, slot=a.slot, candidate=a.candidate,
                        object_id=slots[a.slot] if a.slot >= 0 else None,
                        candidate_id=candidates[a.candidate] if a.candidate >= 0 else None) for a in acts]
        n = len(actions)
        traj = rng.normal(0, 10, size=(n, 6, 60, 5)).astype(np.float32)
        logits = rng.normal(0, 1, size=(n, 6))
        prob = (np.exp(logits) / np.exp(logits).sum(axis=1, keepdims=True)).astype(np.float32)
        windows.append(dict(key=dict(recording_id=f'rec{w}', anchor_us=1000 * (w + 1), center_id=slots[0]),
                            vehicle_day=f'vd{w}', slot_ids=slots, candidate_ids=candidates, actions=actions,
                            input_sha256=[digest(f'{w}-{i}'.encode()) for i in range(n)], traj=traj, prob=prob))
    assert sum(len(w['actions']) for w in windows) == ACTIONS
    u = np.float32(0.24)
    up1, dn1 = np.nextafter(u, np.float32(1)), np.nextafter(u, np.float32(0))
    up2, dn2 = np.nextafter(up1, np.float32(1)), np.nextafter(dn1, np.float32(0))
    base = np.array([0.18, 0.24, 0.08, 0.18, 0.08, 0.24], dtype=np.float32)
    flips = {(0, 30): ((up2, dn2), (dn2, up2)), (1, 3): ((dn1, up1), (u, u))}
    certificate_prob = {}
    for (w, pos), (formal_15, certificate_15) in flips.items():
        t = windows[w]['traj']
        t[pos, 5] = t[pos, 1]
        t[pos, 5, :, 0] += 100.0
        p = base.copy()
        p[1], p[5] = formal_15
        windows[w]['prob'][pos] = p
        q = base.copy()
        q[1], q[5] = certificate_15
        certificate_prob[(w, pos)] = q
    for w in windows:
        c = w['traj'].copy()
        c[:, :, :30, :2] += rng.uniform(-1e-5, 1e-5, size=c[:, :, :30, :2].shape).astype(np.float32)
        c[:, :, 30:, :] += np.float32(1.0)
        c[:, :, :30, 2:] += np.float32(1.0)
        w['ctraj'] = c
        w['cprob'] = w['prob'].copy()
    for (w, pos), q in certificate_prob.items():
        windows[w]['cprob'][pos] = q
    for (w, pos, amount) in ((0, 10, 3e-4), (0, 50, 3e-4), (0, 51, 1.2e-4), (2, 5, 5e-4)):
        windows[w]['ctraj'][pos, 2, 7, 0] += np.float32(amount)
    for w in windows:
        w['top1'] = np.argmax(w['prob'], axis=1).astype(np.int16)
        w['ctop1'] = np.argmax(w['cprob'], axis=1).astype(np.int16)
    f_sha = write_ledger(work / 'formal', 'formal', windows, ('traj', 'prob', 'top1'))
    c_sha = write_ledger(attempt / 'ledger', 'certificate', windows, ('ctraj', 'cprob', 'ctop1'))
    Ledger(work / 'formal', f_sha)
    Ledger(attempt / 'ledger', c_sha)
    receipt = compare_ledgers(work / 'formal', f_sha, attempt / 'ledger', c_sha, attempt / 'compare')
    (work / 'terminal.json').write_text('{}\n')
    wids = [digest(canonical(w['key'])) for w in windows]
    expected = dict(wids=wids, crossings={(wids[0], 10): 11, (wids[0], 50): 51, (wids[0], 51): 52, (wids[2], 5): 105},
                    maximum_line=105, flips={(wids[0], 30): (31, 1, 5), (wids[1], 3): (98, 5, 1)})
    return receipt, expected


def write_ledger(directory, packing, windows, names):
    directory.mkdir(parents=True)
    header = dict(schema='cl787-ledger-v1', packing=packing, batch_size=PACKINGS[packing],
                  model=dict(model='Wayformer', epoch=150, checkpoint_sha256='a' * 64, config_sha256='b' * 64,
                             source_sha256='c' * 64, precision='float32/highest', deterministic=True),
                  cache_sha256='d' * 64, code_sha256='e' * 64, K=K, slots=SLOTS, store='full')
    json_new(directory / 'HEADER.json', header)
    records = []
    for w in windows:
        wid = digest(canonical(w['key']))
        file = directory / (wid + '.npz')
        with file.open('xb') as handle:
            np.savez(handle, trajectory=w[names[0]], probability=w[names[1]], top1=w[names[2]])
        records.append(dict(window_id=wid, key=w['key'], vehicle_day=w['vehicle_day'], slot_ids=w['slot_ids'],
                            candidate_ids=w['candidate_ids'], actions=w['actions'], input_sha256=w['input_sha256'],
                            batches=[list(c) for c in batch_slices(len(w['actions']), packing)],
                            shard_sha256=file_sha(file)))
    json_new(directory / 'INDEX.json', dict(header_sha256=file_sha(directory / 'HEADER.json'), windows=records))
    index_sha = file_sha(directory / 'INDEX.json')
    json_new(directory / 'COMPLETE.json', dict(ledger_sha256=index_sha, windows=len(records),
                                               actions=sum(len(r['actions']) for r in records)))
    return index_sha


def rewrite_json(path, value):
    path.unlink()
    json_new(path, value)


def load(path):
    return json.loads(path.read_bytes())


def rebind(top, header_roles=(), index_roles=(), differences=False):
    """Re-bind digests after a one-field change: HEADER -> INDEX -> COMPLETE and RECEIPT; DIFFERENCES -> RECEIPT."""
    root, work, attempt = paths(top)
    dirs = dict(formal=work / 'formal', certificate=attempt / 'ledger')
    index_roles = set(index_roles) | set(header_roles)
    for role in header_roles:
        index = load(dirs[role] / 'INDEX.json')
        index['header_sha256'] = file_sha(dirs[role] / 'HEADER.json')
        rewrite_json(dirs[role] / 'INDEX.json', index)
    receipt = load(attempt / 'compare/RECEIPT.json')
    for role in index_roles:
        index_sha = file_sha(dirs[role] / 'INDEX.json')
        complete = load(dirs[role] / 'COMPLETE.json')
        complete['ledger_sha256'] = index_sha
        rewrite_json(dirs[role] / 'COMPLETE.json', complete)
        receipt[role + '_sha256'] = index_sha
    if differences:
        receipt['differences_sha256'] = file_sha(attempt / 'compare/DIFFERENCES.jsonl')
    rewrite_json(attempt / 'compare/RECEIPT.json', receipt)


def reader_args(top, **override):
    root, work, attempt = paths(top)
    values = dict(root=str(root), seed_dir=SEED_DIR, attempt=ATTEMPT,
                  receipt=file_sha(attempt / 'compare/RECEIPT.json'),
                  differences=file_sha(attempt / 'compare/DIFFERENCES.jsonl'),
                  formal=file_sha(work / 'formal/INDEX.json'), certificate=file_sha(attempt / 'ledger/INDEX.json'),
                  certificate_header=file_sha(attempt / 'ledger/HEADER.json'),
                  certificate_complete=file_sha(attempt / 'ledger/COMPLETE.json'),
                  packing_py=file_sha(T5 / BUNDLE_FILES[0]), packing_gate=file_sha(T5 / BUNDLE_FILES[1]),
                  windows=str(WINDOWS), actions=str(ACTIONS),
                  differences_bytes=str((attempt / 'compare/DIFFERENCES.jsonl').stat().st_size))
    values.update(override)
    order = ('root', 'seed_dir', 'attempt', 'receipt', 'differences', 'formal', 'certificate', 'certificate_header',
             'certificate_complete', 'packing_py', 'packing_gate', 'windows', 'actions', 'differences_bytes')
    return [values[k] for k in order]


def run_reader(args, cuda=''):
    env = dict(os.environ)
    env['CUDA_VISIBLE_DEVICES'] = cuda
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    p = subprocess.run([sys.executable, '-I', '-B', str(READER)] + args, capture_output=True, text=True, env=env,
                       timeout=600)
    events = [json.loads(line[len(PREFIX) + 1:]) for line in p.stdout.splitlines() if line.startswith(PREFIX + ' ')]
    return p.returncode, events, p.stderr


def kinds(events):
    return [e['kind'] for e in events]


def first(events, kind):
    return next((e['value'] for e in events if e['kind'] == kind), None)


def fresh(base, scratch, name):
    top = scratch / name
    shutil.copytree(base, top)
    return top


def rewrite_differences_line(top, line_number, change):
    _, _, attempt = paths(top)
    path = attempt / 'compare/DIFFERENCES.jsonl'
    lines = path.read_bytes().split(b'\n')
    row = json.loads(lines[line_number - 1])
    change(row)
    lines[line_number - 1] = canonical(row)
    path.unlink()
    path.write_bytes(b'\n'.join(lines))


def rewrite_shard(top, role, wid, change):
    root, work, attempt = paths(top)
    directory = work / 'formal' if role == 'formal' else attempt / 'ledger'
    path = directory / (wid + '.npz')
    with np.load(path, allow_pickle=False) as data:
        arrays = {k: data[k].copy() for k in data.files}
    change(arrays)
    path.unlink()
    with path.open('xb') as handle:
        np.savez(handle, **arrays)
    index = load(directory / 'INDEX.json')
    for r in index['windows']:
        if r['window_id'] == wid:
            r['shard_sha256'] = file_sha(path)
    rewrite_json(directory / 'INDEX.json', index)


def expect_stop(case, top, args, marker, cuda='', no_stream=False):
    rc, events, err = run_reader(args, cuda)
    stopped = first(events, 'stopped')
    reason = stopped['reason'] if stopped else None
    ok = rc == 2 and reason is not None and reason.startswith(marker)
    if no_stream:
        ok = ok and 'A3_stream_started' not in kinds(events) and 'A3_counts' not in kinds(events)
    a6 = first(events, 'A6_nothing_changed')
    if cuda == '':
        ok = ok and a6 is not None and a6['holds'] is True
    record(case, 'FAIL ' + marker, ok, f'rc={rc} reason={reason!r} rows_read={"A3_stream_started" in kinds(events)} '
           f'stderr_tail={err.strip()[-200:]!r}')


def main():
    scratch = Path(sys.argv[1])
    scratch.mkdir()
    base = scratch / 'base'
    receipt, ex = build_base(base)
    print('STANDIN_RECEIPT', json.dumps(receipt, sort_keys=True), flush=True)
    wids = ex['wids']
    # r4: precondition of P0 (an unchanged tree). NTFS updates the folder-index copy of a folder's metadata lazily,
    # so a listing taken right after the build can differ from one taken seconds later. Poll the reader's own
    # snapshot of the watched folders every 5 s until two readings agree (cap 300 s); report the wait.
    spec = importlib.util.spec_from_file_location('s08_reader_settle', READER)
    settle = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(settle)
    root_b, work_b, attempt_b = paths(base)
    watched_b = [work_b, work_b / 'formal', attempt_b, attempt_b / 'ledger', attempt_b / 'compare',
                 (root_b / 'bundle' / BUNDLE_FILES[0]).parent, (root_b / 'bundle' / BUNDLE_FILES[1]).parent]
    previous, waited = settle.snapshot(watched_b), 0
    while True:
        time.sleep(5)
        waited += 5
        current = settle.snapshot(watched_b)
        diff = settle.compare_snapshots(previous, current)
        print('SETTLE', waited, 's same' if diff['same'] else 's changed ' + json.dumps(diff['changed'] + diff['added'] + diff['removed']), flush=True)
        if diff['same'] or waited >= 300:
            break
        previous = current

    # P0: must pass.
    rc, events, err = run_reader(reader_args(base))
    counts, a6, fin = first(events, 'A3_counts'), first(events, 'A6_nothing_changed'), first(events, 'finished')
    a4 = [e['value'] for e in events if e['kind'] == 'A4_above_line_action']
    a5 = [e['value'] for e in events if e['kind'] == 'A5_flipped_action']
    checks = {
        'rc 0': rc == 0,
        'receipt status investigate': receipt['status'] == 'investigate',
        'A1 before stream': kinds(events).index('A1_identities_verified_before_rows') < kinds(events).index('A3_stream_started'),
        'rows 162': counts['actions'] == ACTIONS,
        'crossings 4 in 2 windows': counts['coordinate_over_0_1_mm_actions'] == 4 and counts['crossing_windows'] == {wids[0]: 3, wids[2]: 1},
        'unique maximum at line 105': [r['differences_line'] for r in counts['maximum_rows']] == [ex['maximum_line']],
        'flips 2, overlap counts': counts['top1_flip_actions'] == 2 and counts['common_windows_even_if_different_action'] == 1 and counts['flip_and_coordinate_over_actions'] == 0,
        'A4 positions and lines': sorted((r['window_id'], r['position_formal_index'], r['position_certificate_index'], r['differences_line']) for r in a4)
        == sorted((w, p, p, line) for (w, p), line in ex['crossings'].items()),
        'A5 two flips, lines and Top-1': sorted((r['difference']['window_id'], r['difference']['action_index_zero_based'], r['difference']['differences_line'], r['recomputed']['formal_top1'], r['recomputed']['certificate_top1']) for r in a5)
        == sorted((w, p, line, fi, ci) for (w, p), (line, fi, ci) in ex['flips'].items()),
        'A5 first maximum both ledgers': all(r['stored_checks'][k]['stored_top1_is_first_maximum'] for r in a5 for k in ('formal', 'certificate')),
        'A5 recomputed equals DIFFERENCES': all(not r['metric_mismatches'] for r in a5),
        'A5 mode separation about 100 m': all(abs(r['mode_separation']['formal_selected_modes_mean_distance_mm'] - 1e5) < 1.0 for r in a5),
        'A5 tie flip certificate margin 0': any(r['recomputed']['certificate_margin'] == 0.0 for r in a5),
        'A6 holds': a6['holds'] is True and fin['exit_code'] == 0,
    }
    record('P0 pass', 'PASS', all(checks.values()), json.dumps(checks))
    print('P0_A6_EVENT', json.dumps(a6, sort_keys=True), flush=True)
    print('P0_FINISHED_EVENT', json.dumps(fin, sort_keys=True), flush=True)

    # A1a: one expected digest differs -> stop before any row.
    top = fresh(base, scratch, 'a1a')
    good = reader_args(top)
    bad = good[3][:-1] + ('0' if good[3][-1] != '0' else '1')
    expect_stop('A1a RECEIPT digest differs', top, reader_args(top, receipt=bad), 'A1 identity differs: RECEIPT', no_stream=True)

    # A1b: receipt formal field names another digest (receipt digest re-bound).
    top = fresh(base, scratch, 'a1b')
    _, _, attempt = paths(top)
    r = load(attempt / 'compare/RECEIPT.json')
    r['formal_sha256'] = 'f' * 64
    rewrite_json(attempt / 'compare/RECEIPT.json', r)
    expect_stop('A1b receipt field', top, reader_args(top), 'A1 receipt fields name other digests', no_stream=True)

    # A1c: bundle packing_gate.py differs by one byte.
    top = fresh(base, scratch, 'a1c')
    gate = paths(top)[0] / 'bundle' / BUNDLE_FILES[1]
    gate.write_bytes(gate.read_bytes() + b'#')
    expect_stop('A1c bundle packing_gate.py', top, reader_args(top), 'A1 identity differs: cl788_wayformer_ledger_stage_b/code/packing_gate.py', no_stream=True)

    # A2a: certificate HEADER cache_sha256 differs (HEADER -> INDEX -> COMPLETE, RECEIPT re-bound).
    top = fresh(base, scratch, 'a2a')
    _, _, attempt = paths(top)
    h = load(attempt / 'ledger/HEADER.json')
    h['cache_sha256'] = '9' * 64
    rewrite_json(attempt / 'ledger/HEADER.json', h)
    rebind(top, header_roles=('certificate',))
    expect_stop('A2a HEADER field', top, reader_args(top), 'A2 HEADER field differs: cache_sha256')

    # A2b: certificate COMPLETE windows differs.
    top = fresh(base, scratch, 'a2b')
    _, _, attempt = paths(top)
    c = load(attempt / 'ledger/COMPLETE.json')
    c['windows'] = WINDOWS + 1
    rewrite_json(attempt / 'ledger/COMPLETE.json', c)
    expect_stop('A2b COMPLETE windows', top, reader_args(top), 'A2 certificate COMPLETE scope differs')

    # A2c: one certificate INDEX window identity field differs (vehicle_day), INDEX re-bound.
    top = fresh(base, scratch, 'a2c')
    _, _, attempt = paths(top)
    idx = load(attempt / 'ledger/INDEX.json')
    idx['windows'][1]['vehicle_day'] = 'vd-other'
    rewrite_json(attempt / 'ledger/INDEX.json', idx)
    rebind(top, index_roles=('certificate',))
    expect_stop('A2c INDEX window list', top, reader_args(top), 'A2 INDEX window lists differ at window position 1')

    # A3: the stream maximum differs from the receipt maximum (DIFFERENCES re-bound).
    top = fresh(base, scratch, 'a3')
    rewrite_differences_line(top, ex['maximum_line'], lambda row: row.update(max_xy_mm=row['max_xy_mm'] * 1.25))
    rebind(top, differences=True)
    expect_stop('A3 stream maximum', top, reader_args(top), 'A3 stream totals differ from the receipt')

    # A4: one above-line row names another input digest (DIFFERENCES re-bound).
    top = fresh(base, scratch, 'a4')
    rewrite_differences_line(top, 11, lambda row: row.update(input_sha256='0' * 64))
    rebind(top, differences=True)
    expect_stop('A4 input digest', top, reader_args(top), 'A4 input digest differs at line 11')

    # A5a: one flip row recorded as unreachable -> integrity failure (exit 3).
    top = fresh(base, scratch, 'a5a')
    rewrite_differences_line(top, 31, lambda row: row.update(flip_reachable=False))
    rebind(top, differences=True)
    rc, events, err = run_reader(reader_args(top))
    s = first(events, 'A5_summary')
    ok = rc == 3 and s is not None and any(f['property'] == 'A5 reachability' and f['differences_line'] == 31 for f in s['integrity_failures'])
    record('A5a unreachable flip', 'FAIL exit 3 reachability', ok, f'rc={rc} integrity={s and s["integrity_failures"]}')

    # A5b: stored certificate Top-1 is not the first maximum (shard and INDEX/COMPLETE/RECEIPT re-bound).
    top = fresh(base, scratch, 'a5b')
    rewrite_shard(top, 'certificate', wids[0], lambda a: a['top1'].__setitem__(30, 0))
    rebind(top, index_roles=('certificate',))
    rc, events, err = run_reader(reader_args(top))
    s = first(events, 'A5_summary')
    ok = rc == 3 and s is not None and any(f['property'] == 'A5 first maximum' and f['role'] == 'certificate' for f in s['integrity_failures'])
    record('A5b stored Top-1 not first maximum', 'FAIL exit 3 first maximum', ok, f'rc={rc} integrity={s and s["integrity_failures"]}')

    # A5c: a flip shard differs from its INDEX digest -> stop before its row is read.
    top = fresh(base, scratch, 'a5c')
    _, work, _ = paths(top)
    shard = work / 'formal' / (wids[1] + '.npz')
    data = bytearray(shard.read_bytes())
    data[-1] ^= 1
    shard.unlink()
    shard.write_bytes(bytes(data))
    rc, events, err = run_reader(reader_args(top))
    flipped = [e['value']['difference']['window_id'] for e in events if e['kind'] == 'A5_flipped_action']
    stopped = first(events, 'stopped')
    ok = rc == 2 and stopped is not None and stopped['reason'].startswith('A5 before row identity differs: formal shard ' + wids[1]) and wids[1] not in flipped
    record('A5c shard digest', 'FAIL A5 before row', ok, f'rc={rc} reason={stopped and stopped["reason"][:120]!r} flips_read={flipped}')

    # A5d: one flip metric in DIFFERENCES differs by one ulp -> exit 4.
    top = fresh(base, scratch, 'a5d')
    rewrite_differences_line(top, 98, lambda row: row.update(e_mm=math.nextafter(row['e_mm'], math.inf)))
    rebind(top, differences=True)
    rc, events, err = run_reader(reader_args(top))
    s = first(events, 'A5_summary')
    ok = rc == 4 and s is not None and [(m['differences_line'], m['field']) for m in s['metric_mismatches']] == [(98, 'e_mm')]
    record('A5d recomputed metric', 'FAIL exit 4 e_mm', ok, f'rc={rc} mismatches={s and s["metric_mismatches"]}')

    # A6a: CUDA_VISIBLE_DEVICES not empty -> stop before anything is read.
    top = fresh(base, scratch, 'a6a')
    expect_stop('A6a CUDA_VISIBLE_DEVICES', top, reader_args(top), 'A6 CUDA_VISIBLE_DEVICES is not empty', cuda='0', no_stream=True)

    # A6b: snapshot comparison sees one added file and one changed file; unchanged folders compare same.
    spec = importlib.util.spec_from_file_location('s08_reader_under_test', READER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    top = fresh(base, scratch, 'a6b')
    root, work, attempt = paths(top)
    folders = [work, work / 'formal', attempt, attempt / 'ledger', attempt / 'compare']
    before = module.snapshot(folders)
    same = module.compare_snapshots(before, module.snapshot(folders))['same']
    (attempt / 'compare' / 'planted.txt').write_text('x')
    added = module.compare_snapshots(before, module.snapshot(folders))
    before2 = module.snapshot(folders)
    receipt_path = attempt / 'compare/RECEIPT.json'
    os.utime(receipt_path, ns=(receipt_path.stat().st_atime_ns, receipt_path.stat().st_mtime_ns + 1000))
    changed = module.compare_snapshots(before2, module.snapshot(folders))
    ok = same and not added['same'] and added['added'] == [str(attempt / 'compare' / 'planted.txt')] and changed['changed'] == [str(receipt_path)]
    record('A6b snapshot', 'PASS same / FAIL added / FAIL changed', ok, json.dumps(dict(same=same, added=added['added'], changed=changed['changed'])))

    # A6c: static write scan: reader clean; a copy with one write call is flagged.
    planted = scratch / 'reader_with_write.py'
    text = READER.read_text(encoding='ascii')
    planted.write_text(text.replace('    before = snapshot(watched)\n', '    before = snapshot(watched)\n    Path("x").write_text("y")\n', 1), encoding='ascii')
    clean = subprocess.run([sys.executable, '-I', '-B', str(SCANNER), str(READER)], capture_output=True, text=True)
    dirty = subprocess.run([sys.executable, '-I', '-B', str(SCANNER), str(planted)], capture_output=True, text=True)
    ok = clean.returncode == 0 and 'SCAN_RESULT CLEAN 0' in clean.stdout and dirty.returncode == 1 and 'call .write_text()' in dirty.stdout
    record('A6c static write scan', 'PASS reader / FAIL planted write', ok, f'clean_rc={clean.returncode} dirty_rc={dirty.returncode} dirty={dirty.stdout.strip().splitlines()[1:2]}')

    # A1d: builder takes values only from the closeout JSON with the dispatch digest.
    ok_run = subprocess.run([sys.executable, '-I', '-B', str(BUILDER), '--check-only'], capture_output=True, text=True)
    altered = scratch / 'closeout_altered.txt'
    raw = CLOSEOUT.read_bytes()
    altered.write_bytes(raw.replace(b'000eee38f3ac801e', b'000eee38f3ac801f', 1))
    bad_run = subprocess.run([sys.executable, '-I', '-B', str(BUILDER), '--check-only', '--closeout', str(altered)], capture_output=True, text=True)
    ok = (ok_run.returncode == 0 and 'BUILD_CHECK_ONLY' in ok_run.stdout and bad_run.returncode == 1
          and 'BUILD_REFUSED closeout JSON digest differs' in bad_run.stdout)
    record('A1d builder closeout', 'PASS real / FAIL altered copy', ok, f'real_rc={ok_run.returncode} altered_rc={bad_run.returncode} altered={bad_run.stdout.strip()[:120]!r}')
    print('BUILDER_CHECK_ONLY_OUTPUT', ok_run.stdout.strip(), flush=True)

    unexpected = [c for c, ok in RESULTS if not ok]
    print(f'STANDIN_TOTAL {len(RESULTS)} UNEXPECTED {len(unexpected)} {unexpected}', flush=True)
    print('STANDIN_RESULT', 'PASS' if not unexpected else 'FAIL', flush=True)
    return 0 if not unexpected else 1


if __name__ == '__main__':
    sys.exit(main())
