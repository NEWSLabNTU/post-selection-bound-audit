"""Validate the transferred train cache and drive the unchanged CL131 ledgers."""

from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile

import numpy as np


BASE = Path('/home/thsxw/cl417_exposure')
ROOT = BASE / 'cl799_train_20261130_01'
FORMAL = Path('/home/thsxw/cl131/formal_s20261007')
NATIVE = Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
BOUND = FORMAL / 'code/bound_seed2.json'
BOUND_SHA = 'f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6'
BUNDLE = '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'
GPU_UUID = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
ARMS = {
    'X': ('mx_r3', 'cl417-mx-s20261007-v3', 'a93dde243a8a4fddbdc3ff9f5bb9387b',
          'f152b9e28de74018e1db3a1776eba1aa372a335eeaef5ef9d16b4cfe624ce24d', 413700),
    'Y': ('my_r3', 'cl417-my-s20261007-v3', '7c6db4d36cb24edea677b09ab14d1b18',
          'c1a4580d1781a5002ea88ce34504c4a08a479b4c0ba6aecf78e0c61790bfd1e3', 411100),
}
MEMBER = re.compile(r'cache/(?:HEADER\.json|WINDOWS\.jsonl|w/[0-9a-f]{24}\.(?:json|npz))')


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def emit(name, value):
    print(name, json.dumps(value, sort_keys=True, ensure_ascii=False), flush=True)


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as source:
        for block in iter(lambda: source.read(4 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def read_rows(path):
    return [json.loads(line) for line in path.read_bytes().splitlines()]


def save(path, obj):
    with path.open('x', encoding='utf-8') as out:
        json.dump(obj, out, sort_keys=True)
        out.write('\n')


def tools():
    code = FORMAL / 'code'
    sys.path.insert(0, str(code))
    from cl131 import cache_build, common, ledger

    require(Path(ledger.__file__).resolve() == code / 'cl131/ledger.py' and common.tools_sha256() == BUNDLE,
            '241 frozen CL131 package differs')
    return cache_build, common, ledger


def unpack(cache_receipt, archive):
    require(archive.resolve(strict=True) == archive and archive.stat().st_size == cache_receipt['archive_bytes'] and
            sha(archive) == cache_receipt['archive_sha256'], 'cache transfer digest or size differs')
    (ROOT / 'cache').mkdir()
    (ROOT / 'cache/w').mkdir()
    paths = set()
    with tarfile.open(archive, mode='r|gz') as tar:
        for item in tar:
            require(item.isfile() and MEMBER.fullmatch(item.name) and item.name not in paths, 'unexpected cache archive member')
            path = ROOT / item.name
            paths.add(item.name)
            with tar.extractfile(item) as source, path.open('xb') as output:
                shutil.copyfileobj(source, output, 1024 * 1024)
            require(path.stat().st_size == item.size, 'cache archive member is short')
    require(len(paths) == cache_receipt['archive_members'], 'cache archive member count differs')
    return paths


def cache_validation(receipt, cb, common, clledger):
    root = ROOT / 'cache'
    head = root / 'HEADER.json'
    index = root / 'WINDOWS.jsonl'
    require(sha(head) == receipt['raw_header_sha256'] and sha(index) == receipt['index_sha256'],
            '241 raw cache head or index differs')
    header = load(head)
    require(header['split'] == 'train' and header['tools_sha256'] == BUNDLE and
            header['window_list_sha256'] == sha(ROOT / 'windows.csv') and
            common.sha256_json(header) == receipt['cache_header_sha256'], '241 shared cache identity differs')
    rows = read_rows(index)
    selection = load(ROOT / 'selection.pass.json')
    membership = load(ROOT / 'membership.pass.json')
    require(selection['status'] == 'P1_PASS' and membership['status'] == 'P2_PASS' and
            membership['selection_sha256'] == sha(ROOT / 'selection.pass.json') and
            membership['windows_sha256'] == selection['sha256']['WINDOWS.jsonl'] == sha(ROOT / 'WINDOWS.jsonl'),
            '241 positive selection and membership receipt not bound to these windows')
    selected = read_rows(ROOT / 'WINDOWS.jsonl')
    order = [row['window_id'] for row in selected]
    require(len(rows) == len(selected) == receipt['windows'] == receipt['t1_pass'] and
            [row['window_id'] for row in rows] == order, '241 cache window coverage or order differs')
    counts = Counter()
    metas = {}
    for row, window in zip(rows, selected):
        key = common.shard_key(row['window_id'])
        require(row['status'] == 'cached' and row['meta_file'] == f'w/{key}.json' and row['npz_file'] == f'w/{key}.npz',
                'cache shard filename binding')
        meta, arrays = cb.load_window(str(root), row)
        require(meta['h5_group'] == window['record_key'] and meta['scene_sha256'] == window['scene_sha256'] and
                set(meta['t1']) == set(common.T1_FIELDS) and all(meta['t1'].values()) and arrays is not None,
                f'cache T1 and provenance differ: {row["window_id"]}')
        metas[meta['window_id']] = meta
        counts[window['block']] += len(clledger.actions_for(meta))
    require(dict(counts) == receipt['actions_per_arm'], '241 cache action count differs')
    emit('241_CACHE_PASS', dict(windows=len(rows), counts=counts, header=receipt['cache_header_sha256']))
    return selected, {r['window_id']: r for r in rows}, metas


def choose_checks(rows):
    # Same 100-window extent as A3, with a fixed per-block hash order and no predicted values.
    blocks = {block: [r['window_id'] for r in rows if r['block'] == block] for block in ARMS}
    require(all(len(ids) >= 50 for ids in blocks.values()), 'A3-style window subset incomplete')
    return [wid for ids in blocks.values() for wid in sorted(ids, key=lambda item: hashlib.sha256(
            ('CL799-A3-training-v1:' + item).encode()).digest())[:50]]


def verify_checkpoint(arm):
    prefix, identity, run_id, digest, steps = ARMS[arm]
    runtime = BASE / prefix / 'runtime' / identity
    checkpoint = runtime / 'checkpoints' / f'epoch=100-b{run_id[:16]}.ckpt'
    last = read_rows(runtime / 'RUN_LINEAGE.jsonl')[-1]
    expected = ('checkpoint_complete', run_id, 100, steps, str(checkpoint), digest, True)
    observed = (last['kind'], last['run_id'], last['epoch'], last['global_step'], last['checkpoint_path'],
                last['checkpoint_sha256'], last['publication']['sha_readback'])
    require(observed == expected and checkpoint.resolve(strict=True) == checkpoint and
            checkpoint.stat().st_size == last['publication']['logical_bytes'] and sha(checkpoint) == digest,
            f'{arm}: final checkpoint identity differs')
    emit('CHECKPOINT', dict(arm=arm, run_id=run_id, sha256=digest, epoch=100, global_step=steps))
    return checkpoint


def model_identity(model, digest):
    actual = (model['checkpoint_sha256'], model['device'], model['epoch_completed'],
              model['matmul_precision'], model['deterministic'])
    require(actual == (digest, 'cuda:0', 100, 'highest', True), 'checkpoint or evaluation profile differs')


def check_numerical(row, limit, probability=False):
    x = row['max_xy_m']
    return (math.isfinite(x) and 0 <= x <= limit and row['top1_same'] is True and
            (not probability or math.isfinite(row['max_prob']) and 0 <= row['max_prob'] <= 1e-6))


def verify_checks(report, check_windows, digest):
    model_identity(report['model'], digest)
    require(report['windows'] == check_windows, 'numerical check window order differs')
    for name in ('T5', 'permutation', 'batch_flip'):
        require(set(report[name]) == set(check_windows), f'{name}: incomplete window coverage')
    repeat = list(report['T5'].values())
    require(all(check_numerical(row, 1e-5, probability=True) for row in repeat), 'repeat-forward tolerance')
    perms = [row['results'] for row in report['permutation'].values() if row['applicable']]
    require(perms and all(len(rows) == 4 and all(check_numerical(row, 1e-3) for row in rows) for rows in perms),
            'permutation coverage or tolerance')
    flips = [row[name] for row in report['batch_flip'].values() for name in ('first', 'last', 'middle_reversed')]
    require(all(check_numerical(row, 1e-3) for row in flips), 'batch flip tolerance')
    return dict(windows=len(check_windows), repeat_xy_m=max(row['max_xy_m'] for row in repeat),
                repeat_probability=max(row['max_prob'] for row in repeat), permutation_windows=len(perms),
                perm_xy_m=max(row['max_xy_m'] for rows in perms for row in rows),
                batch_flip_xy_m=max(row['max_xy_m'] for row in flips), top1_match=True)


def ledger_validation(out, arm, shared_receipt, selected, cache_index, metas, common, clledger):
    header = load(out / 'HEADER.json')
    model_identity(header['model'], ARMS[arm][3])
    require((header['cache_header_sha256'], header['tools_sha256'], header['split'], header['batch_size'], header['store'])
            == (shared_receipt['cache_header_sha256'], BUNDLE, 'train', 128, 'full'), 'production ledger header differs')
    index = read_rows(out / 'LEDGER.jsonl')
    require([r['window_id'] for r in index] == [r['window_id'] for r in selected], 'ledger window order differs')
    counts = Counter()
    for row, window in zip(index, selected):
        wid = row['window_id']
        require(row['file'] == f'w/{common.shard_key(wid)}.npz' and
                row['cache_npz_sha256'] == cache_index[wid]['npz_sha256'], 'ledger shard binding differs')
        arrays, side = clledger.load_shard(str(out), row)
        meta = metas[wid]
        actions = clledger.actions_for(meta)
        actual = np.column_stack([arrays['a_type'], arrays['o_slot'], arrays['i_index']])
        require(side['window_id'] == wid and side['slot_ids'] == meta['slot_ids'] and side['cand_ids'] == meta['cand_ids']
                and np.array_equal(actual, np.asarray(actions)) and row['n_actions'] == side['n_actions'] == len(actions)
                and side['checks']['T1_s0_path'] and side['checks']['T4_actions'] == len(actions)
                and arrays['traj'].shape == (len(actions), common.MODES, common.FUT, 5),
                f'ledger action shape, identity or order differs: {wid}')
        counts[window['block']] += len(actions)
    require(dict(counts) == shared_receipt['actions_per_arm'], 'full ledger action coverage differs')
    return dict(arm=arm, actions=dict(counts), windows=len(index), header_sha256=sha(out / 'HEADER.json'),
                index_sha256=sha(out / 'LEDGER.jsonl'), cache_header_sha256=header['cache_header_sha256'])


def run_stage(arm, stage, checkpoint, window_file, dest):
    command = ['nvidia-smi', '--query-gpu=index,pci.bus_id,uuid,memory.free', '--format=csv,noheader,nounits', '-i', GPU_UUID]
    identity = [part.strip() for part in subprocess.check_output(command, text=True).strip().split(',')]
    require(identity[:3] == ['1', '00000000:04:00.0', GPU_UUID] and int(identity[3]) >= 8192, 'GPU1 identity or free memory')
    package = str(FORMAL / 'code')
    module = 'cl131.ledger' if stage == 'ledger' else 'cl131.invariants'
    boot = f"import runpy,sys\nsys.path.insert(0,sys.argv.pop(1))\nrunpy.run_module({module!r},run_name='__main__',alter_sys=True)\n"
    output = dest / ('ledger' if stage == 'ledger' else 'invariants.json')
    require(not output.exists() and not output.is_symlink(), f'{arm} {stage}: output already occupied')
    argv = [sys.executable, '-I', '-B', '-u', '-c', boot, package, '--cache', str(ROOT / 'cache'), '--out', str(output),
            '--unitraj-root', str(NATIVE), '--bound-json', str(BOUND), '--checkpoint', str(checkpoint), '--checkpoint-sha256',
            ARMS[arm][3], '--device', 'cuda:0', '--matmul-precision', 'highest', '--windows', str(window_file)]
    if stage == 'ledger':
        argv += ['--batch-size', '128', '--store', 'full']
    emit('STAGE_START', dict(arm=arm, stage=stage, gpu=identity, command=argv))
    with (dest / (stage + '.stdout.txt')).open('xb') as out, (dest / (stage + '.stderr.txt')).open('xb') as err:
        process = subprocess.run(argv, stdout=out, stderr=err, check=False)
    emit('STAGE_EXIT', dict(arm=arm, stage=stage, rc=process.returncode))
    require(process.returncode == 0, f'{arm} {stage}: original CL131 stage failed')
    return output


def main(receipt_sha):
    require(ROOT.resolve(strict=True) == ROOT and sha(ROOT / 'cache.pass.json') == receipt_sha, 'cache receipt differs')
    cache_receipt = load(ROOT / 'cache.pass.json')
    require(cache_receipt['status'] == 'P3_PASS', 'cache evidence missing')
    require(BOUND.resolve(strict=True) == BOUND and sha(BOUND) == BOUND_SHA, 'model native-source binding differs')
    for relative, digest in load(BOUND).items():
        file = NATIVE / relative
        require(file.resolve(strict=True) == file and NATIVE in file.parents and sha(file) == digest, 'native source digest differs')
    cb, common, clledger = tools()
    unpack(cache_receipt, ROOT / 'incoming.CACHE_TRAIN.tar.gz')
    rows, index, metas = cache_validation(cache_receipt, cb, common, clledger)
    expected_actions, bytes_per_arm = clledger.estimate_bytes(metas.values(), 'full')
    require(expected_actions == sum(cache_receipt['actions_per_arm'].values()), 'frozen estimate differs from cache receipt')
    space = clledger.check_volume(str(ROOT), bytes_per_arm)
    require(space['ok'] and bytes_per_arm <= (space['free_bytes'] - bytes_per_arm) // 10,
            'two ledgers cannot satisfy frozen volume guard')
    emit('VOLUME_PASS', dict(check=space, needed_per_arm=bytes_per_arm, arms=2))
    test_windows = choose_checks(rows)
    full_list = ROOT / 'ledger_windows.txt'
    ncheck_list = ROOT / 'train_a3_windows.txt'
    for path, ids in ((full_list, [r['window_id'] for r in rows]), (ncheck_list, test_windows)):
        with path.open('x', encoding='utf-8') as out:
            out.writelines(w + '\n' for w in ids)
    ckpt = {arm: verify_checkpoint(arm) for arm in ARMS}
    dirs = {arm: ROOT / f'M_{arm}' for arm in ARMS}
    for dest in dirs.values():
        dest.mkdir()
    ledgers = {}
    numerical = {}
    for arm in ARMS:
        out = run_stage(arm, 'ledger', ckpt[arm], full_list, dirs[arm])
        ledgers[arm] = ledger_validation(out, arm, cache_receipt, rows, index, metas, common, clledger)
        save(dirs[arm] / 'ledger.pass.json', ledgers[arm])
        emit('LEDGER_PASS', ledgers[arm])
    for arm in ARMS:
        out = run_stage(arm, 'checks', ckpt[arm], ncheck_list, dirs[arm])
        numerical[arm] = verify_checks(load(out), test_windows, ARMS[arm][3])
        save(dirs[arm] / 'checks.pass.json', numerical[arm])
        emit('NUMERICAL_PASS', dict(arm=arm, **numerical[arm]))
    result = dict(status='P4_P5_PASS', cache_header_sha256=cache_receipt['cache_header_sha256'],
                  ledgers=ledgers, numerical=numerical, a3_window_list_sha256=sha(ncheck_list))
    save(ROOT / 'ledgers.pass.json', result)
    emit('P4_P5_PASS', result)


def selftest():
    model = dict(checkpoint_sha256=ARMS['X'][3], device='cuda:0', epoch_completed=100,
                 matmul_precision='highest', deterministic=True)
    model_identity(model, ARMS['X'][3])
    try:
        model_identity(dict(model, checkpoint_sha256=ARMS['Y'][3]), ARMS['X'][3])
    except ValueError as error:
        require(str(error) == 'checkpoint or evaluation profile differs', 'wrong checkpoint negative refusal')
        emit('P5_NEGATIVE', dict(observed=str(error), expected='checkpoint or evaluation profile differs'))
    else:
        raise ValueError('P5 accepted the other checkpoint')
    okay = dict(max_xy_m=0.0, max_prob=0.0, top1_same=True)
    require(check_numerical(okay, 1e-5, probability=True) and
            not check_numerical(dict(okay, max_prob=2e-6), 1e-5, probability=True), 'numerical boundary selftest')
    print('LEDGER_PAIR_SELFTEST_PASS', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == '--selftest':
        selftest()
    else:
        main(sys.argv[1])
