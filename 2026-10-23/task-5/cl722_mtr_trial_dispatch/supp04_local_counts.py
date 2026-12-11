"""Recompute recorded relay throughput and label-free WOMD noise work counts."""

import datetime as dt
import hashlib
import json
import re
from pathlib import Path

from supp03_noise_counts_20261129 import arms, read_authority, windows


T5 = Path(__file__).resolve().parent.parent


def bound(relative, expected):
    raw = (T5 / relative).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError('Source digest differs: ' + relative)
    return raw.decode('utf-8')


def relay():
    source = bound('cl447_wayformer_train_h5_build/records/final20/cl471_pipeline_local_snapshot.log',
                   '607d695023f5e21ae977c76e7278140c0264ba9a7468b0475c8a35ebd47e1dfa')
    rows = []
    for match in re.finditer(r'^=== (\S+) start (\S+)\s*\n(.*?)^=== \1 verified (\S+)', source, re.M | re.S):
        name, start, body, end = match.groups()
        chunks = re.findall(r'^chunk (\d+)/(\d+) ok raw=(\d+) c=(\d+) ([\d.]+)s', body, re.M)
        span = (dt.datetime.fromisoformat(end) - dt.datetime.fromisoformat(start)).total_seconds()
        if not chunks or [int(x[0]) for x in chunks] != list(range(int(chunks[0][1]))):
            raise ValueError('Incomplete chunk ledger for ' + name)
        raw = sum(int(c[2]) for c in chunks)
        wire = sum(int(c[3]) for c in chunks)
        value = dict(batch=name, raw_bytes=raw, compressed_bytes=wire, elapsed_s=span,
                     raw_mb_s=raw / span / 1e6, compressed_mb_s=wire / span / 1e6)
        rows.append(value)
        print('SUPP04_RELAY_HISTORY_BATCH', json.dumps(value, sort_keys=True))
    assert len(rows) == 16
    totals = {k: sum(row[k] for row in rows) for k in ('raw_bytes', 'compressed_bytes', 'elapsed_s')}
    rate = {k.replace('_bytes', '_mb_s'): totals[k] / totals['elapsed_s'] / 1e6 for k in ('raw_bytes', 'compressed_bytes')}
    print('SUPP04_RELAY_HISTORY_TOTAL', json.dumps({'covered_batches': len(rows), **totals, **rate}, sort_keys=True))


def womd():
    frozen = bound('cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md',
                   '73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff').splitlines()
    spec = bound('cl308_womd_noise_controls_presealing/SPEC_CL308_v0_2.md',
                 '5e17c74b63200563d022682f3b3bcd22d02fe2ac136e584b7d89c6e81d43c88b').splitlines()
    assert '5,858' in frozen[209] and '100 次' in frozen[211]
    assert 'Do not generate perturbed order' in spec[34] and '1+k+kL' in spec[34]
    raw = bound('cl250_womd_eval_ledger_forward/cl667_window_counts/records/s01_out_run1.txt',
                '039351b8afef76890b529562349c8c75bca4ec844b885331e6d6a41f24316e43')
    w = [json.loads(row[8:]) for row in raw.splitlines() if row.startswith('CL667_W ')]
    excluded = {(r['superset_index'], r['scenario_sha256']) for r in
                (json.loads(row[8:]) for row in raw.splitlines() if row.startswith('CL667_X '))}
    ns = [r['N'] for r in w if (r['superset_index'], r['scenario_sha256']) not in excluded]
    assert len(ns) == 5858 and len(excluded) == 9
    ref = json.loads(re.search(r'^WOMD K=14 batch=128 (\{.+\})$', (T5 / 'cl684_design_r7_section8/count_forwards_cl684_run1.txt').read_text(encoding='utf-8'), re.M)[1])
    perturb, full = windows(ns, 14, 128)
    assert (perturb['actions'], full['actions'], full['model_calls']) == (ref['replacement'], ref['actions'], ref['batches'])
    deltas = read_authority()
    for batch in (1, 128):
        total = {'actions': 0, 'model_calls': 0}
        for name, delta, answer in arms(windows(ns, 31, batch), *deltas):
            print('SUPP04_WOMD_NOISE_ARM', json.dumps(dict(arm=name, amplitude=delta, K=31, batch=batch, **answer)))
            for key in total:
                total[key] += answer[key]
        print('SUPP04_WOMD_NOISE_TOTAL', json.dumps(dict(K=31, batch=batch, **total)))
    print('SUPP04_WOMD_NOISE_SCOPE', 'items 9–10: addendum 04 lines 207–212,217,234; CL308 line 35 excludes order; R/V unchanged in count')


if __name__ == '__main__':
    relay()
    womd()
