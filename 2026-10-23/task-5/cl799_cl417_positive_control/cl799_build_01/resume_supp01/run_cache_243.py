"""Route bound training groups into the unmodified CL131 train-cache CLI."""

from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tarfile

import h5py
import numpy as np


TRAIN = Path('/mnt/disk1/thsxw/unitraj_av2_v1')
SELECTION = Path('/mnt/disk1/thsxw/cl417_exposure/cl799_train_20261130_01')
WORK = Path('/home/thsxw/cl799_train_cache_20261130_01')
NATIVE = TRAIN / 'isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
WRITER = TRAIN / 'code/task_CL75_h5_serial_v4/base_dataset_provenance.py'
WRITER_SHA = '8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6'
CONFIG_SHA = 'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103'
CONFIG = TRAIN / 'code/task_D_batch6_recovery_v0_5/inputs/by_sha' / CONFIG_SHA / 'autobot_read_config.json'
TOOL_SHA = '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def emit(kind, value):
    print(kind, json.dumps(value, sort_keys=True, ensure_ascii=False), flush=True)


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as source:
        for block in iter(lambda: source.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def open_pinned(path, expected):
    require(path.resolve(strict=True) == path and path.is_file() and digest(path) == expected, f'source differs: {path}')
    return path


def write_json(path, data):
    with path.open('x', encoding='utf-8', newline='\n') as out:
        json.dump(data, out, sort_keys=True, ensure_ascii=False)
        out.write('\n')


def read_json(path):
    return json.loads(path.read_bytes())


def load_tools(package):
    sys.path.insert(0, str(package.resolve(strict=True)))
    from cl131 import cache_build, common, ledger

    paths = (Path(cache_build.__file__), Path(common.__file__), Path(ledger.__file__))
    require(all(path.resolve().parent == package / 'cl131' for path in paths), 'CL131 tool imports differ')
    actual = common.tools_sha256()
    emit('CL131_BUNDLE', dict(observed=actual, expected=TOOL_SHA))
    require(actual == TOOL_SHA, 'CL131 tools package differs')
    return cache_build, common, ledger


def route_h5(path, sources):
    with h5py.File(path, 'x') as router:
        for key, source in sources.items():
            require(re.fullmatch(r'[A-Za-z0-9_.-]+', key) and source.resolve(strict=True) == source,
                    'unsupported or aliased training route')
            router[key] = h5py.ExternalLink(str(source), '/' + key)


def route_inputs(selection_rows, authority, root):
    """Keep the original sample key and slot identities on all three input files."""
    wanted = defaultdict(dict)
    for row in selection_rows:
        wanted[row['root_id']][row['record_key']] = row
    require(sum(map(len, wanted.values())) == len(selection_rows), 'duplicate selected H5 key per root')
    require(set(wanted) == set(authority), 'selected roots differ from the native authority inventory')
    require(len({r['scenario_id'] for r in selection_rows}) == len(selection_rows), 'non-unique selected scenarios')
    routes = {}
    provenance = {}
    for root_id, selected in wanted.items():
        src = authority[root_id]
        p = Path(src['provenance'])
        h5 = Path(src['h5_path'])
        require(p == TRAIN / 'data/h5' / root_id / 'provenance.jsonl' and
                h5 == TRAIN / 'data/h5_trainorder' / root_id / '0.h5' and h5.resolve(strict=True) == h5 and
                h5.stat().st_size == src['h5_bytes'], f'{root_id}: training path or file size differs')
        require(p.resolve(strict=True) == p and p.is_file(), f'{root_id}: noncanonical provenance')
        observed = hashlib.sha256()
        matched = set()
        with p.open('rb') as stream:
            for line in stream:
                observed.update(line)
                row = json.loads(line)
                group = row['group_name']
                if group not in selected:
                    continue
                win = selected[group]
                require(group not in routes and group not in matched and re.fullmatch(src['sample_key_pattern'], group),
                        f'{root_id}: selected group is duplicate or outside the recorded key format')
                require(str(row['scenario_id']) == win['scenario_id'] and str(row['center_objects_id']) == win['sdc_id'] and
                        win['artifact_sha256'] == src['expected_h5_sha256'] and win['h5_name'] == h5.name and
                        str(row['slot_object_ids'][0]) == win['sdc_id'], f'{root_id}: native selector identity differs')
                matched.add(group)
                routes[group] = h5
                provenance[group] = row
        result = observed.hexdigest()
        expected = src['provenance_sha256']
        emit('PROVENANCE', dict(root_id=root_id, observed_sha256=result, expected_sha256=expected,
                                observed_windows=len(matched), expected_windows=len(selected)))
        require(matched == set(selected) and result == expected, f'{root_id}: provenance digest or coverage differs')

    scenes = [dict(scenario_id=row['scenario_id'], recording_id=row['recording_id'],
                   actual_anchor_timestamp_us=row['actual_anchor_timestamp_us'], path=row['scene_path'],
                   sha256=row['scene_sha256']) for row in selection_rows]
    for scene in scenes:
        p = Path(scene['path'])
        require(p.resolve(strict=True) == p and p.relative_to(TRAIN).parts[0] in ('data', 'runtime') and
                p.parent.name == 'scenarios' and 'train-' in str(p), 'scene path outside the enrolled training scope')
    write_json(root / 'SCENES.json', {'scenes': scenes})
    with (root / 'PROVENANCE.jsonl').open('x', encoding='utf-8', newline='\n') as out:
        for row in selection_rows:
            out.write(json.dumps(provenance[row['record_key']], ensure_ascii=False, sort_keys=True) + '\n')
    route_h5(root / 'training_route.h5', routes)
    emit('ROUTE_COMPLETE', dict(groups=len(routes), mode='external links in new file', h5_arrays_read=0))


def run_original_cache(root, windows):
    entry = ("import runpy, sys\n"
             "package = sys.argv.pop(1)\n"
             "sys.path.insert(0, package)\n"
             "runpy.run_module('cl131.cache_build', run_name='__main__', alter_sys=True)\n")
    cmd = [sys.executable, '-I', '-B', '-u', '-c', entry, str(root / 'tool_package'),
           '--out', str(root / 'cache'), '--split', 'train', '--window-list', str(windows),
           '--scene-manifest', str(root / 'SCENES.json'), '--provenance', str(root / 'PROVENANCE.jsonl'),
           '--h5', str(root / 'training_route.h5'), '--h5-sha256', digest(root / 'training_route.h5'),
           '--read-config', str(CONFIG), '--unitraj-root', str(NATIVE), '--provenance-base-dataset', str(WRITER),
           '--provenance-base-dataset-sha256', WRITER_SHA]
    emit('ORIGINAL_CACHE_ARGV', cmd)
    with (root / 'cl131_cache.stdout.txt').open('x', encoding='utf-8', newline='\n') as out, \
            (root / 'cl131_cache.stderr.txt').open('xb') as err:
        with subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=err, text=True, encoding='utf-8') as child:
            complete = 0
            for line in child.stdout:
                out.write(line)
                if re.search(r' (?:t1_fail|no_h5_record) N=\d+ L=\d+\s*$', line):
                    out.flush()
                    child.terminate()
                    child.wait()
                    raise ValueError('CL131 reported a failed T1 or missing eligible H5 record: ' + line.rstrip())
                if re.search(r' cached N=\d+ L=\d+\s*$', line):
                    complete += 1
                    if complete == 1 or complete % 200 == 0:
                        emit('CACHE_PROGRESS', dict(windows=complete, last=line.rstrip()))
                if line.startswith('h5_fields_opened'):
                    print(line.rstrip(), flush=True)
            require(child.wait() == 0, 'CL131 cache CLI exited nonzero')


def verify_and_pack(root, windows, sources, cb, common, ledger):
    cache = root / 'cache'
    head = read_json(cache / 'HEADER.json')
    require(head['split'] == 'train' and head['tools_sha256'] == TOOL_SHA and
            head['window_list_sha256'] == digest(windows) and head['read_config_sha256'] == CONFIG_SHA and
            head['native_base_dataset_sha256'] == WRITER_SHA, 'training cache header differs')
    index = [json.loads(line) for line in (cache / 'WINDOWS.jsonl').read_bytes().splitlines()]
    expected = [row['window_id'] for row in sources]
    require([r['window_id'] for r in index] == expected, 'cache coverage or order differs from P1')
    counts = Counter()
    assets = [cache / 'HEADER.json', cache / 'WINDOWS.jsonl']
    for row, binding in zip(index, sources):
        require(row['status'] == 'cached' and row['meta_file'] == 'w/' + common.shard_key(row['window_id']) + '.json'
                and row['npz_file'] == 'w/' + common.shard_key(row['window_id']) + '.npz', 'cache shard binding')
        meta, arrays = cb.load_window(str(cache), row)
        require(meta['h5_group'] == binding['record_key'] and meta['scene_sha256'] == binding['scene_sha256'] and
                meta['status'] == 'cached' and set(meta['t1']) == set(common.T1_FIELDS) and all(meta['t1'].values()) and
                len(meta['cand_ids']) == meta['L_w'] == max(meta['N_w'] - 14, 0) and arrays is not None,
                f'cached T1 or source identity differs: {row["window_id"]}')
        counts[binding['block']] += len(ledger.actions_for(meta))
        assets.extend((cache / row['meta_file'], cache / row['npz_file']))
    archive = root / 'CACHE_TRAIN.tar.gz'
    require(not archive.exists() and not archive.is_symlink(), 'cache archive path already occupied')
    with tarfile.open(archive, 'x:gz', compresslevel=3) as out:
        for path in assets:
            require(path.resolve(strict=True) == path and path.is_file(), 'noncanonical cache archive member')
            out.add(path, arcname=path.relative_to(root).as_posix(), recursive=False)
    data = dict(status='P3_PASS', windows=len(index), t1_pass=len(index), actions_per_arm=dict(counts),
                cache_header_sha256=common.sha256_json(head), raw_header_sha256=digest(cache / 'HEADER.json'),
                index_sha256=digest(cache / 'WINDOWS.jsonl'), archive_sha256=digest(archive), archive_bytes=archive.stat().st_size,
                archive_members=len(assets), window_list_sha256=digest(windows))
    write_json(root / 'cache.pass.json', data)
    emit('P3_PASS', data)


def main(root):
    require(root == WORK and root.resolve(strict=True) == root, 'CL799 cache work root differs')
    cb, common, ledger = load_tools(root / 'tool_package')
    plan = read_json(root / 'cache_inputs.json')
    receipt = read_json(open_pinned(SELECTION / 'selection.pass.json', plan['selection_sha256']))
    membership = read_json(open_pinned(root / 'membership.pass.json', plan['membership_sha256']))
    require(receipt['status'] == 'P1_PASS' and membership['status'] == 'P2_PASS' and
            membership['selection_sha256'] == plan['selection_sha256'] and
            membership['counts'] == {key: row['eligible_windows'] for key, row in receipt['coverage'].items()},
            'missing positive selection or membership evidence')
    sample_path = open_pinned(SELECTION / 'WINDOWS.jsonl', receipt['sha256']['WINDOWS.jsonl'])
    require(membership['windows_sha256'] == receipt['sha256']['WINDOWS.jsonl'], 'membership and cache window sources differ')
    windows = open_pinned(SELECTION / 'windows.csv', receipt['sha256']['windows.csv'])
    open_pinned(WRITER, WRITER_SHA)
    open_pinned(CONFIG, CONFIG_SHA)
    for name, sha in plan['native_source_sha256'].items():
        open_pinned(NATIVE / name, sha)
    sources = [json.loads(line) for line in sample_path.read_bytes().splitlines()]
    route_inputs(sources, plan['authority'], root)
    run_original_cache(root, windows)
    verify_and_pack(root, windows, sources, cb, common, ledger)


def selftest(package, root):
    cb, common, _ = load_tools(package)
    root.mkdir()
    source = root / 'synthetic_source.h5'
    with h5py.File(source, 'x') as h5:
        h5.create_group('synthetic_window')['obj_trajs'] = np.array([1.0, 2.0], dtype=np.float32)
    router = root / 'synthetic_router.h5'
    route_h5(router, {'synthetic_window': source})
    reader = cb.H5InputSource(str(router))
    try:
        retrieved = reader.read('synthetic_window', ('obj_trajs',))['obj_trajs']
        require(np.array_equal(retrieved, np.array([1.0, 2.0], dtype=np.float32)), 'synthetic H5 route differs')
        try:
            reader.read('synthetic_window', ('center_gt_trajs',))
        except common.BlindRefused:
            require(reader.opened == [('synthetic_window', 'obj_trajs')], 'nonwhitelisted H5 read occurred')
            emit('P7_NEGATIVE', dict(observed='BlindRefused before dataset access', expected='BlindRefused before dataset access'))
        else:
            raise ValueError('P7 accepted a disallowed field')
    finally:
        reader.close()
    s0 = {field: retrieved.copy() for field in common.T1_FIELDS}
    require(all(cb.t1_compare(s0, s0).values()), 'synthetic T1 positive case differed')
    altered = dict(s0, obj_trajs=retrieved.copy())
    altered['obj_trajs'][0] = np.nextafter(altered['obj_trajs'][0], np.float32(2.0))
    cases = cb.t1_compare(s0, altered)
    failed = [key for key, equal in cases.items() if not equal]
    emit('P3_NEGATIVE', dict(observed=failed, expected=['obj_trajs']))
    require(failed == ['obj_trajs'], 'bitwise T1 missed single-value perturbation')
    print('CL799_CACHE_SELFTEST_PASS', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == '--selftest':
        selftest(*(Path(value).resolve() for value in sys.argv[2:]))
    else:
        main(Path(sys.argv[1]))
