"""Measure only the training center masks using the already published WOMD source copy."""
import base64
import collections
import hashlib
import json
import os
import re
import struct
import sys
import tempfile
import time
from pathlib import Path

from google.protobuf import descriptor_pb2, descriptor_pool, message_factory

LANDING = Path('/home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202')
RAW = LANDING / 'training'
MEMBERSHIP = LANDING / 'membership_v1' / 'membership.jsonl'
OUTPUT = Path('/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202')
MANIFEST_DIGEST = 'a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c'
MEMBER_DIGEST = '8312a6bd8bde59ea38fe1e0af7347cd0135e23fbe2dba45e08d7c5323300d49d'
SCHEMA_DIGEST = '3b305b7c8d28dfa5ee60618d7cd48c5c91aeb5c242f633ef50392776c5bf309a'
SOURCE_DIGESTS = {
    'membership.jsonl': MEMBER_DIGEST,
    'order_20261006.jsonl': '0485bafe16bc30dba8ac02d5084471d471eadb9b1c2c944ea46f3f754a5acf85',
    'order_20261007.jsonl': 'af0bbd69bb9519280d571288065073ba24edaeaa9e7279a113291bed973e994f',
    'order_20261008.jsonl': 'f16544379425c511da0ec5e10f75c912ed589e636530bbc1318bfcc79fd7eb6c',
}


def load_members():
    targets = collections.defaultdict(lambda: collections.defaultdict(set))
    seen = set()
    duplicates = 0
    rows = 0
    digest = hashlib.sha256()
    with MEMBERSHIP.open('rb') as file:
        for line in file:
            digest.update(line)
            row = json.loads(line)
            scene, target = row['scenario_id'], row['center_objects_id']
            identity = scene, target
            if identity in seen:
                duplicates += 1
            seen.add(identity)
            targets[row['root_id']][scene].add(target)
            rows += 1
    if digest.hexdigest() != MEMBER_DIGEST:
        raise ValueError('Different training membership')
    return targets, rows, duplicates


def count_shard(path, centers, scenario_type):
    counts = collections.Counter(reference_unique=sum(map(len, centers.values())), matched=0,
                                 duplicate_raw_matches=0, valid10=0, valid20=0, full_future60=0,
                                 any_future60=0, valid50=0, valid70=0, valid80=0)
    patterns = {format(i, '03b'): 0 for i in range(8)}
    seen = set()
    selected = []
    with path.open('rb') as file:
        while True:
            header = file.read(12)
            if not header:
                break
            size, _ = struct.unpack('<QI', header)
            data = file.read(size)
            if len(data) != size or len(file.read(4)) != 4:
                raise ValueError('Short training TFRecord')
            scenario = scenario_type.FromString(data)
            counts['scenes'] += 1
            sid = scenario.scenario_id.split('|')[0]
            target_ids = centers.get(sid)
            if not target_ids:
                continue
            for track in scenario.tracks:
                target = str(track.id)
                if target not in target_ids:
                    continue
                key = sid, target
                if key in seen:
                    counts['duplicate_raw_matches'] += 1
                    continue
                seen.add(key)
                states = track.states
                counts['matched'] += 1
                counts['valid10'] += states[10].valid
                counts['valid20'] += states[20].valid
                future = [s.valid for s in states[21:81]]
                if len(future) != 60:
                    raise ValueError('Incomplete raw training time axis')
                counts['full_future60'] += all(future)
                counts['any_future60'] += any(future)
                bits = (future[29], future[49], future[59])
                if bits[2]:
                    selected.append(key)
                for t, bit in zip((50, 70, 80), bits):
                    counts['valid' + str(t)] += bit
                patterns[''.join('1' if b else '0' for b in bits)] += 1
        counts['raw_bytes'] = file.tell()
    counts['unmatched'] = counts['reference_unique'] - counts['matched']
    return counts, patterns, selected


def publish_shard(path, result):
    with tempfile.NamedTemporaryFile('w', dir=path.parent, delete=False, encoding='utf-8') as f:
        json.dump(result, f, separators=(',', ':'))
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())
    os.link(f.name, path)
    os.unlink(f.name)


def project_original_orders(selected):
    final = OUTPUT / 'final'
    if final.exists():
        meta = json.loads((final/'selection.json').read_bytes())
        if meta['selected'] != len(selected) or meta['source_sha256'] != SOURCE_DIGESTS:
            raise ValueError('Previously completed projection differs')
        return meta
    tmp = Path(tempfile.mkdtemp(prefix='.build-order-', dir=OUTPUT))
    meta = dict(selected=len(selected), source_sha256=SOURCE_DIGESTS, outputs={})
    for name, expected in SOURCE_DIGESTS.items():
        seen = set()
        source_sha = hashlib.sha256()
        output_sha = hashlib.sha256()
        with (MEMBERSHIP.parent/name).open('rb') as source, (tmp/name).open('xb') as output:
            for line in source:
                source_sha.update(line)
                row = json.loads(line)
                key = row['root_id'], row['scenario_id'], row['center_objects_id']
                if key in selected:
                    if key in seen:
                        raise ValueError('Duplicate selected key in reference ordering')
                    seen.add(key)
                    output.write(line)
                    output_sha.update(line)
            output.flush()
            os.fsync(output.fileno())
        if source_sha.hexdigest() != expected or seen != selected:
            raise ValueError('Original ordering digest or selected membership differs')
        meta['outputs'][name] = dict(rows=len(seen), sha256=output_sha.hexdigest())
    (tmp/'selection.json').write_text(json.dumps(meta, sort_keys=True, indent=2)+'\n')
    tmp.rename(final)
    return meta


def main():
    start = time.monotonic()
    schema = base64.b64decode(sys.argv[1], validate=True)
    if hashlib.sha256(schema).hexdigest() != SCHEMA_DIGEST:
        raise ValueError('Different Scenario schema')
    pool = descriptor_pool.DescriptorPool()
    for entry in descriptor_pb2.FileDescriptorSet.FromString(schema).file:
        pool.Add(entry)
    scenario = message_factory.GetMessageClass(pool.FindMessageTypeByName('waymo.open_dataset.Scenario'))
    manifest = (RAW / 'SHA256SUMS_RAW_TRAIN.txt').read_bytes()
    if hashlib.sha256(manifest).hexdigest() != MANIFEST_DIGEST:
        raise ValueError('Different training shard inventory')
    files = {}
    for line in manifest.decode().splitlines():
        name = line.split(maxsplit=1)[1].lstrip('*')
        m = re.fullmatch(r'training\.tfrecord-(\d{5})-of-01000', name)
        if not m or m[1] in files:
            raise ValueError('Invalid or duplicate training shard name')
        files[m[1]] = RAW / name
    members, rows, duplicates = load_members()
    if duplicates or set(members) != {'training-'+s for s in files}:
        raise ValueError('Different shard identities in source and membership')
    print('COHORT', json.dumps(dict(shards=len(files), reference_rows=rows, reference_duplicates=duplicates)), flush=True)
    shard_dir = OUTPUT/'shards'
    shard_dir.mkdir(parents=True, exist_ok=True)
    total = collections.Counter()
    all_patterns = collections.Counter()
    selected = set()
    for shard, path in sorted(files.items()):
        output = shard_dir/(shard+'.json')
        if not output.exists() and not path.is_file():
            wait_start = time.monotonic()
            print('AWAIT_LANDING', shard, flush=True)
            while not path.is_file() and time.monotonic()-wait_start < 180:
                time.sleep(5)
            if not path.is_file():
                print('AWAIT_NEXT_BATCH', shard, flush=True)
                return
        if output.exists():
            record = json.loads(output.read_bytes())
            if record['source_membership'] != MEMBER_DIGEST or record['raw_inventory'] != MANIFEST_DIGEST or record['shard'] != shard:
                raise ValueError('Saved shard has different bindings')
        else:
            counts, patterns, identities = count_shard(path, members['training-'+shard], scenario)
            record = dict(shard=shard, counts=counts, patterns=patterns, selected_ids=identities,
                          raw_inventory=MANIFEST_DIGEST, source_membership=MEMBER_DIGEST)
            if counts['unmatched'] or counts['duplicate_raw_matches'] or len(identities) != counts['valid80']:
                raise ValueError('Training centers did not join one-to-one')
            publish_shard(output, record)
        counts, patterns = record['counts'], record['patterns']
        keys = {('training-'+shard, sid, tid) for sid,tid in record['selected_ids']}
        if len(keys) != counts['valid80'] or counts['matched'] != sum(patterns.values()) or counts['reference_unique'] != counts['matched']:
            raise ValueError('Selected rows do not reconcile with masks')
        total.update(counts)
        all_patterns.update(patterns)
        selected.update(keys)
        print('SHARD', json.dumps(dict(shard=shard, counts=counts, patterns=patterns), sort_keys=True), flush=True)
    print('TOTAL', json.dumps(dict(shards=len(files), reference_rows=rows, reference_duplicates=duplicates,
          counts=total, patterns=all_patterns, elapsed_seconds=time.monotonic()-start), sort_keys=True), flush=True)
    if any(not (MEMBERSHIP.parent/name).is_file() for name in SOURCE_DIGESTS):
        print('AWAIT_ORDERS', flush=True)
        return
    meta = project_original_orders(selected)
    print('SELECTION', json.dumps(meta, sort_keys=True), flush=True)
    print('COMPLETE', json.dumps(dict(shards=len(files), elapsed_seconds=time.monotonic()-start)), flush=True)


if __name__ == '__main__':
    main()
