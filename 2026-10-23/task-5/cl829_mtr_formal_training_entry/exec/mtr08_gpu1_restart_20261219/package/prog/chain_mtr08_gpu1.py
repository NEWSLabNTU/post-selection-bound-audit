"""Start seed 08, attempt a0002, on 142 GPU1 once seed 07 has finished there.  Model: chain_mtr.py (bc3016c1...), which started seed 07.
Runs detached on the server; nothing in it waits for the PC.  Sends no signal to anything.

It waits until ALL of these hold, then calls the launcher once:
  previous  exactly one end record of seed 07 says finished, 40 of 40 epochs;
  receipts  its epoch-40 checkpoint and the lab-drive copy are there, same size, with equal per-tensor receipts on both sides;
  alone     no python process names anything in seed 07's control folder;
  card      GPU1 has no compute process at all, at most 64 MiB in use, 0 % utilisation, in two polls in a row;
  drive     the lab drive is mounted and writable;
  release   <control>/RELEASE_S08_A0002.json names this attempt and the digests of the configuration, the launcher, this program and these facts.
Then: installed files unchanged -> marker launch_called (created exclusively, so at most one call ever) -> launcher submit -> the first step must be
epoch 1 in the entry's one-based count, batch 0, global step 0, which is the start from scratch.
A STOP file in the state folder ends it while it waits.  One instance per state folder (flock).
usage: /usr/bin/python3 -I -S -B chain_mtr08_gpu1.py --facts CHAIN_FACTS.json --facts-sha256 H"""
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

SCHEMA = 'mtr08-gpu1-release-v1'


def now():
    return dt.datetime.now().astimezone().isoformat(timespec='seconds')


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def load(path):
    with open(path, 'rb') as f:
        return json.loads(f.read())


class Chain:
    def __init__(self, f, facts_sha):
        self.f, self.facts_sha, self.archived = f, facts_sha, None

    def log(self, event, **kw):
        row = dict({'t': now(), 'unix': round(time.time(), 3), 'pid': os.getpid(), 'event': event}, **kw)
        with open(os.path.join(self.f['state'], 'chain.log'), 'a', encoding='utf-8') as h:
            h.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + '\n')
            h.flush()
            os.fsync(h.fileno())

    def final(self, outcome, **kw):
        self.log('FINAL', outcome=outcome, **kw)
        p = os.path.join(self.f['state'], 'CHAIN_DONE.json')
        if not os.path.exists(p):      # a later instance never replaces the record of the first one
            with open(p + '.part', 'w', encoding='utf-8') as h:
                json.dump(dict(kw, outcome=outcome, t=now(), attempt=self.f['attempt']), h, sort_keys=True, ensure_ascii=False)
            os.replace(p + '.part', p)
        return 0 if outcome == 'TRAINING_STARTED' else 1

    # ---- conditions: each returns (holds, what was seen)
    def previous(self):
        prev, found = self.f['previous'], []
        for p in sorted(glob.glob(prev['records'])):
            try:
                r = load(p)
            except (OSError, ValueError):
                continue
            if (r.get('terminal_state') == 'finished' and r.get('target_epochs') == r.get('completed_epochs') == prev['epochs']
                    and str(r.get('run_identity', '')).startswith(prev['identity'] + '-a')):
                found.append((p, r))
        return (found[0], found[0][0]) if len(found) == 1 else (None, '%d finished end records' % len(found))

    def drive(self):
        m = self.f['nas_mount']
        try:  # a hung network mount must not hang the chain: the write test is a child with its own time limit
            with open(os.path.join(self.f['proc'], 'self', 'mountinfo')) as h:
                line = [x for x in h if ' %s ' % m['path'] in x and x.rstrip().split(' - ')[1].split()[:2] == [m['fstype'], m['source']]]
            return bool(line) and subprocess.run(self.f['drive_test'], timeout=60).returncode == 0
        except Exception:
            return False

    def receipts(self, record):
        prev, last = self.f['previous'], record.get('last_complete_checkpoint') or {}
        ck = str(last.get('checkpoint_path'))
        if last.get('epoch') != prev['epochs'] or not os.path.isfile(ck) or not os.path.isfile(ck + '.tensor_digests.json'):
            return False, 'epoch-%d checkpoint or its receipt absent: %s' % (prev['epochs'], ck)
        with open(ck + '.tensor_digests.json', 'rb') as h:
            mine = h.read()
        receipt = json.loads(mine)
        rep = str(receipt.get('replica'))
        if receipt.get('checkpoint') != ck or os.path.dirname(rep) != prev['nas']:
            return False, 'the receipt names other files'
        if not os.path.isfile(rep) or not os.path.isfile(rep + '.tensor_digests.json'):
            return False, 'lab-drive copy or its receipt absent: ' + rep
        with open(rep + '.tensor_digests.json', 'rb') as h:
            if h.read() != mine:
                return False, 'the two receipts differ'
        if os.path.getsize(rep) != os.path.getsize(ck):
            return False, 'sizes differ'
        return True, {'checkpoint': ck, 'sha256_recorded': last.get('checkpoint_sha256'), 'replica': rep, 'receipt_sha256': hashlib.sha256(mine).hexdigest()}

    def alive(self):
        folder, found = os.fsencode(self.f['previous']['control'] + '/'), []
        for name in os.listdir(self.f['proc']):
            if not name.isdecimal() or int(name) == os.getpid():
                continue
            try:
                with open(os.path.join(self.f['proc'], name, 'cmdline'), 'rb') as h:
                    argv = h.read().split(b'\0')
            except OSError:
                continue
            if b'python' in argv[0].replace(b'\\', b'/').rsplit(b'/', 1)[-1] and any(a.startswith(folder) for a in argv):
                found.append(int(name))
        return sorted(found)

    def card(self):
        q = self.f['nvidia_smi'] + ['-i', self.f['gpu_uuid']]
        try:
            a = subprocess.run(q + ['--query-compute-apps=pid', '--format=csv,noheader'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True, timeout=60)
            m = subprocess.run(q + ['--query-gpu=memory.used,utilization.gpu', '--format=csv,noheader,nounits'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True, timeout=60)
            if a.returncode or m.returncode:
                return False, 'query rc %s %s' % (a.returncode, m.returncode)
            used, util = [x.strip() for x in m.stdout.strip().split(',')]
            free = not a.stdout.strip() and int(used) <= 64 and util == '0'
            return free, 'idle' if free else 'busy: processes %s' % ','.join(a.stdout.split()[:8])
        except Exception as e:
            return False, 'query error %s' % type(e).__name__

    def release(self):
        p = self.f['release']
        if not os.path.isfile(p):
            return False, 'absent'
        with open(p, 'rb') as h:
            raw = h.read()
        try:
            d = json.loads(raw)
        except ValueError:
            d = {}
        want = {'schema': SCHEMA, 'attempt': self.f['attempt'], 'config_sha256': self.f['installed'][self.f['config']], 'launcher_sha256': self.f['installed'][self.f['launcher']],
                'program_sha256': sha(os.path.abspath(__file__)), 'facts_sha256': self.facts_sha}
        wrong = sorted(k for k, v in want.items() if not isinstance(d, dict) or d.get(k) != v)
        if not wrong and len(str(d.get('release_doc_sha256', ''))) != 64:
            wrong = ['release_doc_sha256']
        return not wrong, 'accepted ' + hashlib.sha256(raw).hexdigest() if not wrong else 'REFUSED, wrong: ' + ','.join(wrong)

    def look(self):
        """One poll.  Cheap tests first; the lab drive and the receipts are read only after seed 07's end record is there."""
        seen = {}
        record, seen['previous'] = self.previous()
        seen['alone'] = self.alive()
        rel, seen['release'] = self.release()
        if record is None:
            return False, seen
        drive = self.drive()
        seen['drive'] = 'writable' if drive else 'not available'
        if drive and self.archived is None:
            ok, got = self.receipts(record[1])
            if ok:
                self.archived = got
            seen['receipts'] = got
        elif self.archived is not None:
            seen['receipts'] = self.archived
        free, seen['card'] = self.card()
        return bool(drive and self.archived and not seen['alone'] and free and rel), seen

    def run(self):
        f, marker = self.f, os.path.join(self.f['state'], 'launch_called')
        self.log('START', argv=sys.argv, attempt=f['attempt'], facts_sha256=self.facts_sha, program_sha256=sha(os.path.abspath(__file__)))
        if os.path.exists(marker):
            return self.final('LAUNCH_ALREADY_CALLED')
        streak, last, beat = 0, None, 0.0
        while streak < 2:
            if os.path.exists(os.path.join(f['state'], 'STOP')):
                return self.final('STOPPED_BY_FILE')
            ok, seen = self.look()
            streak = streak + 1 if ok else 0
            if seen != last or time.time() - beat >= f['heartbeat']:
                self.log('READY' if ok else 'WAIT', **seen)
                last, beat = seen, time.time()
            if streak < 2:
                time.sleep(f['poll'])
        changed = sorted(p for p, h in f['installed'].items() if not os.path.isfile(p) or sha(p) != h)
        if changed:
            return self.final('INSTALLED_FILES_CHANGED', files=changed)
        there = [p for p in (f['output'], f['job']) if os.path.lexists(p)]
        if there:
            return self.final('NEW_ATTEMPT_ALREADY_EXISTS', found=there)
        try:
            os.close(os.open(marker, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644))
        except FileExistsError:
            return self.final('LAUNCH_ALREADY_CALLED')
        self.log('LAUNCH_CALL', command=f['launch'])
        r = subprocess.run(f['launch'], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
        self.log('LAUNCH_RETURN', rc=r.returncode, stdout=r.stdout[-600:], stderr=r.stderr[-600:])
        if r.returncode != 0:
            return self.final('LAUNCH_FAILED', rc=r.returncode)
        t0 = time.time()
        while time.time() - t0 < f['first_step']:
            for p in glob.glob(f['output'] + '/runs/*/step_log_rank0.jsonl'):
                with open(p) as h:
                    line = h.readline()
                if line.endswith('\n'):
                    row = json.loads(line)
                    step = {k: row.get(k) for k in ('epoch', 'batch_idx', 'global_step')}
                    return self.final('TRAINING_STARTED' if step == {'epoch': 1, 'batch_idx': 0, 'global_step': 0} else 'FIRST_STEP_UNEXPECTED', first_step=step,
                                      seconds_after_launch=round(time.time() - t0, 1))
            if os.path.isfile(f['job'] + '/terminal.json'):
                return self.final('TRAINING_ENDED_EARLY', terminal=load(f['job'] + '/terminal.json'))
            time.sleep(f['poll'])
        return self.final('NO_STEP_IN_TIME', seconds=f['first_step'])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--facts', required=True)
    ap.add_argument('--facts-sha256', required=True)
    a = ap.parse_args()
    if sha(a.facts) != a.facts_sha256:
        sys.exit('REFUSED: facts digest differs')
    f = load(a.facts)
    os.makedirs(f['state'], exist_ok=True)
    chain = Chain(f, a.facts_sha256)
    lock = open(os.path.join(f['state'], 'lock'), 'a')
    try:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        chain.log('SECOND_INSTANCE_EXIT')
        return 2
    return chain.run()


if __name__ == '__main__':
    sys.exit(main())
