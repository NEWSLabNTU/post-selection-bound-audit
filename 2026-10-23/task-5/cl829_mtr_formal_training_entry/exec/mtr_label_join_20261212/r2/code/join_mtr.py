"""CL829 item 16: the one label join of the MTR held-out apply package (signed plan v2 section 8.6.2, registered arms and theta1-theta4).

usage: python -I -B join_mtr.py CONFIG CONFIG_SHA256 PRIVATE_ROOT          (all absolute paths)
Order:
  1 PRIVATE_ROOT is created (must not exist), descriptors 1 and 2 go into it; config digest; every code file against SHA256SUMS.
  2 apply package by its manifest digest; Delta_MTR lock by digest; ledger indexes by the digests the package names.
  3 label-free pass over every shard: S0 in the package = ledger Top-1 S0 bit for bit; N6 = C-med - step where it acted; S = C-med + swap - S0
    with a swap of the window; W-S, A-S, P_del and G_direct name actions of the window; same windows, vehicle-days, recordings for the three systems.
    Any refusal in 1-3 exits 2 with no reader built.
  4 AutoBot's reader, unchanged (ho7b_join_reader.py): approval, release, cache, first half of the access record, H5 digest, one open, each window
    once, 30 frames, close.
  5 scalars: per action Top-1, six-kept minimum, 64-query weighted, native winner's ADE where the winner changed, Top-1 under the C-med
    correction; per window the arms.  scores/ is written and sealed by SCORES.json before any statistic.
  6 contrasts, theta, bands, positions and the fixed sentences from those scalars; RESULTS.json; PUBLIC.json; second half of the access record.
A window without 30 valid frames keeps its place: its losses are NaN and every result that needs them is NA.
No coordinate, per-frame or per-query error is written.  exit: 0 done; 2 refused before the H5 was opened; 3 failed afterwards.
statistics-only mode ("mode": "statistics", "from": a sealed PRIVATE_ROOT and its SCORES.json digest) repeats step 6 without a label.
"""
import hashlib
import json
import math
import os
import re
import sys
import time
import traceback
from math import fsum
from multiprocessing import get_context
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SYSTEMS = (20261006, 20261007, 20261008)
FRAMES, K = 30, 31
SCHEMA = 'cl829-mtr-apply-v1'
HELDOUT_H5 = '41f9583d19493dbbbab084498001226ce43f0ee478759ecd2e585dc792653c3c'
REAL = None         # the 7b release sets this in a new revision: dict(binding=..., package_manifest_sha256=..., delta_lock_sha256=...)
REHEARSAL_LEDGERS = {
    'formal': Path('/home/thsxw/cl829_mtr_scoring/heldout_ledgers_4090_20261231_01'),
    'certificate': Path('/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_ledgers_4090_20261231_01'),
}
SCALARS = ('top1_ade_mm', 'minade_mm', 'weighted_ade_mm', 'native_winner_ade_mm', 'calibrated_top1_ade_mm', 'top1_endpoint_3s_mm')
DESCRIPTIVE = {'top1_endpoint_3s_mm': '描述用：首选轨迹第 30 帧（3.0 秒）的误差。不是登记指标，不进任何统计和判定', 'arms_endpoint_3s_mm': '描述用：各冻结臂第 30 帧（3.0 秒）的误差。不进任何统计和判定'}
TRAJECTORY_ARMS = ('S0', 'C-med', 'N6', 'n6u', 'M1', 'M2', 'N6-1se')
CG_KEYS = {'CG(F0)': 'CG_F0', 'CG_S': 'CG_S'}
ARM_ORDER = (*TRAJECTORY_ARMS, 'S', *CG_KEYS)
ARM_ERRORS = ('arms', 'arms_minade_mm', 'arms_weighted_ade_mm', 'arms_endpoint_3s_mm')
_JOB = {}


class Refused(Exception):
    pass


def need(condition, why):
    if not condition:
        raise Refused(why)


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 22), b''):
            h.update(block)
    return h.hexdigest()


def strict(v):
    if isinstance(v, dict):
        return {str(k): strict(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [strict(x) for x in v]
    if isinstance(v, np.generic):
        return strict(v.item())
    if isinstance(v, float) and not math.isfinite(v):
        return 'NaN' if math.isnan(v) else ('Infinity' if v > 0 else '-Infinity')
    if isinstance(v, (str, int, float, bool)) or v is None:
        return v
    raise TypeError(type(v).__name__)


class Private:
    def __init__(self, root):
        self.root = Path(root)
        self.root.mkdir(mode=0o700)

    def event(self, step, **detail):
        with (self.root / 'events.jsonl').open('a', encoding='utf-8') as f:
            f.write(json.dumps({'t': round(time.time(), 3), 'step': step, **detail}, sort_keys=True) + '\n')

    def write(self, rel, value):
        data = (json.dumps(strict(value), ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode('utf-8')
        path = self.root / rel
        path.parent.mkdir(mode=0o700, exist_ok=True)
        with path.open('xb') as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        return sha_bytes(data)

    def arrays(self, rel, values):
        path = self.root / rel
        path.parent.mkdir(mode=0o700, exist_ok=True)
        with path.open('xb') as f:
            np.savez(f, **values)
            f.flush()
            os.fsync(f.fileno())
        return sha_file(path)


def check_code(want):
    raw = (HERE / 'SHA256SUMS').read_bytes()
    need(sha_bytes(raw) == want, 'code manifest digest differs')
    table = dict(reversed(line.split('  ', 1)) for line in raw.decode().splitlines())
    found = {p.relative_to(HERE).as_posix() for p in HERE.rglob('*') if p.is_file()} - {'SHA256SUMS'}
    need(found == set(table), 'code folder holds other files')
    for rel, digest in table.items():
        need(sha_file(HERE / rel) == digest, 'code file differs: ' + rel)


# ---------------------------------------------------------------------------------------------------- package and ledgers
def rehearsal_inputs(cfg, binding):
    """The digest-checked config names the six exact indexes and the apply package.
    Only those prediction inputs can reside outside the synthetic reader root."""
    root = binding.standin_root
    need(root.is_absolute(), 'absolute rehearsal root required')
    root = root.resolve(strict=True)
    for base in REHEARSAL_LEDGERS.values():
        need(not base.is_relative_to(root) and not root.is_relative_to(base),
             'synthetic reader root overlaps a ledger root')
    rc = cfg['reader']
    cache = Path(rc['cache_dir'])
    binding.check_paths(cfg['standin_binding'], rc['h5'], rc['cache_dir'], rc['approval_path'],
                        rc['release_path'], rc['access_log'], cache / 'HEADER.json', cache / 'WINDOWS.jsonl')
    seeds = {str(s) for s in SYSTEMS}
    indexes = []
    for pack, base in REHEARSAL_LEDGERS.items():
        need(set(cfg[pack]) == seeds, 'ledger seed roster: ' + pack)
        for s in SYSTEMS:
            ref = cfg[pack][str(s)]
            directory = Path(ref['index_dir'])
            need(directory.is_absolute() and re.fullmatch('[0-9a-f]{64}', ref['index_sha256']),
                 'ledger index reference')
            indexes.append((base, directory))
    package = Path(cfg['package'])
    need(package.is_absolute() and cfg['package_manifest_sha256'] == binding.a1_manifest_sha256,
         'apply package reference')
    if all(d.is_relative_to(binding.standin_root) for _, d in indexes):
        binding.check_paths(package, *(d for _, d in indexes))
        return False

    # The Lab Drive mount itself may be an alias. Below each fixed root require
    # the selected index and its sibling w/ to belong to this exact ledger.
    for base, directory in indexes:
        need(base in directory.parents and '..' not in directory.parts, 'wrong ledger disk')
        disk = base.resolve(strict=True)
        need(not disk.is_relative_to(root) and not root.is_relative_to(disk), 'overlapping roots')
        target = disk / directory.relative_to(base)
        need(directory.resolve(strict=True) == target and
             (directory.parent / 'w').resolve(strict=True) == target.parent / 'w',
             'redirected ledger directory')
        for name in ('INDEX.json', 'HEADER.json'):
            need(not (directory / name).is_symlink(), 'redirected ledger index')
    need('..' not in package.parts and not package.is_symlink(), 'redirected apply package')
    for name in ('PACKAGE.json', 'common.json', *(f'system_{s}.npz' for s in SYSTEMS)):
        need(not (package / name).is_symlink(), 'redirected apply package member')
    # The reader follows meta_file relative to cache_dir. Its synthetic window
    # map must not redirect individual rows outside the same stand-in root.
    window_map = (cache / 'WINDOWS.jsonl').read_bytes()
    need(sha_bytes(window_map) == rc['cache_windows_sha256'], 'synthetic window map digest differs')
    binding.check_paths(*(cache / json.loads(line)['meta_file'] for line in window_map.splitlines() if line.strip()))
    return True


def load_package(root, manifest_sha):
    root = Path(root)
    raw = (root / 'PACKAGE.json').read_bytes()
    need(sha_bytes(raw) == manifest_sha, 'apply package manifest digest differs')
    man = json.loads(raw)
    need(man['schema'] == SCHEMA and sorted(man['ledgers']) == sorted(str(s) for s in SYSTEMS), 'apply package schema or systems')
    need(set(man['files']) == {'common.json'} | {'system_%d.npz' % s for s in SYSTEMS}, 'apply package file list')
    for rel, want in man['files'].items():
        need(sha_file(root / rel) == want, 'apply package file differs: ' + rel)
    windows = json.loads((root / 'common.json').read_bytes())['windows']
    need(len(windows) == man['windows'] > 0, 'apply package window count')
    for field in ('window_id', 'label_key'):
        need(len({w[field] for w in windows}) == len(windows), 'repeated ' + field)
    systems = {}
    for s in SYSTEMS:
        with np.load(root / ('system_%d.npz' % s), allow_pickle=False) as z:
            systems[s] = {k: z[k] for k in z.files}
        check_system(systems[s], len(windows), man['unavailable'][str(s)])
    return man, windows, systems


def check_system(a, n, unavailable):
    for name in ('S0', 'C_med', 'N6', 'N6_step', 'S', 'M1', 'M2', *CG_KEYS.values()):
        need(a[name].shape == (n, FRAMES, 2) and a[name].dtype == np.float64, 'array shape or type: ' + name)
    need(('N6_1se' in a) == ('N6-1se' not in unavailable), 'N6-1se presence')
    for name in ('N6_acted', 'S_acted', 'WN6_system', 'WN6_recording', 'WS_system', 'WS_recording'):
        need(a[name].shape == (n,) and a[name].dtype == np.bool_, 'flag shape or type: ' + name)
    for name in ('S_best', 'P_del', 'G_direct'):
        need(a[name].shape == (n,) and a[name].dtype == np.int64, 'row shape or type: ' + name)
    need(a['menu_offsets'].shape == (n + 1,) and a['menu_offsets'][0] == 0 and a['menu_offsets'][-1] == len(a['menu_rows'])
         and (np.diff(a['menu_offsets']) >= 0).all(), 'A-S menu offsets')
    for name in ('S0', 'C_med', 'N6', 'S'):
        need(np.isfinite(a[name]).all(), 'non-finite frozen arm: ' + name)
    for key in CG_KEYS.values():
        acted, score = a[key+'_acted'], a['x_'+key+'_score']
        need(acted.shape == (n,) and acted.dtype == np.bool_, 'gate shape or type: ' + key)
        need(score.shape == (n,) and score.dtype == np.float64, 'score shape or type: ' + key)
        need(np.isfinite(score[acted]).all() and np.isfinite(a[key]).all(), 'non-finite ' + key)
        need(np.array_equal(a[key][~acted], a['C_med'][~acted]), 'closed CG differs from C-med')
    need(not np.any(a['S_acted'] & ~a['CG_S_acted']), 'S acted without CG_S')


def top1(prediction):
    t, _, top = prediction
    return np.asarray(t[np.arange(len(top)), top, :FRAMES, :2], dtype=np.float64)


def prelabel_window(task):
    """Label-free checks of one window and its row for postlabel_analysis."""
    s, e = task
    a, ledger, w = _JOB['systems'][s], _JOB['ledgers'][s], _JOB['windows'][e]
    meta = ledger.windows[e]
    key = meta['key']
    need(meta['window_id'] == w['window_id'], 'ledger and package windows differ')
    need('%s|%d|ego' % (key['recording_id'], key['anchor_us']) == w['label_key'] and key['recording_id'] == w['recording'], 'label key differs from the ledger window key')
    Y = top1(ledger.read_predictions(meta))
    _JOB['top1']['formal'][s].put(e, Y)
    actions = meta['actions']
    need(actions[0]['kind'] == 'S0' and Y[0].tobytes() == a['S0'][e].tobytes(), 'frozen S0 differs from the ledger S0 Top-1')
    swaps = {i for i, x in enumerate(actions) if x['kind'] == 'R'}
    need(swaps or not (a['CG_F0_acted'][e] or a['CG_S_acted'][e]), 'CG without a legal replacement')
    dels = {x['slot']: i for i, x in enumerate(actions) if x['kind'] == 'D'}
    corr = a['S0'][e] - a['C_med'][e]
    if a['N6_acted'][e]:
        need(np.array_equal(a['N6'][e], a['C_med'][e] - a['N6_step'][e]), 'N6 is not C-med minus its step')
    else:
        need(np.array_equal(a['N6'][e], a['C_med'][e]), 'N6 without an action is not C-med')
    best = int(a['S_best'][e])
    need(best == -1 or best in swaps, 'S names an action that is not a replacement of the window')
    if a['S_acted'][e]:
        need(best >= 0 and np.array_equal(a['S'][e], Y[best] - corr), 'S is not C-med plus the swap minus S0')
    else:
        need(np.array_equal(a['S'][e], a['C_med'][e]), 'S without an action is not C-med')
    menu = [int(x) for x in a['menu_rows'][a['menu_offsets'][e]:a['menu_offsets'][e + 1]]]
    need(bool(menu) == bool(a['S_acted'][e]) and len(menu) == len(set(menu)) and set(menu) <= swaps and (not menu or best in menu), 'A-S menu')
    s_aid = 'b:%d' % best
    arms = {'S0': 'S0', 'C-med': 'C-med', 'M1': 'M1', 'M2': 'M2', 'N6': 'N6', 'S': s_aid if a['S_acted'][e] else 'C-med'}
    for which in ('system', 'recording'):
        n6, ws = bool(a['WN6_' + which][e]), bool(a['WS_' + which][e])
        need(not n6 or np.isfinite(a['N6_step'][e]).all(), 'W-N6 selects a window without a step')
        need(not ws or best >= 0, 'W-S selects a window without a swap')
        arms['W-N6-' + which] = 'n6u' if n6 else 'C-med'
        arms['W-S-' + which] = s_aid if ws else 'C-med'
    row = dict(key=w['window_id'], city=w['city'], vehicle_day=w['vehicle_day'], vehicle=w['vehicle'], date=w['date'], recording=w['recording'],
               s_acted=bool(a['S_acted'][e]), arms=arms, s_menu=['b:%d' % j for j in menu], p_del=None, g_direct=None)
    p, g = int(a['P_del'][e]), int(a['G_direct'][e])
    if p >= 0:
        need(p in dels.values() and len(dels) == K and swaps, 'P_del is not a deletion of a full window')
        row['p_del'] = dict(action='a:%d' % p, menu=['a:%d' % dels[o] for o in sorted(dels)])
    if g >= 0:
        need(g in swaps, 'G_direct is not a replacement')
        slot = actions[g]['slot']
        row['g_direct'] = dict(action='a:%d' % g, deletion='a:%d' % dels[slot], same_slot_swaps=['a:%d' % i for i in sorted(swaps) if actions[i]['slot'] == slot])
    return row


def certificate_window(task):
    s, e = task
    meta, formal = _JOB['certificates'][s].windows[e], _JOB['ledgers'][s].windows[e]
    need(meta['actions'] == formal['actions'] and meta['input_sha256'] == formal['input_sha256'], 'certificate actions or inputs differ from the formal ledger')
    _JOB['top1']['certificate'][s].put(e, top1(_JOB['certificates'][s].read_predictions(meta)))


def ade(trajectory, y):
    """The registered form: 1000 x correctly rounded sum of the 30 distances / 30."""
    return 1000.0 * fsum(np.linalg.norm(trajectory - y, axis=1).tolist()) / FRAMES


def endpoint(trajectory, y):
    """描述用: the last of the 30 distances of the registered form, in mm."""
    return 1000.0 * float(np.linalg.norm(trajectory - y, axis=1)[FRAMES - 1])


def losses_window(task):
    """All scalars of one window for one ledger."""
    from wfledger.scoring import loss_row
    from join3 import arm_metrics
    from core_n import ERROR
    s, e, packing = task
    ledger = _JOB['ledgers' if packing == 'formal' else 'certificates'][s]
    meta = ledger.windows[e]
    count = len(meta['actions'])
    out = np.full((len(SCALARS), count), np.nan)
    if not _JOB['valid'][e]:
        return out, {}
    y, a = _JOB['y'][e], _JOB['systems'][s]
    prediction = ledger.read_predictions(meta)
    t, p, top = prediction
    native = int(top[0])
    corr = a['S0'][e] - a['C_med'][e]
    for i, Y in enumerate(top1(prediction)):
        row, per_query = loss_row(t[i], p[i], y, int(top[i]), prediction.kept[i])
        out[:4, i] = row['top1_ade_mm'], row['minade_mm'], row['weighted_ade_mm'], per_query[native] if int(top[i]) != native else np.nan
        out[4, i] = ade(Y - corr, y)
        out[5, i] = endpoint(Y, y)
    # All frozen arms consume this same prediction, probability vector and
    # kept order. Only scalar losses leave the window operation.
    errors = {}
    for name in ARM_ORDER:
        if name == 'N6-1se' and 'N6_1se' not in a:
            continue
        metrics = arm_metrics(prediction, a, e, y, name, formal=packing == 'formal')
        if metrics is not None:
            errors[name] = tuple(metrics[k] for k in ERROR)
    return out, errors


def arm_arrays(a, parts):
    names = [name for name in ARM_ORDER if name != 'N6-1se' or 'N6_1se' in a]
    missing = (math.nan,)*len(ARM_ERRORS)
    block = np.array([[p.get(name, missing) for _,p in parts] for name in names], dtype=np.float64)
    result = dict(arm_names=np.asarray(names, dtype='U16'))
    for index, column in enumerate(ARM_ERRORS):
        result[column] = block[:, :, index]
    for key in CG_KEYS.values():
        for column in (key+'_acted', 'x_'+key+'_score'):
            result[column] = a[column]
    return result


def top_losses(arrays):
    values = arrays['arms']
    return {str(name): values[i] for i,name in enumerate(arrays['arm_names'])}


def fork_map(function, tasks, workers):
    if workers == 1:
        return [function(t) for t in tasks]
    with get_context('fork').Pool(workers) as pool:
        return pool.map(function, tasks, chunksize=8)


def open_ledgers(refs, windows, packing, named):
    from wfledger.ledger import Ledger
    out = {}
    for s in SYSTEMS:
        ref = refs[str(s)]
        need(named is None or ref['index_sha256'] == named[str(s)], 'ledger is not the one the package was built from')
        led = out[s] = Ledger(ref['index_dir'], ref['index_sha256'])
        need(led.header['packing'] == packing and led.header['model']['seed'] == s, 'ledger packing or seed differs')
        need([w['window_id'] for w in led.windows] == [w['window_id'] for w in windows], 'ledger windows differ from the package')
        day = {}
        for w, m in zip(windows, led.windows):
            need(day.setdefault(w['vehicle_day'], m['vehicle_day']) == m['vehicle_day'], 'vehicle-day grouping differs from the ledger')
        need(len(set(day.values())) == len(day), 'vehicle-day grouping differs from the ledger')
    return out


def load_delta(ref):
    need(sha_file(ref['path']) == ref['sha256'], 'Delta_MTR lock digest differs')
    lock = json.loads(Path(ref['path']).read_bytes())
    need(sorted(lock['seeds']) == sorted(str(s) for s in SYSTEMS), 'Delta_MTR lock does not hold the three seeds')
    value = lock['delta_mtr_mm']
    need(repr(value) == lock['delta_mtr_mm_repr'] and math.isfinite(value) and value > 0
         and value == 0.01 * (sum(lock['seeds'][str(s)]['mean_mm'] for s in SYSTEMS) / 3.0), 'Delta_MTR lock value')
    return value


# ---------------------------------------------------------------------------------------------------- statistics
def label_table(rows, offsets, scalars, arms):
    table = {}
    for e, row in enumerate(rows):
        ids = set(row['arms'].values()) | set(row['s_menu'])
        for part in ('p_del', 'g_direct'):
            for v in (row[part] or {}).values():
                ids.update([v] if isinstance(v, str) else v)
        values = {}
        for aid in ids:
            kind, _, j = aid.partition(':')
            values[aid] = float(scalars[{'a': 0, 'b': 4}[kind], offsets[e] + int(j)]) if j else float(arms[aid][e])
        table[row['key']] = values
    return table


def signed(x):
    return '%+.3f' % x


def sentences(tables, days, recordings, delta):
    out = {'header': 'Held-out population: %d eligible vehicle-days, %d recordings' % (days, recordings),
           'delta': 'Delta_MTR = %.3f mm (1%% of MTR development native error; an operational reference, not a practical-effect threshold)' % delta, 'endpoints': {}}
    for name, worse in (('N6-C-med', 'N6'), ('S-N6', 'S'), ('S-C-med', 'S')):
        t = tables[name]
        avg, per = t['average'], [t[str(s)]['point'] for s in SYSTEMS]
        e = out['endpoints'][name] = {'role': {'N6-C-med': 'primary', 'S-N6': 'key secondary', 'S-C-med': 'descriptive'}[name]}
        g = avg['point']
        if g is None or any(p is None for p in per):
            e['text'] = 'NA: ' + str(avg['integrity_error'] or avg['status'])
            continue
        suffix = '' if g > 0 else ' (no difference)' if g == 0 else ' (error was higher under %s)' % worse
        a, b, c = map(signed, per)
        if name == 'N6-C-med':
            e['text'] = ('Across the %d eligible held-out vehicle-days (%d recordings%s), the frozen N6 policy changed three-second Top-1 ADE relative to the frozen, '
                         'development-fitted speed-stratified calibration by a signed gain of %s mm (calibration error minus N6 error; positive means lower error under N6), '
                         'the mean of three separately trained systems (%s, %s, %s mm), each a day-equal mean; this describes these recordings and is not an estimate for '
                         'unseen vehicles, dates or cities%s.') % (days, recordings, ', one per day' if days == recordings else '', signed(g), a, b, c, suffix)
        elif name == 'S-N6':
            e['text'] = ('On the same vehicle-days, the frozen S policy changed three-second Top-1 ADE relative to frozen N6 by a signed gain of %s mm (N6 error minus S '
                         'error; positive means lower error under S; systems %s, %s, %s mm)%s.') % (signed(g), a, b, c, suffix)
        else:
            e['numbers_mm'] = {'average': signed(g), 'systems': [a, b, c], 'suffix': suffix.strip()}
        d, v = avg['day'], avg['cluster']
        if d['usable'] and v['usable']:
            e['bands'] = ('Two nominal 98.75%% bands, unvalidated for this contrast and neither confidence intervals nor significance tests, were [%s,%s] mm '
                          '(city-stratified day resampling) and [%s,%s] mm (vehicle-ID/date clustering).') % tuple(map(signed, (d['low'], d['high'], v['low'], v['high'])))
            e['positions'] = [x['text'] for x in avg['interpretation']]
        elif d['usable'] or v['usable']:
            band = d if d['usable'] else v
            e['bands'] = '[%s,%s] mm; %s' % (signed(band['low']), signed(band['high']), avg['band_label'])
            e['positions'] = [avg['single_band_note'], avg['single_band_limit']]
        else:
            e['bands'] = 'no band: ' + '; '.join(d['reasons'] + v['reasons'])
    return out


def statistics(rows, unavailable, scores, delta, controls=None):
    """Everything that needs no label any more: from rows, scalars and the locked Delta."""
    import postlabel_analysis_mtr as PA
    import stat_inference as SI
    need(PA.DELTA is None and PA.day.SYSTEMS == SYSTEMS, 'statistics module state')
    PA.DELTA = delta
    prelabel = {s: {'windows': rows[s], 'unavailable': set(unavailable[str(s)])} for s in SYSTEMS}
    labels = {s: label_table(rows[s], *scores[s]) for s in SYSTEMS}
    out = PA.analyze(prelabel, labels, SI, {name: (0., delta) for name in PA.THETA})
    tables = {name: {str(k): v for k, v in t.items()} for name, t in out.pop('tables').items()}
    first = rows[SYSTEMS[0]]
    days, recordings = len({(r['city'], r['vehicle_day']) for r in first}), len({r['recording'] for r in first})
    result = dict(delta_mtr_mm=delta, windows=len(first), days=days, recordings=recordings, tables=tables, bundles=out['bundles'],
                  cluster_fallbacks=out['cluster_fallbacks'], sentences=sentences(tables, days, recordings, delta))
    if controls is not None:
        result['descriptive'] = controls
    return result


def read_scores(root, scores_sha256):
    root = Path(root)
    raw = (root / 'SCORES.json').read_bytes()
    need(sha_bytes(raw) == scores_sha256, 'sealed scores digest differs')
    man = json.loads(raw)
    for rel, want in man['files'].items():
        need(sha_file(root / rel) == want, 'sealed score file differs: ' + rel)
    rows = json.loads((root / 'scores/rows.json').read_bytes())
    scores, packed = {}, {}
    for s in SYSTEMS:
        with np.load(root / ('scores/formal_%d.npz' % s), allow_pickle=False) as z:
            scores[s] = (z['offsets'], z['scalars'], top_losses(z))
    controls = None
    if man.get('cg_keys'):
        from compare_n import control_tables
        packed['formal'] = {s:scores[s][2] for s in SYSTEMS}
        if 'scores/certificate_%d.npz' % SYSTEMS[0] in man['files']:
            packed['certificate'] = {}
            for s in SYSTEMS:
                with np.load(root / ('scores/certificate_%d.npz' % s), allow_pickle=False) as z:
                    packed['certificate'][s] = top_losses(z)
        mask = json.loads((root / 'scores/mask.json').read_bytes())
        missing = set(mask['mismatch_windows'])
        axis = rows[str(SYSTEMS[0])]
        controls = control_tables(axis, [r['key'] not in missing for r in axis], packed)
    return man, {s: rows[str(s)] for s in SYSTEMS}, scores, controls


# ---------------------------------------------------------------------------------------------------- main
def run(cfg_path, cfg_sha, priv, state, *, policy=None, rehearsal_only=False):
    raw = Path(cfg_path).read_bytes()
    need(sha_bytes(raw) == cfg_sha, 'config digest differs')
    cfg = json.loads(raw)
    need(cfg['mode'] in ('real', 'rehearsal', 'statistics'), 'mode')
    if rehearsal_only:
        need(cfg['mode'] == 'rehearsal', 'rehearsal mode required')
    check_code(cfg['code_sha256sums'])
    sys.path.insert(0, str(HERE))
    priv.event('code_checked', mode=cfg['mode'])
    if cfg['mode'] == 'statistics':
        man, rows, scores, controls = read_scores(**cfg['from'])
        state['results'] = priv.write('RESULTS.json', statistics(rows, man['unavailable'], scores, man['delta_mtr_mm'], controls))
        return 0
    import ho7b_join_reader as RD
    split_inputs = False
    if cfg['mode'] == 'real':
        need(REAL is not None, 'real mode is not released')
        binding, package_sha = RD.Binding(**REAL['binding']), REAL['package_manifest_sha256']
        need(cfg['delta_lock']['sha256'] == REAL['delta_lock_sha256'], 'Delta_MTR lock is not the released one')
    else:
        b = json.loads(Path(cfg['standin_binding']).read_bytes())
        need(b.get('standin_root') and b['heldout_h5_sha256'] != HELDOUT_H5, 'a rehearsal must use stand-ins')
        binding, package_sha = RD.Binding(**b), cfg['package_manifest_sha256']
        split_inputs = rehearsal_inputs(cfg, binding)
    man, windows, systems = load_package(cfg['package'], package_sha)
    need(binding.a1_manifest_sha256 == package_sha, 'reader binding names another package')
    if split_inputs:
        need(man['mode'] == 'real' and man['labels_read'] is False, 'expected frozen label-free apply')
        for s in SYSTEMS:
            key = str(s)
            need(man['bindings']['seeds'][key]['ledger'] == man['ledgers'][key] ==
                 cfg['formal'][key]['index_sha256'], 'apply package and formal index differ')
    state['package'] = package_sha
    delta = load_delta(cfg['delta_lock'])
    formal = open_ledgers(cfg['formal'], windows, 'formal', man['ledgers'])
    certificates = open_ledgers(cfg['certificate'], windows, 'certificate', None)
    if split_inputs:
        for led in (*formal.values(), *certificates.values()):
            need(all(not (led.directory.parent / w['file']).is_symlink() for w in led.windows),
                 'redirected ledger shard')
    need(all(formal[s].header['model'] == certificates[s].header['model'] for s in SYSTEMS), 'formal and certificate model identities differ')
    n, workers = len(windows), int(cfg['workers'])
    need(n == 4817, 'held-out window count')
    _JOB.update(systems=systems, ledgers=formal, certificates=certificates, windows=windows)
    import stat_inference as SI
    import supplement_n6 as SN
    import compare_n as comp
    import join_o
    packings = join_o.PACKINGS
    speeds = join_o.prepare(windows, systems, formal, policy)
    _JOB['top1'] = {p: {s: SN.Top1Store([len(w['actions']) for w in formal[s].windows], FRAMES) for s in SYSTEMS} for p in packings}
    rows = {}
    for s in SYSTEMS:
        rows[s] = fork_map(prelabel_window, [(s, e) for e in range(n)], workers)
        fork_map(certificate_window, [(s, e) for e in range(n)], workers)
        priv.event('prelabel_system', system=s)
    priv.write('identity.json', dict(config_sha256=cfg_sha, code_sha256sums=cfg['code_sha256sums'], package=package_sha, delta_lock=cfg['delta_lock']['sha256'],
                                     formal=man['ledgers'], certificate={k: v['index_sha256'] for k, v in (cfg.get('certificate') or {}).items()}, workers=workers))
    priv.event('prelabel_done', windows=n)
    # ---- the one label read
    rc, keys = cfg['reader'], [w['label_key'] for w in windows]
    log = state['log'] = RD.AccessLog(rc['access_log'])
    reader = state['reader'] = RD.LabelReader.heldout(
        h5_path=rc['h5'], cache_dir=rc['cache_dir'], cache_windows_sha256=rc['cache_windows_sha256'], keys=keys, approval_path=rc['approval_path'],
        approval_sha256=rc['approval_sha256'], release_path=rc['release_path'], release_sha256=rc['release_sha256'], access_log=log, pc_time=rc['pc_time'], binding=binding)
    priv.event('reader_checked')
    state['opened'] = True
    reader.open()
    traj, mask = reader.read(keys)
    state['windows_read'] = reader.windows_read
    reader.close()
    priv.event('labels_read', windows=state['windows_read'])
    if not state['windows_read'] == n == len(traj) == len(mask):
        raise RuntimeError('read count differs from the package')
    y = np.asarray(traj[:, :FRAMES, :2], dtype=np.float64)
    valid = np.asarray(mask, dtype=bool).all(axis=1) & np.isfinite(y).all(axis=(1, 2))
    _JOB.update(y=y, valid=valid)
    files = {'scores/rows.json': priv.write('scores/rows.json', {str(s): rows[s] for s in SYSTEMS}),
             'scores/mask.json': priv.write('scores/mask.json', dict(windows=n, mismatch=int((~valid).sum()), mismatch_windows=[windows[i]['window_id'] for i in np.flatnonzero(~valid)]))}
    scores, packed = {}, {}
    for packing in packings:
        packed[packing] = {}
        for s in SYSTEMS:
            parts = fork_map(losses_window, [(s, e, packing) for e in range(n)], workers)
            offsets = np.concatenate([[0], np.cumsum([p.shape[1] for p, _ in parts])]).astype(np.int64)
            scalars = np.concatenate([p for p, _ in parts], axis=1)
            fields = arm_arrays(systems[s], parts)
            arms = packed[packing][s] = top_losses(fields)
            rel = 'scores/%s_%d.npz' % (packing, s)
            files[rel] = priv.arrays(rel, dict(offsets=offsets, scalars=scalars, scalar_names=np.array(SCALARS), **fields))
            if packing == 'formal':
                scores[s] = (offsets, scalars, arms)
            priv.event('losses', packing=packing, system=s)
    state['scores'] = priv.write('SCORES.json', dict(schema='cl829-mtr-heldout-scores-v1', descriptive_fields=DESCRIPTIVE, files=files, unavailable=man['unavailable'], delta_mtr_mm=delta, package=package_sha, cg_keys=CG_KEYS))
    priv.event('scores_sealed')
    controls = comp.control_tables(windows, valid, packed)
    state['results'] = priv.write('RESULTS.json', statistics(rows, man['unavailable'], scores, delta, controls))
    priv.event('results_written')
    extra = {}
    try:                                            # nothing here can touch what is sealed above, and a failure is only recorded
        extra = SN.run(_JOB, ade, rows, packings, workers, priv.arrays, priv.event, SI)
        priv.write('SUPPLEMENT_N6.json', dict(extra, scores_sha256=state['scores']))
    except Exception as exc:                                                                              # noqa: BLE001
        priv.event('supplement_n6_missing', packing='all', reason=type(exc).__name__)
    try:
        join_o._supplement(priv, state['scores'], files, speeds, packings, workers,
                           extra.get('files', {}), controls, cfg['mode'])
    except Exception as exc:
        priv.event('supplement_missing', reason=type(exc).__name__)
    priv.event('supplements_done')
    return 0


def main(argv, *, policy=None, rehearsal_only=False):
    if len(argv) != 4 or not all(Path(a).is_absolute() for a in (argv[1], argv[3])) or not re.fullmatch('[0-9a-f]{64}', argv[2]):
        return 2
    priv = Private(argv[3])
    for fd, name in ((1, 'stdout.txt'), (2, 'stderr.txt')):
        new = os.open(str(priv.root / name), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        os.dup2(new, fd)
        os.close(new)
    state = dict(reader=None, log=None, opened=False, windows_read=0, package=None, scores=None, results=None)
    try:
        code = run(argv[1], argv[2], priv, state, policy=policy, rehearsal_only=rehearsal_only)
    except Exception as exc:                                                                              # noqa: BLE001
        code = 3 if state['opened'] else 2
        priv.write('failure.json', {'class': type(exc).__name__, 'reason': str(exc), 'trace': traceback.format_exc()})
    finally:
        _JOB.clear()
    if state['reader'] is not None:
        state['reader'].close()
    priv.write('PUBLIC.json', dict(windows_read=state['windows_read'], package_manifest_sha256=state['package'], scores_sha256=state['scores'], results_sha256=state['results']))
    if state['log'] is not None and state['log'].entry is not None:
        state['log'].finish(state['windows_read'], code)
    priv.event('exit', code=code)
    return code


if __name__ == '__main__':
    # -I runs this file as __main__. The original helper modules share this exact job.
    sys.modules['join_mtr'] = sys.modules[__name__]
    sys.exit(main(sys.argv))
