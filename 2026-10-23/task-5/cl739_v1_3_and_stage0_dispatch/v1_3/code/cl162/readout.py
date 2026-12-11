"""CL739 v1.3: readings and criteria of the planted-signal control (addendum 05 s4 items 1-7, s5; family 2 per
addendum 06 draft v0.2 s2).  Reads the group outputs of one run root (written by cl162.run_planted under the
driver's layout) and the label-free surfaces; computes V and V_ref from the stored actions; never opens a label table.

Comparisons are strict (equality is not exceedance), on point values; bands are never used to exclude 0 or Delta.
"""
import json
import math
import os

import numpy as np

from . import core as C
from . import planted as P
from . import report as RP

NA = float('nan')


def isnum(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def gid(policy, family, draw, form, level):
    return 'F%d_d%02d_%s_%s_k%02d' % (family, draw, policy, form, level)


def zero_gid(policy, family, draw):
    return gid(policy, family, draw, P.LEVEL0_FORM[policy], 0)


def gmax(xs):
    v = [x for x in xs if isnum(x)]
    return max(v) if v else NA


# ================================================================================================ loading
class Run:
    """The completed groups of a run root and the label-free surfaces of its feature table."""

    def __init__(self, root, dev, surf):
        self.root, self.dev, self.surf = root, dev, surf
        self.groups = {}
        gdir = os.path.join(root, 'groups')
        for g in sorted(os.listdir(gdir)) if os.path.isdir(gdir) else []:
            sp = os.path.join(gdir, g, 'STATUS.json')
            if not os.path.isfile(sp):
                continue
            with open(sp, encoding='utf-8') as f:
                st = json.load(f)
            if st.get('outcome') not in ('complete', 'fit_incomplete'):
                continue
            out = os.path.join(gdir, g, st['final_try'], 'out')
            with open(os.path.join(out, 'report_planted.json'), encoding='utf-8') as f:
                rep = json.load(f)
            self.groups[g] = {'status': st, 'out': out, 'report': rep, 'spec': st['spec']}
        self._acts = {}

    def has(self, g):
        return g in self.groups

    def complete(self, g):
        return g in self.groups and self.groups[g]['report'].get('complete') is True

    def acts(self, g, s):
        key = (g, s)
        if key not in self._acts:
            sp = self.groups[g]['spec']
            p = os.path.join(self.groups[g]['out'], 'actions', '%s_s%d.csv' % (sp['policy'], C.SYSTEMS[s]))
            self._acts[key] = P.actions_from_csv(self.dev, p, C.kind_of(sp['policy'])) if os.path.isfile(p) else None
        return self._acts[key]

    def U(self, g):
        """Three-system mean U (point) or NaN when the group is missing or incomplete."""
        if not self.complete(g):
            return NA
        return float(self.groups[g]['report']['mean_of_systems']['U']['value'])

    def U_sys(self, g, s):
        if g not in self.groups:
            return NA
        ps = self.groups[g]['report']['per_system'].get(str(C.SYSTEMS[s]), {})
        return float(ps['U']['value']) if ps.get('status') == 'ok' else NA

    def V(self, g_actions, plant):
        """(per-system list, three-system mean) of V of group g_actions' actions on the planted component `plant`."""
        if g_actions not in self.groups:
            return [NA] * 3, NA
        vals = []
        for s in range(3):
            a = self.acts(g_actions, s)
            vals.append(P.V_of(self.dev, a, plant) if a is not None else NA)
        return vals, (RP.nan_mean(vals) if all(isnum(v) for v in vals) else NA)


# ================================================================================================ criteria (s5)
def recovered(U, V, Vref, delta, M):
    """Recovery: U > max(Delta, M) and V > max(0, V_ref).  None when an input is NA."""
    if not all(isnum(x) for x in (U, V, Vref, M)):
        return None
    return U > max(delta, M) and V > max(0.0, Vref)


def captured(V, Vref):
    if not all(isnum(x) for x in (V, Vref)):
        return None
    return V > max(0.0, Vref)


def partial(U, V, Vref, delta, M):
    c, r = captured(V, Vref), recovered(U, V, Vref, delta, M)
    if c is None or r is None:
        return None
    return c and not r


def upward_closed(levels, rec_set):
    """True when every tested level above a recovered level is recovered."""
    lv = sorted(levels)
    seen = False
    for k in lv:
        if k in rec_set:
            seen = True
        elif seen:
            return False
    return True


def below_level(grid, L1):
    """Next tested level below L1 in the ladder's tested grid; 0 (the zero level) when L1 is the lowest."""
    lower = [k for k in grid if k < L1]
    return max(lower) if lower else 0


class Reader:
    def __init__(self, run, B, grids, delta=P.DELTA_MM):
        """grids: tested nonzero levels per form, e.g. {'main': (2,4,8,16), 'sparse': (4,8,16), 'del': (2,4,8)}."""
        self.run, self.B, self.grids, self.delta = run, int(B), grids, delta
        self.zero_draws = list(range(1, self.B + 1))

    def plant(self, form, k):
        try:
            return self.run.surf.plant(form, k)
        except P.LadderNotRun:
            return None

    def M(self, policy, family):
        Us = [self.run.U(zero_gid(policy, family, d)) for d in self.zero_draws]
        return gmax(Us), sum(1 for u in Us if isnum(u)), Us

    def cell(self, policy, family, draw, form, k, M):
        """One (level, form, family, draw) cell of s4 item 1 with the s5 judgement."""
        g = gid(policy, family, draw, form, k)
        z = zero_gid(policy, family, draw)
        rec = {'group': g, 'present': self.run.has(g), 'complete': self.run.complete(g)}
        plant = None if k == 0 else self.plant(form, k)
        if k and plant is None:                          # the ladder's A is not a positive finite number: not run
            rec.update(ladder_not_run=True, U=NA, V=NA, V_ref=NA, recovered=None, partial=None, captured=None, M=M)
            return rec
        U = self.run.U(g) if k else self.run.U(z)
        if plant is None:                                # zero level: no planted component, V = V_ref = 0
            Vs, V = [0.0] * 3, (0.0 if self.run.has(z) else NA)
            Vrs, Vr = [0.0] * 3, (0.0 if self.run.has(z) else NA)
        else:
            Vs, V = self.run.V(g, plant)
            Vrs, Vr = self.run.V(z, plant)
        rec.update(U=U, U_per_system=[self.run.U_sys(g if k else z, s) for s in range(3)], V=V, V_per_system=Vs,
                   V_ref=Vr, V_ref_per_system=Vrs,
                   V_minus_Vref=(V - Vr) if isnum(V) and isnum(Vr) else NA,
                   U_minus_V=(U - V) if isnum(U) and isnum(V) else NA, M=M,
                   recovered=recovered(U, V, Vr, self.delta, M), partial=partial(U, V, Vr, self.delta, M),
                   captured=captured(V, Vr))
        if self.run.complete(g if k else z):
            rep = self.run.groups[g if k else z]['report']
            rec['U_band_mean_of_systems'] = rep['mean_of_systems']['U'].get('band')
        return rec

    # ------------------------------------------------------------------ L1 after stage 2 (driver) and the ladder table
    def ladder(self, name, policy, form):
        grid = list(self.grids.get(form, ()))
        M, nM, Us = self.M(policy, 1)
        cells = {k: self.cell(policy, 1, 1, form, k, M) for k in grid}
        rec_set = {k for k, c in cells.items() if c['recovered'] is True}
        incomplete = any(c['recovered'] is None for c in cells.values()) or nM < len(self.zero_draws)
        L1 = min(rec_set) if rec_set else None
        out = {'ladder': name, 'policy': policy, 'form': form, 'tested_grid': grid, 'M': M, 'M_valid_draws': nM,
               'zero_U_family1': Us, 'draw1': cells, 'recovered_draw1': sorted(rec_set), 'L1': L1,
               'monotone': upward_closed(grid, rec_set), 'fit_incomplete': incomplete}
        if L1 is not None:
            below = below_level(grid, L1)
            out['below'] = below
            out['boundary'] = {}
            for d in (1, 2, 3):
                out['boundary'][str(d)] = {'L1': self.cell(policy, 1, d, form, L1, M),
                                           'below': self.cell(policy, 1, d, form if below else P.LEVEL0_FORM[policy],
                                                              below, M)}
            b = out['boundary']
            l1_all = all(b[str(d)]['L1']['recovered'] is True for d in (1, 2, 3))
            below_none = all(b[str(d)]['below']['recovered'] is False for d in (1, 2, 3))
            if any(b[str(d)][x]['recovered'] is None for d in (1, 2, 3) for x in ('L1', 'below')):
                out['fit_incomplete'] = True
            out['L_star'] = L1 if (l1_all and below_none and out['monotone']) else None
            out['boundary_consistent'] = l1_all and below_none
        return out

    def negative_control(self):
        M, _, _ = self.M('G_direct', 1)
        c = self.cell('G_direct', 1, 1, 'neg', P.NEG_K, M)
        plant = self.plant('neg', P.NEG_K)
        zV = [self.run.V(zero_gid('G_direct', 1, d), plant)[1] for d in self.zero_draws] if plant is not None else []
        vmax = gmax(zV)
        f1 = isnum(c['U']) and isnum(c['V']) and isnum(c['V_ref']) and c['U'] > self.delta and c['V'] > max(0.0, c['V_ref'])
        f2 = isnum(c['V']) and isnum(vmax) and c['V'] > vmax
        nd = not (isnum(c['U']) and isnum(c['V']) and isnum(c['V_ref']) and isnum(vmax))
        return {'cell': c, 'zero_V_on_flipped_surface': zV, 'zero_V_max': vmax,
                'fail_clause_U_and_V': bool(f1), 'fail_clause_V_above_zero_max': bool(f2),
                'failed': bool(f1 or f2), 'undetermined': nd}

    def l1_decisions(self):
        return {name: self.ladder(name, pol, form) for name, pol, form in P.LADDERS if self.grids.get(form)}

    # ------------------------------------------------------------------ s4 item 2: real against the zero draws
    @staticmethod
    def position(real, zeros):
        valid = [z for z in zeros if isnum(z)]
        n = len(valid)
        out = {'valid_draws': n, 'real': real if isnum(real) else NA}
        if not isnum(real) or n == 0:
            out.update(position=NA, below=NA, tied=NA, above=NA, real_minus_zero_mean=NA, mc_se=NA)
            return out
        below = sum(1 for z in valid if z < real)
        tied = sum(1 for z in valid if z == real)
        above = sum(1 for z in valid if z > real)
        mean = math.fsum(valid) / n
        sd = math.sqrt(math.fsum((z - mean) ** 2 for z in valid) / (n - 1)) if n >= 2 else NA
        out.update(position=below + 1, of=n + 1, below=below, tied=tied, above=above, real_minus_zero_mean=real - mean,
                   mc_se=(sd / math.sqrt(n)) if isnum(sd) else NA, zero_mean=mean, zero_sd_ddof1=sd)
        return out

    def quantity(self, g, q, s=None):
        if g not in self.run.groups:
            return NA
        rep = self.run.groups[g]['report']
        if s is None:
            if not rep.get('complete'):
                return NA
            m = rep['mean_of_systems']
            v = m[q]['value'] if q == 'U' else m[q]
        else:
            ps = rep['per_system'].get(str(C.SYSTEMS[s]), {})
            if ps.get('status') != 'ok':
                return NA
            v = ps[q]['value'] if q in ('U', 'spearman') else ps[q]
        return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else NA

    def real_vs_zero(self, policy, identity_same, ref_values):
        """ref_values: {(q, s or None): value} from the first-round files, used when identity_same is True."""
        gI = gid(policy, 1, 0, P.LEVEL0_FORM[policy], 0)
        out = {}
        for q in ('U', 'spearman', 'acted_windows', 'acted_real_mean'):
            for s in (None, 0, 1, 2):
                key = 'mean_of_systems' if s is None else str(C.SYSTEMS[s])
                if identity_same and (q, s) in ref_values and not (policy == 'P_del' and q == 'spearman'):
                    real, src = ref_values[(q, s)], 'first-round stored value (identity rule: identical)'
                else:
                    real, src = self.quantity(gI, q, s), 'identity-permutation run'
                zeros = [self.quantity(zero_gid(policy, 1, d), q, s) for d in self.zero_draws]
                rec = self.position(real, zeros)
                rec['real_source'] = src
                out.setdefault(q, {})[key] = rec
        return out

    def family_range(self, policy, family):
        Us = [self.run.U(zero_gid(policy, family, d)) for d in self.zero_draws]
        v = [u for u in Us if isnum(u)]
        if not v:
            return {'valid_draws': 0}
        return {'valid_draws': len(v), 'min': min(v), 'max': max(v), 'mean': math.fsum(v) / len(v),
                'range': max(v) - min(v), 'values': Us}

    def trigger(self, real_U):
        """Conditional follow-up (s3): real three-system mean U of G_direct or P_del strictly below or strictly above
        every valid family-1 zero draw."""
        res = {}
        for pol in ('G_direct', 'P_del'):
            Us = [u for u in (self.run.U(zero_gid(pol, 1, d)) for d in self.zero_draws) if isnum(u)]
            r = real_U.get(pol)
            res[pol] = {'real': r, 'valid_zero_draws': len(Us),
                        'extreme': bool(isnum(r) and Us and (all(r < u for u in Us) or all(r > u for u in Us)))}
        res['triggered_by_position'] = res['G_direct']['extreme'] or res['P_del']['extreme']
        return res

    def rswap_diffs(self):
        gI = gid('G_direct', 1, 0, 'main', 0)
        out = {}
        for pol in ('G_direct', 'P_del'):
            gI = zero_gid(pol, 1, 0)
            if gI not in self.run.groups:
                continue
            ref = [np.load(os.path.join(self.run.groups[gI]['out'], 'rswap', 'Rswap_window_U_s%d.npy' % C.SYSTEMS[s]))
                   for s in range(3)]
            for d in self.zero_draws:
                g = zero_gid(pol, 1, d)
                if g not in self.run.groups:
                    continue
                rec = []
                for s in range(3):
                    p = os.path.join(self.run.groups[g]['out'], 'rswap', 'Rswap_window_U_s%d.npy' % C.SYSTEMS[s])
                    v = np.load(p)
                    dlt = v - ref[s]
                    rec.append({'max_abs_diff': float(np.max(np.abs(dlt))), 'n_nonzero': int(np.sum(dlt != 0))})
                out[g] = rec
        return out

    def family2_check(self, ladders, feasible, followup_ran):
        out = {}
        for name, pol, form in (('G_main', 'G_direct', 'main'), ('P_main', 'P_del', 'del')):
            lad = ladders.get(name)
            if not feasible.get(pol) or not lad or lad.get('L1') is None:
                out[name] = {'run': False, 'reason': 'family 2 not feasible for %s' % pol if not feasible.get(pol)
                             else 'no L1'}
                continue
            L1, below = lad['L1'], lad['below']
            M2 = self.M(pol, 2)[0] if followup_ran else NA
            M1 = lad['M']
            rows = {}
            for lev in (L1, below):
                f = form if lev else P.LEVEL0_FORM[pol]
                c2 = self.cell(pol, 2, 1, f, lev, M2 if followup_ran else M1)
                c1 = self.cell(pol, 1, 1, f, lev, M1)
                rows[str(lev)] = {'family2_draw1': c2, 'family1_draw1': c1}
            c2, c1 = rows[str(L1)]['family2_draw1'], rows[str(L1)]['family1_draw1']
            cap = None if c2['captured'] is None or c1['captured'] is None else (c2['captured'] == c1['captured'])
            full = 'undetermined'
            if followup_ran:
                r2 = recovered(c2['U'], c2['V'], c2['V_ref'], self.delta, M2)
                r1 = c1['recovered']
                full = None if r2 is None or r1 is None else bool(r2 == r1)
            out[name] = {'run': True, 'L1': L1, 'below': below, 'rows': rows, 'capture_agrees': cap,
                         'full_recovery_agrees': full, 'M_family2': M2}
        return out

    # ------------------------------------------------------------------ the whole reading
    def full(self, stage0, identity, ref_values, feasible, followup_ran):
        ladders = self.l1_decisions()
        neg = self.negative_control()
        out = {'B': self.B, 'delta_mm': self.delta, 'tested_grids': {k: list(v) for k, v in self.grids.items()}}
        out['item1_ladders'] = ladders
        out['negative_control'] = neg
        same = bool(identity and identity.get('all_same'))
        out['identity_rule'] = {'all_same': same, 'source': 'identity_check.json'}
        out['item2_real_vs_zero'] = {p: self.real_vs_zero(p, same, ref_values.get(p, {})) for p in ('G_direct', 'P_del')}
        out['item3_rswap_window_diffs'] = self.rswap_diffs()
        bsd = {}
        for pol in ('G_direct', 'P_del'):
            g = zero_gid(pol, 1, 0)
            if g in self.run.groups:
                bsd[pol] = self.run.groups[g]['report'].get('background_sd')
        out['item4'] = {'stage0': stage0, 'background_sd_from_identity_runs': bsd}
        it5 = {}
        for g, ent in sorted(self.run.groups.items()):
            rep = ent['report']
            it5[g] = {'per_system': {k: {'item5': v.get('item5'), 'rswap_shares': v.get('rswap_shares')}
                                     for k, v in rep['per_system'].items()},
                      'mean_of_systems_item5': rep['mean_of_systems'].get('item5') if rep.get('complete') else NA,
                      'rswap_mean_of_systems': rep.get('rswap_mean_of_systems')}
        out['item5'] = it5
        out['item6_family2'] = self.family2_check(ladders, feasible, followup_ran)
        out['item7_zero_ranges'] = {p: {'family1': self.family_range(p, 1),
                                        'family2': self.family_range(p, 2) if followup_ran else 'not run'}
                                    for p in ('G_direct', 'P_del')}
        if followup_ran:
            for p in ('G_direct', 'P_del'):
                real = out['item2_real_vs_zero'][p]['U']['mean_of_systems']['real']
                r = out['item7_zero_ranges'][p]
                rec = {}
                for fam in ('family1', 'family2'):
                    fr = r[fam]
                    if isinstance(fr, dict) and fr.get('valid_draws'):
                        rec[fam] = {'inside_range': fr['min'] <= real <= fr['max'] if isnum(real) else NA,
                                    'real_minus_mean_mm': real - fr['mean'] if isnum(real) else NA}
                r['real_location'] = rec
        out['statement_class'] = self.classes(ladders, neg)
        return out

    def classes(self, ladders, neg):
        """s5 priority: negative-control failure > incomplete fit > non-monotone or boundary-inconsistent > rest."""
        out = {}
        for name, lad in ladders.items():
            if name.startswith('G_') and neg['failed']:
                cls = 'negative_control_failed: no ladder sentence'
            elif lad.get('fit_incomplete') or (name.startswith('G_') and neg['undetermined']):
                cls = 'fit_incomplete'
            elif not lad['monotone']:
                cls = 'non_monotone: no L*'
            elif lad.get('L1') is not None and not lad.get('boundary_consistent'):
                cls = 'boundary_inconsistent'
            elif lad.get('L1') is None:
                cls = 'no_L1: no level recovered on draw 1'
            else:
                cls = 'L_star=%d' % lad['L_star']
            out[name] = cls
        return out


def write_json(path, obj):
    if os.path.exists(path):
        raise FileExistsError(path)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(RP.strip_private(obj), f, indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False)
        f.write('\n')
