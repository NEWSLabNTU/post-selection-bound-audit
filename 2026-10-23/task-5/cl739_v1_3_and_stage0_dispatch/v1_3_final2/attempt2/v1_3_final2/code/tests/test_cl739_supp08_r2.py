"""CL739 supplement 08 r2 tests P27-P32 (v1.3 r4).  Synthetic labels only.
r2 of this file: supersedes tests/test_cl739_supp08.py (e1a76899...); reasons in records/CHECK_SCRIPT_REVISION_02.md.
Run from v1_3_r4/code:
  python -B -m unittest -v tests.test_cl739_supp08_r2 tests.test_cl739_supp07 tests.test_cl739_r2.P03FamilyOne
Environment: CL739_V13R2_CODE (default ../../v1_3_r2/code) for P27.
"""
import json
import os
import shutil
import signal
import subprocess
import sys
import threading
import time
import unittest

import numpy as np

from tests import test_cl739_r2 as T2                 # module import: T2.P01DerivedEntry is not re-collected here
from tests.test_cl739_r2 import C, LB, P, RPL, check, tree_files
from tests.test_cl739_supp07 import R2, S7Base, table
from cl162 import driver_planted as DR
from cl162 import supp07 as S7

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = 'supp07_readings.json'


def run_entry(code, args):
    r = subprocess.run([sys.executable, '-B', '-m', 'cl162.run_planted'] + args, cwd=code,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return r.returncode, r.stdout.decode(), r.stderr.decode()


def same_05(o_ref, o_new):
    """Every file of o_ref (05 outputs incl. DONE.json and MANIFEST.json) byte-identical in o_new; o_new extras."""
    fa, fb = tree_files(o_ref), tree_files(o_new)
    diff = [f for f in fa if f not in fb or open(os.path.join(o_ref, f), 'rb').read() != open(os.path.join(o_new, f), 'rb').read()]
    return diff, sorted(set(fb) - set(fa))


def same_05_injected(o_ref, o_new, inject):
    """r2: an injected run records its --test-inject in CONFIG.json (by design).  Returns the list of differences
    other than exactly that: every other file byte-identical; CONFIG.json equal after removing test_inject, whose
    value must be `inject` (reference: None); MANIFEST.json equal except the CONFIG.json entry."""
    diff, _ = same_05(o_ref, o_new)
    bad = [f for f in diff if f not in ('CONFIG.json', 'MANIFEST.json')]
    cr = json.load(open(os.path.join(o_ref, 'CONFIG.json'), encoding='utf-8'))
    cn = json.load(open(os.path.join(o_new, 'CONFIG.json'), encoding='utf-8'))
    if cr.get('test_inject') is not None or cn.get('test_inject') != inject:
        bad.append('CONFIG.json:test_inject=%r' % cn.get('test_inject'))
    cr.pop('test_inject', None); cn.pop('test_inject', None)
    if cr != cn:
        bad.append('CONFIG.json:other keys')
    mr = json.load(open(os.path.join(o_ref, 'MANIFEST.json'), encoding='utf-8'))
    mn = json.load(open(os.path.join(o_new, 'MANIFEST.json'), encoding='utf-8'))
    mr.pop('CONFIG.json', None); mn.pop('CONFIG.json', None)
    if mr != mn:
        bad.append('MANIFEST.json:entries other than CONFIG.json')
    return bad


def order_ok(out, stderr):
    """DONE.json and MANIFEST.json written before the section-3 phase started."""
    lines = [l for l in stderr.splitlines() if l.startswith('[cl739] ')]
    i_done = next((i for i, l in enumerate(lines) if l.split()[1] == 'done'), None)
    i_s3 = next((i for i, l in enumerate(lines) if 'section 3 start' in l), None)
    t_done = os.stat(os.path.join(out, 'DONE.json')).st_mtime_ns
    t_man = os.stat(os.path.join(out, 'MANIFEST.json')).st_mtime_ns
    t_s7 = os.stat(os.path.join(out, NAME)).st_mtime_ns if os.path.isfile(os.path.join(out, NAME)) else None
    return i_done is not None and i_s3 is not None and i_done < i_s3 and (t_s7 is None or (t_done <= t_s7 and t_man <= t_s7))


class S8Base(S7Base):
    def ident_args(self, out, policy='P_del', form='del', extra=()):
        return self.args(out, policy=policy, form=form, level=0, draw=0, extra=list(extra))

    def driver_for(self, root, inject=None):
        cfg = {'mode': 'rehearsal', 'root': root, 'code_dir': CODE, 'python': sys.executable, 'features': self.feat,
               'labels': self.labdir, 'object_ids': self.ids,
               'matched': self.args('x')[self.args('x').index('--matched') + 1],
               'stat_inference': self.args('x')[self.args('x').index('--stat-inference') + 1],
               'delta': repr(P.DELTA_MM), 'threads': 1, 'parallel': 1, 'gpu_check': False, 'budgets': '3,5,8',
               'band_replicates': 200, 'poll_s': 1, 'launch_gap_s': 0, 'feasibility_record': self.feas, 'max_tries': 3,
               'rehearsal': {'inject': inject or {}}}
        p = root + '.cfg.json'
        json.dump(cfg, open(p, 'w', encoding='utf-8'))
        return DR.Driver(p)


# ================================================================================================ P27 order, bytes
class P27Order(S8Base):
    def test_05_outputs_identical_to_r2_and_written_first(self):
        self.assertTrue(os.path.isdir(os.path.join(R2, 'cl162')), 'set CL739_V13R2_CODE')
        res = {}
        for pol, form in (('G_direct', 'main'), ('P_del', 'del')):
            o2, o4 = self.out('p27r2'), self.out('p27r4')
            rc2, _, _ = run_entry(R2, self.ident_args(o2, pol, form))
            rc4, _, err4 = run_entry(CODE, self.ident_args(o4, pol, form))
            diff, extra = same_05(o2, o4)
            s7 = json.load(open(os.path.join(o4, NAME), encoding='utf-8'))
            res[pol] = (rc2, rc4, diff, extra, order_ok(o4, err4), s7['status'])
            check('P27.%s' % pol, res[pol], (0, 0, [], [NAME], True, 'complete'),
                  res[pol] == (0, 0, [], [NAME], True, 'complete'))
        self.assertTrue(all(v == (0, 0, [], [NAME], True, 'complete') for v in res.values()))

    def test_order_checker_must_fail(self):
        o = self.out('p27x')
        rc, _, err = run_entry(CODE, self.ident_args(o))
        late = os.stat(os.path.join(o, NAME)).st_mtime_ns + 10 ** 9
        os.utime(os.path.join(o, 'DONE.json'), ns=(late, late))          # pretend DONE was written after section 3
        bad_err = err.replace('[cl739] section 3 start', '[cl739] section 3 start-before').replace(
            '\n[cl739] done', '\n[cl739] donex')
        ok = not order_ok(o, err) and not order_ok(o, bad_err)
        self.assertTrue(check('P27.order_must_fail', ok, True, ok))


# ================================================================================================ P28 injections
EXPECT_STAGE = {'load': 'load', 'compute': 'compute', 'write': 'write', 'partial': 'write', 'hang': 'timeout'}


class P28Injections(S8Base):
    def judge(self, out, stderr_text, rc):
        """What the driver records for a group whose try directory holds `out` and this stderr."""
        root = self.out('p28drv')
        d = self.driver_for(root)
        g = 'F1_d00_P_del_del_k00'
        tdir = os.path.join(root, 'groups', g, 'try01')
        shutil.copytree(out, os.path.join(tdir, 'out'))
        open(os.path.join(tdir, 'stderr.log'), 'w', encoding='utf-8').write(stderr_text)
        DR.write_json(os.path.join(root, 'groups', g, 'STATUS.json'),
                      {'gid': g, 'spec': DR.Z('P_del', 1, 0), 'tries': [{'try': 'try01', 'pid': 1, 'gpu': 'cpu', 'start': DR.now()}],
                       'outcome': None})
        try:
            outcome = d.finish(g, rc)
            stopped = False
        except DR.Stop:
            outcome, stopped = 'STOP', True
        st = json.load(open(os.path.join(root, 'groups', g, 'STATUS.json'), encoding='utf-8'))
        return outcome, stopped, len(st['tries'])

    def test_five_failures_and_oom(self):
        ref = self.out('p28ref')
        run_entry(CODE, self.ident_args(ref))
        res, oks = {}, {}
        for mode in ('load', 'compute', 'write', 'partial', 'hang', 'oom'):
            o = self.out('p28' + mode)
            rc, sout, err = run_entry(CODE, self.ident_args(o, extra=['--test-inject', 's07:' + mode, '--s07-timeout-s', '2']))
            diff = same_05_injected(ref, o, 's07:' + mode)
            f = os.path.join(o, NAME)
            s7 = json.load(open(f, encoding='utf-8')) if os.path.isfile(f) else None
            judged = self.judge(o, err, rc)
            res[mode] = {'rc': rc, '05_diff': diff, 'status': s7 and s7['status'], 'stage': s7 and s7.get('failed_stage'),
                         'driver': judged}
            if mode == 'oom':
                ok = rc != 0 and diff == [] and s7 is None and judged == ('complete', False, 1)
            else:
                ok = rc == 0 and diff == [] and s7['status'] == 'failed' and s7['failed_stage'] == EXPECT_STAGE[mode] \
                    and judged == ('complete', False, 1)
            check('P28.%s' % mode, res[mode], 'rc (0, or killed for oom), 05 outputs identical except the recorded '
                  'test_inject, status failed/stage (oom: missing), driver complete without stop or rerun', ok)
            oks[mode] = ok
        self.assertTrue(all(oks.values()), res)
        # must fail: without DONE.json the same oom stderr makes the driver stop the chain
        o = self.out('p28nodone')
        shutil.copytree(os.path.join(self.tmp, [x for x in os.listdir(self.tmp) if x.startswith('p28oom')][0]), o)
        os.remove(os.path.join(o, 'DONE.json'))
        j = self.judge(o, 'RuntimeError: CUDA out of memory', -9)
        self.assertTrue(check('P28.must_fail_no_done', j[:2], ('STOP', True), j[:2] == ('STOP', True)))


# ================================================================================================ P29 SIGKILL under the driver
class P29KillUnderDriver(S8Base):
    def test_kill_during_section3(self):
        root = self.out('p29')
        g = 'F1_d00_P_del_del_k00'
        d = self.driver_for(root, inject={g: 's07:sleep'})
        killed = {}

        def killer():
            sp = os.path.join(root, 'groups', g, 'STATUS.json')
            for _ in range(1200):
                time.sleep(0.25)
                if os.path.isfile(sp):
                    st = json.load(open(sp, encoding='utf-8'))
                    out = os.path.join(root, 'groups', g, st['tries'][-1]['try'], 'out')
                    err = os.path.join(root, 'groups', g, st['tries'][-1]['try'], 'stderr.log')
                    if os.path.isfile(os.path.join(out, 'DONE.json')) and os.path.isfile(err) and \
                            'section 3 start' in open(err, encoding='utf-8', errors='replace').read():
                        time.sleep(1.0)
                        pid = st['tries'][-1]['pid']
                        os.kill(pid, signal.SIGKILL if os.name == 'posix' else signal.SIGTERM)
                        killed['pid'] = pid
                        return
        th = threading.Thread(target=killer)
        th.start()
        stopped = False
        try:
            d.run_groups([DR.Z('P_del', 1, 0)], 'p29')
        except DR.Stop:
            stopped = True
        th.join()
        st = json.load(open(os.path.join(root, 'groups', g, 'STATUS.json'), encoding='utf-8'))
        out = os.path.join(root, 'groups', g, 'try01', 'out')
        lines = open(os.path.join(root, 'driver', 'progress.log'), encoding='utf-8').read().splitlines()
        ok = bool(killed) and not stopped and st['outcome'] == 'complete' and len(st['tries']) == 1 \
            and not os.path.isfile(os.path.join(out, NAME)) and any(l.endswith('complete') and 'END ' + g in l for l in lines)
        self.assertTrue(check('P29.sigkill', (bool(killed), stopped, st['outcome'], len(st['tries'])),
                              (True, False, 'complete', 1), ok))


# ================================================================================================ P30 denominators
class P30Denominators(S8Base):
    def test_relative_to_all(self):
        D0, G0 = self.noise()
        st = S7.Structure(self.dev, self.objects)
        lv = S7.Level(st, 'pdel_slot', table(self.dev, D0, G0))
        u = S7.units(st, lv.pairs())
        recs_with_pairs = {(int(st.day[w]), int(st.rec[w])) for w, _, _ in st.wpairs}
        no_pair_recs = len(self.dev.rec_names) - len(recs_with_pairs)
        ok = u['recordings_total'] == len(self.dev.rec_names) and u['vehicle_days_total'] == len(self.dev.day_names) \
            and u['adjacent_pairs_all'] == st.n_adjacent_all and u['window_pairs_dropped'] == st.n_adjacent_all - u['window_pairs_kept'] \
            and u['recordings_dropped'] == u['recordings_total'] - u['recordings_kept'] and no_pair_recs > 0
        old_dropped = len(recs_with_pairs) - u['recordings_kept']            # r3: only recordings with pairs counted
        self.assertTrue(check('P30.denominators', (u['recordings_total'], u['recordings_dropped'], old_dropped, no_pair_recs),
                              'total = all recordings; dropped includes recordings without eligible window pairs', ok))
        self.assertTrue(check('P30.must_fail_r3_formula', u['recordings_dropped'] - old_dropped, no_pair_recs,
                              u['recordings_dropped'] - old_dropped == no_pair_recs))


# ================================================================================================ P31 addendum 07 binding
class P31Addendum07(T2.P01DerivedEntry):
    def unlock(self, **over):
        over = dict(over)
        if 'addendum07_sha256' not in over:
            over['addendum07_sha256'] = C.sha256_file(RPL.ADDENDUM07_BOUND)
        return T2.P01DerivedEntry.unlock(self, **over)

    def real_ident(self, out, unlock):
        a = self.real_args(out, unlock)
        for flag, val in (('--draw', '0'), ('--level', '0'), ('--form', 'del'), ('--policy', 'P_del')):
            a[a.index(flag) + 1] = val
        return a

    def test_missing_wrong_right(self):
        res = {}
        for name, over in (('missing', {'addendum07_sha256': None}), ('wrong', {'addendum07_sha256': '4' * 64})):
            rf = self.rf
            out = self.out('p31' + name)
            try:
                RPL.main(self.real_ident(out, self.unlock(**over)))
                res[name] = 'ran'
            except RPL.Refused as e:
                res[name] = 'Refused' if not os.path.exists(out) else 'Refused after out'
        out = self.out('p31right')
        rc = RPL.main(self.real_ident(out, self.unlock()))
        d = json.load(open(os.path.join(out, NAME), encoding='utf-8'))
        res['right'] = (rc, d['addendum07_sha256'] == C.sha256_file(RPL.ADDENDUM07_BOUND), d['binding'])
        o2 = self.out('p31syn')
        self.run_group(o2, policy='P_del', form='del', level=0, draw=0)
        d2 = json.load(open(os.path.join(o2, NAME), encoding='utf-8'))
        ok = res['missing'] == 'Refused' and res['wrong'] == 'Refused' and res['right'][:2] == (0, True) \
            and res['right'][2].startswith('CL739 unlock') and d2['binding'].startswith('synthetic table')
        self.assertTrue(check('P31.addendum07', res, "missing/wrong Refused before out; right: unlock value recorded", ok))

    def test_missing_refused_before_arrays(self):
        for k in LB.ARRAYS:
            os.remove(os.path.join(self.rf, k + '.npy'))
        out = self.out('p31arr')
        try:
            RPL.main(self.real_ident(out, self.unlock(addendum07_sha256=None)))
            got = 'ran'
        except RPL.Refused as e:
            got = str(e)
        self.assertTrue(check('P31.before_arrays', got, 'unlock lacks addendum07_sha256', got == 'unlock lacks addendum07_sha256'))


# ================================================================================================ P32 item 7 zero scale
class P32ZeroScale(S8Base):
    def test_zero_scale_undefined(self):
        st = S7.Structure(self.dev, self.objects)
        lv = S7.Level(st, 'pdel_slot', table(self.dev, np.zeros((3, self.dev.n_oi)), np.zeros((3, self.dev.n_o))))
        r = S7.item7(lv, lv.identities('any_two'))
        ok = r['per_system'] == ['undefined'] * 3 and r['mean_of_systems'] == 'undefined'
        self.assertTrue(check('P32.zero_scale', (r['per_system'], r['mean_of_systems']), (['undefined'] * 3, 'undefined'), ok))


if __name__ == '__main__':
    unittest.main()
