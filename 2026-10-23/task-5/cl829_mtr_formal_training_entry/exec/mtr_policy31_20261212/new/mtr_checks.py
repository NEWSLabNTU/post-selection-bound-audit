"""MTR-specific refusals and the interface to the item-12 scoring output.
usage: python -B -m policy31.cl1012_r1.mtr_checks FAKE_REAL_PROFILE.json SCORED_LEDGER_INDEX_DIR INDEX_SHA256 SCORES_DIR OUT_DIR"""
import copy
import csv
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from wfledger.ledger import Ledger
from wfledger.storage import file_sha, json_new

from . import bound_launch_r4 as B
from .native_scores_r4 import project_scores


def refused(name, fn, needle):
    try:
        fn()
    except (PermissionError, ValueError, KeyError) as e:
        if needle not in str(e):
            raise
        print('MTR_REFUSED', name, '|', str(e)[:110], flush=True)
    else:
        raise RuntimeError('not refused: ' + name)


def main():
    profile, ledger_dir, ledger_sha, scores, out = sys.argv[1:]
    out = Path(out)
    out.mkdir()
    p = json.loads(Path(profile).read_bytes())
    refused('delta_before_lock', lambda: B.require_numeric_delta(p), 'locked native numeric Delta_MTR')
    B.bind_delta(p)
    print('MTR_DELTA_BOUND', B.require_numeric_delta(p), flush=True)
    for name, value in (('string', str(p['delta_mm'])), ('rounded', round(p['delta_mm'], 3)), ('wayformer_value', 2.4881979157507845)):
        refused('delta_' + name, lambda v=value: B.require_numeric_delta(dict(p, delta_mm=v)), 'locked native numeric Delta_MTR')
    refused('lock_digest', lambda: B.bind_delta(dict(p, delta_lock_sha256='0' * 64)), 'digest mismatch')
    q = copy.deepcopy(p)
    q['seeds'][1]['ledger_sha256'] = '0' * 64
    refused('lock_of_other_ledger', lambda: B.bind_delta(q), 'another formal ledger')
    refused('not_mtr_profile', lambda: B.bind_delta({k: v for k, v in p.items() if k != 'model'}), 'not an MTR nuPlan profile')
    # ledger refusals: one header field changed at a time in a copy of the fixture ledger
    src = Path(p['seeds'][0]['ledger'])
    index = json.loads((src / 'INDEX.json').read_bytes())
    head = json.loads((src / 'HEADER.json').read_bytes())

    def variant(name, change):
        d = out / name
        d.mkdir()
        json_new(d / 'HEADER.json', dict(copy.deepcopy(head), **change))
        json_new(d / 'INDEX.json', dict(index, header_sha256=file_sha(d / 'HEADER.json')))
        return Ledger(d, file_sha(d / 'INDEX.json'))

    B.check_ledger(p, 20261006, variant('unchanged', {}))
    refused('wayformer_ledger', lambda: variant('wayformer', dict(schema='cl787-ledger-v1')), 'ledger header')
    refused('trial_ledger', lambda: B.check_ledger(p, 20261006, variant('trial', dict(scientific_ledger=False))), 'not the scientific formal')
    refused('other_seed', lambda: B.check_ledger(p, 20261007, variant('seed', {})), 'not the scientific formal')
    refused('other_cache', lambda: B.check_ledger(p, 20261006, variant('cache', dict(cache_sha256='0' * 64))), 'cache lineage')
    refused('certificate_ledger', lambda: B.check_ledger(p, 20261006, variant('certificate', dict(packing='certificate', batch_size=1))), '')
    # the real output format of the item-12 scoring bundle
    ledger = Ledger(ledger_dir, ledger_sha)
    receipt_sha = file_sha(Path(scores) / 'RECEIPT.json')
    refused('score_receipt', lambda: project_scores(scores, '0' * 64, ledger, out / 'bad_projection'), 'SHA-256 mismatch')
    header = project_scores(scores, receipt_sha, ledger, out / 'projection')
    with (out / 'projection/actions.csv').open(encoding='utf-8', newline='') as f:
        mine = [(r['window_id'], int(r['a_type']), int(r['o_slot']), float(r['J_top1_mm']), float(r['minADE_mm']), int(r['top1_mode'])) for r in csv.DictReader(f)]
    with np.load(out / 'projection/store.npz', allow_pickle=False) as z:
        weighted = z['pw_ade'].tolist()
    code = {'S0': 0, 'D': 1, 'R': 2}
    raw = [json.loads(x) for x in (Path(scores) / 'ACTIONS.jsonl').read_bytes().splitlines()]
    raw.sort(key=lambda r: r['window_id'].encode())       # stable: the action order inside a window stays
    want = [(r['window_id'], code[r['action']['kind']], r['action']['slot'], r['losses']['top1_ade_mm'], r['losses']['minade_mm'], r['losses']['top1']) for r in raw]
    if mine != want or weighted != [r['losses']['weighted_ade_mm'] for r in raw]:
        raise RuntimeError('projection differs from the scoring output')
    print('MTR_INTERFACE_PASS windows', header['n_windows'], 'actions', header['n_actions'], 'split', header['split'], 'top1 ids up to', max(m[5] for m in mine), flush=True)
    print('MTR_CHECKS_COMPLETE', flush=True)


if __name__ == '__main__':
    main()
