"""CL829 item 14: lock Delta_MTR = 0.01 x arithmetic mean of the three registered MTR seeds' dev native S0 Top-1 ADE
day-equal means (MTR plan v2 section 8.6.1), from the three seeds' formal registered-scoring outputs.
usage: python -B delta_mtr_lock.py CONFIG.json CONFIG_SHA256 OUT.json
CONFIG = {"aggregator": {"path": .../ego_scorer.py, "sha256": "2c422b83..."},
          "seeds": [{"seed": 20261006, "formal_sha256": ..., "index": FORMAL_INDEX_DIR, "checkpoint_sha256": ..., "receipt": {"path","sha256"}, "actions": PATH, "windows": PATH}, ...]}
Path A: ego_scorer.aggregate(rows, 'S0_top1') with the row shape of the ported CL152 kernel agg() (window -> recording
-> vehicle-day, equal day weight). Path B: an independent second parse and grouping of the same files. Any difference
between the paths, any receipt not passed, any digest mismatch, a seed missing or repeated, or a scorable window without
exactly one native S0 row stops the script with a non-zero exit and no output file: Delta_MTR is then unavailable for the
named reason; no two-seed mean, no certificate-derived value. Only S0 rows enter any number."""
import hashlib
import importlib.util
import itertools
import json
import math
import re
import sys
from pathlib import Path

SEEDS = (20261006, 20261007, 20261008)


def file_sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(4 << 20), b''):
            h.update(block)
    return h.hexdigest()


def stop(message):
    raise SystemExit('STOP: Delta_MTR unavailable: ' + message)


def load_aggregator(ref):
    if file_sha(ref['path']) != ref['sha256']:
        stop('aggregator digest differs')
    sys.path.insert(0, str(Path(ref['path']).parent))
    spec = importlib.util.spec_from_file_location('registered_aggregate', ref['path'])
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.aggregate


def verify_ledger(entry):
    """The scored ledger must be the formal packing of this seed's designated checkpoint."""
    index = Path(entry['index'])
    if file_sha(index / 'INDEX.json') != entry['formal_sha256']:
        stop(f"{entry['seed']}: ledger index digest differs")
    with open(index / 'INDEX.json', 'rb') as f:
        head = re.match(rb'\{"header_sha256":"([0-9a-f]{64})"', f.read(100))
    if head is None or file_sha(index / 'HEADER.json') != head.group(1).decode():
        stop(f"{entry['seed']}: ledger header digest differs")
    header = json.loads((index / 'HEADER.json').read_bytes())
    if header['schema'] != 'cl829-mtr-index-v1' or header['packing'] != 'formal' or header['batch_size'] != 128:
        stop(f"{entry['seed']}: the scored ledger is not the formal packing")
    if header['model']['seed'] != entry['seed'] or header['model']['checkpoint_sha256'] != entry['checkpoint_sha256'] or header['scientific_ledger'] is not True:
        stop(f"{entry['seed']}: the ledger belongs to another seed, checkpoint or a trial run")


def verify_inputs(entry):
    verify_ledger(entry)
    raw = Path(entry['receipt']['path']).read_bytes()
    if hashlib.sha256(raw).hexdigest() != entry['receipt']['sha256']:
        stop(f"{entry['seed']}: receipt digest differs")
    receipt = json.loads(raw)
    if receipt.get('status') != 'passed':
        stop(f"{entry['seed']}: receipt status {receipt.get('status')!r} is not passed")
    if receipt['ledger_sha256'] != entry['formal_sha256']:
        stop(f"{entry['seed']}: receipt formal ledger differs")
    digests = {'actions': file_sha(entry['actions']), 'windows': file_sha(entry['windows'])}
    if digests['actions'] != receipt['actions_sha256'] or digests['windows'] != receipt['windows_sha256']:
        stop(f"{entry['seed']}: ACTIONS or WINDOWS digest differs from its receipt")
    return receipt, digests


def path_a(entry, aggregate):
    """Rows as the CL152 kernel builds them, one native S0 row per scorable window."""
    windows = {}
    with open(entry['windows'], 'rb') as f:
        for line in f:
            w = json.loads(line)
            if w['window_id'] in windows:
                stop('duplicate window record')
            windows[w['window_id']] = w
    scorable = {k: w for k, w in windows.items() if w['scorable']}
    s0 = {}
    with open(entry['actions'], 'rb') as f:
        for line in f:
            row = json.loads(line)
            if row['action']['kind'] != 'S0':
                continue
            wid = row['window_id']
            if wid in s0:
                stop(f'{wid}: more than one S0 row')
            s0[wid] = float(row['losses']['top1_ade_mm'])
    if set(s0) != set(scorable):
        stop('S0 rows and scorable windows differ')
    rows = [{'identity': wid, 'vehicle_id': w['vehicle_day'], 'date': w['vehicle_day'],
             'recording_id': w['recording_id'], 'S0_top1': s0[wid]} for wid, w in sorted(scorable.items())]
    a = aggregate(rows, 'S0_top1')
    return dict(mean_mm=a['total'], n_windows=a['n_windows'], n_recordings=a['n_recordings'], n_days=a['n_days'],
                n_na_windows=len(windows) - len(scorable), n_records=len(windows))


def path_b(entry):
    """Second parse: group sorted (day, recording) tuples; mean = fsum / count at each level."""
    meta = []
    with open(entry['windows'], encoding='utf-8') as f:
        for text in f:
            w = json.loads(text)
            if w.get('scorable') is True:
                meta.append((w['window_id'], w['vehicle_day'], w['recording_id']))
    values = {}
    with open(entry['actions'], encoding='utf-8') as f:
        for text in f:
            row = json.loads(text)
            if row['action']['kind'] == 'S0':
                values.setdefault(row['window_id'], []).append(row['losses']['top1_ade_mm'])
    if any(len(v) != 1 for v in values.values()) or sorted(values) != sorted(m[0] for m in meta):
        stop('second path: S0 support differs')
    table = sorted((day, rec, float(values[wid][0])) for wid, day, rec in meta)
    day_means = []
    n_rec = 0
    for day, group in itertools.groupby(table, key=lambda t: t[0]):
        rec_means = []
        for rec, items in itertools.groupby(group, key=lambda t: t[1]):
            v = [t[2] for t in items]
            rec_means.append(math.fsum(v) / len(v))
        n_rec += len(rec_means)
        day_means.append(math.fsum(rec_means) / len(rec_means))
    return dict(mean_mm=math.fsum(day_means) / len(day_means), n_windows=len(table), n_recordings=n_rec, n_days=len(day_means))


def main():
    config_path, config_sha, out_path = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    raw = Path(config_path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != config_sha:
        stop('config digest differs')
    config = json.loads(raw)
    seeds = [e['seed'] for e in config['seeds']]
    if sorted(seeds) != list(SEEDS) or len(seeds) != 3:
        stop(f'seeds must be exactly {SEEDS} once each; got {seeds}')
    if out_path.exists():
        stop('output exists')
    aggregate = load_aggregator(config['aggregator'])
    result = dict(rule='Delta_MTR = 0.01 x arithmetic mean of three seeds dev native S0 Top-1 ADE day-equal means (mm)',
                  seeds={}, inputs=dict(config=dict(path=str(config_path), sha256=config_sha),
                                        aggregator=config['aggregator'],
                                        code=dict(path=str(Path(__file__).resolve()), sha256=file_sha(__file__))))
    means = []
    for entry in sorted(config['seeds'], key=lambda e: e['seed']):
        receipt, digests = verify_inputs(entry)
        a = path_a(entry, aggregate)
        b = path_b(entry)
        for k in ('mean_mm', 'n_windows', 'n_recordings', 'n_days'):
            if a[k] != b[k]:
                stop(f"{entry['seed']}: paths differ on {k}: {a[k]!r} vs {b[k]!r}")
        result['seeds'][str(entry['seed'])] = dict(a, mean_mm_repr=repr(a['mean_mm']), second_path_mean_mm_repr=repr(b['mean_mm']),
                                                   formal_sha256=entry['formal_sha256'], receipt=entry['receipt'],
                                                   actions=dict(path=entry['actions'], sha256=digests['actions']),
                                                   windows=dict(path=entry['windows'], sha256=digests['windows']))
        means.append(a['mean_mm'])
    mean = sum(means) / 3.0
    delta = 0.01 * mean
    result.update(mean_of_three_mm=mean, mean_of_three_mm_repr=repr(mean), delta_mtr_mm=delta, delta_mtr_mm_repr=repr(delta),
                  delta_mtr_mm_display=f'{delta:.3f}')
    with out_path.open('x', encoding='utf-8') as f:
        json.dump(result, f, indent=1, sort_keys=True)
        f.write('\n')
    print('DELTA_MTR_WRITTEN', out_path, file_sha(out_path))


if __name__ == '__main__':
    main()
