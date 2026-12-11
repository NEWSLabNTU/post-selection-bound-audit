"""After all 100 shards complete, join extra MTR training keys to CL211 skip evidence."""

import csv
import hashlib
import json
import os
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

import h5py


ROOT = Path('/home/thsxw/cl722_supp06_20261129')
LAB = Path('/mnt/evo/thsxw/womd_train')
LOG = LAB / 'cl211_logs'
OLD = Path('/home/thsxw/cl417_evo_relocated/womd_train/cache_v2')
BINDING_SHA = '9c12bbdbb28e006afd42755215b92f2ec3dc4f346a4a6ad904674fef1f24a90f'
LEGACY_SHA = '9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c'
MARKER = 'SUPP06_BUILD_COMPLETE '


def sha(data):
    return hashlib.sha256(data).hexdigest()


def bound(path, digest):
    raw = path.read_bytes()
    if sha(raw) != digest:
        raise ValueError(f'Unexpected source digest for {path.name}')
    return raw


def id_field(ds):
    item = ds[()].item() if ds.shape == (1,) else ds[()]
    if isinstance(item, bytes):
        item = item.decode('utf-8', errors='strict')
    return str(item)


def training_identities(path, expected):
    full = path.resolve(strict=True)
    if full != path or not path.is_file():
        raise ValueError('Training HDF5 file has an unexpected filesystem identity')
    index = {}
    with h5py.File(path, 'r') as h5:
        if set(h5) != expected:
            raise ValueError('Training HDF5 keys differ from the bound manifest')
        for label in h5:
            group = h5[label]
            identity = id_field(group['scenario_id']), id_field(group['center_objects_id'])
            if identity in index:
                raise ValueError('Duplicate physical training target prevents unique key attribution')
            index[identity] = label
    return index


def cl211_exclusions(shard, reference):
    folder = LOG / 'shards' / shard
    doc = json.loads((folder / 'pilot_result.json').read_bytes())
    if doc['status'] != 'PASS' or doc['samples'] != reference or len(doc['exception_details']) != doc['preprocess_skipped']:
        raise ValueError('CL211 shard result differs from its identity manifest')
    target_messages = Counter(item['message'] for item in doc['exception_details'])
    if not target_messages:
        return {}, 'complete'
    raw_identity = LAB / 'converted_v2' / shard / 'raw_identity.jsonl'
    mapping = {}
    for line in raw_identity.read_bytes().splitlines():
        row = json.loads(line)
        path = Path(row['converted_file'])
        if path.name in mapping:
            raise ValueError('Ambiguous converted-scene basename in CL211 training metadata')
        mapping[path.name] = row['scenario_id']
    candidates = []
    for name in ('console.log', 'console_resume.log'):
        log = folder / name
        if not log.is_file():
            continue
        records = []
        for line in log.read_text(encoding='utf-8', errors='replace').splitlines():
            m = re.fullmatch(r'Warning: (.+) in (sd_[^ ]+\.pkl)', line.strip())
            if m is not None and m[1] in target_messages and m[2] in mapping:
                records.append((mapping[m[2]], m[1]))
        if Counter(msg for _, msg in records) == target_messages and len({scene for scene, _ in records}) == len(records):
            candidates.append(dict(records))
    if not candidates or any(rows != candidates[0] for rows in candidates[1:]):
        return {}, 'unresolved'
    return candidates[0], 'complete'


def main():
    if Path.cwd() != ROOT or os.getuid() != 1000090 or os.environ.get('CUDA_VISIBLE_DEVICES') != '' or os.nice(0) != 19:
        raise ValueError('Wrong training-disclosure execution scope')
    if subprocess.check_output(['ionice', '-p', str(os.getpid())], text=True).strip() != 'idle':
        raise ValueError('Training-disclosure audit requires idle-class I/O')
    registered = json.loads(bound(ROOT / 'build_bindings.json', BINDING_SHA))['work']
    terminal = [json.loads(line[len(MARKER):]) for line in (ROOT / 'build.log').read_text().splitlines() if line.startswith(MARKER)]
    if len(terminal) != 1 or terminal[0]['mode'] != 'womd' or len(registered) != 100:
        raise ValueError('Training build must finish before per-key attribution')
    old_keys = defaultdict(set)
    for line in bound(LOG / 'full_sample_identity_manifest.jsonl', LEGACY_SHA).splitlines():
        row = json.loads(line)
        old_keys[row['root_id']].add(row['record_key'])
    heading = ('shard', 'mtr_record_key', 'cl211_scene_skip', 'cl211_skip_message')
    results, totals, index = [], Counter(), []
    for spec in registered:
        label = spec['shard']
        old_dir = OLD / ('training-' + label)
        now = ROOT / 'products' / label
        cert = json.loads((now / 'complete.json').read_bytes())
        assert cert['scope_sha256'] == BINDING_SHA and cert['label'] == label
        reference = old_keys['training-' + label]
        assert len(reference) == spec['identity_rows']
        new_keys = {json.loads(line)['record_key'] for line in (now / 'lzf/record_digests.jsonl').read_bytes().splitlines()}
        assert len(new_keys) == cert['build']['mtr_count'] == cert['pack']['records']
        old = training_identities(old_dir / '0.h5', reference)
        new = training_identities(now / 'lzf/0.h5', new_keys)
        updated = new.keys() - old.keys()
        missing = old.keys() - new.keys()
        skipped, scope = cl211_exclusions(label, len(old))
        for identity in sorted(updated, key=new.get):
            scene = identity[0]
            result = 'yes' if scene in skipped else 'no' if scope == 'complete' else 'unresolved'
            results.append((label, new[identity], result, skipped.get(scene, '')))
            totals[result] += 1
        row = {'shard': label, 'mtr_records': len(new), 'cl211_records': len(old), 'extra_mtr_keys': len(updated),
               'cl211_only_keys': len(missing), 'cl211_skip_source_state': scope, 'cl211_skip_scenes_identified': len(skipped)}
        index.append(row)
        print('SUPP06_EXTRA_KEYS_PROGRESS', json.dumps(row, sort_keys=True), flush=True)
    assert sum(r['mtr_records'] for r in index) == terminal[0]['records'] and sum(r['cl211_records'] for r in index) == 486484
    out = ROOT / 'training_identity_disclosure'
    out.mkdir(mode=0o700)
    target = out / 'womd_extra_mtr_training_keys.tsv'
    with target.open('x', encoding='utf-8', newline='') as stream:
        w = csv.writer(stream, delimiter='\t')
        w.writerow(heading)
        w.writerows(results)
    summary = {'shards': index, 'classification_counts': totals, 'records': len(results), 'table_sha256': sha(target.read_bytes()),
               'join': ['scenario_id', 'center_objects_id'], 'output_scope': str(out)}
    with (out / 'summary.json').open('x', encoding='utf-8') as stream:
        json.dump(summary, stream, indent=2, sort_keys=True)
        stream.write('\n')
    print('SUPP06_EXTRA_KEYS_COMPLETE', json.dumps({k: v for k, v in summary.items() if k != 'shards'}, sort_keys=True))


if __name__ == '__main__':
    main()
