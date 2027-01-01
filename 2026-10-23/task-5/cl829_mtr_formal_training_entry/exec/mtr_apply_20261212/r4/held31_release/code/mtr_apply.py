"""CL829 item 16, step before the label join: apply the three frozen MTR fits and the first-round final policies to a window set, label-free.

usage: python -I -B mtr_apply.py CONFIG CONFIG_SHA256 PRIVATE_ROOT          (all absolute paths; standard streams are redirected into PRIVATE_ROOT)
Order:
  1 PRIVATE_ROOT is created (must not exist); config digest; every code file against SHA256SUMS; every declared input by digest.
  2 read boundary (read_isolation_retry.restrict): from here the process can open only the declared inputs, its code and the runtime.
  3 windows: attributes, MTR inputs and the identity index agree; 31-slot features from history.npz.
  4 per seed: formal ledger, frozen handoff, actions.apply_system including CG(F0) and CG_S, and first_round_refs.apply.
  5 the package join_mtr.py reads, in the ledger's window order; PACKAGE.json is written last, so a stopped run leaves no package.
No label path exists in this program.  exit: 0 package written; 2 refused or failed (reason only in PRIVATE_ROOT/failure.json)."""
import hashlib
import json
import math
import os
import re
import sys
import time
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
SYSTEMS = (20261006, 20261007, 20261008)
SCHEMA, CONFIG_SCHEMA = 'cl829-mtr-apply-v1', 'cl829-mtr-apply-config-v1'
REAL = dict(
    split='heldout',
    inputs='07f444f87d8cbf51133cb3c761e83c8fbe9c88837d10ea3ec71c8a68cf89b381',
    attributes='c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430',
    identity_index='40c661ea829429413caf06fe74c62fb23750c2ecc31aee76de01eb31e3d53400',
    approval='b19d523704ad390df2ccc82803355e0bb2917c8897d21c59cb6eab2550682a69',
    references=None,
    ledgers={'20261006': None, '20261007': None, '20261008': None},
    receipts={
        '20261006': 'b9425912d4ece4e01fca01750456e3cd451954cf66eef7fb762c5e7f3b5481f3',
        '20261007': 'bbb648a983ea5697ca8f710dc4fa1b6e6ec81f3ae1d35586496e5392a93fd3f5',
        '20261008': '9c3440d20dc6442d0424be7daa072628a9ff51223da2ee77f3756f98b04c98eb',
    })
FORBIDDEN_MODULES = ('h5py', 'cl449.truth', 'cl449.worker', 'cl449.supervisor', 'cl449.fitcore', 'join_mtr', 'ho7b_join_reader', 'postlabel_analysis_mtr', 'cl131', 'stat_inference')
ENTRY_VERSION = 'cl829-mtr-blindfit-1.1-cg'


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
    """JSON without NaN or infinity literals."""
    import numpy as np
    if isinstance(v, dict):
        return {str(k): strict(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [strict(x) for x in v]
    if isinstance(v, np.ndarray):
        return strict(v.tolist())
    if isinstance(v, np.generic):
        return strict(v.item())
    if isinstance(v, float) and not math.isfinite(v):
        return 'NaN' if math.isnan(v) else ('Infinity' if v > 0 else '-Infinity')
    return v


class Private:
    def __init__(self, root):
        self.root = Path(root)
        self.root.mkdir(mode=0o700)
        (self.root / 'scratch').mkdir(mode=0o700)

    def event(self, step, **detail):
        with (self.root / 'events.jsonl').open('a', encoding='utf-8') as f:
            f.write(json.dumps({'t': round(time.time(), 3), 'step': step, **detail}, sort_keys=True) + '\n')

    def write(self, rel, value):
        data = (json.dumps(strict(value), ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode('utf-8')
        with (self.root / rel).open('xb') as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        return sha_bytes(data)


def check_code(want):
    raw = (HERE / 'SHA256SUMS').read_bytes()
    need(sha_bytes(raw) == want, 'code manifest digest differs')
    table = dict(reversed(line.split('  ', 1)) for line in raw.decode().splitlines())
    found = {p.relative_to(HERE).as_posix() for p in HERE.rglob('*') if p.is_file()} - {'SHA256SUMS'}
    need(found == set(table), 'code folder holds other files')
    for rel, digest in table.items():
        need(sha_file(HERE / rel) == digest, 'code file differs: ' + rel)


def only_code_on_path():
    need(sys.flags.isolated and sys.flags.dont_write_bytecode, 'run under python -I -B')
    prefixes = tuple(str(Path(p).resolve()) for p in {sys.prefix, sys.base_prefix, sys.exec_prefix})
    sys.path[:] = [str(HERE)] + [p for p in sys.path if p and str(Path(p).resolve()).startswith(prefixes)]


def read(entry):
    data = Path(entry['path']).read_bytes()
    need(sha_bytes(data) == entry['sha256'], 'digest differs: ' + Path(entry['path']).name)
    return data


# ---------------------------------------------------------------------------------------------------- configuration
def load_config(path, digest):
    raw = Path(path).read_bytes()
    need(sha_bytes(raw) == digest, 'config digest differs')
    cfg = json.loads(raw)
    need(cfg['schema'] == CONFIG_SCHEMA and cfg['mode'] in ('rehearsal', 'real') and sorted(cfg['systems']) == [str(s) for s in SYSTEMS], 'config schema, mode or systems')
    return cfg


def check_inputs(cfg):
    """Every declared file by digest before anything is parsed further; returns the roots the run may read."""
    real = cfg['mode'] == 'real'
    inp = cfg['inputs']
    files = [cfg['attributes'], cfg['references']] + [cfg['systems'][str(s)][k] for s in SYSTEMS for k in ('binding', 'handoff', 'receipt')]
    files += [dict(path=os.path.join(inp['dir'], 'RECEIPT.json'), sha256=inp['receipt_sha256']), dict(path=os.path.join(inp['dir'], 'WINDOWS.jsonl'), sha256=inp['windows_sha256']),
              dict(path=os.path.join(cfg['identity_index']['dir'], 'INDEX.json'), sha256=cfg['identity_index']['sha256'])]
    files += [dict(path=os.path.join(cfg['systems'][str(s)]['ledger']['index_dir'], 'INDEX.json'), sha256=cfg['systems'][str(s)]['ledger']['index_sha256']) for s in SYSTEMS]
    if real:
        need(REAL is not None, 'real mode is not released')
        files.append(cfg['approval'])
        got = dict(split='heldout', inputs=inp['windows_sha256'], attributes=cfg['attributes']['sha256'], identity_index=cfg['identity_index']['sha256'],
                   references=cfg['references']['sha256'], approval=cfg['approval']['sha256'], ledgers={str(s): cfg['systems'][str(s)]['ledger']['index_sha256'] for s in SYSTEMS},
                   receipts={str(s): cfg['systems'][str(s)]['receipt']['sha256'] for s in SYSTEMS})
        need(got == REAL, 'an input is not the released one')
    for f in files:
        need(Path(f['path']).is_absolute() and Path(f['path']).is_file() and sha_file(f['path']) == f['sha256'], 'missing input or digest differs: ' + Path(f['path']).name)
    receipt = json.loads(Path(inp['dir'], 'RECEIPT.json').read_bytes())
    need(receipt['status'] == 'PASS' and receipt['labels_read'] is False and receipt['future_written'] is False and receipt['windows_jsonl_sha256'] == inp['windows_sha256'], 'input build receipt')
    need((receipt['split'] == 'heldout') is real, 'the input split does not belong to this mode')
    roots = [Path(f['path']) for f in files] + [Path(inp['dir']), Path(cfg['references']['assets_dir'])]
    roots += [Path(cfg['systems'][str(s)]['ledger']['index_dir']).parent for s in SYSTEMS]
    for probe in cfg['denied_probes']:
        p = Path(probe).resolve()
        need(p.is_file() and not any(r.resolve() == p or r.resolve() in p.parents for r in roots), 'a denied probe lies inside the declared inputs')
    need(bool(cfg['denied_probes']), 'no denied probe')
    return roots


def fit_receipt(raw, system, real):
    r = json.loads(raw)
    need((r['status'], r['exit_status'], r['system'], r['entry_version']) == ('SUCCESS', 0, system, ENTRY_VERSION) and (r['h5_sha256'] is not None) is real, 'fit receipt: %d' % system)
    return r


# ---------------------------------------------------------------------------------------------------- one seed
def ledger_row(actions, kind, slot, candidate):
    hit = [i for i, a in enumerate(actions) if a['kind'] == kind and a['slot'] == slot and (kind == 'D' or a['candidate'] == candidate)]
    need(len(hit) == 1, 'a policy names an action that is not in the ledger')
    return hit[0]


def policy_rows(np, fields, led, deletion):
    """First-round action fields -> ledger action rows (-1 = no action)."""
    out = np.full(len(led.actions), -1, dtype=np.int64)
    for e in np.flatnonzero(fields['acted']):
        out[e] = ledger_row(led.actions[e], 'D' if deletion else 'R', int(fields['slot'][e]), int(fields['candidate_index'][e]))
    return out


def flags(np, n, match):
    """Selected windows of one W control; None (too few candidates) -> no window and an 'unavailable' entry."""
    out = np.zeros(n, dtype=bool)
    if match is None:
        return out, False
    out[np.asarray(match, dtype=np.int64)] = True
    return out, True


def recording_match(np, match):
    if not match['recording_match_available']:
        return None
    parts = [m['selected'] for m in match['recordings'].values() if len(m['selected'])]
    return np.concatenate(parts) if parts else np.zeros(0, dtype=np.int64)


def seed_arrays(np, win, led, act, arrays):
    """The arrays join_mtr.py reads, plus the x_ arrays it ignores, in window_id order."""
    n, unavailable = win.n, []
    a = {'S0': act['S0'], 'C_med': act['C_med'], 'N6': act['N6']['output'], 'N6_step': act['N6']['ungated_step'], 'S': act['S']['output'], 'M1': act['M1']['output'],
         'M2': act['M2']['output'], 'N6_acted': act['N6']['acted'], 'S_acted': act['S']['acted'], 'S_best': act['S']['ungated_row']}
    for label, key in (('CG(F0)', 'CG_F0'), ('CG_S', 'CG_S')):
        a[key] = act[label]['output']
        a[key + '_acted'] = act[label]['acted']
        a['x_' + key + '_score'] = act[label]['score']
    if act['N6_1se'] is None:
        unavailable.append('N6-1se')
    else:
        a['N6_1se'], a['x_N6_1se_acted'] = act['N6_1se']['output'], act['N6_1se']['acted']
    for control, match in (('N6', act['W_N6']), ('S', act['W_S'])):
        for which, chosen in (('system', match['system']['selected']), ('recording', recording_match(np, match))):
            a['W%s_%s' % (control, which)], ok = flags(np, n, chosen)
            if not ok:
                unavailable.append('W-%s-%s' % (control, which))
    refs = act['references']
    a['P_del'], a['G_direct'] = policy_rows(np, refs['P_del'], led, True), policy_rows(np, refs['G_direct'], led, False)
    for name in ('H_cv', 'H_cv_tau0', 'G_direct_forced'):
        a['x_' + name] = policy_rows(np, refs[name], led, False)
    a.update(x_P_diff=act['P_diff'], x_quintile=act['cells']['quintile'].astype(np.int64), x_L_band=np.asarray(act['cells']['L_band'], dtype=np.int64), x_N6_score=act['N6']['score'],
             x_S_score=act['S']['score'], x_M2_score=act['M2']['score'], x_M2_acted=act['M2']['acted'], x_M2_donor=act['M2']['mapping'], x_calibration_fallback=act['calibration_fallback'])
    tables = dict(W={k: dict(system={x: m['system'][x] for x in ('requested', 'available', 'shortfall')}, recordings_short=sum(r['selected'] is None for r in m['recordings'].values()))
                     for k, m in (('N6', act['W_N6']), ('S', act['W_S']))},
                  cells={k: act['cells'][k] for k in ('cuts', 'counts', 'unavailable', 'status')}, M2=dict(act['M2']['counts'], map_sha256=act['M2']['map_sha256']),
                  n6_pool=act['n6_pool_counts'], s_nonfinite=act['s_nonfinite'], acted={k: int(a[k].sum()) for k in ('N6_acted', 'S_acted', 'CG_F0_acted', 'CG_S_acted')},
                  policies={k: int((a[k] >= 0).sum()) for k in ('P_del', 'G_direct', 'x_H_cv', 'x_H_cv_tau0', 'x_G_direct_forced')})
    for action, tau in (('N6', 'n6.tau'), ('M2', 'm2.ref_n6_tau'), ('S', 's.tau'), ('CG(F0)', 'cg.tau'), ('CG_S', 's.tau')):
        need(np.array_equal(act[action]['acted'], np.isfinite(act[action]['score']) & (act[action]['score'] > arrays[tau][0])), action + ' gate differs from the handoff')
    need(np.array_equal(act['M1']['acted'], act['N6']['acted']), 'M1 gate differs from N6')
    return a, act['A_S']['menus'], unavailable, tables


def check_arrays(np, win, led, a, menus):
    """What the join will demand, checked here while nothing is sealed yet."""
    for e in range(win.n):
        Y, swaps = led.top1[e], led.kind[e] == 2
        corr, best = a['S0'][e] - a['C_med'][e], int(a['S_best'][e])
        ok = Y[0].astype(np.float64).tobytes() == a['S0'][e].tobytes() and (best == -1 or bool(swaps[best]))
        ok = ok and np.array_equal(a['N6'][e], a['C_med'][e] - a['N6_step'][e] if a['N6_acted'][e] else a['C_med'][e])
        ok = ok and np.array_equal(a['S'][e], Y[best].astype(np.float64) - corr if a['S_acted'][e] else a['C_med'][e])
        ok = ok and bool(len(menus[e])) == bool(a['S_acted'][e]) and (not len(menus[e]) or (bool(swaps[menus[e]].all()) and best in menus[e]))
        need(ok, 'package identity fails in window ' + win.window_id[e])
    for name in ('S0', 'C_med', 'N6', 'S', 'N6_step', 'CG_F0', 'CG_S'):
        need(np.isfinite(a[name]).all(), 'non-finite frozen arm: ' + name)


# ---------------------------------------------------------------------------------------------------- main
def run(cfg_path, cfg_sha, priv, state):
    cfg = load_config(cfg_path, cfg_sha)
    check_code(cfg['code_sha256sums'])
    only_code_on_path()
    real, workers, scratch = cfg['mode'] == 'real', int(cfg['workers']), priv.root / 'scratch'
    roots = check_inputs(cfg)
    priv.event('inputs_checked', mode=cfg['mode'])
    import numpy as np
    import torch  # noqa: F401                                                       loaded before the boundary
    import cl240_core as C
    import cl259_core as core
    import first_round_refs as FR
    import handoff as HO
    import load_heldout as LH
    import mtr_windows as MW
    from actions import Batch, apply_system
    from cl162 import core as PC, features_v1 as FV
    from cl449.inputs import s0_summary
    from read_isolation_retry import restrict
    from wfledger import history as HC, ledger as LG, storage as ST
    need(FV.K == PC.K == C.K == LG.K == 31, 'slot count')
    runtime = [Path(sys.prefix), Path(sys.base_prefix), Path('/usr/lib'), Path('/lib'), Path('/dev/urandom'), Path('/etc/ld.so.cache')]
    abi = restrict([HERE, Path(cfg_path), *roots, *runtime], priv.root, scratch)
    for probe in cfg['denied_probes']:
        try:
            Path(probe).read_bytes()
        except PermissionError:
            continue
        raise Refused('a denied probe was readable')
    PC.setup_torch(PC.Config(device='cpu', threads=4))
    priv.event('boundary', landlock_abi=abi)

    refs = json.loads(read(cfg['references']))
    attributes = LH.read_attributes(read(cfg['attributes']))
    metas = MW.load_inputs(FV, ST, cfg['inputs']['dir'], cfg['inputs']['windows_sha256'])
    win = MW.Windows(PC, FV, ST, metas, attributes, workers, scratch)
    identity = HC.load_cache_index(cfg['identity_index']['dir'], cfg['identity_index']['sha256'])
    for r in identity['windows']:
        m = metas.get(r['window_id'])
        need(m is not None and r['key'] == m['window_key'] and [s for s in r['slot_ids'] if s is not None] == [s for s in m['slot_ids'] if s is not None]
             and r['candidate_ids'] == m['cand_ids'] and r['vehicle_day'] == attributes[MW.label_key(r['key'])][1], 'identity index differs from the inputs')
    need(len(identity['windows']) == len(metas), 'identity index covers other windows')
    dates, vehicles = [], []
    for r in win.rows:
        m = re.fullmatch(r'(\d{4}\.\d{2}\.\d{2})\.\d{2}\.\d{2}\.\d{2}_(veh-[A-Za-z0-9-]+)', r['recording_id'])
        need(m is not None, 'recording name without a date and a vehicle')
        dates.append(m.group(1).replace('.', '-'))
        vehicles.append(m.group(2))
    batch = Batch(tuple(win.window_id), *(tuple(r[k] for r in win.rows) for k in ('recording_id', 'vehicle_day', 'city')), tuple(vehicles), tuple(dates), win.v0, win.L)
    context = win.context(FV)
    priv.event('windows', windows=win.n, replaceable=win.n_repl, feature_rows=win.n_oi)

    order, results, bindings = None, {}, {}
    for s in SYSTEMS:
        entry = cfg['systems'][str(s)]
        led = MW.SeedLedger(LG, C, s0_summary, win, entry['ledger'], s, real, cfg['inputs']['windows_sha256'], cfg['identity_index']['sha256'], workers, scratch)
        need(order in (None, led.order), 'the seeds do not hold the windows in one order')
        order = led.order
        need([a for acts in led.actions for a in acts] == (results[SYSTEMS[0]]['actions'] if results else [a for acts in led.actions for a in acts]), 'the seeds hold different actions')
        F0 = np.column_stack([context, led.S0S[win.repl_eval]])
        need(F0.shape == (win.n_repl, 36) and np.isfinite(F0).all(), 'F0')
        receipt, binding_raw = fit_receipt(read(entry['receipt']), s, real), read(entry['binding'])
        need(receipt['binding_sha256'] == entry['binding']['sha256'] and receipt['handoff_sha256'] == entry['handoff']['sha256'], 'receipt names another binding or handoff: %d' % s)
        fit = json.loads(binding_raw)
        arrays, ident, _ = HO.load(read(entry['handoff']), receipt['handoff_sha256'])
        model = led.ledger.header['model']
        need(ident['entry_version'] == ENTRY_VERSION and ident['system'] == fit['system'] == s and (ident['mode'] == 'real') is real and ident['f0_columns'] == MW.f0_names(FV)
             and ident['code_manifest_sha256'] == receipt['code_manifest_sha256'] and ident['binding_sha256'] == receipt['binding_sha256'], 'handoff identity: %d' % s)
        need(ident['checkpoint']['sha256'] == fit['inputs']['checkpoint_sha256'] == model['checkpoint_sha256'] and ident['checkpoint']['run_id'] == fit['inputs']['run_id'] == model['run_id'],
             'the ledger and the fit come from different checkpoints: %d' % s)
        before = {k: sha_bytes(v.tobytes()) for k, v in arrays.items()}
        act, _ = apply_system(batch, arrays, F0, led.Y0, led.accessor, core, PC)
        need({k: sha_bytes(v.tobytes()) for k, v in arrays.items()} == before, 'handoff values changed during apply')
        act['references'] = FR.apply(win, s, refs['systems'][str(s)], PC, asset_root=Path(cfg['references']['assets_dir']))
        a, menus, unavailable, tables = seed_arrays(np, win, led, act, arrays)
        check_arrays(np, win, led, a, menus)
        # Carry the registered full-window anchor speeds onto the same ledger permutation.
        a['axis'] = np.asarray(win.window_id, dtype=str)
        a['F0'] = np.full((win.n, 36), np.nan, dtype=np.float64)
        a['F0'][:, 20] = win.v0
        a['F0'][win.repl_eval] = F0
        results[s] = dict(arrays=a, menus=menus, unavailable=unavailable, tables=tables, actions=[x for acts in led.actions for x in acts])
        bindings[str(s)] = dict(ledger=entry['ledger']['index_sha256'], handoff=receipt['handoff_sha256'], fit_receipt=entry['receipt']['sha256'], fit_binding=receipt['binding_sha256'],
                                checkpoint=model['checkpoint_sha256'], parameters=before)
        priv.event('seed', system=s, unavailable=unavailable)

    # ---- the package, in the ledger's order
    position = {w: e for e, w in enumerate(win.window_id)}
    perm = np.array([position[w] for w in order], dtype=np.int64)
    inverse = np.empty(win.n, dtype=np.int64)
    inverse[perm] = np.arange(win.n)
    pkg = priv.root / 'package'
    pkg.mkdir(mode=0o700)
    ST.json_new(pkg / 'common.json', dict(windows=[dict(window_id=win.window_id[e], label_key=win.rows[e]['label_key'], city=batch.city[e], recording=batch.recording[e], vehicle_day=batch.day[e],
                                                        vehicle=batch.vehicle[e], date=batch.date[e]) for e in perm]))
    files = {'common.json': sha_file(pkg / 'common.json')}
    for s in SYSTEMS:
        out = {k: np.ascontiguousarray(v[perm]) for k, v in results[s]['arrays'].items()}
        donor = out['x_M2_donor']
        out['x_M2_donor'] = np.where(donor >= 0, inverse[donor], -1)
        menus = [np.asarray(results[s]['menus'][e], dtype=np.int64) for e in perm]
        out['menu_offsets'] = np.concatenate([[0], np.cumsum([len(m) for m in menus])]).astype(np.int64)
        out['menu_rows'] = np.concatenate(menus).astype(np.int64)
        ST.npz_new(pkg / ('system_%d.npz' % s), out)
        files['system_%d.npz' % s] = sha_file(pkg / ('system_%d.npz' % s))
    loaded = sorted(m for m in sys.modules if m in FORBIDDEN_MODULES)
    need(not loaded, 'label-side modules are loaded: ' + ', '.join(loaded))
    check_code(cfg['code_sha256sums'])
    body = dict(schema=SCHEMA, mode=cfg['mode'], windows=win.n, files=files, unavailable={str(s): results[s]['unavailable'] for s in SYSTEMS},
                ledgers={str(s): cfg['systems'][str(s)]['ledger']['index_sha256'] for s in SYSTEMS}, tables={str(s): strict(results[s]['tables']) for s in SYSTEMS},
                bindings=dict(config=cfg_sha, code_sha256sums=cfg['code_sha256sums'], inputs=cfg['inputs']['windows_sha256'], identity_index=cfg['identity_index']['sha256'],
                              attributes=cfg['attributes']['sha256'], references=cfg['references']['sha256'], exposure=cfg.get('exposure_sha256'), seeds=bindings), labels_read=False)
    ST.json_new(pkg / 'PACKAGE.json', body)
    state['package'], state['windows'] = sha_file(pkg / 'PACKAGE.json'), win.n
    priv.event('package', sha256=state['package'])
    return 0


def main(argv):
    if len(argv) != 4 or not all(Path(a).is_absolute() for a in (argv[1], argv[3])) or not re.fullmatch('[0-9a-f]{64}', argv[2]):
        return 2
    priv = Private(argv[3])
    for fd, name in ((1, 'stdout.txt'), (2, 'stderr.txt')):
        new = os.open(str(priv.root / name), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        os.dup2(new, fd)
        os.close(new)
    os.environ['TMPDIR'] = str(priv.root / 'scratch')                    # the only folder the read boundary leaves for temporary files
    state = dict(package=None, windows=None)
    try:
        code = run(argv[1], argv[2], priv, state)
    except Exception as exc:                                                                              # noqa: BLE001
        code = 2
        priv.write('failure.json', {'class': type(exc).__name__, 'reason': str(exc), 'trace': traceback.format_exc()})
    priv.write('PUBLIC.json', dict(exit=code, windows=state['windows'], package_sha256=state['package'], mode_labels_read=False))
    priv.event('exit', code=code)
    return code


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
