"""TP readback after the GPU process has exited (run with no visible GPU): every saved shard of every segment is
reopened through cl131.ledger.load_shard (shard SHA-256 against its LEDGER row); ledger-type shards (formal,
certificate, N2) go through C04's prediction_view; noise shards get the same returned-six and Top-1 checks.
Action identities must agree across repetitions and between formal and certificate.  Timing is reported apart."""
import json
import sys
import time
from pathlib import Path

import numpy as np

import entry_tp as E


def check_noise(arrays, side):
    n = len(arrays['probs'])
    ids = arrays['kept_ids']
    if arrays['traj'].shape != (n, 64, 30, 2) or ids.shape != (n, 6) or n != side['n_actions']:
        raise ValueError('noise shard shapes')
    if not np.array_equal(arrays['traj'][np.arange(n)[:, None], ids], arrays['kept_traj']):
        raise ValueError('noise returned-six readback differs')
    if not np.array_equal(arrays['probs'].argmax(-1), arrays['top1']):
        raise ValueError('noise Top-1 differs')


def main(run_dir):
    t0 = time.perf_counter()
    run = Path(run_dir)
    summary = json.loads((run / 'SUMMARY.json').read_text(encoding='utf-8'))
    out = {'run': str(run), 'segments': {}, 'labels_read': False}
    keys_by_segment = {}
    for res in summary['segments']:
        name = res['segment']
        d = run / name
        if not (d / 'LEDGER.jsonl').is_file():
            out['segments'][name] = {'rows': 0, 'note': 'no ledger written'}
            continue
        s0 = time.perf_counter()
        header = json.loads((d / 'HEADER.json').read_text(encoding='utf-8'))
        rows = [json.loads(x) for x in (d / 'LEDGER.jsonl').read_text(encoding='utf-8').splitlines() if x.strip()]
        first_keys, n_inputs = None, 0
        for row in rows:
            arrays, side = E.upstream_ledger.load_shard(str(d), row)
            if header['segment']['kind'] in ('ledger', 'N2'):
                view = E.prediction_view(arrays, side)
                keys = view['action_keys']
            else:
                check_noise(arrays, side)
                keys = side['tensor_sha256']
            if first_keys is None:
                first_keys = keys
            elif keys != first_keys:
                raise ValueError('%s repetition %s: identities differ from repetition 0' % (name, row['repetition']))
            n_inputs += len(arrays['probs'])
        keys_by_segment[name] = first_keys
        out['segments'][name] = {'rows': len(rows), 'inputs_read_back': n_inputs,
                                 'inputs_in_summary': res.get('completed_input_rows'), 'seconds': time.perf_counter() - s0,
                                 'match_summary': n_inputs == res.get('completed_input_rows')}
    if 'formal' in keys_by_segment and 'certificate' in keys_by_segment:
        out['formal_certificate_action_identities_equal'] = keys_by_segment['formal'] == keys_by_segment['certificate']
    out['readback_seconds'] = time.perf_counter() - t0
    out['all_match'] = all(v.get('match_summary', True) for v in out['segments'].values()) and \
        out.get('formal_certificate_action_identities_equal', True)
    E.atomic_write_json(str(run / 'READBACK_TP.json'), out)
    print(json.dumps(out, indent=2))
    return 0 if out['all_match'] else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
