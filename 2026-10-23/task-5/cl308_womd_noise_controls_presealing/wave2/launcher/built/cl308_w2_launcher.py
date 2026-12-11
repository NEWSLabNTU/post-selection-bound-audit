"""CL308 wave 2: detached launcher of chain W2B on 241 (supplement 01, decision 3).  Supersedes s69_w2_chainB.sh.

Host side, standard library only, outside the pinned code directory.  It changes no prediction program, input,
configuration or order: the plan it writes is byte-identical to the one s69 would write, run by the same chain.sh.

  launcher.py real         wait for pincheck_w2; start W2B only on a pass
  launcher.py drill ROOT   the same logic on a fake tree below ctl/w2_launcher/drill (fake receipt, fake chain)
  launcher.py probe        read-only look through the real providers; writes nothing, starts nothing

pincheck writes no JSON, so its receipt is work/status/pincheck_w2.rc (written by stage.sh), together with the line
'pin check passed: <sha>' in its log, whose sha must equal CODE_PIN.json.

START      receipt 0 and every precondition of s69 holds.  Admission rc 8 (card deferred) is waited out.
NO_START   receipt non-zero or unreadable; chain W2A gone without a receipt; any precondition false; CANCEL; exception.
While a CL308 chain runs the two checks of the local wait scripts are repeated here, so that they do not depend on the
local machine: CL417 training on GPU 0, and a non-zero h5py count; either writes a STOP for the next stage boundary.
Each round is logged to CHECKS.jsonl, so any gap is visible.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import traceback

REAL = '/home/thsxw/cl131/cl308_womd_noise_w1'
DRILL_BASE = REAL + '/ctl/w2_launcher/drill/'
GPU0 = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
SEED = '20261008'
MANIFEST_SHA = '069cfdaa7b8816fc8148f997de627ba5044f442781edb8449717bf748dcd968e'
PLAN_SHA = '2474462f64843df53d889676f496056bab088b0be531642e21fb53504a257ea7'
PUSH58_SHA = '5154bf07f40cc6a9d6fd022af1a8b007894148107b3cd3a6a3ea003f69ac2052'
GATES = ('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH', 'R_' + SEED, 'V_' + SEED)
PINNED = ('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH')
H5_ZERO = '"h5_open_refused": 0, "h5py_file_calls": 0'


def now():
    t = time.time()
    return time.strftime('%Y-%m-%dT%H:%M:%S', time.localtime(t)) + '.%03d' % ((t % 1) * 1000) + time.strftime('%z')


def rd(path):
    with open(path, 'rb') as f:
        return f.read()


def sha(path):
    return hashlib.sha256(rd(path)).hexdigest()


def plan_text(root):
    code = root + '/code'
    out = []
    for m, a in [('N1', 0), ('N1', 1), ('N1', 2), ('N1', 3), ('N1b', 0), ('N1b', 1), ('N1b', 2), ('N1b', 3),
                 ('N2', 0), ('N2', 1)]:
        out.append('pos_%s_%s_%d gpu:%s 6000000000 -I -B %s/cl308_gpu.py pos --seed %s --method %s --a %d'
                   % (SEED, m, a, GPU0, code, SEED, m, a))
    for s in ('seal', 'accept'):
        out.append('%s_%s cpu 0 -I -B %s/cl308_gpu.py %s --seed %s' % (s, SEED, code, s, SEED))
    return '\n'.join(out) + '\n'


class RealSystem:
    """The only code that differs in a drill: processes, GPU processes, admission, expected manifest, time scales."""
    interval, end_grace, busy_grace = 30, 120, 600

    def __init__(self, root):
        self.root = root

    def manifest_sha(self):
        return MANIFEST_SHA

    def cl308_processes(self):
        marks = [self.root + '/code/' + x for x in ('chain.sh', 'cl308_cpu.py', 'cl308_gpu.py')]
        found, uid = [], os.getuid()
        for p in os.listdir('/proc'):
            if not p.isdigit() or int(p) == os.getpid():
                continue
            try:
                if os.stat('/proc/' + p).st_uid != uid:
                    continue
                cmd = rd('/proc/%s/cmdline' % p).replace(b'\0', b' ').decode('utf-8', 'replace')
            except OSError:
                continue                                          # the process ended while being read
            if any(m in cmd for m in marks):
                found.append(int(p))
        return found

    def gpu0_commands(self):
        out = subprocess.run(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader'],
                             stdout=subprocess.PIPE, check=True, timeout=60).stdout.decode('utf-8', 'replace')
        cmds = []
        for line in out.splitlines():
            if not line.startswith(GPU0):
                continue
            pid = line.split(',')[1].strip()
            try:
                cmds.append(rd('/proc/%s/cmdline' % pid).replace(b'\0', b' ').decode('utf-8', 'replace'))
            except OSError:
                cmds.append('')
        return cmds

    def admission(self):
        p = subprocess.run(['python3', self.root + '/code/admission.py', 'entry', 'precheck_W2B', 'gpu:' + GPU0,
                            '6000000000'], stdout=subprocess.PIPE, timeout=120)
        return p.returncode, p.stdout.decode('utf-8', 'replace')[:3000]


class DrillSystem(RealSystem):
    interval, end_grace, busy_grace = 1, 4, 6

    def _fake(self, name):
        return rd('%s/fake_%s' % (self.root, name)).decode('utf-8')

    def manifest_sha(self):
        return self._fake('manifest_sha').strip()

    def cl308_processes(self):
        return [1] if self._fake('procs').strip() == '1' else []

    def gpu0_commands(self):
        return [x for x in self._fake('gpu0').splitlines() if x]

    def admission(self):
        return int(self._fake('admission')), 'drill'


class Launcher:
    def __init__(self, root, system):
        self.root, self.sys = root, system
        self.code, self.ctl = root + '/code', root + '/ctl'
        self.status, self.gates = root + '/work/status', root + '/work/gates'
        self.run_dir = self.ctl + '/w2_launcher/armed'
        self.plan = self.ctl + '/plan_W2B.txt'

    def log(self, event, **kw):
        line = json.dumps(dict(time=now(), event=event, **kw), sort_keys=True)
        with open(self.run_dir + '/CHECKS.jsonl', 'a') as f:
            f.write(line + '\n')

    def decide(self, decision, reason, **kw):
        rec = dict(time=now(), decision=decision, reason=reason, launcher_sha256=sha(os.path.abspath(__file__)), **kw)
        with open(self.run_dir + '/DECISION.json.part', 'x') as f:
            f.write(json.dumps(rec, indent=1, sort_keys=True) + '\n')
            f.flush()
            os.fsync(f.fileno())
        os.rename(self.run_dir + '/DECISION.json.part', self.run_dir + '/DECISION.json')
        self.log('decision', decision=decision, reason=reason)

    def receipt(self):
        """None = not written yet (or still empty)."""
        p = self.status + '/pincheck_w2.rc'
        if not os.path.exists(p):
            return None
        return rd(p).decode('utf-8', 'replace').strip() or None

    def stops(self):
        return sorted(x for x in os.listdir(self.status) if x.startswith('STOP') or x.startswith('YIELD'))

    def h5_nonzero(self):
        lines = rd(self.status + '/H5GUARD.jsonl').decode('utf-8', 'replace').splitlines()
        return [x for x in lines if H5_ZERO not in x]

    def cl417_on_gpu0(self):
        return [c[:300] for c in self.sys.gpu0_commands() if re.search(r'cl417.*train_entry', c)]

    def stop_record(self, name, text):
        try:
            with open('%s/%s' % (self.status, name), 'x') as f:
                f.write('%s %s\n' % (now(), text))
        except FileExistsError:
            return
        self.log('stop_written', name=name)

    def guard(self, phase):
        try:
            cl417 = self.cl417_on_gpu0()
            bad = self.h5_nonzero()
            if cl417:
                self.stop_record('STOP_cl417card', 'CL417 training on GPU 0 (241 launcher); hold before the next stage')
            if bad:
                self.stop_record('STOP_h5guard', 'H5GUARD nonzero count recorded (241 launcher)')
            self.log('guard', phase=phase, cl417=bool(cl417), h5_nonzero=len(bad), stops=self.stops())
        except Exception as e:
            self.log('guard_not_checked', phase=phase, error=repr(e))

    def unmet(self):
        bad = []
        if self.stops():
            bad.append('STOP / YIELD present: %s' % self.stops())
        if os.path.exists(self.plan):
            bad.append('plan_W2B exists already')
        man = self.ctl + '/manifest_w2.sha256'
        if sha(man) != self.sys.manifest_sha():
            bad.append('manifest_w2 digest differs')
        for line in rd(man).decode('utf-8').splitlines():
            if line.strip():
                d, n = line.split('  ', 1)
                if sha('%s/%s' % (self.code, n)) != d:
                    bad.append('code differs from manifest_w2: %s' % n)
        recs = {n: json.loads(rd('%s/GATE_%s.json' % (self.gates, n)).decode('utf-8')) for n in GATES}
        bad += ['gate %s did not pass' % n for n in GATES if recs[n].get('passed') is not True]
        r = recs['R_' + SEED]
        if r['t1d_stop'] or r['top1_diff'] or \
                (r['needs_investigation_gt_1e-4_m'] and not (r.get('investigation') or {}).get('explained')):
            bad.append('gate R reading')
        pin_path = self.gates + '/CODE_PIN.json'
        pin = json.loads(rd(pin_path).decode('utf-8'))
        for n in PINNED:
            if pin['gate_receipts'].get(n) != sha('%s/GATE_%s.json' % (self.gates, n)):
                bad.append('pin does not bind %s' % n)
        if SEED not in pin['config']['binds']:
            bad.append('pin is not the wave-2 pin')
        logged = re.findall(r'pin check passed: ([0-9a-f]{64})',
                            rd(self.root + '/work/logs/pincheck_w2.log').decode('utf-8', 'replace'))
        if logged[-1:] != [sha(pin_path)]:
            bad.append('pincheck log does not name the present CODE_PIN')
        if self.h5_nonzero():
            bad.append('nonzero h5py count')
        if self.cl417_on_gpu0():
            bad.append('CL417 training on GPU 0')
        return bad

    def cancelled(self):
        return os.path.exists(self.ctl + '/w2_launcher/CANCEL')

    def wait_for_receipt(self):
        idle_since = None
        while True:
            if self.cancelled():
                return self.decide('NO_START', 'cancelled')
            procs = self.sys.cl308_processes()
            r = self.receipt()
            if r is not None:
                if r != '0':
                    return self.decide('NO_START', 'failure receipt', receipt=r)
                self.log('receipt_pass')
                return True
            if procs:
                idle_since = None
                self.guard('waiting')
            else:
                idle_since = idle_since or time.time()
                if time.time() - idle_since >= self.sys.end_grace:
                    return self.decide('NO_START', 'chain W2A ended without a receipt', stops=self.stops())
            self.log('waiting', receipt=None, cl308_processes=len(procs))
            time.sleep(self.sys.interval)

    def wait_then_start(self):
        busy_since = None
        while True:
            if self.cancelled():
                return self.decide('NO_START', 'cancelled')
            if self.sys.cl308_processes():
                busy_since = busy_since or time.time()
                if time.time() - busy_since >= self.sys.busy_grace:
                    return self.decide('NO_START', 'CL308 processes still running after the receipt')
                self.log('waiting_for_exit')
                time.sleep(self.sys.interval)
                continue
            busy_since = None
            if self.receipt() != '0':
                return self.decide('NO_START', 'receipt changed')
            bad = self.unmet()
            if bad:
                return self.decide('NO_START', 'preconditions', unmet=bad)
            rc, text = self.sys.admission()
            if rc == 8:
                self.log('admission_deferred')
                time.sleep(self.sys.interval)
                continue
            if rc != 0:
                return self.decide('NO_START', 'admission', admission_rc=rc, admission=text)
            return self.start(text)

    def start(self, admission):
        text = plan_text(self.root).encode('utf-8')
        with open(self.plan, 'xb') as f:
            f.write(text)
        with open(self.status + '/stages.log', 'a') as f:
            f.write('%s CL477 step 5 condition met (PUSH58_DONE %s..., pincheck_w2 rc 0); chain W2B starts '
                    '(241 launcher)\n' % (now(), PUSH58_SHA[:8]))
        with open(self.status + '/chain_W2B.out', 'ab') as out:
            child = subprocess.Popen(['bash', self.code + '/chain.sh', self.plan], stdin=subprocess.DEVNULL, stdout=out,
                                     stderr=subprocess.STDOUT, start_new_session=True, cwd=os.path.expanduser('~'))
        self.decide('START', 'pincheck_w2 passed', chain_pid=child.pid, admission=admission,
                    plan_sha256=hashlib.sha256(text).hexdigest())
        while child.poll() is None:
            self.guard('W2B')
            time.sleep(self.sys.interval)
        with open(self.run_dir + '/CHAIN_ENDED.json', 'x') as f:
            f.write(json.dumps(dict(time=now(), rc=child.returncode, stops=self.stops())) + '\n')

    def main(self):
        os.makedirs(self.ctl + '/w2_launcher', exist_ok=True)
        os.mkdir(self.run_dir)                                    # single instance: fails if armed before
        try:
            self.log('armed', pid=os.getpid(), ppid=os.getppid(), sid=os.getsid(0), nice=os.nice(0), root=self.root,
                     launcher_sha256=sha(os.path.abspath(__file__)))
            if hashlib.sha256(plan_text(REAL).encode('utf-8')).hexdigest() != PLAN_SHA:
                return self.decide('NO_START', 'plan differs from the s69 plan')
            if self.wait_for_receipt() is True:
                self.wait_then_start()
        except Exception:
            self.log('exception', traceback=traceback.format_exc())
            if not os.path.exists(self.run_dir + '/DECISION.json'):
                self.decide('NO_START', 'exception', traceback=traceback.format_exc())


def probe():
    s = RealSystem(REAL)
    lau = Launcher(REAL, s)
    print('gpu0 processes', len(s.gpu0_commands()), 'cl417 on gpu0', bool(lau.cl417_on_gpu0()))
    print('cl308 processes', len(s.cl308_processes()))
    print('receipt', lau.receipt())
    print('stops', lau.stops())
    print('h5 nonzero', len(lau.h5_nonzero()))
    print('manifest ok', sha(REAL + '/ctl/manifest_w2.sha256') == MANIFEST_SHA)
    print('plan ok', hashlib.sha256(plan_text(REAL).encode('utf-8')).hexdigest() == PLAN_SHA)
    print('admission rc', s.admission()[0])


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'real':
        subprocess.run(['nvidia-smi', '--query-gpu=index,memory.free', '--format=csv,noheader'], check=False)
        Launcher(REAL, RealSystem(REAL)).main()
    elif mode == 'drill':
        r = os.path.realpath(sys.argv[2])
        if not r.startswith(DRILL_BASE):
            sys.exit('drill root must be below ' + DRILL_BASE)
        Launcher(r, DrillSystem(r)).main()
    elif mode == 'probe':
        probe()
    else:
        sys.exit('mode?')
