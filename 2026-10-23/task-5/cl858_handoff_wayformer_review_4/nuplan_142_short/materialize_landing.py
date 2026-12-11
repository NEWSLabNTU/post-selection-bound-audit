"""Materialize the prepared CL829 input bindings from the accepted CL722 path table on 142."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path

VIEW = Path('/tmp3/thsxw_mtr_formal/nuplan_142_inputs')
LANDING = Path('/tmp3/thsxw_cl722_supp06_20261129')


def file_ref(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            digest.update(block)
    return {'path': str(path), 'sha256': digest.hexdigest()}


def save(path, value):
    with path.open('x', encoding='utf-8') as out:
        json.dump(value, out, sort_keys=True, indent=2)
        out.write('\n')
    return file_ref(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('accepted_tsv', type=Path)
    parser.add_argument('tsv_sha256')
    parser.add_argument('prepared_directory', type=Path)
    parser.add_argument('attempt', type=Path)
    args = parser.parse_args()
    if file_ref(args.accepted_tsv)['sha256'] != args.tsv_sha256:
        raise ValueError('Landing table differs from accepted delivery')
    with args.accepted_tsv.open(encoding='utf-8', newline='') as src:
        rows = list(csv.DictReader(src, delimiter='\t'))
    lookup = {(r['batch'], r['file']): r for r in rows}
    configs = [json.loads((args.prepared_directory / f'MTR_NUPLAN_S{seed}_PREPARED.json').read_bytes())
               for seed in (20261006, 20261007, 20261008)]
    roots = configs[0]['fields']['train_roots']['value']
    if len(lookup) != len(rows) or len(rows) != 3 * len(roots):
        raise ValueError('Incomplete landing table')
    args.attempt.mkdir(exist_ok=False)
    frozen = []
    for root in roots:
        directory = Path(root['h5_dir'])
        if directory.parent != VIEW:
            raise ValueError('Unexpected training directory')
        directory.mkdir(parents=True, exist_ok=True)
        for name in ('0.h5', 'file_list.pkl'):
            row = lookup[directory.name, name]
            source = Path(row['path_142'])
            if not source.resolve(strict=True).is_relative_to(LANDING) or source != source.resolve():
                raise ValueError('Unexpected landed file')
            basis = file_ref(source.parent / 'complete.json')
            if basis['sha256'] != row['receipt_sha256']:
                raise ValueError('Landing receipt differs')
            if name == '0.h5' and row['sha256'] != root['artifact_sha256']:
                raise ValueError('Landed H5 differs from the prepared nuPlan root')
            dest = directory / name
            if not dest.exists():
                os.link(source, dest)
            if not dest.samefile(source):
                raise ValueError('Training path already points at another file')
        frozen.append(dict(root_id=root['root_id'], artifact_sha256=root['artifact_sha256'],
                           h5_name='0.h5', file_list_sha256=row['sha256'],
                           acceptance={'state': 'ACCEPTED', 'basis': basis}))
    frozen_ref = save(args.attempt / 'frozen_roots.json', {'roots': frozen})
    for config in configs:
        fields = config['fields']
        seed = fields['seed']['value']
        order = config['mtr']['order']
        projection = args.attempt / f'membership_{seed}.jsonl'
        digest = hashlib.sha256()
        count = 0
        with Path(order['path']).open('rb') as src, projection.open('xb') as out:
            for line in src:
                digest.update(line)
                item = json.loads(line)
                core = {k: item[k] for k in ('root_id', 'artifact_sha256', 'h5_name', 'record_key')}
                out.write((json.dumps(core, ensure_ascii=False, sort_keys=True) + '\n').encode())
                count += 1
        if digest.hexdigest() != order['sha256'] or count != sum(r['h_count'] for r in roots):
            raise ValueError('Seed order differs from the 243 membership delivery')
        fields['frozen_h_manifest']['value'] = file_ref(projection)
        fields['frozen_root_record']['value'] = frozen_ref
        save(args.attempt / f'MTR_NUPLAN_S{seed}_LANDED.json', config)


if __name__ == '__main__':
    main()
