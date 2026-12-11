"""CL739 supplement 07 tests P20-P26 (addendum 07 draft v0.14 s3 readings in the identity run).  Synthetic labels only.
Run from v1_3_r3/code:  python -B -m unittest -v tests.test_cl739_supp07 tests.test_cl739_r2.P03FamilyOne
Environment: CL739_V13R2_CODE = the v1.3 r2 code directory (default ../../v1_3_r2/code) for P21.
"""
import copy
import json
import math
import os
import subprocess
import sys
import unittest

import numpy as np

from tests.test_cl739_r2 import Base, C, P, RPL, check, tree_files, INPUTS, DELTA, BUD
from cl162 import supp07 as S7

R2 = os.environ.get('CL739_V13R2_CODE', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                                      '..', '..', 'v1_3_r2', 'code'))
M_TEST = 199


def table(dev, D0, G0):
    """An in-memory table with the three systems given (arrays (3, n_oi) and (3, n_o)) on metric Top-1."""
    D = np.zeros((3, 3, dev.n_oi)); G = np.zeros((3, 3, dev.n_o))
    D[:, 0, :] = D0; G[:, 0, :] = G0
    return {'header': {}, 'D': D, 'Gdel': G}


class S7Base(Base):
    def rng(self, k):
        return np.random.Generator(np.random.PCG64(9000 + k))

    def noise(self, sd=1.0, k=1):
        r = self.rng(k)
        return r.normal(0, sd, (3, self.dev.n_oi)), r.normal(0, sd, (3, self.dev.n_o))

    def persistent(self, amp=5.0, k=2):
        """noise + a persistent component per identity (recording, object, role)."""
        dev, ob = self.dev, self.objects
        r = self.rng(k)
        D0, G0 = self.noise(1.0, k + 10)
        us, uc = {}, {}
        for w in range(dev.n_repl):
            rec = int(dev.rec[dev.repl_eval[w]])
            L = int(dev.n_rows[w] // 14)
            a = int(dev.row_off[w])
            for p, o in enumerate(ob.slot[w]):
                u = us.setdefault((rec, o), r.normal(0, amp, 3))
                G0[:, w * 14 + p] += u
                D0[:, a + p * L:a + (p + 1) * L] += u[:, None]
            for q, i in enumerate(ob.cand[w]):
                u = uc.setdefault((rec, i), r.normal(0, amp, 3))
                D0[:, a + q:a + 14 * L:L] += u[:, None]
        return D0, G0


# ================================================================================================ P20, P21, P26
class P20IdentityOnly(S7Base):
    def test_only_identity_runs_write_the_file(self):
        got = {}
        for name, kw in (('id_G', dict(draw=0, level=0, form='main')), ('id_P', dict(policy='P_del', draw=0, level=0, form='del')),
                         ('d1_zero', dict(draw=1, level=0, form='main')), ('d1_k2', dict(draw=1, level=2, form='main'))):
            out = self.out('p20' + name)
            self.assertIn(self.run_group(out, **kw), (0, 1))
            got[name] = os.path.isfile(os.path.join(out, S7.OUTPUT_NAME))
            if got[name]:
                d = json.load(open(os.path.join(out, S7.OUTPUT_NAME), encoding='utf-8'))
                got[name + '_status'] = d['status']
        exp = {'id_G': True, 'id_P': True, 'd1_zero': False, 'd1_k2': False, 'id_G_status': 'complete', 'id_P_status': 'complete'}
        self.assertTrue(check('P20.identity_only', got, exp, got == exp))


class P21OneNewFile(S7Base):
    def r2_run(self, out, policy, form):
        a = self.args(out, policy=policy, form=form, level=0, draw=0)
        r = subprocess.run([sys.executable, '-B', '-m', 'cl162.run_planted'] + a, cwd=R2, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'),
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return r.returncode

    def compare(self, o2, o3):
        f2, f3 = tree_files(o2), tree_files(o3)
        extra = sorted(set(f3) - set(f2))
        same = [f for f in f2 if f != 'MANIFEST.json' and open(os.path.join(o2, f), 'rb').read() == open(os.path.join(o3, f), 'rb').read()]
        m2 = json.load(open(os.path.join(o2, 'MANIFEST.json'))); m3 = json.load(open(os.path.join(o3, 'MANIFEST.json')))
        m3m = {k: v for k, v in m3.items() if k != S7.OUTPUT_NAME}
        return extra, len(same) == len(f2) - 1, m3m == m2, len(f2)

    def test_existing_bytes_unchanged(self):
        self.assertTrue(os.path.isdir(os.path.join(R2, 'cl162')), 'set CL739_V13R2_CODE')
        res = {}
        for pol, form in (('G_direct', 'main'), ('P_del', 'del')):
            o2, o3 = self.out('p21r2'), self.out('p21r3')
            self.assertIn(self.r2_run(o2, pol, form), (0, 1))
            self.assertIn(self.run_group(o3, policy=pol, form=form, level=0, draw=0), (0, 1))
            res[pol] = self.compare(o2, o3)
            ok = res[pol][0] == [S7.OUTPUT_NAME] and res[pol][1] and res[pol][2]
            check('P21.%s' % pol, res[pol], ([S7.OUTPUT_NAME], True, True, 'n files'), ok)
            self.assertTrue(ok)
        # must fail: one changed byte in an existing output is detected
        o2, o3 = self.out('p21r2x'), self.out('p21r3x')
        self.r2_run(o2, 'P_del', 'del')
        self.run_group(o3, policy='P_del', form='del', level=0, draw=0)
        p = os.path.join(o3, 'actions', 'P_del_s20261006.csv')
        b = bytearray(open(p, 'rb').read()); b[-2] = ord('7') if b[-2] != ord('7') else ord('6'); open(p, 'wb').write(bytes(b))
        ex = self.compare(o2, o3)
        self.assertTrue(check('P21.must_fail', ex[1], False, ex[1] is False))


class P26FailureKeepsOutputs(S7Base):
    def test_failure_record_and_outputs_kept(self):
        o_ok, o_bad = self.out('p26ok'), self.out('p26bad')
        self.run_group(o_ok, policy='P_del', form='del', level=0, draw=0)
        orig = S7.compute
        try:
            def boom(*a, **k):
                raise RuntimeError('injected supp07 failure')
            S7.compute = boom
            rc = self.run_group(o_bad, policy='P_del', form='del', level=0, draw=0)
        finally:
            S7.compute = orig
        d = json.load(open(os.path.join(o_bad, S7.OUTPUT_NAME), encoding='utf-8'))
        same = all(open(os.path.join(o_ok, f), 'rb').read() == open(os.path.join(o_bad, f), 'rb').read()
                   for f in tree_files(o_ok) if f not in (S7.OUTPUT_NAME, 'MANIFEST.json'))
        ok = rc == 0 and d['status'] == 'failed' and d['error_type'] == 'RuntimeError' and same
        self.assertTrue(check('P26.failure', (rc, d['status'], same), (0, 'failed', True), ok))


# ================================================================================================ P22
class P22NotPrinted(S7Base):
    def test_no_content_in_stdout_or_logs(self):
        out = self.out('p22')
        a = self.args(out, policy='G_direct', form='main', level=0, draw=0)
        r = subprocess.run([sys.executable, '-B', '-m', 'cl162.run_planted'] + a, cwd=os.path.dirname(os.path.dirname(S7.__file__)),
                           env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        text = r.stdout.decode() + r.stderr.decode()
        d = json.load(open(os.path.join(out, S7.OUTPUT_NAME), encoding='utf-8'))
        vals = [repr(d['levels']['gd_action']['nested']['T_real']), repr(d['alignment']['main']['k_bar']),
                repr(d['levels']['gd_slot_marginal']['pair_equal']['T_real'])]
        leaked = [v for v in vals if v in text]
        lines_ok = all(ln.startswith('[cl739] ') for ln in r.stderr.decode().splitlines() if ln.strip())
        src = ''.join(open(os.path.join(os.path.dirname(S7.__file__), f), encoding='utf-8').read() for f in ('driver_planted.py', 'readout.py'))
        refs = [n for n in (S7.OUTPUT_NAME, 'supp07') if n in src]
        ok = r.returncode == 0 and not leaked and lines_ok and not refs and r.stdout == b''
        self.assertTrue(check('P22.not_printed', (r.returncode, leaked, lines_ok, refs), (0, [], True, []), ok))
        fake = text + '\n[cl739] T=%s' % vals[0]
        self.assertTrue(check('P22.must_fail', vals[0] in fake, True, vals[0] in fake))


# ================================================================================================ P23
class P23ReferenceStream(S7Base):
    def test_stream(self):
        same1 = all(np.array_equal(S7.perm_window(1, j, w, int(self.dev.n_rows[w] // 14))[0], P.family1_window(w, j, int(self.dev.n_rows[w] // 14))[0])
                    and np.array_equal(S7.perm_window(1, j, w, int(self.dev.n_rows[w] // 14))[1], P.family1_window(w, j, int(self.dev.n_rows[w] // 14))[1])
                    for j in (1, 7, 19) for w in range(self.dev.n_repl))
        diff11 = sum(not np.array_equal(S7.perm_window(11, j, w, int(self.dev.n_rows[w] // 14))[0], P.family1_window(w, j, int(self.dev.n_rows[w] // 14))[0])
                     for j in (1, 7, 19) for w in range(self.dev.n_repl))
        D0, G0 = self.noise()
        res = S7.compute(self.dev, table(self.dev, D0, G0), self.objects, self.surf, 'P_del', M=5, registered=3)
        # registered draw j recomputed through planted.Permutations (registered stream) gives the same T
        lv = S7.Level(S7.Structure(self.dev, self.objects), 'pdel_slot', table(self.dev, D0, G0))
        perms = P.Permutations(self.dev, 1, 2)
        per, _, _ = S7.covariance_T(lv, list(zip(perms.pi, perms.rho)))
        t2 = S7.mean3([x[0] for x in per])
        ok = same1 and diff11 > 0 and res['levels']['pdel_slot']['nested']['registered_draws_T'][1] == t2 and res['M'] == 5
        self.assertTrue(check('P23.stream', (same1, diff11 > 0, res['levels']['pdel_slot']['nested']['registered_draws_T'][1] == t2),
                              (True, True, True), ok))


# ================================================================================================ P24 known answers
class P24KnownAnswers(S7Base):
    def test_a_identity_hand(self):
        D0, G0 = self.noise()
        tb = table(self.dev, D0, G0)
        st = S7.Structure(self.dev, self.objects)
        lv = S7.Level(st, 'pdel_slot', tb)
        res = S7.compute(self.dev, tb, self.objects, self.surf, 'P_del', M=3, registered=1)
        # independent: centre per window, slot pairs, nested by hand
        dev, ob = self.dev, self.objects
        hand = []
        for s in range(3):
            xt = G0[s].reshape(-1, 14) - G0[s].reshape(-1, 14).mean(axis=1, keepdims=True)
            groups = {}
            for j, (w, w2, g) in enumerate(st.wpairs):
                for p, o in enumerate(ob.slot[w]):
                    if o in ob.slot[w2]:
                        groups.setdefault((int(st.day[w]), int(st.rec[w]), j), []).append(xt[w, p] * xt[w2, ob.slot[w2].index(o)])
            byrec = {}
            for (d, r, j), v in groups.items():
                byrec.setdefault((d, r), []).append(np.mean(v))
            byday = {}
            for (d, r), v in byrec.items():
                byday.setdefault(d, []).append(np.mean(v))
            hand.append(np.mean([np.mean(v) for v in byday.values()]))
        got = res['levels']['pdel_slot']['nested']['T_real']
        ok = abs(got - np.mean(hand)) < 1e-12
        self.assertTrue(check('P24.a_identity', (got, float(np.mean(hand))), 'equal', ok))

    def test_b_persistence_vs_noise(self):
        Dp, Gp = self.persistent()
        Dn, Gn = self.noise(5.0, 7)
        rp = S7.compute(self.dev, table(self.dev, Dp, Gp), self.objects, self.surf, 'P_del', M=M_TEST, registered=1)
        rn = S7.compute(self.dev, table(self.dev, Dn, Gn), self.objects, self.surf, 'P_del', M=M_TEST, registered=1)
        gp = rp['levels']['pdel_slot']['nested']['reference']['g']
        gn = rn['levels']['pdel_slot']['nested']['reference']['g']
        ok = gp <= 0.05 * M_TEST and gn > 0.05 * M_TEST
        self.assertTrue(check('P24.b_persistence', (gp, gn), ('<=5% of M', '>5% of M'), ok))

    def test_c_known_projection_three_forms(self):
        res = {}
        for form, pol, c in (('main', 'G_direct', 2.0), ('sparse', 'G_direct', 3.0), ('del', 'P_del', -1.5)):
            D0, G0 = self.noise(1e-6, 3)
            if form == 'del':
                G0 = G0 + c * self.surf.fdel[None, :]
            else:
                F = self.surf.f if form == 'main' else self.surf.f_g
                D0 = D0 + c * F[None, :]
            r = S7.compute(self.dev, table(self.dev, D0, G0), self.objects, self.surf, pol, M=3, registered=1)['alignment'][form]
            A = S7.size_of(self.surf, form, S7.form_surface(self.surf, form))
            An = S7.size_of(self.surf, form, -S7.form_surface(self.surf, form))
            exp_k = c * A / P.DELTA_MM
            res[form] = (r['status'], abs(r['k_bar'] - exp_k) < 1e-4 * max(1, abs(exp_k)),
                         abs(r.get('k_minus_F', abs(c) * An / P.DELTA_MM) - abs(c) * An / P.DELTA_MM) < 1e-4)
        ok = res['main'][0] == 'same direction' and res['sparse'][0] == 'same direction' and res['del'][0] == 'opposite' \
            and all(v[1] and v[2] for v in res.values())
        self.assertTrue(check('P24.c_projection', res, 'k matches c; del opposite with k_{-F}', ok))

    def test_d_zero_and_undefined(self):
        tb = table(self.dev, np.zeros((3, self.dev.n_oi)), np.zeros((3, self.dev.n_o)))
        r0 = S7.compute(self.dev, tb, self.objects, self.surf, 'P_del', M=2, registered=1)['alignment']['del']['status']
        s = copy.copy(self.surf)
        s.f_g = np.zeros_like(self.surf.f_g)
        ru = S7.compute(self.dev, tb, self.objects, s, 'G_direct', M=2, registered=1)['alignment']['sparse']['status']
        self.assertTrue(check('P24.d_branches', (r0, ru), ('projection zero', 'undefined'), r0 == 'projection zero' and ru == 'undefined'))

    def test_e_mixed_signs_mean_of_beta(self):
        F = self.surf.f
        D0 = np.stack([2.0 * F, -1.0 * F, -0.5 * F])
        r = S7.compute(self.dev, table(self.dev, D0, np.zeros((3, self.dev.n_o))), self.objects, self.surf, 'G_direct', M=2, registered=1)['alignment']['main']
        bbar = (2.0 - 1.0 - 0.5) / 3.0
        A = self.surf.size_swap(F)
        ok = r['status'] == 'same direction' and abs(r['beta_bar'] - bbar) < 1e-12 and abs(r['k_bar'] - bbar * A / P.DELTA_MM) < 1e-12 \
            and 'k_minus_F' not in r
        self.assertTrue(check('P24.e_mean_of_beta', (r['status'], r['beta_bar']), ('same direction', bbar), ok))

    def test_items_6_7(self):
        D0, G0 = self.noise()
        tb = table(self.dev, D0, G0)
        st = S7.Structure(self.dev, self.objects)
        lv = S7.Level(st, 'pdel_slot', tb)
        ids = lv.identities('any_two')
        lv.xt = np.ones_like(lv.xt)                      # equal scale everywhere: item 7 equals n_corr/n_ind
        r7 = S7.item7(lv, ids)
        cnt = np.bincount(ids)
        cov = cnt[ids] >= 2
        r6 = S7.item6(lv, ids)
        ok = all(abs(x - r7['equal_scale_value_n_corr_over_n_ind']) < 1e-12 for x in r7['per_system']) \
            and all(abs(x - 1.0) < 1e-12 for x in r6['per_system']) and r6['covered_entries'] == int(cov.sum())
        self.assertTrue(check('P24.items67', (r7['per_system'][0], r7['equal_scale_value_n_corr_over_n_ind'], r6['per_system'][0]),
                              'item7 = n_corr/n_ind; item6 = 1', ok))


if __name__ == '__main__':
    unittest.main()
