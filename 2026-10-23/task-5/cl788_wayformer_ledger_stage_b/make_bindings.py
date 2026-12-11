"""Build the CL788 pinned input table from already saved text receipts."""
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
LOG = T5 / 'cl471_wayformer_training' / 'remote' / 'ssh142_log'
CL447 = T5 / 'cl447_wayformer_train_h5_build' / 'evidence' / 's14' / 'real' / 'real'
PINS = {
    LOG / '0166_10.2.15.142' / 'stdout.txt': 'e5dc52ce31bf3a5c915348cb04720e9bd4a3e04dcf4964ad3a4d3e985091084f',
    LOG / '0168_10.2.15.142' / 'stdout.txt': 'bfe0922a35921ffeb0393a8997f2d27666f527184439b6aa7cc3cfaa311aa9f4',
    CL447 / 'inputs.json': '0d9ee146cf6ba783881cd2c0b51f4b37f044bf1d231e0a67385df18d02d12d7d',
    CL447 / 'plan.json': 'c54a86a681454e6cd11af7f6d388c9a680af0156c92e0033ad8df18b8e0dc9f0',
    CL447 / 'run' / 'acceptance' / 'ego_coverage.csv': 'ce925a49b56081f5a8b663a1332eb34ed771c955a4e926d83943043b9c98b958',
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def pinned(path):
    raw = path.read_bytes()
    got = sha(raw)
    print(path.name, 'observed', got, 'expected', PINS[path])
    if got != PINS[path]:
        raise ValueError(f'Raw identity differs: {path}')
    return raw.decode('utf-8')

def write(name, obj):
    raw = (json.dumps(obj, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()
    with (HERE / name).open('xb') as handle:
        handle.write(raw)
    print(name, sha(raw))
    return sha(raw)

def main():
    observed = {}
    for line in pinned(LOG / '0166_10.2.15.142' / 'stdout.txt').splitlines():
        if line.startswith('SOURCE '):
            _, path, digest = line.split()
            observed[path] = digest
    dists, seeds = {}, {}
    for line in pinned(LOG / '0168_10.2.15.142' / 'stdout.txt').splitlines():
        if line.startswith('CONFIG '):
            _, seed, path, digest, payload = line.split(' ', 4)
            seeds[seed] = dict(path=path, sha256=digest, **json.loads(payload))
        elif line.startswith('DISTRIBUTION '):
            _, name, version, digest = line.split()
            dists[name] = dict(version=version, record_sha256=digest)
    if set(seeds) != {'20261006', '20261007', '20261008'}:
        raise ValueError('Expected all three launch configuration receipts')
    for seed, record in seeds.items():
        root = record['unitraj_root']
        for path, value in observed.items():
            if record['bound_source_sha256'][path[len(root)+1:]] != value:
                raise ValueError(f'Observed source bytes disagree with launch {seed}: {path}')
    lineage = LOG / '0165_10.2.15.142' / 'stdout.txt'
    receipts = [json.loads(line.split(' ', 1)[1])
                for line in lineage.read_text(encoding='utf-8').splitlines()
                if line.startswith('TERMINAL_MATCH ')]
    checkpoints = {}
    for row in receipts:
        checkpoint = row['last_complete_checkpoint']
        if row['terminal_state'] != 'finished' or row['completed_epochs'] != 150 or checkpoint['epoch'] != 150:
            raise ValueError('Terminal readback does not support a final epoch')
        checkpoints[str(row['seed'])] = dict(path=checkpoint['checkpoint_path'],
                                             sha256=checkpoint['checkpoint_sha256'], epoch=150)
    if set(checkpoints) != {'20261006', '20261007'}:
        raise ValueError('Unexpected terminal seed set')
    p = json.loads(pinned(CL447 / 'plan.json'))
    identity = json.loads(pinned(CL447 / 'inputs.json'))
    files = {Path(row['path']).name: row for row in identity['bound_files'].values()}
    targets = files['dev_targets_ego.csv.gz']
    coverage_path = CL447 / 'run' / 'acceptance' / 'ego_coverage.csv'
    coverage = list(csv.DictReader(pinned(coverage_path).splitlines()))
    if len(coverage) != 2915 or any(r['same'] != 'True' or r['in_wayformer'] != 'True' for r in coverage):
        raise ValueError('Coverage does not match the CL447 report')
    subsets = {}
    for name, marker in (('original', 'False'), ('added', 'True')):
        eligible = [r for r in coverage if r['exempted_in_wayformer'] == marker]
        eligible.sort(key=lambda r: (r['recording_id'].encode(), int(r['actual_anchor_timestamp_us']), r['sdc_id'].encode()))
        subsets[name] = [dict(recording_id=r['recording_id'], anchor_us=int(r['actual_anchor_timestamp_us']),
                              center_id=r['sdc_id'], scenario_id=r['scenario_id'], coverage=name)
                         for r in eligible[:2]]
    subset = [*subsets['original'], *subsets['added']]
    subset_sha = write('REHEARSAL_WINDOWS_CL788.json', subset)
    prod = dict(schema='cl788-production-bindings-v1',  launch=seeds, distributions=dists,
                checkpoints=checkpoints, pending_checkpoint=20261008,
                dev=dict(h5={'path': p['output_root'] + '/0.h5',
                             'sha256': 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560'},
                         provenance={'path': p['output_root'] + '/provenance.jsonl',
                                     'sha256': '631e65ae6077ae08e6cd9d56eadeed034b756005caac7ebfa627f666200c51be'},
                         windows=targets, coverage_sha256=PINS[coverage_path],
                         rehearsal_sha256=subset_sha, h5_bytes=50936357525,
                         **{n:p[n] for n in ('scene_manifest','scenario_root','manifest_path_prefix',
                                            'read_config','provenance_base_dataset','unitraj_root',
                                            'unitraj_source_sha256','source_roots','python')}),
                evidence={'seed_lineage_sha256': sha(lineage.read_bytes()),
                          'receipts': {path.relative_to(T5).as_posix(): value for path, value in PINS.items()}})
    write('PRODUCTION_BINDINGS_CL788.json', prod)

if __name__ == '__main__':
    main()
