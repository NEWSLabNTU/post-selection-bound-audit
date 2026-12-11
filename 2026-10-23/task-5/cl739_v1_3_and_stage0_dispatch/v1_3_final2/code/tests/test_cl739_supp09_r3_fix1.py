"""CL739 supplement 09 r3 tests (v1.3 r5), fix 1.  Synthetic labels only.
fix 1 supersedes tests/test_cl739_supp09_r3.py (fbc57be3...): the two must-fail fixture picks in P28R take the output
*directory* (os.listdir order on Linux put p28Room_NNN.timing.json first, NotADirectoryError on 241); nothing else
changed (records/CHECK_SCRIPT_REVISION_05.md).
Supersedes the r2-design file tests/test_cl739_supp09.py (d327a4ec..., archived in records/superseded/supp09_r2_design/,
its one run stopped unread when r3 arrived); reasons in records/CHECK_SCRIPT_REVISION_04.md (the r3 injection
'sigblock' replaces 'chang'; the must-fail stand-in is a main-process SIGALRM limit instead of r4's interrupt_main).
P28R: revision of P28 (tests/test_cl739_supp08_r2.py P28Injections, kept unchanged in the tree and not run any more).
  Ruling (supplement 09 s0): (a) the readings file is not a 05 output and is excluded from the 05 comparison;
  (b) the short time limit is given only to the hang injections; the others run with the default limit.
  Expected exit status of the timeout cases follows r5's design (the watchdog ends the process: non-zero); reasons in
  records/CHECK_SCRIPT_REVISION_03.md.  The oom case is property 4 (supplement 09 r3): the phase runs in the group
  process, so the out-of-memory text reaches the driver through the group's stderr.log, as in r4.
P33: property 1 under the real chain's launch mode (new session, SIGINT ignored, as `nohup setsid ... &`); posix only.
Run from v1_3_r5/code:
  python -B -m unittest -v tests.test_cl739_supp09_r3
Environment: CL739_V13R4_CODE (default ../../v1_3_r4/code) for P34 and the r4 must-fail case of P33.
"""
import json
import os
import shutil
import signal
import subprocess
import sys
import time
import unittest

from tests.test_cl739_r2 import check
from tests import test_cl739_supp08_r2 as T8        # module import: T8.P28Injections is not re-collected here
from tests.test_cl739_supp08_r2 import CODE, NAME, S8Base, run_entry, same_05_injected
from cl162 import s07_watchdog as WD

R4 = os.environ.get('CL739_V13R4_CODE', os.path.join(CODE, '..', '..', 'v1_3_r4', 'code'))
SHORT_S = 2.0
LIMIT_S = SHORT_S + WD.KILL_WAIT_S          # property 1: the group process is gone within the limit + the fixed margin
EXPECT_STAGE = {'load': 'load', 'compute': 'compute', 'write': 'write', 'partial': 'write', 'hang': 'timeout',
                'sigblock': 'timeout'}


def diff_05(ref, o, inject):
    """(a): differences other than the recorded test_inject, the readings file excluded (it is not a 05 output)."""
    return [x for x in same_05_injected(ref, o, inject) if x != NAME]


# ================================================================================================ P28R injections
class P28RInjections(S8Base):
    judge = T8.P28Injections.judge

    def test_failures_timeouts_and_oom(self):
        ref = self.out('p28Rref')
        run_entry(CODE, self.ident_args(ref))
        res, oks = {}, {}
        for mode in ('load', 'compute', 'write', 'partial', 'hang', 'sigblock', 'oom'):
            o = self.out('p28R' + mode)
            extra = ['--test-inject', 's07:' + mode] + (['--s07-timeout-s', repr(SHORT_S)] if mode in ('hang', 'sigblock') else [])
            t = time.time()
            rc, sout, err = run_entry(CODE, self.ident_args(o, extra=extra))
            wall = round(time.time() - t, 1)
            diff = diff_05(ref, o, 's07:' + mode)
            f = os.path.join(o, NAME)
            s7 = json.load(open(f, encoding='utf-8')) if os.path.isfile(f) else None
            judged = self.judge(o, err, rc)
            res[mode] = {'rc': rc, '05_diff': diff, 'status': s7 and s7['status'], 'stage': s7 and s7.get('failed_stage'),
                         'elapsed_s': s7 and s7.get('elapsed_s'), 'driver': judged, 'wall_s': wall}
            if mode == 'oom':
                ok = rc != 0 and diff == [] and s7 is None and judged == ('complete', False, 1)
                exp = 'rc non-zero (killed), 05 identical, readings file missing, driver complete, no stop, 1 try'
            elif mode in ('hang', 'sigblock'):
                ok = rc != 0 and diff == [] and s7['status'] == 'failed' and s7['failed_stage'] == 'timeout' \
                    and s7['elapsed_s'] <= LIMIT_S and s7.get('watchdog_parent_gone') is True \
                    and judged == ('complete', False, 1)
                exp = 'rc non-zero (ended by the watchdog), 05 identical, failed/timeout, elapsed_s <= %s, driver ' \
                      'complete, no stop, 1 try' % LIMIT_S
            else:
                ok = rc == 0 and diff == [] and s7['status'] == 'failed' and s7['failed_stage'] == EXPECT_STAGE[mode] \
                    and judged == ('complete', False, 1)
                exp = 'rc 0, 05 identical, failed/%s, driver complete, no stop, 1 try' % EXPECT_STAGE[mode]
            check('P28R.%s' % mode, res[mode], exp, ok)
            oks[mode] = ok
        self.assertTrue(all(oks.values()), res)
        # must fail: without DONE.json the same oom stderr makes the driver stop the chain
        o = self.out('p28Rnodone')
        shutil.copytree(os.path.join(self.tmp, [x for x in sorted(os.listdir(self.tmp)) if x.startswith('p28Room') and os.path.isdir(os.path.join(self.tmp, x))][0]), o)
        os.remove(os.path.join(o, 'DONE.json'))
        j = self.judge(o, 'RuntimeError: CUDA out of memory', -9)
        self.assertTrue(check('P28R.must_fail_no_done', j[:2], ('STOP', True), j[:2] == ('STOP', True)))
        # must fail: the 05 comparison still sees a changed 05 file
        o2 = self.out('p28Rtamper')
        shutil.copytree(os.path.join(self.tmp, [x for x in sorted(os.listdir(self.tmp)) if x.startswith('p28Rload') and os.path.isdir(os.path.join(self.tmp, x))][0]), o2)
        open(os.path.join(o2, 'DONE.json'), 'a', encoding='utf-8').write(' ')
        d = diff_05(ref, o2, 's07:load')
        self.assertTrue(check('P28R.must_fail_05_changed', d, ['DONE.json'], d == ['DONE.json']))


# ================================================================================================ P34 normal case vs r4
class P34NormalCaseVsR4(S8Base):
    def test_identity_outputs_and_readings_equal_r4(self):
        self.assertTrue(os.path.isdir(os.path.join(R4, 'cl162')), 'set CL739_V13R4_CODE')
        res = {}
        for pol, form in (('G_direct', 'main'), ('P_del', 'del')):
            o4, o5 = self.out('p34r4'), self.out('p34r5')
            rc4, _, _ = run_entry(R4, self.ident_args(o4, pol, form))
            rc5, _, _ = run_entry(CODE, self.ident_args(o5, pol, form))
            diff, extra = T8.same_05(o4, o5)
            res[pol] = (rc4, rc5, diff, extra)
            check('P34.%s' % pol, res[pol], (0, 0, [], []), res[pol] == (0, 0, [], []))
        self.assertTrue(all(v == (0, 0, [], []) for v in res.values()))
        # must fail: one value of the readings changed is seen
        f = os.path.join(o5, NAME)
        d = json.load(open(f, encoding='utf-8'))
        d['policy'] = d['policy'] + 'x'
        open(f, 'w', encoding='utf-8').write(json.dumps(d, indent=1, sort_keys=True, ensure_ascii=False) + '\n')
        diff, _ = T8.same_05(o4, o5)
        self.assertTrue(check('P34.must_fail_readings_changed', diff, [NAME], diff == [NAME]))


# ================================================================================================ P33 launch mode
def sigint_ignored(pid):
    try:
        for line in open('/proc/%d/status' % pid):
            if line.startswith('SigIgn:'):
                return bool(int(line.split()[1], 16) & (1 << (signal.SIGINT - 1)))
    except OSError:
        return None
    return None


def chain_like(cmd, cwd, err_path):
    """Start like the real chain (`nohup setsid ... &`): new session, SIGINT ignored, stdin from /dev/null."""
    def pre():
        signal.signal(signal.SIGINT, signal.SIG_IGN)
        signal.signal(signal.SIGHUP, signal.SIG_IGN)
    return subprocess.Popen(cmd, cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                            stderr=open(err_path, 'wb'), preexec_fn=pre, start_new_session=True,
                            env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))


def ends_within(cmd, cwd, err_path, limit):
    """Seconds from 'section 3 start' to exit if within `limit`, else None (the process session is then killed).
    Also returns whether SIGINT was ignored in the started process."""
    p = chain_like(cmd, cwd, err_path)
    ign = None
    t_start = None
    deadline0 = time.time() + 900
    while t_start is None and time.time() < deadline0 and p.poll() is None:
        if ign is None:
            ign = sigint_ignored(p.pid)
        if 'section 3 start' in open(err_path, encoding='utf-8', errors='replace').read():
            t_start = time.time()
        else:
            time.sleep(0.1)
    if t_start is None:
        if p.poll() is None:
            os.killpg(p.pid, signal.SIGKILL)
            p.wait()
        return 'no section 3 start', ign, p.returncode
    try:
        p.wait(timeout=limit)
        return round(time.time() - t_start, 2), ign, p.returncode
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)                  # this test's own process session
        p.wait()
        return None, ign, p.returncode


@unittest.skipUnless(os.name == 'posix', 'launch mode of the real chain (SIGINT ignored, new session) is posix only')
class P33LaunchMode(S8Base):
    def test_ends_within_limit_under_chain_launch(self):
        self.assertTrue(os.path.isdir(os.path.join(R4, 'cl162')), 'set CL739_V13R4_CODE')
        res = {}
        for name, code, mode in (('r5_sigblock', CODE, 'sigblock'), ('r5_hang', CODE, 'hang'), ('r4_hang', R4, 'hang')):
            o = self.out('p33' + name)
            cmd = [sys.executable, '-B', '-m', 'cl162.run_planted'] + self.ident_args(
                o, extra=['--test-inject', 's07:' + mode, '--s07-timeout-s', repr(SHORT_S)])
            took, ign, rc = ends_within(cmd, code, o + '.stderr', LIMIT_S)
            f = os.path.join(o, NAME)
            s7 = json.load(open(f, encoding='utf-8')) if os.path.isfile(f) else None
            res[name] = {'ended_after_s': took, 'sigint_ignored': ign, 'rc': rc,
                         'stage': s7 and s7.get('failed_stage'), 'done': os.path.isfile(os.path.join(o, 'DONE.json'))}
        sa = self.out('p33standin')
        took, ign, rc = ends_within([sys.executable, '-I', '-B', os.path.join(CODE, 'tests', 'standin_sigalrm_sigblock.py')],
                                    CODE, sa + '.stderr', LIMIT_S)
        res['standin_sigalrm_sigblock'] = {'ended_after_s': took, 'sigint_ignored': ign, 'rc': rc}
        ok = {}
        for name in ('r5_sigblock', 'r5_hang'):
            r = res[name]
            ok[name] = isinstance(r['ended_after_s'], float) and r['ended_after_s'] <= LIMIT_S and r['sigint_ignored'] is True \
                and r['stage'] == 'timeout' and r['done'] is True
            check('P33.%s' % name, r, 'ends within %s s of section 3 start; SIGINT ignored; failed/timeout; DONE.json' % LIMIT_S,
                  ok[name])
        for name in ('r4_hang', 'standin_sigalrm_sigblock'):
            r = res[name]
            ok[name] = r['ended_after_s'] is None and r['sigint_ignored'] is True
            check('P33.must_fail_%s' % name, r, 'does NOT end within %s s (SIGINT ignored)' % LIMIT_S, ok[name])
        self.assertTrue(all(ok.values()), res)


if __name__ == '__main__':
    unittest.main()
