"""CL268 driver: S0 forward of the WOMD training-split ego records (SPEC_CL268_v1_1.md c887c1f8...).

Subcommands
  inventory  - step 3, CPU.  Per training root (root_id ascending = root_index), every H5 record visited in on-disk
               address order (cl254_train.py lines 195-198); only scenario_id and center_objects_id are opened.  The
               ego record of a scenario is the record whose center_objects_id equals the scenario's sdc_id from the
               root's raw_identity.jsonl (only its scenario_id / sdc_id fields are used).  Writes INDEX_<root_index>.csv
               (ego records, address order) and INVENTORY.json (counts).  No future field, no scenario pickle.
  ckptcheck  - spec 1 'model': the CL250 B0 check of each seed's epoch-100 checkpoint (writes CKPT_CHECK.json).
  run        - step 5 (stage 2).  One pass over the ego records (reading order of cl254_train.py lines 309-325),
               S0 forward once per record per seed (plus the spec 3.1 recheck of the first 200), sealed RECORDS.npz /
               GATE_VALUES.json, open counts / v0 profile / two booleans.

Sealing (spec 4): e, e_mix, u, ADE and anything derived from them only flow 'computed -> saved'.  Every log line is a
JSON object of whitelisted integer / boolean / fixed-string fields; any failure inside run() prints a fixed error code
only (no traceback, no value, no exception text).
"""
import argparse
import hashlib
import importlib
import io
import json
import os
import re
import sys
import time
import warnings
import zipfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl254_train as T  # noqa: E402  (dec, forward_batch, INPUT_FIELDS, TRUTH_FIELDS only)
import cl254_core as K   # noqa: E402  (history_quantities, model_quantities, HIST_NEED)
import cl240_core as C   # noqa: E402
import cl243_core as P   # noqa: E402

GIB = float(1 << 30)
GATE_N = 200
GATE_SPLIT_1 = (128, 72)
GATE_SPLIT_2 = 50
GATE_TOL_M = 1e-3
V0_QS = (0.01, 0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.95, 0.99)
DECILES = tuple(k / 10.0 for k in range(1, 10))
BOUND_CODE = ('cl254_train.py', 'cl254_core.py', 'cl240_core.py', 'cl243_core.py', 'cl244_core.py', 'cl247_core.py')
SHARD_RE = re.compile(r'training-(\d{5})')


# ================================================================================================ logging / stop codes
def emit(ev, **kv):
    """The only output channel: one JSON object per line on stderr."""
    print(json.dumps(dict(ev=ev, **kv), sort_keys=True), file=sys.stderr, flush=True)


def _warn(message, category, filename, lineno, file=None, line=None):  # noqa: ARG001 - no message text is printed
    emit('warning', category=category.__name__)


class Stop(Exception):
    """A spec stop condition.  code is a fixed string; ctx holds integers only."""

    def __init__(self, code, **ctx):
        super().__init__(code)
        self.code = code
        self.ctx = {k: int(v) for k, v in ctx.items()}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def plain(o):
    if isinstance(o, dict):
        return {str(k): plain(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [plain(v) for v in o]
    if isinstance(o, np.bool_):
        return bool(o)
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.floating):
        return float(o)
    if isinstance(o, np.ndarray):
        return plain(o.tolist())
    return o


def dump(path, obj):
    tmp = path + '.part'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(plain(obj), f, indent=1, sort_keys=True)
    os.replace(tmp, path)


def check_files(cfg):
    """Bound code next to this file + tools_sha256 of cfg['tools_dir'] (already on sys.path)."""
    got = {}
    for name in BOUND_CODE:
        got[name] = sha256_file(os.path.join(HERE, name))
        if got[name] != cfg['bound_code_sha256'][name]:
            raise Stop('E108')
    from cl131.common import tools_sha256
    got['tools_sha256'] = tools_sha256()
    if got['tools_sha256'] != cfg['tools_sha256']:
        raise Stop('E109')
    got['cl268_train_womd.py'] = sha256_file(os.path.abspath(__file__))
    return got


def free_bytes(path):
    st = os.statvfs(path)
    return st.f_bavail * st.f_frsize


# ================================================================================================ roots / identities
def load_train_configs(cfg):
    """The training configs of the seeds (spec 1): SHA-checked, train_roots four fields identical."""
    fields = []
    for i, ent in enumerate(cfg['train_configs']):
        if sha256_file(ent['path']) != ent['sha256']:
            raise Stop('E111', config=i)
        with open(ent['path'], encoding='utf-8') as f:
            fields.append(json.load(f)['fields'])
    proj = lambda fl: sorted((r['root_id'], r['artifact_sha256'], int(r['h_count']), r['h5_dir'])  # noqa: E731
                             for r in fl['train_roots']['value'])
    ref = proj(fields[0])
    if any(proj(fl) != ref for fl in fields[1:]):
        raise Stop('E101')
    for key in ('unitraj_root', 'bound_source_sha256', 'bound_import_sha256'):
        if any(fl[key]['value'] != fields[0][key]['value'] for fl in fields[1:]):
            raise Stop('E101')
    if len(ref) != int(cfg['n_roots']) or sum(r[2] for r in ref) != int(cfg['h_count_total']) or \
            len(set(r[0] for r in ref)) != len(ref):
        raise Stop('E102')
    return fields, ref


def roots_of(cfg, ref):
    roots = []
    for ri, (root_id, art, hc, h5_dir) in enumerate(ref):          # ref is sorted: root_id ascending
        m = SHARD_RE.fullmatch(root_id)
        if m is None:
            raise Stop('E103', root_index=ri)
        roots.append({'root_index': ri, 'root_id': root_id, 'artifact_sha256': art, 'h_count': hc,
                      'h5': os.path.join(h5_dir, '0.h5'),
                      'identity': os.path.join(cfg['identity_root'], m.group(1), 'raw_identity.jsonl')})
    return roots


def load_identity(path, ri):
    """scenario_id -> sdc_id from one root's raw_identity.jsonl (successfully converted scenarios)."""
    if not os.path.isfile(path):
        raise Stop('E103', root_index=ri)
    ids = {}
    with open(path, encoding='utf-8') as f:
        for line in f:
            if not line.strip():
                continue
            d = json.loads(line)
            sid, sdc = d['scenario_id'], d['sdc_id']
            if not isinstance(sid, str) or not isinstance(sdc, str) or sid in ids:
                raise Stop('E104', root_index=ri)
            ids[sid] = sdc
    return ids


def address_order(f):
    names = list(f)
    addr = np.array([f.id.links.get_info(nm.encode('utf-8')).u for nm in names], dtype=np.int64)
    order = np.argsort(addr, kind='mergesort')
    return [names[int(i)] for i in order], addr[order]


def index_path(d, ri):
    return os.path.join(d, 'INDEX_%03d.csv' % ri)


# ================================================================================================ inventory (step 3)
def inventory(cfg, out_dir):
    import h5py
    t_all = time.time()
    if os.path.exists(out_dir):
        raise Stop('E110')
    if free_bytes(os.path.dirname(os.path.abspath(out_dir))) < float(cfg['min_free_bytes']):
        raise Stop('E304')
    fchk = check_files(cfg)
    _, ref = load_train_configs(cfg)
    roots = roots_of(cfg, ref)
    os.makedirs(out_dir)
    res = {'started': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'files': fchk, 'fields_opened': ['scenario_id', 'center_objects_id'],
           'identity_fields_used': ['scenario_id', 'sdc_id'], 'roots': []}
    keys = ('records', 'ego_records', 'scenarios', 'scen_ego0', 'scen_ego1', 'scen_no_h5')
    tot = dict.fromkeys(keys, 0)
    for root in roots:
        t0 = time.time()
        ri = root['root_index']
        ids = load_identity(root['identity'], ri)
        ego = {}
        seen = set()
        n = 0
        with h5py.File(root['h5'], 'r') as f, open(index_path(out_dir, ri) + '.part', 'w', encoding='utf-8', newline='') as fo:
            fo.write('group,address\n')
            names, addr = address_order(f)
            for nm, ad in zip(names, addr):
                g = f[nm]
                n += 1
                sid = T.dec(g['scenario_id'][()])
                if sid not in ids:
                    raise Stop('E105', root_index=ri)
                seen.add(sid)
                if T.dec(g['center_objects_id'][()]) != ids[sid]:
                    continue
                ego[sid] = ego.get(sid, 0) + 1
                if ego[sid] >= 2:
                    raise Stop('E106', root_index=ri)
                if ',' in nm or '\n' in nm:
                    raise Stop('E112', root_index=ri)
                fo.write('%s,%d\n' % (nm, int(ad)))
        os.replace(index_path(out_dir, ri) + '.part', index_path(out_dir, ri))
        if n != root['h_count']:
            raise Stop('E107', root_index=ri)
        row = {'root_index': ri, 'root_id': root['root_id'], 'records': n, 'h_count': root['h_count'],
               'ego_records': len(ego), 'scenarios': len(ids), 'scen_ego1': len(ego), 'scen_ego0': len(ids) - len(ego),
               'scen_no_h5': len(set(ids) - seen), 'index_sha256': sha256_file(index_path(out_dir, ri)),
               'seconds': round(time.time() - t0, 1)}
        res['roots'].append(row)
        for k in keys:
            tot[k] += row[k]
        emit('inventory_root', **{k: row[k] for k in ('root_index', 'root_id', 'records', 'h_count', 'ego_records', 'scenarios',
                                                     'scen_ego0', 'scen_ego1', 'scen_no_h5', 'seconds')})
    res['total'] = tot
    res['finished'] = time.strftime('%Y-%m-%d %H:%M:%S %z')
    dump(os.path.join(out_dir, 'INVENTORY.json'), res)
    emit('inventory_done', records=tot['records'], ego_records=tot['ego_records'], scenarios=tot['scenarios'],
         scen_ego0=tot['scen_ego0'], seconds=round(time.time() - t_all, 1))
    return 0


def read_index(index_dir, roots):
    with open(os.path.join(index_dir, 'INVENTORY.json'), encoding='utf-8') as f:
        inv = json.load(f)
    if [(r['root_id'], r['h_count']) for r in inv['roots']] != [(r['root_id'], r['h_count']) for r in roots]:
        raise Stop('E113')
    out = []
    for root, row in zip(roots, inv['roots']):
        p = index_path(index_dir, root['root_index'])
        if sha256_file(p) != row['index_sha256']:
            raise Stop('E113', root_index=root['root_index'])
        with open(p, encoding='utf-8') as f:
            lines = f.read().splitlines()
        if lines[0] != 'group,address':
            raise Stop('E113', root_index=root['root_index'])
        rows = [ln.rsplit(',', 1) for ln in lines[1:]]
        if len(rows) != row['ego_records']:
            raise Stop('E113', root_index=root['root_index'])
        out.append([nm for nm, _ in rows])
    return out


# ================================================================================================ models
def checkpoint_check(seed_cfg):
    """CL250 B0 (spec 1 'model'): terminal completed_finished, 100 checkpoint_complete events ending at epoch 100,
    console counts 0, checkpoint SHA == lineage (and == the spec's value where given)."""
    run_dir = seed_cfg['run_dir']
    name = os.path.basename(run_dir.rstrip('/'))
    runtime = os.path.join(run_dir, 'runtime', name)
    terminal = os.path.join(run_dir, 'job', 'terminal.json')
    out = {'system': int(seed_cfg['system']), 'terminal_exists': os.path.isfile(terminal)}
    if not out['terminal_exists']:
        out['pass'] = False
        return out
    with open(terminal, encoding='utf-8') as f:
        out['state'] = json.load(f).get('state')
    with open(os.path.join(runtime, 'RUN_LINEAGE.jsonl'), 'rb') as f:
        ev = [json.loads(r) for r in f.read().splitlines(keepends=True) if r.endswith(b'\n')]
    ev = [r for r in ev if r.get('kind') == 'checkpoint_complete']
    out['checkpoint_complete'] = len(ev)
    out['last_epoch'] = ev[-1]['epoch'] if ev else None
    pats = ('out of memory', 'Traceback', r'\bnan\b', r'\bkilled\b')
    cnt = dict.fromkeys(pats, 0)
    with open(os.path.join(run_dir, 'job', 'console.log'), errors='replace') as f:
        for line in f:
            for p_ in pats:
                cnt[p_] += len(re.findall(p_, line, flags=re.IGNORECASE))
    out['console_counts'] = cnt
    ok = out['state'] == 'completed_finished' and len(ev) == 100 and out['last_epoch'] == 100 and not any(cnt.values())
    if ok:
        path = ev[-1]['checkpoint_path']
        real = os.path.realpath(path)
        ok = os.path.isfile(path) and (real + os.sep).startswith(os.path.realpath(runtime) + os.sep)
        out['path'] = path
        if ok:
            out['sha256'] = sha256_file(path)
            ok = out['sha256'] == ev[-1]['checkpoint_sha256'] and \
                (seed_cfg.get('expect_ckpt_sha256') in (None, out['sha256']))
    out['pass'] = bool(ok)
    return out


def load_adapters(cfg, fields):
    systems = [int(s['system']) for s in cfg['seeds']]
    if cfg.get('fake_model'):
        mod, cls = cfg['fake_model'].split(':')
        Fake = getattr(importlib.import_module(mod), cls)
        return {s: Fake(s) for s in systems}, {'fake_model': True}
    import torch
    from cl131 import model_adapter as MA
    checks = {}
    for s in cfg['seeds']:
        checks[int(s['system'])] = checkpoint_check(s)
        if not checks[int(s['system'])]['pass']:
            raise Stop('E201', seed=int(s['system']))
    ur = fields[0]['unitraj_root']['value']
    bsrc, bimp = fields[0]['bound_source_sha256']['value'], fields[0]['bound_import_sha256']['value']
    for rel, digest in bsrc.items():
        if sha256_file(os.path.join(ur, rel)) != digest:
            raise Stop('E202')
    bound = dict(bsrc)
    bound.update(bimp)
    for key in ('unitraj/configs/config.yaml', 'unitraj/configs/method/autobot.yaml'):
        if key not in bound:
            raise Stop('E202')
    if not torch.cuda.is_available():
        raise Stop('E203')
    dev = torch.device(cfg['device'])
    free, total = torch.cuda.mem_get_info(dev)
    info = {'device': cfg['device'], 'gpu_name': torch.cuda.get_device_name(dev), 'free_gib_before_load': free / GIB,
            'total_gib': total / GIB, 'checkpoints': checks}
    emit('gpu', device=cfg['device'], gpu_free_gib=round(free / GIB, 2))
    if free / GIB < float(cfg['min_free_gib']):
        raise Stop('E204')
    ad = {}
    for s in cfg['seeds']:
        c = checks[int(s['system'])]
        ad[int(s['system'])] = MA.load_checkpoint_model(ur, bound, c['path'], c['sha256'], cfg['device'], cfg['matmul_precision'])
        if ad[int(s['system'])].identity.get('epoch_completed') != 100:
            raise Stop('E205', seed=int(s['system']))
    info['identity'] = {str(k): v.identity for k, v in ad.items()}
    return ad, info


# ================================================================================================ sealed writer
def write_npz(path, arrays):
    """Byte-deterministic .npz (stored zip, fixed timestamps), readable by numpy.load."""
    tmp = path + '.part'
    with zipfile.ZipFile(tmp, 'w', compression=zipfile.ZIP_STORED, allowZip64=True) as zf:
        for k in sorted(arrays):
            buf = io.BytesIO()
            np.lib.format.write_array(buf, np.ascontiguousarray(arrays[k]), allow_pickle=False)
            zi = zipfile.ZipInfo(k + '.npy', date_time=(1980, 1, 1, 0, 0, 0))
            zi.create_system = 3
            zi.external_attr = 0o600 << 16
            zi.compress_type = zipfile.ZIP_STORED
            zf.writestr(zi, buf.getvalue())
    os.chmod(tmp, 0o600)
    os.replace(tmp, path)


def write_private(path, data):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'wb') as f:
        f.write(data)


# ================================================================================================ run (stage 2)
def _forward_all(ad, items, sizes):
    tr, pr = [], []
    st = 0
    for n in sizes:
        t_, p_ = T.forward_batch(ad, items[st:st + n])
        tr.append(np.asarray(t_)); pr.append(np.asarray(p_))
        st += n
    return np.concatenate(tr), np.concatenate(pr)


def _split(n, first):
    out, st = [], 0
    for b in first:
        if st >= n:
            break
        out.append(min(b, n - st)); st += out[-1]
    while st < n:
        out.append(min(GATE_SPLIT_2, n - st)); st += out[-1]
    return out


def run(cfg, index_dir, out_root):
    """out_root gets open/ (counts, profile, booleans) and sealed/ (RECORDS.npz, GATE_VALUES.json, SEALED_SHA256SUMS.txt)."""
    import h5py
    from cl131 import cache_build as CB
    t_all = time.time()
    open_dir, sealed_dir = os.path.join(out_root, 'open'), os.path.join(out_root, 'sealed')
    if os.path.exists(open_dir) or os.path.exists(sealed_dir):
        raise Stop('E110')
    if free_bytes(out_root) < float(cfg['min_free_bytes']):
        raise Stop('E304')
    fchk = check_files(cfg)
    fields, ref = load_train_configs(cfg)
    roots = roots_of(cfg, ref)
    index = read_index(index_dir, roots)
    adapters, ginfo = load_adapters(cfg, fields)
    systems = sorted(adapters)
    bs = int(cfg['batch_size'])
    calls = {s: 0 for s in systems}
    items_fw = {s: 0 for s in systems}
    keys = ('ego', 'fail_future30', 'fail_hist1920', 'fail_both', 'cv_none', 'included')
    counts = []
    acc = {k: [] for k in ('root_index', 'group', 'v0', 'a0', 'tier')}
    U, E, EM, ADE = [], {s: [] for s in systems}, {s: [] for s in systems}, {s: [] for s in systems}
    s_top = {s: 0.0 for s in systems}
    s_cv = [0.0]
    pend, py, pcv = [], [], []
    gate = {'done': False, 'pass': {}}

    def consume(traj_by_s, probs_by_s):
        y = np.stack(py)
        cv = np.stack(pcv)
        U.append(y - cv)
        s_cv[0] += float(np.sum(C.ade_mm(cv, y)))
        for s in systems:
            mq = K.model_quantities(traj_by_s[s], probs_by_s[s], y)
            E[s].append(mq['e']); EM[s].append(mq['e_mix']); ADE[s].append(mq['ade'])
            s_top[s] += float(np.sum(mq['ade']))
        del pend[:], py[:], pcv[:]

    def do_gate():
        n = len(pend)
        first, second = _split(n, GATE_SPLIT_1), _split(n, ())
        tb, pb = {}, {}
        for s in systems:
            t1, p1 = _forward_all(adapters[s], pend, first)
            t2, p2 = _forward_all(adapters[s], pend, second)
            calls[s] += len(first) + len(second); items_fw[s] += 2 * n
            d = np.abs(t1[:, :, :60, :2].astype(np.float64) - t2[:, :, :60, :2].astype(np.float64))
            same = np.array_equal(np.argmax(p1.astype(np.float64), axis=1), np.argmax(p2.astype(np.float64), axis=1))
            ok = bool(t1.shape[1] == 6 and t1.shape[2] >= 60 and t1.shape == t2.shape and float(d.max()) <= GATE_TOL_M and same)
            gate['pass'][s] = ok
            emit('gate_repeat', seed=s, n=n, **{'pass': ok})
            if not ok:
                raise Stop('E302', seed=s)
            tb[s], pb[s] = t1, p1
        gate['done'] = True
        consume(tb, pb)

    def flush():
        if not pend:
            return
        tb, pb = {}, {}
        for s in systems:
            tb[s], pb[s] = T.forward_batch(adapters[s], pend)
            calls[s] += 1; items_fw[s] += len(pend)
        consume(tb, pb)

    f_in, f_ti = T.INPUT_FIELDS[:4], T.INPUT_FIELDS[4]
    f_gt, f_gm = T.TRUTH_FIELDS
    for root, groups in zip(roots, index):
        t0 = time.time()
        ri = root['root_index']
        cnt = dict.fromkeys(keys, 0)
        cnt['ego'] = len(groups)
        with h5py.File(root['h5'], 'r') as f:
            for nm in groups:
                g = f[nm]
                ti = int(np.asarray(g[f_ti][()]).reshape(()))
                ot = g[f_in[0]][()]
                om = g[f_in[1]][()]
                hq = K.history_quantities(CB, ot[ti], om[ti])
                gm = np.asarray(g[f_gm][()])
                fut_ok = bool(gm[:C.SCORE_FRAMES].astype(bool).all())
                if not fut_ok or not hq['hist_ok']:
                    cnt['fail_future30'] += int(not fut_ok); cnt['fail_hist1920'] += int(not hq['hist_ok'])
                    cnt['fail_both'] += int((not fut_ok) and (not hq['hist_ok']))
                    continue
                if hq['cv'] is None:
                    cnt['cv_none'] += 1
                    continue
                y = np.asarray(g[f_gt][()], dtype=np.float64)[:C.SCORE_FRAMES, :2]
                pend.append({f_in[0]: ot, f_in[1]: om, f_in[2]: g[f_in[2]][()], f_in[3]: g[f_in[3]][()], 'ti': ti})
                py.append(y); pcv.append(hq['cv'])
                acc['root_index'].append(ri); acc['group'].append(nm)
                acc['v0'].append(hq['v0']); acc['a0'].append(hq['a0']); acc['tier'].append(hq['tier'])
                cnt['included'] += 1
                if not gate['done']:
                    if len(pend) == GATE_N:
                        do_gate()
                elif len(pend) == bs:
                    flush()
        counts.append(dict(cnt, root_index=ri, root_id=root['root_id'], seconds=round(time.time() - t0, 1)))
        emit('run_root', root_index=ri, root_id=root['root_id'], seconds=round(time.time() - t0, 1), **cnt)
    if not gate['done'] and pend:
        do_gate()
    else:
        flush()
    n = len(acc['v0'])
    if n == 0:
        raise Stop('E305')
    # ---------------- assemble
    v0 = np.asarray(acc['v0'], dtype=np.float64)
    tier = np.asarray(acc['tier'], dtype=np.int64)
    rec = {'root_index': np.asarray(acc['root_index'], dtype=np.int64),
           'group': np.array(acc['group'], dtype='<U%d' % max(1, max(len(g) for g in acc['group']))),
           'v0': v0, 'a0': np.asarray(acc['a0'], dtype=np.float64), 'a0_tier': tier,
           'tier_p3': P.stratum_p3(v0).astype(np.int64), 'u': np.concatenate(U).astype(np.float64)}
    for s in systems:
        rec['e_%d' % s] = np.concatenate(E[s]).astype(np.float64)
        rec['e_mix_%d' % s] = np.concatenate(EM[s]).astype(np.float64)
        rec['ade_%d' % s] = np.concatenate(ADE[s]).astype(np.float64)
    for k, v in rec.items():
        if len(v) != n:
            raise Stop('E306')
    gv = {'n': n, 'mean_ade_cv_mm': s_cv[0] / n, 'mean_ade_top1_mm': {str(s): s_top[s] / n for s in systems}}
    gate2 = {str(s): bool(gv['mean_ade_top1_mm'][str(s)] < gv['mean_ade_cv_mm']) for s in systems}
    # ---------------- sealed (computed -> saved; never printed)
    old = os.umask(0o077)
    try:
        os.makedirs(sealed_dir, mode=0o700)
        os.chmod(sealed_dir, 0o700)
        write_npz(os.path.join(sealed_dir, 'RECORDS.npz'), rec)
        write_private(os.path.join(sealed_dir, 'GATE_VALUES.json'), json.dumps(gv, indent=1, sort_keys=True).encode())
        sums = ''.join('%s  %s\n' % (sha256_file(os.path.join(sealed_dir, nm)), nm) for nm in ('RECORDS.npz', 'GATE_VALUES.json'))
        write_private(os.path.join(sealed_dir, 'SEALED_SHA256SUMS.txt'), sums.encode())
    finally:
        os.umask(old)
    # ---------------- open (history-only quantities, counts, booleans)
    os.makedirs(open_dir)
    st3 = P.stratum_p3(v0)
    fast = v0[v0 >= 0.5]
    prof = {'n': n,
            'P3': {C_: {'count': int(np.sum(st3 == l)), 'share': float(np.mean(st3 == l))} for l, C_ in enumerate(K.P3_NAMES)},
            'v0_quantiles': {'%g' % q: float(x) for q, x in zip(V0_QS, np.quantile(v0, V0_QS))},
            'v0_below_0.5': int(np.sum(v0 < 0.5)),
            'v0_at_least_0.5_decile_cuts': ({'%g' % q: float(x) for q, x in zip(DECILES, np.quantile(fast, DECILES))}
                                            if len(fast) else None),
            'a0_tier_counts': {'not_estimable': int(np.sum(tier < 0)), 'tier0_decel': int(np.sum(tier == 0)),
                               'tier1_mid': int(np.sum(tier == 1)), 'tier2_accel': int(np.sum(tier == 2))},
            'quantile_method': 'numpy.quantile linear'}
    dump(os.path.join(open_dir, 'V0_PROFILE.json'), prof)
    tot = {k: int(sum(c[k] for c in counts)) for k in keys}
    dump(os.path.join(open_dir, 'INVENTORY.json'), {'roots': counts, 'total': tot, 'files': fchk, 'gpu': ginfo,
                                                    'batch_size': bs, 'forward_calls': {str(s): calls[s] for s in systems},
                                                    'forward_items': {str(s): items_fw[s] for s in systems},
                                                    'seconds': round(time.time() - t_all, 1)})
    dump(os.path.join(open_dir, 'GATES.json'), {'repeat_forward_consistent': {str(s): gate['pass'][s] for s in systems},
                                                'top1_mean_ade_below_cv': gate2,
                                                'sealed_sha256sums_sha256': sha256_file(os.path.join(sealed_dir, 'SEALED_SHA256SUMS.txt'))})
    for s in systems:
        emit('gate_path', seed=s, **{'pass': gate2[str(s)]})
    emit('run_done', included=tot['included'], seconds=round(time.time() - t_all, 1))
    return 0


# ================================================================================================ main
def guarded(fn, sealed):
    try:
        return fn()
    except Stop as s:
        emit('stop', code=s.code, **s.ctx)
        return 3
    except BaseException:  # noqa: BLE001 - fixed code only; nothing of the exception is printed
        emit('stop', code='E301' if sealed else 'E900')
        return 4


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    a_ = sub.add_parser('inventory'); a_.add_argument('--config', required=True); a_.add_argument('--out', required=True)
    a_ = sub.add_parser('ckptcheck'); a_.add_argument('--config', required=True); a_.add_argument('--out', required=True)
    a_ = sub.add_parser('run'); a_.add_argument('--config', required=True); a_.add_argument('--index', required=True)
    a_.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    warnings.showwarning = _warn
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    sys.path.insert(1, cfg['tools_dir'])
    emit('start', stage=a.cmd)
    if a.cmd == 'inventory':
        rc = guarded(lambda: inventory(cfg, a.out), False)
    elif a.cmd == 'ckptcheck':
        def ck():
            res = {str(s['system']): checkpoint_check(s) for s in cfg['seeds']}
            dump(a.out, res)
            for k, v in sorted(res.items()):
                emit('ckpt', seed=int(k), **{'pass': v['pass']})
            return 0 if all(v['pass'] for v in res.values()) else 2
        rc = guarded(ck, False)
    else:
        rc = guarded(lambda: run(cfg, a.index, a.out), True)
    emit('exit', rc=rc)
    return rc


if __name__ == '__main__':
    sys.exit(main())
