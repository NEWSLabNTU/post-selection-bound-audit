"""Automatic continuation of the MTR nuPlan evaluation on the two cards of 118 (supplements CL1017-27 section 2 and CL1017-31).  Standard library only.
usage: python3 -B chain118.py QUEUE.json QUEUE_SHA256 gpu0|gpu1|cpu        one process per lane, each in its own tmux session, independent of the PC

The queue lists tasks in order of priority.  A lane takes the first task that names it, whose needs have all PASSED, whose release is in place and
that no other lane has claimed.  Nothing here decides science: verdicts come from the named programs, and a task that did not pass blocks every task
that needs it.  A lane ends when nothing it could still run is left, and writes why.
 verdict  the double precision records: named files, exact digests, every line of the list present the given number of times, no FAIL line
 checks   K4: waits for the completion receipt of the training that holds the card, then the original chain_checks.sh; PASS only if both comparisons
          are comparable and every action is bitwise equal
 ledger   one job of a ledger program.  Exit 4 (card not free) is waited for; exit 3 (a worker failed) is continued with the same command at most twice;
          any other end is a failure and ends the lane
 command  a CPU program; PASS is exit 0
 external a job that another released chain runs (r2): no lane starts it; it has passed when that chain wrote exit code 0 for it, failed at any other code
Before any GPU task the card must be free in two consecutive readings: no process and at most 64 MiB.  A task with a release needs the release file
naming its job and the released document itself, whose bytes must carry the digest in that file and the digest of the job.
A file STOP in the state folder ends every lane before its next task.  This program sends no signal, deletes nothing and reads no label."""
import fcntl
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


class Lane:
    def __init__(self, queue, want, lane):
        data = Path(queue).read_bytes()
        if sha_bytes(data) != want:
            sys.exit('REFUSED: queue digest')
        self.q, self.lane = json.loads(data), lane
        if self.q['schema'] != 'cl829-mtr-118-queue-v1' or lane not in ('gpu0', 'gpu1', 'cpu'):
            sys.exit('REFUSED: schema or lane')
        names = [t['name'] for t in self.q['tasks']]
        if len(set(names)) != len(names) or any(n not in names for t in self.q['tasks'] for v in t['on'].values() for n in v['needs']):
            sys.exit('REFUSED: task names')
        self.state = Path(self.q['state'])
        self.state.mkdir(parents=True, exist_ok=True)
        self.lock = open(self.state / (lane + '.lock'), 'a')
        try:
            fcntl.flock(self.lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            sys.exit('REFUSED: this lane is running already')
        self.files()
        self.last = None
        self.put('START', pid=os.getpid(), queue_sha256=want, program_sha256=sha_file(__file__))

    def files(self):
        for p, d in self.q['files'].items():
            if sha_file(p) != d:
                sys.exit('REFUSED: file digest ' + p)

    def put(self, event, **k):
        with open(self.state / (self.lane + '.log'), 'a', encoding='utf-8') as f:
            f.write(json.dumps(dict(k, event=event, t=time.strftime('%Y-%m-%dT%H:%M:%S%z')), sort_keys=True) + '\n')

    def wait(self, why, **k):
        """Log a waiting state when it changes and every half hour, then sleep one interval."""
        note = json.dumps([why, k], sort_keys=True)
        if self.last is None or self.last[0] != note or time.time() - self.last[1] >= self.q['heartbeat_s']:
            self.put('WAIT', why=why, **k)
            self.last = (note, time.time())
        time.sleep(self.q['poll_s'])

    # ---- records -----------------------------------------------------------------------------------------------------------------
    def new(self, name, obj):
        """Write a record once: a complete file appears under its name or none, and an existing one is never replaced."""
        tmp = self.state / ('.%s.%s.%d' % (name, self.lane, os.getpid()))
        with open(tmp, 'w', encoding='utf-8') as f:
            f.write(json.dumps(obj, sort_keys=True, indent=1) + '\n')
            f.flush()
            os.fsync(f.fileno())
        try:
            os.link(tmp, self.state / name)
            return True
        except FileExistsError:
            return False
        finally:
            os.unlink(tmp)

    def record(self, name):
        p = self.state / name
        return json.loads(p.read_text(encoding='utf-8')) if p.exists() else None

    def finish(self, name, ok, **k):
        self.new(name + '.done.json', dict(k, task=name, **{'pass': bool(ok)}, lane=self.lane, t=time.strftime('%Y-%m-%dT%H:%M:%S%z')))
        self.put('DONE', task=name, ok=bool(ok), **k)

    def outside(self, t):
        p = Path(t['exit_code_file'])
        text = p.read_text(encoding='utf-8').strip() if p.is_file() else ''
        return {'pass': text == '0', 'exit_code': text} if text else None

    # ---- choice ------------------------------------------------------------------------------------------------------------------
    def dead(self):
        """Tasks that cannot pass any more: failed, or every way to run them needs a dead task."""
        done = {t['name']: self.outside(t) if t['kind'] == 'external' else self.record(t['name'] + '.done.json') for t in self.q['tasks']}
        gone = {n for n, r in done.items() if r and not r['pass']}
        while True:
            more = {t['name'] for t in self.q['tasks'] if t['kind'] != 'external' and not done[t['name']] and t['name'] not in gone and all(set(v['needs']) & gone for v in t['on'].values())}
            if not more:
                return done, gone
            gone |= more

    def released(self, v):
        if 'release' not in v:
            return True, None
        p = Path(v['release'])
        if not p.is_file():
            return False, 'no release file'
        try:
            r = json.loads(p.read_text(encoding='utf-8'))
            doc = (p.parent / Path(r['release_doc']).name).read_bytes()
        except (OSError, ValueError, KeyError) as e:
            return False, 'release unreadable: %s' % type(e).__name__
        if r.get('schema') != 'cl829-mtr-ledger-release-v1' or r.get('job_core_sha256') != v['job_core_sha256']:
            return False, 'release names another job'
        if sha_bytes(doc) != r.get('release_doc_sha256') or v['job_sha256'].encode() not in doc:
            return False, 'the released document does not name this job'
        return True, None

    def choose(self):
        done, gone = self.dead()
        left, why = False, {}
        for t in self.q['tasks']:
            n, v = t['name'], t['on'].get(self.lane)
            if v is None or done[n] or n in gone:
                continue
            owner = self.record(n + '.claim.json')
            if owner and owner['lane'] != self.lane:
                continue
            if set(v['needs']) & gone:
                continue
            left = True
            open_needs = [x for x in v['needs'] if not done[x]]
            ok, reason = self.released(v)
            if not open_needs and ok:
                return t, v, None
            why[n] = reason if not open_needs else 'needs ' + ' '.join(open_needs)
        return None, None, (why if left else None)

    # ---- card --------------------------------------------------------------------------------------------------------------------
    def reading(self):
        base = self.q['nvidia_smi'] + ['-i', self.q['cards'][self.lane]]
        try:
            a = subprocess.run(base + ['--query-compute-apps=pid,used_memory', '--format=csv,noheader'], capture_output=True, text=True, timeout=60)
            m = subprocess.run(base + ['--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=60)
            if a.returncode or m.returncode:
                return False, 'nvidia-smi failed'
            return not a.stdout.strip() and int(m.stdout) <= 64, 'processes %d memory %d MiB' % (len(a.stdout.split('\n')) - 1 if a.stdout.strip() else 0, int(m.stdout))
        except (OSError, ValueError, subprocess.SubprocessError) as e:
            return False, 'nvidia-smi: ' + type(e).__name__

    def card_free(self):
        ok, note = self.reading()
        if not ok:
            return False, note
        time.sleep(self.q['card_gap_s'])
        ok2, note2 = self.reading()
        return ok2, '%s | %s' % (note, note2)

    # ---- tasks -------------------------------------------------------------------------------------------------------------------
    def verdict(self, name, v):
        bad = []
        for f in v['files']:
            if not Path(f['path']).is_file() or sha_file(f['path']) != f['sha256']:
                bad.append('digest ' + f['path'])
                continue
            lines = Path(f['path']).read_text(encoding='utf-8').splitlines()
            bad += ['%s: %d of "%s"' % (f['path'], lines.count(x), x) for x, n in f['lines'].items() if lines.count(x) != n]
            bad += ['%s: %s' % (f['path'], x) for x in lines if x.startswith('FAIL')]
        self.finish(name, not bad, problems=bad)

    def checks(self, name, v):
        rc = self.run(name, v['cmd'])
        out, ok = {}, rc == 0
        for c in v['comparisons']:
            try:
                x = json.loads(Path(c).read_text(encoding='utf-8'))
                out[x['pair']] = {k: x.get(k) for k in ('comparable', 'all_equal', 'actions', 'bitwise_equal_actions', 'max_xy_gap_m', 'top1_changes')}
                ok = ok and x['comparable'] is True and x['all_equal'] is True and x['actions'] == x['bitwise_equal_actions'] == v['actions']
            except (OSError, ValueError, KeyError) as e:
                out[c], ok = 'not readable: ' + type(e).__name__, False
        self.finish(name, ok, rc=rc, comparisons=out)

    def run(self, name, cmd):
        env = dict({k: w for k, w in os.environ.items() if k in ('PATH', 'LANG', 'USER', 'LOGNAME')}, **self.q['env'])
        env['CUDA_VISIBLE_DEVICES'] = self.q['cards'].get(self.lane, '')
        self.put('RUN', task=name, cmd=cmd)
        with open(self.state / (name + '.out'), 'ab') as o, open(self.state / (name + '.err'), 'ab') as e:
            return subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=o, stderr=e, env=env, cwd=self.q['cwd']).returncode

    def ledger(self, name, v):
        waits = fails = 0
        while True:
            if sha_file(v['job']) != v['job_sha256'] or sha_file(v['program']) != self.q['files'][v['program']]:
                rc = 'digest of the job or of the program'
                break
            rc = self.run(name, self.q['python'] + ['-B', '-u', v['program'], 'supervise', '--job', v['job'], '--job-sha256', v['job_sha256']])
            if rc == 4 and waits < self.q['waits_max']:
                waits += 1
                time.sleep(self.q['poll_s'])
                continue
            if rc == 3 and fails < 2:
                fails += 1
                continue
            break
        self.finish(name, rc == 0, rc=rc, waits=waits, continued=fails)
        return rc == 0

    def holder(self, v):
        """The training that has the card must have written its completion receipt; an empty card alone can be a restart."""
        h = v.get('after_receipt')
        if not h:
            return None
        try:
            r = json.loads(Path(h['path']).read_text(encoding='utf-8'))
        except (OSError, ValueError) as e:
            return 'completion receipt: ' + type(e).__name__
        return None if all(r.get(k) == w for k, w in h['fields'].items()) else 'completion receipt differs'

    def loop(self):
        while True:
            if (self.state / 'STOP').exists():
                return 'STOP'
            t, v, why = self.choose()
            if t is None and why is None:
                return 'NOTHING_LEFT'
            if t is None:
                self.wait('tasks not ready', tasks=why)
                continue
            n = t['name']
            if self.lane != 'cpu':
                note = self.holder(v)
                if note:
                    self.wait('card not handed over', task=n, note=note)
                    continue
                ok, note = self.card_free()
                if not ok:
                    self.wait('card not free', task=n, note=note)
                    continue
                self.put('CARD_FREE', task=n, note=note)
            if not self.new(n + '.claim.json', {'lane': self.lane, 'pid': os.getpid(), 't': time.strftime('%Y-%m-%dT%H:%M:%S%z')}) and self.record(n + '.claim.json')['lane'] != self.lane:
                continue
            if t['kind'] == 'verdict':
                self.verdict(n, v)
            elif t['kind'] == 'checks':
                self.checks(n, v)
            elif t['kind'] == 'command':
                rc = self.run(n, v['cmd'])
                self.finish(n, rc == 0, rc=rc)
            elif not self.ledger(n, v):
                return 'LEDGER_FAILED'


def main():
    lane = Lane(*sys.argv[1:])
    why = lane.loop()
    done, gone = lane.dead()
    table = {n: ('PASS' if r['pass'] else 'FAIL') if r else ('blocked' if n in gone else 'open') for n, r in done.items()}
    lane.put('END', why=why, tasks=table)
    print('LANE_END %s %s %s' % (lane.lane, why, json.dumps(table, sort_keys=True)))


if __name__ == '__main__':
    main()
