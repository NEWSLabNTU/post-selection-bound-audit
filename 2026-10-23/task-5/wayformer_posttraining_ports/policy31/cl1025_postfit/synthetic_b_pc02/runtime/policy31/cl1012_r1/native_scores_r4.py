"""Project digest-bound CL812 scores into the CL173 policy converter convention."""
import csv
import json
from pathlib import Path

import numpy as np

from .score_store_r4 import ScoreStore
from ..common import A_DEL, A_REP, A_S0, STORE_FORMAT, sha256_file


def project_scores(directory, expected_receipt_sha256, ledger, out):
    """Read only an explicitly supplied committed score root, not the ground-truth source."""
    source = ScoreStore(directory, expected_receipt_sha256, ledger)
    windows = sorted(source.iter_windows(), key=lambda item: item[0]['window_id'].encode('utf-8'))
    # Only a receipt generated as synthetic can produce a synthetic CL173 slice.
    split = 'synthetic' if source.receipt.get('split') == 'synthetic' else 'dev'
    action_rows, window_rows, offsets = [], [], [0]
    arrays = {k: [] for k in ('top1_ade', 'min_ade', 'pw_ade', 'top1_mode')}
    type_codes = {'S0': A_S0, 'D': A_DEL, 'R': A_REP}
    for meta, window, rows in windows:
        wid = meta['window_id']
        if not window['scorable'] or not rows:
            raise ValueError(f'{wid}: unscorable window requires registered disposition')
        base = rows[0]
        if base['action']['kind'] != 'S0':
            raise ValueError(f'{wid}: missing ordered S0')
        s0 = base['losses']
        rep = [i for i, r in enumerate(rows) if r['action']['kind'] == 'R']
        # CL173 validates the first raw maximal swap even if the scientific action is abstain.
        # Keep both conventions distinct: the latter is the source receipt's actual policy.
        best_ix = max(rep, key=lambda j: rows[j]['gains']['top1_ade_mm']) if rep else -1
        gain = max(0.0, float(rows[best_ix]['gains']['top1_ade_mm'])) if rep else 0.0
        best = dict(choice='replace' if gain > 0 else 'abstain',
                    action=rows[best_ix]['action'] if gain > 0 else None, gain_mm=gain)
        if best != window['best']:
            raise ValueError(f'{wid}: committed first-positive winner mismatch')
        window_rows.append(dict(window_id=wid, scorable=True, J_S0_mm=s0['top1_ade_mm'],
                                minADE_S0_mm=s0['minade_mm'], H_w_mm=gain, best_swap=best_ix,
                                m0=s0['top1'], L_w=len(meta['candidate_ids'])))
        for r in rows:
            a, loss, gains = r['action'], r['losses'], r['gains']
            d = gains['top1_ade_mm']
            action_rows.append(dict(window_id=wid, a_type=type_codes[a['kind']], o_slot=a['slot'],
                                    o_id=a['object_id'] or '', i_id=a['candidate_id'] or '', D_mm=d,
                                    G_del_mm=d if a['kind'] == 'D' else r.get('G_del_mm', ''),
                                    J_top1_mm=loss['top1_ade_mm'], minADE_mm=loss['minade_mm'],
                                    top1_mode=loss['top1'], mode_switch=(loss['top1'] != s0['top1'])))
            for dest, key in zip(arrays, ('top1_ade_mm', 'minade_mm', 'weighted_ade_mm', 'top1')):
                arrays[dest].append(loss[key])
        offsets.append(len(action_rows))
    out = Path(out)
    out.mkdir()
    for name, rows in [('actions.csv', action_rows), ('windows.csv', window_rows)]:
        with (out/name).open('w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
            w.writeheader()
            w.writerows(rows)
    header = dict(format=STORE_FORMAT, split=split, ledger_header_sha256=ledger.sha256,
                  source_receipt_sha256=expected_receipt_sha256,
                  store_script_sha256=sha256_file(__file__),
                  n_actions=len(action_rows), n_windows=len(window_rows))
    pack = lambda v: np.frombuffer(json.dumps(v, sort_keys=True).encode(), np.uint8)
    np.savez(out/'store.npz', offsets=np.array(offsets, np.int64), header_json=pack(header),
             window_ids_json=pack([w['window_id'] for w in window_rows]), **arrays)
    return header
