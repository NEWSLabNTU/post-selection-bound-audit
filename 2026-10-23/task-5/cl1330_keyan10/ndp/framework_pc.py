"""Identify the historical framework from the pinned adapter bytes, offline.

No adapter imports, station access, predictions or runtime attestations.
"""
import csv
import hashlib
import io
import json
from pathlib import Path

T = Path(__file__).resolve().parents[2]
P = T / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep'
ROOT = P / 'first_seed_ledger'
SOURCES = T / 'cl1330_keyan10/records/numeric_sources_ndp_r2.json'
FACTS = ROOT / 'cl1118_inputs/FACTS.tsv'
FIRST = P / 'post_checkpoint_executor/work/predict_ledger_r4.py'
LATER = ROOT / 'predict_ledger_243_ndpnet_next_progress_DRAFT.py'
MAP_PIN = '72a19d104199d4acf80bda8c727ce51a40a96c73906b92a615231c8d15c144ef'
PINS = {
    FACTS: '88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579',
    FIRST: '0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8',
    LATER: '1eb0ace6fb068c57874f4126daff4c72c9e2c398d4eac21e38fd930106edd6da',
    SOURCES: MAP_PIN,
}


def digest(buf):
    return hashlib.sha256(buf).hexdigest()


def require(test):
    if not test:
        raise ValueError('unmatched PC adapter evidence')


def confirm():
    buf = {p: p.read_bytes() for p in PINS}
    require(all(digest(b) == PINS[p] for p, b in buf.items()))
    old = b'/home/thsxw/ndpnet_womd_prep_20261202'
    new = b'/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/sources'
    require(buf[FIRST].count(old) == 1)
    original = buf[FIRST].replace(old, new)
    progress = buf[LATER].replace(b'\r\n', b'\n')
    lines = progress.splitlines(keepends=True)
    require(b'enumerate(rows, start=1)' in lines[65])
    require(b'NDP_LEDGER_PROGRESS' in lines[113])
    # Check the complete diff, including all lines outside the progress counter.
    plain = lines[:65] + [b'        for row in rows:\n'] + lines[66:112] + lines[114:]
    require(b''.join(plain) == original.replace(b'\r\n', b'\n'))
    for idx, pattern in [(5, b'import torch'), (29, b'torch.load('),
                         (35, b'from torch_geometric.data import Batch'),
                         (55, b'model.to(args.device).eval()'),
                         (65, b'torch.inference_mode()'),
                         (82, b'Batch.from_data_list([target_graph('),
                         (84, b'center_prediction(model,graph)')]:
        require(pattern in lines[idx - 1])
    records = list(csv.DictReader(io.StringIO(buf[FACTS].decode()), delimiter='\t'))
    source = json.loads(buf[SOURCES])['per_seed']
    require([r['seed'] for r in records] == list(source) == ['20261006','20261007','20261008'])
    evidence = {}
    for number, r in enumerate(records, 2):
        s = r['seed']
        ref = source[s]['fixed']
        h = digest(original if number == 2 else progress)
        require(h == r['adapter_sha256'] == ref['adapter_sha256'])
        require(r['sha256'] == ref['original_sha256'] and r['checkpoint_sha256'] == ref['checkpoint'])
        require(r['receipt_sha256'] == ref['generation_receipt_sha256'])
        require(ref['producer_record_verified'] is ref['paired_environment_resolved'] is False)
        require(ref['build'] == ref['precision'] == 'unknown')
        path = FIRST if number == 2 else LATER
        evidence[s] = dict(framework='PyTorch', adapter_sha256=h,
            record_lines=f'{FACTS.relative_to(T).as_posix()} L{number}, '
                         f'{path.relative_to(T).as_posix()} L5,25,29,34-36,55,65,82-84',
            transform='NROOT only, preserve CRLF' if number == 2 else 'CRLF to LF only')
    return dict(source_map_sha256=MAP_PIN, code_evidence=evidence,
                sources={p.relative_to(T).as_posix(): h for p,h in PINS.items()},
                runtime_version='unproven', runtime_verified=False, authorization=False)


if __name__ == '__main__':
    print(json.dumps(confirm(), ensure_ascii=False, sort_keys=True))
