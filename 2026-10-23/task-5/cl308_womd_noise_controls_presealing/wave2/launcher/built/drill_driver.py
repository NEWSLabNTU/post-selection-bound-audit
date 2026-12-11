"""Drill of cl308_w2_launcher.py on 241: fake receipt paths and a fake chain.sh; starts no real stage.

Fixed before the run.  The raw output is written as it happens; a failed assertion is recorded and never retried.
Covers: waiting, the decision, and not starting.  Runs detached; the first scenario begins 20 s after the start, i.e.
after the SSH session that started it has closed.
"""
import hashlib
import json
import os
import subprocess
import sys
import time
import traceback

REAL = '/home/thsxw/cl131/cl308_womd_noise_w1'
HOME = REAL + '/ctl/w2_launcher'
LAUNCHER = HOME + '/cl308_w2_launcher.py'
BASE = HOME + '/drill'
SEED = '20261008'
GATES = ('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH', 'R_' + SEED, 'V_' + SEED)
ZERO = {'h5_open_refused': 0, 'h5py_file_calls': 0, 'argv': ['drill'], 'pid': 1}
CL417 = 'python -B /fake/cl417_exposure/code/train_entry.py --mode train'
results = []


def say(*a):
    print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), *a, flush=True)


def put(path, text):
    with open(path + '.tmp', 'w') as f:
        f.write(text)
    os.replace(path + '.tmp', path)


def get(path):
    with open(path, 'rb') as f:
        return f.read()


def digest(path):
    return hashlib.sha256(get(path)).hexdigest()


def real_state():
    s = REAL + '/work/status'
    log = get(s + '/stages.log').decode('utf-8', 'replace')
    return {'plan_W2B': os.path.exists(REAL + '/ctl/plan_W2B.txt'),
            'data_20261008': os.path.exists(REAL + '/work/data/' + SEED),
            'status_files': sorted(x for x in os.listdir(s) if x.startswith(('pos_' + SEED, 'seal_' + SEED,
                                                                            'accept_' + SEED, 'chain_W2B'))),
            'stages_log_lines': sum(1 for x in log.splitlines() if 'pos_' + SEED in x or 'W2B' in x),
            'real_armed': os.path.exists(HOME + '/armed')}


class Case:
    def __init__(self, name):
        self.name, self.root = name, '%s/%s' % (BASE, name)
        self.checks = []
        self.proc = None
        for d in ('code', 'ctl', 'work/status', 'work/gates', 'work/logs'):
            os.makedirs('%s/%s' % (self.root, d))
        # fake chain: records the call, stays until released (at most 40 s)
        put(self.root + '/code/chain.sh',
            '#!/bin/bash\nR=%s\necho "$1" >> "$R/CHAIN_CALLS"\n'
            'for i in $(seq 1 40); do [ "$(cat "$R/fake_release")" = 1 ] && exit 0; sleep 1; done\nexit 0\n' % self.root)
        man = '%s  chain.sh\n' % digest(self.root + '/code/chain.sh')
        put(self.root + '/ctl/manifest_w2.sha256', man)
        self.fake('manifest_sha', hashlib.sha256(man.encode()).hexdigest())
        for k, v in (('procs', '1'), ('gpu0', 'python /fake/other_user/job.py\n'), ('admission', '0'), ('release', '0')):
            self.fake(k, v)
        for n in GATES:
            rec = {'passed': True}
            if n == 'R_' + SEED:
                rec.update({'t1d_stop': False, 'top1_diff': 0, 'needs_investigation_gt_1e-4_m': True,
                            'investigation': {'explained': True}})
            self.gate(n, rec)
        self.pin()
        put(self.root + '/work/status/H5GUARD.jsonl', json.dumps(ZERO, sort_keys=True) + '\n')
        put(self.root + '/work/status/stages.log', '')

    def fake(self, name, value):
        put('%s/fake_%s' % (self.root, name), value)

    def gate(self, name, rec):
        put('%s/work/gates/GATE_%s.json' % (self.root, name), json.dumps(rec) + '\n')

    def pin(self):
        g = self.root + '/work/gates'
        rec = {'gate_receipts': {n: digest('%s/GATE_%s.json' % (g, n)) for n in GATES[:6]},
               'config': {'binds': {SEED: {}}}}
        put(g + '/CODE_PIN.json', json.dumps(rec) + '\n')
        put(self.root + '/work/logs/pincheck_w2.log', '[drill] pin check passed: %s\n' % digest(g + '/CODE_PIN.json'))

    def receipt(self, value):
        put(self.root + '/work/status/pincheck_w2.rc', value)

    def launch(self):
        out = open(self.root + '/launcher.out', 'ab')
        self.proc = subprocess.Popen([sys.executable, '-I', '-B', LAUNCHER, 'drill', self.root],
                                     stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT,
                                     start_new_session=True)
        self.until(lambda: os.path.exists(self.root + '/ctl/w2_launcher/armed/CHECKS.jsonl'))

    def until(self, cond, seconds=30):
        t0 = time.time()
        while time.time() - t0 < seconds:
            if cond():
                return True
            time.sleep(0.25)
        return False

    def check(self, what, ok):
        self.checks.append((what, bool(ok)))
        say('  %s %s' % ('PASS' if ok else 'FAIL', what))

    def events(self):
        p = self.root + '/ctl/w2_launcher/armed/CHECKS.jsonl'
        return get(p).decode() if os.path.exists(p) else ''

    def decision(self):
        p = self.root + '/ctl/w2_launcher/armed/DECISION.json'
        return json.loads(get(p).decode()) if os.path.exists(p) else None

    def calls(self):
        p = self.root + '/CHAIN_CALLS'
        return get(p).decode().splitlines() if os.path.exists(p) else []

    def still_waiting(self, label):
        time.sleep(4)
        self.check('waits while %s: alive, no decision, no plan, no chain call' % label,
                   self.proc.poll() is None and self.decision() is None and not self.calls()
                   and not os.path.exists(self.root + '/ctl/plan_W2B.txt'))

    def expect_no_start(self, reason, detail=''):
        self.check('launcher exits', self.until(lambda: self.proc.poll() is not None))
        d = self.decision() or {}
        self.check('decision NO_START / %s %s' % (reason, detail),
                   d.get('decision') == 'NO_START' and d.get('reason') == reason and detail in json.dumps(d))
        self.check('no chain call', not self.calls())

    def expect_start(self):
        self.check('decision START', self.until(lambda: (self.decision() or {}).get('decision') == 'START'))
        self.check('fake chain called exactly once with plan_W2B',
                   self.until(lambda: self.calls() == [self.root + '/ctl/plan_W2B.txt']))
        lines = get(self.root + '/ctl/plan_W2B.txt').decode().splitlines()
        names = ['pos_%s_%s_%d' % (SEED, m, a) for m, n in (('N1', 4), ('N1b', 4), ('N2', 2)) for a in range(n)]
        names += ['seal_' + SEED, 'accept_' + SEED]
        self.check('plan has the 12 stages in the fixed order', [x.split()[0] for x in lines] == names)

    def finish_chain(self):
        self.fake('release', '1')
        self.check('launcher exits after the chain', self.until(lambda: self.proc.poll() is not None, 50))
        self.check('CHAIN_ENDED written', os.path.exists(self.root + '/ctl/w2_launcher/armed/CHAIN_ENDED.json'))
        self.check('still exactly one chain call', len(self.calls()) == 1)

    def close(self):
        self.fake('release', '1')
        if self.proc and self.proc.poll() is None:
            put(self.root + '/ctl/w2_launcher/CANCEL', 'drill end\n')
            self.until(lambda: self.proc.poll() is not None, 50)
        ok = bool(self.checks) and all(x for _, x in self.checks)
        results.append({'case': self.name, 'passed': ok, 'checks': self.checks, 'decision': self.decision(),
                        'chain_calls': len(self.calls())})
        say('%s %s' % ('CASE-PASS' if ok else 'CASE-FAIL', self.name))


def pass_receipt(c):
    c.fake('procs', '0')
    c.receipt('0\n')


def s01(c):
    c.launch(); c.still_waiting('there is no receipt')
    c.receipt(''); c.still_waiting('the receipt is still empty')
    pass_receipt(c); c.expect_start(); c.finish_chain()


def s02(c):
    c.launch(); c.still_waiting('there is no receipt')
    c.fake('procs', '0'); c.receipt('4\n'); c.expect_no_start('failure receipt')


def s03(c):
    c.launch(); c.receipt('garbage\n'); c.expect_no_start('failure receipt')


def s04(c):
    c.launch(); c.fake('procs', '0'); c.expect_no_start('chain W2A ended without a receipt')


def s05(c):
    put(c.root + '/work/status/STOP_drill', 'x\n')
    c.launch(); pass_receipt(c); c.expect_no_start('preconditions', 'STOP / YIELD present')


def s06(c):
    put(c.root + '/work/status/YIELD', 'x\n')
    c.launch(); pass_receipt(c); c.expect_no_start('preconditions', 'STOP / YIELD present')


def s07(c):
    c.gate('K', {'passed': False}); c.pin()
    c.launch(); pass_receipt(c); c.expect_no_start('preconditions', 'gate K did not pass')


def s08(c):
    c.gate('R_' + SEED, {'passed': True, 't1d_stop': True, 'top1_diff': 0, 'needs_investigation_gt_1e-4_m': False})
    c.launch(); pass_receipt(c); c.expect_no_start('preconditions', 'gate R reading')


def s09(c):
    c.gate('R_' + SEED, {'passed': True, 't1d_stop': False, 'top1_diff': 0, 'needs_investigation_gt_1e-4_m': True,
                         'investigation': {'explained': False}})
    c.launch(); pass_receipt(c); c.expect_no_start('preconditions', 'gate R reading')


def s10(c):
    c.gate('ROSTER', {'passed': True, 'other': 'bytes'})
    c.launch(); pass_receipt(c); c.expect_no_start('preconditions', 'pin does not bind ROSTER')


def s11(c):
    put(c.root + '/work/logs/pincheck_w2.log', '[drill] pin check passed: %s\n' % ('0' * 64))
    c.launch(); pass_receipt(c); c.expect_no_start('preconditions', 'pincheck log does not name')


def s12(c):
    put(c.root + '/code/chain.sh', get(c.root + '/code/chain.sh').decode() + '# changed\n')
    c.launch(); pass_receipt(c); c.expect_no_start('preconditions', 'code differs from manifest_w2')


def s13(c):
    c.fake('manifest_sha', '0' * 64)
    c.launch(); pass_receipt(c); c.expect_no_start('preconditions', 'manifest_w2 digest differs')


def s14(c):
    c.launch()
    put(c.root + '/work/status/H5GUARD.jsonl', json.dumps(dict(ZERO, h5py_file_calls=1), sort_keys=True) + '\n')
    c.check('guard writes STOP_h5guard while waiting',
            c.until(lambda: os.path.exists(c.root + '/work/status/STOP_h5guard')))
    pass_receipt(c); c.expect_no_start('preconditions', 'nonzero h5py count')


def s15(c):
    c.launch(); c.fake('gpu0', CL417 + '\n')
    c.check('guard writes STOP_cl417card while waiting',
            c.until(lambda: os.path.exists(c.root + '/work/status/STOP_cl417card')))
    pass_receipt(c); c.expect_no_start('preconditions', 'CL417 training on GPU 0')


def s16(c):
    c.fake('admission', '8')
    c.launch(); pass_receipt(c)
    c.check('admission deferral logged', c.until(lambda: 'admission_deferred' in c.events()))
    c.still_waiting('admission defers')
    c.fake('admission', '0'); c.expect_start(); c.finish_chain()


def s17(c):
    c.fake('admission', '9')
    c.launch(); pass_receipt(c); c.expect_no_start('admission')


def s18(c):
    put(c.root + '/ctl/plan_W2B.txt', 'already there\n')
    c.launch(); pass_receipt(c); c.expect_no_start('preconditions', 'plan_W2B exists already')


def s19(c):
    c.launch(); put(c.root + '/ctl/w2_launcher/CANCEL', 'x\n'); c.expect_no_start('cancelled')


def s20(c):
    c.launch(); c.receipt('0\n')
    c.check('sees the pass receipt while W2A still runs', c.until(lambda: 'waiting_for_exit' in c.events()))
    c.fake('procs', '0'); c.expect_start(); c.finish_chain()


def s21(c):
    c.launch(); c.receipt('0\n'); c.expect_no_start('CL308 processes still running after the receipt')


def s22(c):
    put(c.root + '/work/gates/GATE_K.json', '{broken')
    c.launch(); pass_receipt(c); c.expect_no_start('exception')


def s23(c):
    c.launch(); pass_receipt(c); c.expect_start(); c.fake('gpu0', CL417 + '\n')
    c.check('guard writes STOP_cl417card while the chain runs',
            c.until(lambda: os.path.exists(c.root + '/work/status/STOP_cl417card')))
    c.finish_chain()


def s24(c):
    c.launch()
    second = subprocess.run([sys.executable, '-I', '-B', LAUNCHER, 'drill', c.root], stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
    c.check('a second instance refuses', second.returncode != 0 and b'FileExistsError' in second.stdout)
    c.still_waiting('a second instance was refused')
    c.fake('procs', '0'); c.receipt('3\n'); c.expect_no_start('failure receipt')


CASES = [('s01_wait_then_pass', s01), ('s02_failure_receipt', s02), ('s03_bad_receipt', s03),
         ('s04_chain_ended_no_receipt', s04), ('s05_stop', s05), ('s06_yield', s06), ('s07_gate_failed', s07),
         ('s08_r_t1d_stop', s08), ('s09_r_unexplained', s09), ('s10_pin_binding', s10), ('s11_pincheck_log', s11),
         ('s12_code_changed', s12), ('s13_manifest_changed', s13), ('s14_h5_nonzero', s14), ('s15_cl417', s15),
         ('s16_admission_defer', s16), ('s17_admission_stop', s17), ('s18_plan_exists', s18), ('s19_cancel', s19),
         ('s20_receipt_before_exit', s20), ('s21_never_exits', s21), ('s22_exception', s22),
         ('s23_guard_during_chain', s23), ('s24_single_instance', s24)]


def main():
    me, lau = os.path.abspath(__file__), LAUNCHER
    sha0 = (digest(me), digest(lau))
    say('driver start pid %d ppid %d sid %d; driver %s launcher %s' % ((os.getpid(), os.getppid(), os.getsid(0)) + sha0))
    before = real_state()
    say('real state before', json.dumps(before))
    time.sleep(20)
    say('after 20 s: ppid %d (1 = detached)' % os.getppid())
    detached = os.getppid() == 1
    for name, fn in CASES:
        say('CASE', name)
        c = Case(name)
        try:
            fn(c)
        except Exception:
            say(traceback.format_exc())
            c.check('no exception in the scenario', False)
        c.close()
    after = real_state()
    sha1 = (digest(me), digest(lau))
    say('real state after', json.dumps(after))
    extra = {'detached_ppid_1': detached, 'real_state_unchanged': before == after,
             'no_real_stage': not any(after.values()), 'script_sha_unchanged': sha0 == sha1}
    for k, v in sorted(extra.items()):
        say('%s %s' % ('PASS' if v else 'FAIL', k))
    n = sum(len(r['checks']) for r in results)
    good = sum(1 for r in results for _, x in r['checks'] if x)
    ok = len(results) == len(CASES) and all(r['passed'] for r in results) and all(extra.values())
    rec = {'all_passed': ok, 'cases': len(results), 'cases_passed': sum(r['passed'] for r in results),
           'assertions': n, 'assertions_passed': good, 'extra': extra, 'driver_sha256': sha1[0],
           'launcher_sha256': sha1[1], 'results': results, 'before': before, 'after': after}
    put(BASE + '/DRILL_RESULT.json', json.dumps(rec, indent=1, sort_keys=True) + '\n')
    say('DRILL all_passed=%s cases %d/%d assertions %d/%d' % (ok, rec['cases_passed'], len(CASES), good, n))


if __name__ == '__main__':
    main()
