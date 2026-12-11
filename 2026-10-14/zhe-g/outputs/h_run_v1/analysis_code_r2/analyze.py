"""h_run_v1 frozen analysis (registration sections 4-6). Usage: python analyze.py SF|WF

Reads only: the formal-run forward records, the frozen shift/shuffle tables, the stored gain matrices
(gains.npz: D, J1, minADE) and stored baselines (complete.json: J0, baseline_metrics.minADE), the action map
of step 2, and the Part A top-m lists of step 1. Generates the bootstrap table from the third stream at the
start. Computes exactly the registered quantities and writes tables plus the report section.
Records format (one row per forward):
  model,scene_id,recording,ftype,draw,obj_rank,theta,delta,J_top1,J_minADE6
  ftype in {base, shift, delete}; draw = sampling index (1-based) for shift, position among the legal
  out agents (1-based) for delete, 0 for base; obj_rank = native rank (1..K) of the object, 0 for base.
"""
import os, sys, io, json, csv, math, hashlib, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hstats as hs
from hrecords import REC_FIELDS

METRICS = dict(SF=['top1'], WF=['top1', 'minADE6'])
MLABEL = dict(top1='Top-1 ADE', minADE6='minADE@6')
D_TOL = 1e-12


def check(cond, msg):
    if not cond:
        raise RuntimeError('ANALYSIS CHECK FAILED: ' + str(msg))


def real_cfg(name):
    BASE = Path('/root/autodl-tmp'); OUT = BASE / 'h_run_v1'; SRC = BASE / 'data_size_learning_curve_v1'
    return dict(name=name, records=OUT / 'formal' / ('records_%s.csv' % name), action_map=OUT / 'structure' / ('action_map_%s.npz' % name),
                shift_table=OUT / 'tables' / ('shift_table_%s.npz' % name), shuffle_table=OUT / 'tables' / ('shuffle_table_%s.npz' % name),
                data_root=SRC / 'data' / name, topm=OUT / 'a_part' / ('topm_64_p5_%s.npz' % name), out_dir=OUT / 'analysis_r2',
                plan=SRC / 'plan.json', sealed_list=BASE / 'data_expansion_audit_v1/NEW_DATA_PARTITION.json', B=hs.B)


class Reader:
    """Allow-list (development scene ids of plan.json) + deny-list (sealed groups, raw DBs) on every read."""
    def __init__(self, cfg):
        self.read = {}
        plan = json.loads(self._raw(cfg['plan'])); part = json.loads(self._raw(cfg['sealed_list']))
        self.sealed = set(part['sealed_confirmation_groups']); self.groups = set(plan['groups'])
        check(not (self.groups & self.sealed), 'development groups overlap sealed')
        self.qgroup = {q['scene_id']: q['group'] for q in plan['queue']}; self.allow = frozenset(self.qgroup)
        check(all(g in self.groups and g not in self.sealed for g in self.qgroup.values()), 'queue group not development')

    def _raw(self, p):
        b = Path(p).read_bytes(); self.read[str(p)] = (hashlib.sha256(b).hexdigest(), len(b)); return b

    def rd(self, p, sid=None):
        p = str(p); low = p.lower()
        check('sealed' not in low and not low.endswith('.db') and not any(g in p for g in self.sealed), 'forbidden path ' + p)
        if sid is not None:
            check(sid in p and sid in self.allow and self.qgroup[sid] in self.groups and self.qgroup[sid] not in self.sealed, 'scene not allowed ' + str(sid))
        return self._raw(p)

    def npz(self, p, sid=None):
        with np.load(io.BytesIO(self.rd(p, sid)), allow_pickle=False) as f:
            return {k: f[k] for k in f.files}


def load(cfg):
    name = cfg['name']; R = Reader(cfg); am = R.npz(cfg['action_map']); st = R.npz(cfg['shift_table']); R.rd(cfg['shuffle_table'])
    sids = [str(s) for s in am['scene_ids']]; W = len(sids); K = int(am['K']); check(sids == sorted(sids) and len(set(sids)) == W, 'window order')
    check([str(s) for s in st['scene_ids']] == sids, 'shift table windows'); groups = [str(g) for g in am['groups']]
    off = am['offsets']; lof = am['legal_out_offsets']; soff = st['offsets']
    wins = []
    for w, sid in enumerate(sids):
        check(R.qgroup.get(sid) == groups[w], 'window group ' + sid)
        n = int(am['n_w'][w]); kw = int(am['k_w'][w]); cw = int(am['c_w'][w]); Mw = int(am['M_w'][w])
        check(Mw == min(hs.M_CAP, n) and n >= kw and int(off[w + 1] - off[w]) == n and int(soff[w + 1] - soff[w]) == Mw, 'structure ' + sid)
        wins.append(dict(sid=sid, group=groups[w], N=int(am['N'][w]), n=n, k_w=kw, c_w=cw, M_w=Mw,
                         o=am['out_rank0'][off[w]:off[w + 1]].astype(np.int64), j=am['cand0'][off[w]:off[w + 1]].astype(np.int64),
                         dec=am['in_decile'][off[w]:off[w + 1]].astype(np.int64), legal=am['legal_out_rank0'][lof[w]:lof[w + 1]].astype(np.int64),
                         obj=st['obj_index'][soff[w]:soff[w + 1]].astype(np.int64), theta=st['theta'][soff[w]:soff[w + 1]].astype(np.float64)))
    # ---- forward records ----
    by = {sid: dict(base=[], shift={}, delete={}) for sid in sids}; nrow = 0; wf = (name == 'WF')
    text = R.rd(cfg['records']).decode('utf-8'); rd = csv.DictReader(io.StringIO(text)); check(rd.fieldnames == REC_FIELDS, 'records header')
    for r in rd:
        nrow += 1; check(r['model'] == name and r['scene_id'] in by, 'record window'); e = by[r['scene_id']]
        jt = float(r['J_top1']); jm = float(r['J_minADE6']) if wf else None
        check(math.isfinite(jt) and (jm is None or math.isfinite(jm)) and (wf or r['J_minADE6'] == ''), 'record J')
        e.setdefault('rec', r['recording']); check(e['rec'] == r['recording'], 'record recording')
        if r['ftype'] == 'base':
            check(r['draw'] == '0' and r['obj_rank'] == '0' and r['theta'] == '' and r['delta'] == '', 'base row'); e['base'].append((jt, jm))
        elif r['ftype'] == 'shift':
            d = hs.DELTAS.index(float(r['delta'])); key = (d, int(r['draw'])); check(key not in e['shift'], 'duplicate shift row')
            e['shift'][key] = (jt, jm, int(r['obj_rank']), float(r['theta']))
        elif r['ftype'] == 'delete':
            check(r['theta'] == '' and r['delta'] == '', 'delete row'); key = int(r['draw']); check(key not in e['delete'], 'duplicate delete row')
            e['delete'][key] = (jt, jm, int(r['obj_rank']))
        else:
            check(False, 'unknown ftype ' + r['ftype'])
    check(nrow == sum(1 + 5 * x['M_w'] + x['k_w'] for x in wins), 'record count %d' % nrow)
    dmax = 0.
    for x in wins:
        sid = x['sid']; e = by[sid]; check(e['rec'] == x['group'] and len(e['base']) == 1, 'base rows ' + sid)
        check(len(e['shift']) == 5 * x['M_w'] and len(e['delete']) == x['k_w'], 'row counts ' + sid)
        x['Jb'] = dict(top1=e['base'][0][0], minADE6=e['base'][0][1])
        sh = dict(top1=np.empty((5, x['M_w'])), minADE6=np.empty((5, x['M_w']))); x['obj_rank0'] = x['legal'][x['obj']]
        for d in range(5):
            for s in range(x['M_w']):
                jt, jm, rk, th = e['shift'][(d, s + 1)]
                check(rk == int(x['obj_rank0'][s]) + 1 and th == float(x['theta'][s]), 'shift row does not match the frozen table ' + sid)
                sh['top1'][d, s] = jt; sh['minADE6'][d, s] = jm if wf else np.nan
        dl = dict(top1=np.empty(x['k_w']), minADE6=np.empty(x['k_w']))
        for pos in range(x['k_w']):
            jt, jm, rk = e['delete'][pos + 1]; check(rk == int(x['legal'][pos]) + 1, 'delete row rank ' + sid)
            dl['top1'][pos] = jt; dl['minADE6'][pos] = jm if wf else np.nan
        x['Jshift'] = sh; x['Jdel'] = dl
        # ---- stored baseline and stored swap values ----
        info = json.loads(R.rd(Path(cfg['data_root']) / sid / 'complete.json', sid).decode('utf-8'))
        check(info['scene_id'] == sid and info['group'] == x['group'] and info['N'] == x['N'] and info['actions'] == x['n'], 'complete.json ' + sid)
        g = R.npz(Path(cfg['data_root']) / sid / 'gains.npz', sid)
        check(all(g[k].shape == (x['n'],) and np.isfinite(g[k]).all() for k in ('D', 'J1', 'minADE')), 'gains ' + sid)
        x['Jst0'] = dict(top1=float(info['J0']), minADE6=float(info['baseline_metrics']['minADE']))
        x['Jst'] = dict(top1=g['J1'].astype(np.float64), minADE6=g['minADE'].astype(np.float64))
        dd = float(np.max(np.abs(g['D'].astype(np.float64) - (x['Jst0']['top1'] - x['Jst']['top1'])))); dmax = max(dmax, dd)
        check(dd <= D_TOL, 'stored D differs from J0 - J1 in %s: %g' % (sid, dd))            # registration 2.7
    return name, R, wins, K, dict(records=nrow, max_abs_storedD_minus_J0_minus_J1=dmax)


def quantities(wins, metric):
    """Per-window quantities (metres) and per-row arrays for the rank tables, for one metric."""
    W = len(wins); z = lambda *s: np.zeros(s if s else (W,))
    Q = dict(Jb=z(), S=z(), G1=z(), P=z(5, W), R=z(), SR=z(), PF={M: z(5, W) for M in hs.FIXED_M}, SF={M: z() for M in hs.FIXED_M},
             sh_mean=z(5, W), sh_abs=z(5, W), del_mean=z(), del_abs=z(), sw_mean=z(), sw_abs=z(), inc_mean=z(), inc_abs=z())
    rows = []
    for w, x in enumerate(wins):
        Jb = x['Jb'][metric]; D = x['Jst0'][metric] - x['Jst'][metric]; Dp = Jb - x['Jshift'][metric]; Dr = Jb - x['Jdel'][metric]
        pos_of_rank = {int(r): p for p, r in enumerate(x['legal'])}
        I = x['Jdel'][metric][[pos_of_rank[int(o)] for o in x['o']]] - x['Jst'][metric]
        check(np.isfinite(D).all() and np.isfinite(Dp).all() and np.isfinite(Dr).all() and np.isfinite(I).all(), 'non-finite quantity ' + x['sid'])
        n = x['n']; Mw = x['M_w']; kw = x['k_w']
        Q['Jb'][w] = Jb; Q['S'][w] = hs.E_M(D, Mw); Q['G1'][w] = max(0.0, float(D.max()))
        if n <= hs.M_CAP: check(Q['S'][w] == Q['G1'][w], 'S_w != G1_w with n_w <= 64 ' + x['sid'])
        mw = min(kw, n); check(mw == kw, 'n_w < k_w ' + x['sid'])                  # registration 4.4: m_w = k_w
        Q['SR'][w] = hs.E_M(D, mw); Q['R'][w] = hs.E_M(Dr, mw)
        for d in range(5):
            Q['P'][d, w] = hs.E_M(Dp[d], Mw)
            Q['sh_mean'][d, w] = float(Dp[d].mean()); Q['sh_abs'][d, w] = float(np.abs(Dp[d]).mean())
        for M in hs.FIXED_M:
            if n >= M:
                Q['SF'][M][w] = hs.E_M(D, M)
                for d in range(5): Q['PF'][M][d, w] = hs.E_M(Dp[d], M)
        Q['del_mean'][w] = float(Dr.mean()); Q['del_abs'][w] = float(np.abs(Dr).mean())
        Q['sw_mean'][w] = float(D.mean()); Q['sw_abs'][w] = float(np.abs(D).mean())
        Q['inc_mean'][w] = float(I.mean()); Q['inc_abs'][w] = float(np.abs(I).mean())
        rows.append(dict(D=D, Dp=Dp, Dr=Dr))
    return Q, rows


def rank_tables(wins, rows, K):
    """Descriptive tables by native rank: point estimates and counts only (registration 6.2).
    Each cell pools the events that fall in it with equal weight."""
    sw = dict(sum=np.zeros((K, 10)), pos=np.zeros((K, 10)), n=np.zeros((K, 10), np.int64), win=np.zeros((K, 10), np.int64))
    dl = dict(sum=np.zeros(K), pos=np.zeros(K), n=np.zeros(K, np.int64))
    sh = dict(sum=np.zeros((K, 5)), n=np.zeros((K, 5), np.int64), win=np.zeros((K, 5), np.int64))
    wr = np.zeros(K, np.int64); wd = np.zeros(10, np.int64); wall = 0
    for x, r in zip(wins, rows):
        o = x['o']; dc = x['dec'] - 1; D = r['D']
        np.add.at(sw['sum'], (o, dc), D); np.add.at(sw['pos'], (o, dc), (D > 0).astype(np.float64)); np.add.at(sw['n'], (o, dc), 1)
        seen = np.zeros((K, 10), bool); seen[o, dc] = True; sw['win'] += seen; wr += seen.any(1); wd += seen.any(0); wall += 1
        for p, rk in enumerate(x['legal']):
            dl['sum'][rk] += r['Dr'][p]; dl['pos'][rk] += float(r['Dr'][p] > 0); dl['n'][rk] += 1
        rk = x['obj_rank0']
        for d in range(5):
            np.add.at(sh['sum'][:, d], rk, np.abs(r['Dp'][d])); np.add.at(sh['n'][:, d], rk, 1)
            seen = np.zeros(K, bool); seen[rk] = True; sh['win'][:, d] += seen
    def cell(s, p, n, win):
        return dict(n=int(n), windows=int(win), mean=(float(s) / int(n) if n else None), P_pos=(float(p) / int(n) if n else None))
    swap = []
    for o in range(K):
        for d in range(10): swap.append(dict(out_rank=o + 1, in_decile=d + 1, **cell(sw['sum'][o, d], sw['pos'][o, d], sw['n'][o, d], sw['win'][o, d])))
        swap.append(dict(out_rank=o + 1, in_decile='all', **cell(sw['sum'][o].sum(), sw['pos'][o].sum(), sw['n'][o].sum(), wr[o])))
    for d in range(10): swap.append(dict(out_rank='all', in_decile=d + 1, **cell(sw['sum'][:, d].sum(), sw['pos'][:, d].sum(), sw['n'][:, d].sum(), wd[d])))
    swap.append(dict(out_rank='all', in_decile='all', **cell(sw['sum'].sum(), sw['pos'].sum(), sw['n'].sum(), wall)))
    delete = [dict(rank=o + 1, n=int(dl['n'][o]), mean=(float(dl['sum'][o]) / int(dl['n'][o]) if dl['n'][o] else None),
                   P_pos=(float(dl['pos'][o]) / int(dl['n'][o]) if dl['n'][o] else None)) for o in range(K)]
    shift = [dict(rank=o + 1, delta=hs.DELTAS[d], n=int(sh['n'][o, d]), windows=int(sh['win'][o, d]),
                  abs_mean=(float(sh['sum'][o, d]) / int(sh['n'][o, d]) if sh['n'][o, d] else None)) for o in range(K) for d in range(5)]
    return dict(swap=swap, delete=delete, shift=shift)


def add_rank_units(wins, tables, metric):
    """Authorized r2: retain event-weighted numerators; divide by the equal-window
    baseline mean over exactly the distinct windows represented in each rank cell.
    Each WF metric uses its own Jb. No probabilities, counts or old fields change.
    """
    selected_by_rank = {}
    for kind, records in tables.items():
        for row in records:
            selected = []
            for w, x in enumerate(wins):
                if kind == 'swap':
                    mask = np.ones(len(x['o']), dtype=bool)
                    if row['out_rank'] != 'all': mask &= x['o'] == row['out_rank'] - 1
                    if row['in_decile'] != 'all': mask &= x['dec'] == row['in_decile']
                    used = bool(mask.any())
                elif kind == 'delete':
                    used = bool(np.any(x['legal'] == row['rank'] - 1))
                elif kind == 'shift':
                    used = bool(np.any(x['obj_rank0'] == row['rank'] - 1))
                else:
                    check(False, 'unknown rank table ' + kind)
                if used: selected.append(w)
            nw = len(selected)
            if 'windows' in row: check(row['windows'] == nw, 'rank cell window count')
            if kind == 'shift':
                key = row['rank']
                if key in selected_by_rank: check(selected_by_rank[key] == selected, 'shift rank windows differ across deltas')
                else: selected_by_rank[key] = selected
            value_key = 'abs_mean' if kind == 'shift' else 'mean'
            value = row[value_key]
            check((row['n'] > 0) == (nw > 0), 'rank cell events/windows consistency')
            baseline = math.fsum(float(wins[w]['Jb'][metric]) for w in selected) / nw if nw else None
            check(baseline is None or math.isfinite(baseline), 'rank baseline is not finite')
            relative = value / baseline if nw and baseline != 0 else None
            row[value_key + '_mm'] = value * 1000.0 if value is not None else None
            row['baseline_mean_m'] = baseline
            row['baseline_mean_mm'] = baseline * 1000.0 if baseline is not None else None
            row['relative'] = relative
            row['relative_pct'] = relative * 100.0 if relative is not None else None
            row['relative_status'] = 'no_windows' if not nw else ('undefined' if baseline == 0 else 'ok')
            if 'windows' not in row: row['windows'] = nw


def render_rank_units(metric, tables):
    """Additive presentation only: the entire original rendered report is retained."""
    begin = '<!-- R2 rank-relative begin:%s -->' % metric
    end = '<!-- R2 rank-relative end:%s -->' % metric
    number = lambda v: '—' if v is None else '%.3f' % v
    relative = lambda r: ('—（仅计数）' if r['relative_status'] == 'no_windows' else
                          '未定义（分母为 0）' if r['relative_status'] == 'undefined' else number(r['relative_pct']))
    L = [begin, '', '**补充：名次描述表的相对值（获准量纲修复）**', '',
         '每格原均值保留格内事件等权口径；相对值 = 该均值 ÷ 该格覆盖的不同窗口的 J_1(S0) 均值（窗口等权）。分母与窗口数逐格列出；WF 各指标使用自己的基线。P(D > 0) 与计数不换算。以下只列点估计与计数。', '',
         'swap：', '', '|换出名次|换入候选十分位|窗口数|分母基线均值 (mm)|平均 D (mm)|相对值 (%)|', '|---|---|---:|---:|---:|---:|']
    for r in tables['swap']:
        L.append('|%s|%s|%d|%s|%s|%s|' % (r['out_rank'], r['in_decile'], r['windows'], number(r['baseline_mean_mm']), number(r['mean_mm']), relative(r)))
    L += ['', '删除：', '', '|被删名次|窗口数|分母基线均值 (mm)|平均 D_rem (mm)|相对值 (%)|', '|---:|---:|---:|---:|---:|']
    for r in tables['delete']:
        L.append('|%d|%d|%s|%s|%s|' % (r['rank'], r['windows'], number(r['baseline_mean_mm']), number(r['mean_mm']), relative(r)))
    L += ['', '平移：名次 × δ；同一名次各 δ 的窗口和分母相同，代码逐格断言。', '',
          '|被平移名次|δ (cm)|窗口数|分母基线均值 (mm)|Abs(Δ) (mm)|相对值 (%)|', '|---:|---:|---:|---:|---:|---:|']
    for r in tables['shift']:
        L.append('|%d|%g|%d|%s|%s|%s|' % (r['rank'], 100.0 * r['delta'], r['windows'], number(r['baseline_mean_mm']), number(r['abs_mean_mm']), relative(r)))
    L += ['', end]
    return L


def diversity(R, cfg, wins):
    """Top-m set diversity (registration 6.1): per window-seed, distinct out / in agents among the top-m
    actions minus the exact expectation under m uniform draws; seeds averaged within the window."""
    t = R.npz(cfg['topm']); W = len(wins); check([str(s) for s in t['scene_ids']] == [x['sid'] for x in wins], 'top-m windows')
    ns = len(t['seeds']); off = t['top_offsets']; check(len(off) == W * ns + 1, 'top-m offsets')
    out = dict(m=np.zeros(W, np.int64), obs_out=np.zeros(W), exp_out=np.zeros(W), exc_out=np.zeros(W), obs_in=np.zeros(W), exp_in=np.zeros(W), exc_in=np.zeros(W))
    for w, x in enumerate(wins):
        n = x['n']; m = int(t['m'][w]); check(int(t['n'][w]) == n and m == max(1, (5 * n + 99) // 100), 'top-m n/m ' + x['sid'])
        co = np.bincount(x['o']); co = co[co > 0]; ci = np.bincount(x['j']); ci = ci[ci > 0]
        eo = hs.diversity_expectation(n, co.tolist(), m); ei = hs.diversity_expectation(n, ci.tolist(), m); uo = []; ui = []
        for s in range(ns):
            top = t['top_flat'][off[w * ns + s]:off[w * ns + s + 1]].astype(np.int64)
            check(len(top) == m and len(set(top.tolist())) == m and top.min() >= 0 and top.max() < n, 'top-m list ' + x['sid'])
            uo.append(len(set(x['o'][top].tolist()))); ui.append(len(set(x['j'][top].tolist())))
        out['m'][w] = m; out['obs_out'][w] = float(np.mean(uo)); out['exp_out'][w] = eo; out['exc_out'][w] = float(np.mean([u - eo for u in uo]))
        out['obs_in'][w] = float(np.mean(ui)); out['exp_in'][w] = ei; out['exc_in'][w] = float(np.mean([u - ei for u in ui]))
    return out


def build_cells(wins, K, Qs, div, rec, nrec, C):
    W = len(wins); ones = np.ones(W); allw = np.ones(W, bool); cells = []
    n_w = np.array([x['n'] for x in wins]); M_w = np.array([x['M_w'] for x in wins]); strat = np.array([hs.stratum_of(int(v)) for v in M_w])
    def add(metric, family, quantity, unit, a, b, mask, ref=None, delta=None, M=None, stratum=None, source=None):
        c = dict(metric=metric, family=family, quantity=quantity, unit=unit, ref=ref, delta=delta, M=M, stratum=stratum, source=source)
        c.update(hs.eval_cell(a, b, mask, rec, nrec, C)); c['position'] = hs.position(c['ci_low'], c['ci_high'], ref) if ref is not None else None; cells.append(c)
    def both(metric, family, quantity, a, Jb, mask, ref=None, **kw):
        add(metric, family, quantity, 'm', a, ones, mask, ref, **kw); add(metric, family, quantity, 'rel', a, Jb, mask, ref, **kw)
    for metric, Q in Qs.items():
        Jb = Q['Jb']
        add(metric, 'baseline', 'J1_S0', 'm', Jb, ones, allw)
        # (a) main: rho(delta), S, G1, sum S / sum G1
        both(metric, 'main', 'S', Q['S'], Jb, allw); both(metric, 'main', 'G1', Q['G1'], Jb, allw)
        add(metric, 'main', 'S_over_G1', 'ratio', Q['S'], Q['G1'], allw, 1)
        for d, dl in enumerate(hs.DELTAS):
            both(metric, 'main', 'num', Q['P'][d], Jb, allw, delta=dl); add(metric, 'main', 'rho', 'ratio', Q['P'][d], Q['S'], allw, 1, delta=dl)
        # (b) fixed M
        for M in hs.FIXED_M:
            mk = n_w >= M; both(metric, 'fixedM', 'den', Q['SF'][M], Jb, mk, M=M)
            for d, dl in enumerate(hs.DELTAS):
                both(metric, 'fixedM', 'num', Q['PF'][M][d], Jb, mk, delta=dl, M=M); add(metric, 'fixedM', 'rho', 'ratio', Q['PF'][M][d], Q['SF'][M], mk, 1, delta=dl, M=M)
        # (c) main by M_w stratum
        for s, (lo, hi) in enumerate(hs.STRATA):
            mk = strat == s; lab = '%d-%d' % (lo, hi) if lo != hi else str(lo); both(metric, 'strata', 'den', Q['S'], Jb, mk, stratum=lab)
            for d, dl in enumerate(hs.DELTAS):
                both(metric, 'strata', 'num', Q['P'][d], Jb, mk, delta=dl, stratum=lab); add(metric, 'strata', 'rho', 'ratio', Q['P'][d], Q['S'], mk, 1, delta=dl, stratum=lab)
        # (d) deletion control
        both(metric, 'deletion', 'num', Q['R'], Jb, allw); both(metric, 'deletion', 'den', Q['SR'], Jb, allw)
        add(metric, 'deletion', 'rho_rem', 'ratio', Q['R'], Q['SR'], allw, 1)
        # (e) M = 1
        src = [('shift', dl, Q['sh_mean'][d], Q['sh_abs'][d]) for d, dl in enumerate(hs.DELTAS)]
        src += [('delete', None, Q['del_mean'], Q['del_abs']), ('swap', None, Q['sw_mean'], Q['sw_abs']), ('increment', None, Q['inc_mean'], Q['inc_abs'])]
        for source, dl, mean, ab in src:
            add(metric, 'M1', 'signed', 'm', mean, ones, allw, 0, delta=dl, source=source); add(metric, 'M1', 'signed', 'rel', mean, Jb, allw, 0, delta=dl, source=source)
            add(metric, 'M1', 'abs', 'm', ab, ones, allw, delta=dl, source=source); add(metric, 'M1', 'pct_abs', 'rel', ab, Jb, allw, delta=dl, source=source)
    # (i) top-m diversity (model level)
    mk = div['m'] >= 2
    for side in ('out', 'in'):
        add(None, 'diversity', 'observed', 'count', div['obs_' + side], ones, mk, source=side); add(None, 'diversity', 'expected', 'count', div['exp_' + side], ones, mk, source=side)
        add(None, 'diversity', 'excess', 'count', div['exc_' + side], ones, mk, 0, source=side)
    return cells


# ----------------------------------------------------------------------------------------- rendering
POS1 = dict(below='整体低于 1', above='整体高于 1', includes='包含 1'); POS0 = dict(below='整体低于 0', above='整体高于 0', includes='包含 0')
SCALE = dict(m=(1000.0, 3), rel=(100.0, 3), ratio=(1.0, 4), count=(1.0, 3))


def fmt(c, with_pos=True):
    sc, nd = SCALE[c['unit']]; f = lambda v: ('%.' + str(nd) + 'f') % (v * sc)
    if c['status'] == 'no_windows':
        return '—（窗口数 0，只报计数）'
    if c['status'] == 'undefined':
        return '未定义（分子之和 %.6f m，分母之和 %.6f m）' % (c['sum_num'], c['sum_den'])
    s = f(c['point'])
    if c['ci_low'] is None:
        s += '；无区间（%d 个自助样本中 %d 个该格无窗口、%d 个分母为 0）' % (c['boot_replicates'], c['boot_no_windows'], c['boot_zero_denominator'])
    else:
        s += ' [%s, %s]' % (f(c['ci_low']), f(c['ci_high']))
        if with_pos and c['ref'] is not None: s += '，' + (POS1 if c['ref'] == 1 else POS0)[c['position']]
    return s


def render(name, K, cells, tables, meta):
    idx = {}
    for c in cells: idx[(c['metric'], c['family'], c['quantity'], c['unit'], c['delta'], c['M'], c['stratum'], c['source'])] = c
    g = lambda metric, family, quantity, unit, delta=None, M=None, stratum=None, source=None: idx[(metric, family, quantity, unit, delta, M, stratum, source)]
    cm = lambda dl: '%g cm' % (dl * 100)
    L = ['### %s' % name, '', '窗口 %d 个，recordings %d 个；自助法 B = %d，百分位区间取 numpy.quantile(…, [0.025, 0.975], method=\'%s\')。' % (meta['windows'], meta['recordings'], meta['B'], hs.QUANTILE_METHOD),
         '收益类量一律为“之前的 J 减之后的 J”（正值表示 J 下降）。方括号为 95% 区间；比值后注明区间相对 1 的位置，有符号均值后注明区间相对 0 的位置。mm 列为窗口等权均值，相对值列为同一组窗口上该量之和除以 J_1(S0) 之和。', '']
    for metric in METRICS[name]:
        ml = MLABEL[metric]; L += ['#### %s · %s' % (name, ml), '', '基线 J_1(S0) 的窗口均值：%s mm。' % fmt(g(metric, 'baseline', 'J1_S0', 'm')), '']
        L += ['**(a) 主口径 ρ(δ)**', '', '|δ|分子 Σ E_{M_w}(D_pert) 的窗口均值 (mm)|分子相对值 (%)|ρ(δ)|', '|---|---|---|---|']
        for dl in hs.DELTAS: L.append('|%s|%s|%s|%s|' % (cm(dl), fmt(g(metric, 'main', 'num', 'm', dl)), fmt(g(metric, 'main', 'num', 'rel', dl)), fmt(g(metric, 'main', 'rho', 'ratio', dl))))
        L += ['', '分母 S_w = E_{M_w}(D_w) 的窗口均值：%s mm（相对值 %s %%）。G1_w 的窗口均值：%s mm（相对值 %s %%）。Σ S_w / Σ G1_w = %s。' % (
            fmt(g(metric, 'main', 'S', 'm')), fmt(g(metric, 'main', 'S', 'rel')), fmt(g(metric, 'main', 'G1', 'm')), fmt(g(metric, 'main', 'G1', 'rel')), fmt(g(metric, 'main', 'S_over_G1', 'ratio'))), '']
        L += ['**(b) 固定 M（只用 n_w ≥ M 的窗口）**', '', '|M|窗口数|δ|分子 (mm)|分子相对值 (%)|分母 (mm)|分母相对值 (%)|比值|', '|---|---:|---|---|---|---|---|---|']
        for M in hs.FIXED_M:
            for dl in hs.DELTAS:
                r = g(metric, 'fixedM', 'rho', 'ratio', dl, M)
                L.append('|%d|%d|%s|%s|%s|%s|%s|%s|' % (M, r['n_windows'], cm(dl), fmt(g(metric, 'fixedM', 'num', 'm', dl, M)), fmt(g(metric, 'fixedM', 'num', 'rel', dl, M)),
                                                     fmt(g(metric, 'fixedM', 'den', 'm', None, M)), fmt(g(metric, 'fixedM', 'den', 'rel', None, M)), fmt(r)))
        L += ['', '**(c) 主口径按 M_w 分层**', '', '|M_w 层|窗口数|recording 数|δ|分子 (mm)|分子相对值 (%)|分母 (mm)|分母相对值 (%)|ρ(δ)|', '|---|---:|---:|---|---|---|---|---|---|']
        for lo, hi in hs.STRATA:
            lab = '%d-%d' % (lo, hi) if lo != hi else str(lo)
            for dl in hs.DELTAS:
                r = g(metric, 'strata', 'rho', 'ratio', dl, None, lab)
                L.append('|%s|%d|%d|%s|%s|%s|%s|%s|%s|' % (lab, r['n_windows'], r['n_recordings'], cm(dl), fmt(g(metric, 'strata', 'num', 'm', dl, None, lab)), fmt(g(metric, 'strata', 'num', 'rel', dl, None, lab)),
                                                        fmt(g(metric, 'strata', 'den', 'm', None, None, lab)), fmt(g(metric, 'strata', 'den', 'rel', None, None, lab)), fmt(r)))
        L += ['', '**(d) 删除对照 ρ_rem（m_w = min(k_w, n_w) = k_w）**', '',
              '分子 Σ E_{m_w}(D_rem) 的窗口均值：%s mm（相对值 %s %%）；分母 Σ E_{m_w}(D_w) 的窗口均值：%s mm（相对值 %s %%）；ρ_rem = %s。' % (
                  fmt(g(metric, 'deletion', 'num', 'm')), fmt(g(metric, 'deletion', 'num', 'rel')), fmt(g(metric, 'deletion', 'den', 'm')), fmt(g(metric, 'deletion', 'den', 'rel')), fmt(g(metric, 'deletion', 'rho_rem', 'ratio'))), '']
        L += ['**(e) M = 1 口径（先在窗口内平均，再按窗口等权平均；只作与文献可比的参照）**', '', '|对象|有符号均值 (mm)|有符号均值相对值 (%)|Abs(Δ) (mm)|%Abs(Δ) (%)|', '|---|---|---|---|---|']
        srcs = [('shift', dl, '平移 δ = ' + cm(dl)) for dl in hs.DELTAS] + [('delete', None, '删除 D_rem'), ('swap', None, 'swap D（机会参照）'), ('increment', None, '换入增量 I(o,i)')]
        for source, dl, lab in srcs:
            L.append('|%s|%s|%s|%s|%s|' % (lab, fmt(g(metric, 'M1', 'signed', 'm', dl, None, None, source)), fmt(g(metric, 'M1', 'signed', 'rel', dl, None, None, source)),
                                          fmt(g(metric, 'M1', 'abs', 'm', dl, None, None, source)), fmt(g(metric, 'M1', 'pct_abs', 'rel', dl, None, None, source))))
        T = tables[metric]; mm = lambda v: '—' if v is None else '%.3f' % (1000 * v); pc = lambda v: '—' if v is None else '%.1f%%' % (100 * v)
        sw = {(r['out_rank'], r['in_decile']): r for r in T['swap']}; cols = list(range(1, 11)) + ['all']; rws = list(range(1, K + 1)) + ['all']; hd = ''.join('|%s' % ('第%d档' % c if c != 'all' else '合计') for c in cols) + '|'
        L += ['', '**(j) 按原生名次的描述表（只列点估计与计数；格内全部事件等权合并，不做检验）**', '', 'swap 的平均 D（mm）：行 = 换出名次，列 = 换入候选相对位置十分位（第 1 档离 ego 最近）。', '', '|换出名次' + hd, '|---:' + '|---:' * len(cols) + '|']
        for r in rws: L.append('|%s|' % ('合计' if r == 'all' else r) + '|'.join(mm(sw[(r, c)]['mean']) for c in cols) + '|')
        L += ['', 'swap 的 P(D > 0)：', '', '|换出名次' + hd, '|---:' + '|---:' * len(cols) + '|']
        for r in rws: L.append('|%s|' % ('合计' if r == 'all' else r) + '|'.join(pc(sw[(r, c)]['P_pos']) for c in cols) + '|')
        L += ['', 'swap 的计数（swap 数 / 窗口数）：', '', '|换出名次' + hd, '|---:' + '|---:' * len(cols) + '|']
        for r in rws: L.append('|%s|' % ('合计' if r == 'all' else r) + '|'.join('%d / %d' % (sw[(r, c)]['n'], sw[(r, c)]['windows']) for c in cols) + '|')
        L += ['', '删除：按被删 agent 的名次。', '', '|名次|删除次数（= 窗口数）|平均 D_rem (mm)|P(D_rem > 0)|', '|---:|---:|---:|---:|']
        for r in T['delete']: L.append('|%d|%d|%s|%s|' % (r['rank'], r['n'], mm(r['mean']), pc(r['P_pos'])))
        sh = {(r['rank'], r['delta']): r for r in T['shift']}
        L += ['', '平移的 Abs(Δ)（mm）：按被平移 agent 的名次与 δ；括号内为抽样次数 / 窗口数。', '', '|名次|' + '|'.join('δ = ' + cm(dl) for dl in hs.DELTAS) + '|', '|---:' + '|---:' * 5 + '|']
        for o in range(1, K + 1): L.append('|%d|' % o + '|'.join('%s（%d / %d）' % (mm(sh[(o, dl)]['abs_mean']), sh[(o, dl)]['n'], sh[(o, dl)]['windows']) for dl in hs.DELTAS) + '|')
        L.append('')
        L.extend(render_rank_units(metric, tables[metric]))
    L += ['#### %s · top-m 集合多样性（A 部分主要观察单元：64 组、p = 5%%；只用 m ≥ 2 的窗口）' % name, '', '|对象|窗口数|recording 数|top-m 中不重复 agent 数的均值|等概率取 m 个的精确期望的均值|差（观察 − 期望）|', '|---|---:|---:|---|---|---|']
    for side, lab in (('out', '换出 agent'), ('in', '换入 agent')):
        e = g(None, 'diversity', 'excess', 'count', None, None, None, side)
        L.append('|%s|%d|%d|%s|%s|%s|' % (lab, e['n_windows'], e['n_recordings'], fmt(g(None, 'diversity', 'observed', 'count', None, None, None, side)), fmt(g(None, 'diversity', 'expected', 'count', None, None, None, side)), fmt(e)))
    L += ['', '#### %s · 摘要（逐项列出整条曲线）' % name, '']
    for metric in METRICS[name]:
        ml = MLABEL[metric]
        L.append('- %s，主口径 ρ(δ)，δ 由小到大：' % ml + '；'.join('%s：%s' % (cm(dl), fmt(g(metric, 'main', 'rho', 'ratio', dl))) for dl in hs.DELTAS) + '。Σ S_w / Σ G1_w = %s。' % fmt(g(metric, 'main', 'S_over_G1', 'ratio')))
        for M in hs.FIXED_M:
            L.append('- %s，固定 M = %d（%d 个窗口），δ 由小到大：' % (ml, M, g(metric, 'fixedM', 'rho', 'ratio', hs.DELTAS[0], M)['n_windows']) + '；'.join('%s：%s' % (cm(dl), fmt(g(metric, 'fixedM', 'rho', 'ratio', dl, M))) for dl in hs.DELTAS) + '。')
        L.append('- %s，删除对照 ρ_rem = %s。' % (ml, fmt(g(metric, 'deletion', 'rho_rem', 'ratio'))))
        L.append('- %s，换入增量 I 的有符号均值 = %s mm。' % (ml, fmt(g(metric, 'M1', 'signed', 'm', None, None, None, 'increment'))))
    L.append('- 分层、M = 1 口径、名次表与多样性见上表，均只作描述。')
    L.append('')
    return '\n'.join(L)


def run(cfg):
    started = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()); out = Path(cfg['out_dir']); out.mkdir(parents=True, exist_ok=True); name = cfg['name']
    targets = {k: out / (k % name) for k in ['bootstrap_table_%s.npz', 'results_%s.json', 'cells_%s.csv', 'section12_%s.md', 'inputs_sha256_%s.json']}
    for p in targets.values(): check(not p.exists(), 'analysis output exists: ' + str(p))
    name, R, wins, K, chk = load(cfg)
    recs = sorted({x['group'] for x in wins}); rix = {g: i for i, g in enumerate(recs)}; rec = np.array([rix[x['group']] for x in wins]); nrec = len(recs)
    draws = hs.bootstrap_draws(nrec, cfg['B']); np.savez(targets['bootstrap_table_%s.npz'], model=np.array(name), recordings=np.array(recs), draws=draws.astype(np.int16))
    check(int(draws.min()) >= 0 and int(draws.max()) < nrec and draws.shape == (cfg['B'], nrec), 'bootstrap table'); C = hs.draw_counts(draws, nrec)
    Qs = {}; tables = {}
    for metric in METRICS[name]:
        Q, rows = quantities(wins, metric); Qs[metric] = Q; tables[metric] = rank_tables(wins, rows, K); add_rank_units(wins, tables[metric], metric)
    div = diversity(R, cfg, wins); cells = build_cells(wins, K, Qs, div, rec, nrec, C)
    meta = dict(model=name, K=K, windows=len(wins), recordings=nrec, B=int(cfg['B']), quantile_method=hs.QUANTILE_METHOD, ci_probs=list(hs.CI_PROBS), deltas_m=list(hs.DELTAS),
                started_utc=started, finished_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), checks=chk,
                bootstrap_table_sha256=hashlib.sha256(targets['bootstrap_table_%s.npz'].read_bytes()).hexdigest(),
                units='cells with unit m are metres (rendered in mm); rel = fraction of the J_1(S0) sum; ratio and count are dimensionless',
                cell_definition='point = sum_w a_w / sum_w b_w over the windows of the cell; see hstats.eval_cell')
    targets['results_%s.json'].write_text(json.dumps(dict(meta=meta, cells=cells, rank_tables=tables), ensure_ascii=False, indent=1, allow_nan=False), encoding='utf-8')
    keys = ['metric', 'family', 'quantity', 'unit', 'delta', 'M', 'stratum', 'source', 'ref', 'status', 'n_windows', 'n_recordings', 'point', 'ci_low', 'ci_high', 'position', 'sum_num', 'sum_den', 'boot_replicates', 'boot_no_windows', 'boot_zero_denominator']
    with targets['cells_%s.csv'].open('w', newline='', encoding='utf-8') as f:
        wr = csv.DictWriter(f, fieldnames=keys); wr.writeheader(); wr.writerows([{k: ('' if c[k] is None else c[k]) for k in keys} for c in cells])
    for metric in METRICS[name]:
        for tname, rows in tables[metric].items():
            p = out / ('rank_%s_%s_%s.csv' % (tname, name, metric)); check(not p.exists(), 'exists ' + str(p))
            with p.open('w', newline='', encoding='utf-8') as f:
                wr = csv.DictWriter(f, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows([{k: ('' if v is None else v) for k, v in r.items()} for r in rows])
    targets['section12_%s.md'].write_text(render(name, K, cells, tables, meta), encoding='utf-8')
    targets['inputs_sha256_%s.json'].write_text(json.dumps(dict(count=len(R.read), entries=[dict(path=p, sha256=h, size=s) for p, (h, s) in sorted(R.read.items())]), ensure_ascii=False, indent=1), encoding='utf-8')
    return meta, cells, tables


if __name__ == '__main__':
    assert sys.dont_write_bytecode, 'start with PYTHONDONTWRITEBYTECODE=1'
    m, c, t = run(real_cfg(sys.argv[1]))
    print('ANALYSIS COMPLETE', m['model'], 'cells', len(c), 'windows', m['windows'], 'recordings', m['recordings'])
