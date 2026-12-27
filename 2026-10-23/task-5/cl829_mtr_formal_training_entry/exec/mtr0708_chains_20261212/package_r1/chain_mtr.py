"""MTR nuPlan 08 (MIG) / 07 (GPU1) training chain on 142 (supplement CL1017-19 section 4).  Runs detached on the server;
nothing in it waits for the PC.

seed 08: C1 b1 finished (launch_b1/CHAIN_DONE.json), or b1 will not run any more (its waiter ended without a successful
         launch) and 2 h have passed since then for a repair; C2 a finished Wayformer WOMD 07 end record (150 of 150 epochs);
         C3 GPU0 without compute processes and <= 64 MiB, two polls in a row -> MIG acceptance (accept_mig08.py, own
         process, at most once) -> acceptance PASS -> release file -> launcher submit -> first training step seen.
seed 07: C2 a finished Wayformer WOMD 08 end record (150 of 150 epochs); C3 GPU1 free as above; release file -> launcher
         submit -> first training step seen.
Release file: <control>/RELEASE_S<ss>.json {"schema": "cl1017-19-mtr-release-v1", "seed", "config_sha256",
"launcher_sha256", "release_doc", "release_doc_sha256"}.  Absent: the chain waits before training and logs one line on
entry and every 30 min.  Wrong seed or digests: one REFUSED line per distinct file content, then it keeps waiting.
The launcher is called at most once (marker file).  A failed acceptance or launcher ends the chain with a FINAL line.
Single instance per state dir (flock).  Signals: none sent to anything.  To replace the program: create <state>/STOP; a
waiting chain then writes FINAL STOPPED_BY_FILE and exits (checked only while waiting, never after the launcher call).
usage: /usr/bin/python3 -I -S -B chain_mtr.py --seed 8|7 --mode real
       ... --mode rehearsal --base DIR   (every path under DIR, GPU query from DIR/gpu_apps, short polls)
"""
import argparse
import datetime as dt
import fcntl
import glob
import hashlib
import json
import os
import subprocess
import sys
import time

R = '/tmp3/thsxw_mtr_formal'
NAS_MOUNT = ('/home/thsxw/labdrive_home', 'fuse.sshfs', 'thsxw@140.112.28.100:/home')
REAL = {
    8: dict(ss='08', seed=20261008, nas=NAS_MOUNT[0] + '/mtr_formal/nuplan/20261008', state=R + '/mtr0708_chain/state_08', control=R + '/control/cl829-mtr-nuplan-s20261008',
            launcher='launch_08_a0001.py', launcher_sha256='89bbd8e6894c2a676ff1dd0bd7219069fadb3b17db564a29526875b36eb3dded', config='MTR_NUPLAN_S20261008_CANDIDATE.json', config_sha256='775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc',
            output=R + '/runs/cl829-mtr-nuplan-s20261008-a0001', runner='runner-cl829-mtr-nuplan-s20261008-a0001',
            wf_glob='/tmp3/thsxw_wf/womd_v1/train/womd-s20261007-v1*/runs/*/run_end_record.json', gpu='GPU-d675772b-2b14-5155-8855-14786b425f58',
            b1_done=R + '/throughput06_20261206/launch_b1/CHAIN_DONE.json', b1_log=R + '/throughput06_20261206/waiter_mig_b1_r3/state/waiter.log',
            accept=R + '/mig08_acceptance_20261206/tools/accept_mig08.py', accept_sha256='90b6d0cfceb3a78173757897a39ff49be1c17bab227928625c082412020a731f',
            accept_result=R + '/mig08_acceptance_20261206/state/ACCEPTANCE_RESULT.json'),
    7: dict(ss='07', seed=20261007, nas=NAS_MOUNT[0] + '/mtr_formal/nuplan/20261007', state=R + '/mtr0708_chain/state_07', control=R + '/control/cl829-mtr-nuplan-s20261007',
            launcher='launch_07_a0001.py', launcher_sha256='28de05b817d90ef00169612596f6d00f82f5966ad2e0c35b918892033aa0d84a', config='MTR_NUPLAN_S20261007_CANDIDATE.json', config_sha256='395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4',
            output=R + '/runs/cl829-mtr-nuplan-s20261007-a0001', runner='runner-cl829-mtr-nuplan-s20261007-a0001',
            wf_glob='/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1*/runs/*/run_end_record.json', gpu='GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe',
            b1_done=None, b1_log=None, accept=None, accept_sha256=None, accept_result=None),
}
POLL, HEARTBEAT, B1_GRACE, FIRST_STEP = 15.0, 1800.0, 7200.0, 3600.0


def now():
    return dt.datetime.now().astimezone().isoformat(timespec='seconds')


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


class Stopped(Exception):
    pass


class Chain:
    def __init__(self, c, mode, base):
        self.c, self.mode, self.base = c, mode, base
        self.poll, self.beat, self.grace, self.first = (POLL, HEARTBEAT, B1_GRACE, FIRST_STEP) if mode == 'real' else (0.3, 3.0, 3.0, 20.0)

    def log(self, event, **kw):
        row = dict({'t': now(), 'unix': round(time.time(), 3), 'pid': os.getpid(), 'event': event}, **kw)
        with open(os.path.join(self.c['state'], 'chain.log'), 'a') as f:
            f.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + '\n')
            f.flush()
            os.fsync(f.fileno())
        print(json.dumps(row, sort_keys=True, ensure_ascii=False), flush=True)

    def final(self, outcome, **kw):
        self.log('FINAL', outcome=outcome, **kw)
        p = os.path.join(self.c['state'], 'CHAIN_DONE.json')
        with open(p + '.part', 'w') as f:
            json.dump(dict(kw, outcome=outcome, t=now(), seed=self.c['seed']), f, sort_keys=True)
        os.replace(p + '.part', p)
        return 0 if outcome == 'TRAINING_STARTED' else 1

    # ---- conditions
    def wf_finished(self):
        for p in sorted(glob.glob(self.c['wf_glob'])):
            if '-readcheck/' in p:
                continue
            try:
                r = json.load(open(p))
            except (OSError, ValueError):
                continue
            if r.get('terminal_state') == 'finished' and r.get('target_epochs') == 150 and r.get('completed_epochs') == 150:
                return True, p
        return False, None

    def b1_state(self):
        if self.c['b1_done'] is None:
            return True, 'not used'
        if os.path.isfile(self.c['b1_done']):
            return True, 'CHAIN_DONE'
        try:
            rows = [json.loads(x) for x in open(self.c['b1_log']).read().splitlines() if x.strip()]
        except (OSError, ValueError):
            return False, 'b1 waiter log unreadable'
        fin = [r for r in rows if r.get('event') == 'FINAL']
        if fin and not (fin[-1].get('outcome') == 'CALLED' and fin[-1].get('launch_rc') == 0):
            left = fin[-1]['unix'] + self.grace - time.time()
            return left <= 0, 'b1 ended without a run (%s rc %s); repair window left %.0f s' % (fin[-1].get('outcome'), fin[-1].get('launch_rc'), max(0, left))
        return False, 'b1 not finished'

    def gpu_free(self):
        if self.mode == 'rehearsal':
            p = os.path.join(self.base, 'gpu_apps')
            return os.path.isfile(p) and open(p).read().strip() == '', 'standin'
        q = ['nvidia-smi', '-i', self.c['gpu']]
        try:
            a = subprocess.run(q + ['--query-compute-apps=pid', '--format=csv,noheader'], capture_output=True, text=True, timeout=60)
            m = subprocess.run(q + ['--query-gpu=memory.used,utilization.gpu', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=60)
            if a.returncode or m.returncode:
                return False, 'query rc %s %s' % (a.returncode, m.returncode)
            used, util = [x.strip() for x in m.stdout.strip().split(',')]
            return (not a.stdout.strip() and int(used) <= 64 and util in ('0', '[N/A]', 'N/A')), 'apps %r used %s util %s' % (a.stdout.strip()[:60], used, util)
        except Exception as e:
            return False, 'query error %r' % (e,)

    def nas_ok(self):
        if self.mode == 'rehearsal':
            return os.path.isdir(self.c['nas'])
        line = [x for x in open('/proc/self/mountinfo') if ' %s ' % NAS_MOUNT[0] in x and x.rstrip().split(' - ')[1].split()[:2] == list(NAS_MOUNT[1:])]
        try:  # a hung sshfs must not hang the chain: the write test is a child with its own time limit
            return bool(line) and subprocess.run(['timeout', '-k', '5s', '20s', 'test', '-w', self.c['nas']], timeout=60).returncode == 0
        except Exception:
            return False

    def release(self):
        p = os.path.join(self.c['control'], 'RELEASE_S%s.json' % self.c['ss'])
        if not os.path.isfile(p):
            return None, 'absent'
        raw = open(p, 'rb').read()
        try:
            d = json.loads(raw)
        except ValueError:
            return False, hashlib.sha256(raw).hexdigest()
        ok = (d.get('schema') == 'cl1017-19-mtr-release-v1' and d.get('seed') == self.c['seed'] and d.get('config_sha256') == self.c['config_sha256']
              and d.get('launcher_sha256') == self.c['launcher_sha256'] and len(str(d.get('release_doc_sha256', ''))) == 64)
        return ok, hashlib.sha256(raw).hexdigest()

    def wait(self, name, cond):
        last, beat = None, 0.0
        while True:
            if os.path.exists(os.path.join(self.c['state'], 'STOP')):
                raise Stopped()
            ok, key, detail = cond()
            t = time.time()
            if key != last or t - beat >= self.beat:
                self.log(name, ok=ok, detail=detail)
                last, beat = key, t
            if ok:
                return
            time.sleep(self.poll)

    def run(self):
        c = self.c
        streak = [0]

        def ready():
            wf, path = self.wf_finished()
            b1, note = self.b1_state()
            free, gd = self.gpu_free() if wf and b1 else (False, 'not asked yet')
            nas = self.nas_ok() if free else None
            streak[0] = streak[0] + 1 if wf and b1 and free and nas else 0
            return streak[0] >= 2, (wf, b1, free, nas), {'wf_finished': wf, 'wf_record': path, 'b1': note, 'gpu_free': free, 'gpu': gd, 'nas_writable': nas}
        self.wait('WAIT_CARD', ready)
        if c['accept']:
            marker = os.path.join(c['state'], 'accept_called')
            if not os.path.exists(marker):
                if os.path.exists(c['accept_result']):
                    return self.final('ACCEPTANCE_ALREADY_PRESENT', path=c['accept_result'])
                if sha(c['accept']) != c['accept_sha256']:
                    return self.final('ACCEPT_PROGRAM_CHANGED')
                os.close(os.open(marker, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644))
                self.log('ACCEPT_START')
                with open(os.path.join(c['state'], 'accept.stdout'), 'wb') as fo, open(os.path.join(c['state'], 'accept.stderr'), 'wb') as fe:
                    rc = subprocess.run(['/usr/bin/python3', '-I', '-S', '-B', c['accept'], '--mode', 'real'] if self.mode == 'real'
                                        else ['/bin/bash', os.path.join(self.base, 'accept_standin.sh')], stdin=subprocess.DEVNULL, stdout=fo, stderr=fe).returncode
                self.log('ACCEPT_END', rc=rc)
            try:
                res = json.load(open(c['accept_result']))
            except (OSError, ValueError) as e:
                return self.final('ACCEPTANCE_NO_RESULT', error=repr(e))
            if res.get('result') != 'PASS':
                return self.final('ACCEPTANCE_FAIL', stopped_at=res.get('stopped_at'))
            self.log('ACCEPTANCE_PASS', result_sha256=sha(c['accept_result']))

        def rel():
            ok, key = self.release()
            return ok is True, (ok, key), {'release': 'absent: waiting before training' if ok is None else 'REFUSED (seed or digests differ)' if not ok else 'accepted', 'file_sha256': key}
        self.wait('WAIT_RELEASE', rel)
        streak[0] = 0

        def card():
            free, gd = self.gpu_free()
            nas = self.nas_ok() if free else None
            streak[0] = streak[0] + 1 if free and nas else 0
            return streak[0] >= 2, (free, nas), {'gpu_free': free, 'gpu': gd, 'nas_writable': nas}
        self.wait('WAIT_CARD_AGAIN', card)
        lau = os.path.join(c['control'], c['launcher'])
        if sha(lau) != c['launcher_sha256'] or sha(os.path.join(c['control'], c['config'])) != c['config_sha256']:
            return self.final('INSTALLED_FILES_CHANGED')
        marker = os.path.join(c['state'], 'launch_called')
        if os.path.exists(marker):
            return self.final('LAUNCH_ALREADY_CALLED')
        os.close(os.open(marker, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644))
        self.log('LAUNCH_CALL', launcher=lau)
        r = subprocess.run(['/usr/bin/python3', '-I', '-S', '-B', lau, 'submit'] if self.mode == 'real' else ['/bin/bash', os.path.join(self.base, 'launch_standin.sh')],
                           stdin=subprocess.DEVNULL, capture_output=True, text=True)
        self.log('LAUNCH_RETURN', rc=r.returncode, stdout=r.stdout[-600:], stderr=r.stderr[-600:])
        if r.returncode != 0:
            return self.final('LAUNCH_FAILED', rc=r.returncode)
        t0 = time.time()
        while time.time() - t0 < self.first:
            term = os.path.join(c['control'], c['runner'], 'terminal.json')
            if os.path.isfile(term):
                return self.final('TRAINING_ENDED_EARLY', terminal=open(term).read()[:600])
            for p in glob.glob(c['output'] + '/runs/*/step_log_rank0.jsonl'):
                with open(p) as f:
                    line = f.readline()
                if line.endswith('\n'):
                    return self.final('TRAINING_STARTED', first_step=line[:300], seconds_after_launch=round(time.time() - t0, 1))
            time.sleep(self.poll)
        return self.final('NO_STEP_IN_TIME', seconds=self.first)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--seed', type=int, choices=(7, 8), required=True)
    ap.add_argument('--mode', choices=('real', 'rehearsal'), required=True)
    ap.add_argument('--base')
    a = ap.parse_args()
    c = dict(REAL[a.seed])
    if a.mode == 'real' and a.base:
        sys.exit('real mode takes no --base')
    if a.mode == 'rehearsal':
        b = os.path.abspath(a.base)
        if os.path.basename(os.path.dirname(b)) != 'mtr0708_chain_rehearsal':
            sys.exit('rehearsal base must lie in a mtr0708_chain_rehearsal directory')
        for k in ('state', 'control', 'output', 'nas', 'b1_done', 'b1_log', 'accept', 'accept_result'):
            if c[k]:
                c[k] = b + '/' + k + ('' if k in ('state', 'control', 'output', 'nas') else '_file')
        c['wf_glob'] = b + '/wf/*/runs/*/run_end_record.json'
        for k, p in (('launcher_sha256', c['launcher']), ('config_sha256', c['config'])):
            c[k] = sha(os.path.join(c['control'], p))
        if c['accept']:
            c['accept_sha256'] = sha(c['accept'])
    os.makedirs(c['state'], exist_ok=True)
    ch = Chain(c, a.mode, a.base and os.path.abspath(a.base))
    lock = open(os.path.join(c['state'], 'lock'), 'a')
    try:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        ch.log('SECOND_INSTANCE_EXIT')
        return 2
    ch.log('START', mode=a.mode, argv=sys.argv, seed=c['seed'], config_sha256=c['config_sha256'], launcher_sha256=c['launcher_sha256'],
           accept_sha256=c['accept_sha256'], program_sha256=sha(os.path.abspath(__file__)))
    try:
        return ch.run()
    except Stopped:
        return ch.final('STOPPED_BY_FILE')


if __name__ == '__main__':
    sys.exit(main())
