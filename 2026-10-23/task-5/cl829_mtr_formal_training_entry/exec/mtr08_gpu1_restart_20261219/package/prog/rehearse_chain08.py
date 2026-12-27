"""Rehearse chain_mtr08_gpu1.py with stand-ins only: a process table, nvidia-smi, the lab drive and the launcher are small files and scripts under BASE.
Same program, same code path; only the facts file differs.  No GPU, no training.  Every case states what must and what must not happen; cases run side by side.
usage: python -B rehearse_chain08.py CHAIN.py BASE [--shim fcntl_standin.py]      (--shim only on the PC)"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('chain')
ap.add_argument('base')
ap.add_argument('--shim')
A = ap.parse_args()
BASE = Path(A.base).resolve()
BASE.mkdir(parents=True, exist_ok=False)
PY = [sys.executable, '-B'] if A.shim else [sys.executable, '-I', '-S', '-B']
RUN = PY + ([A.shim] if A.shim else []) + [A.chain]
SMI = 'import sys\nb = %r\nprint(open(b + ("/gpu_apps" if "--query-compute-apps=pid" in sys.argv else "/gpu_mem")).read().strip())\n'
DRIVE = 'import os, sys\nsys.exit(0 if os.path.isdir(%r) else 1)\n'
LAUNCH = '''import json, os, sys
b, step, rc = %r, %r, %d
open(b + '/launch_count', 'a').write('x')
if rc:
    sys.exit(rc)
os.makedirs(b + '/new_out/runs/r2')
open(b + '/new_out/runs/r2/step_log_rank0.jsonl', 'w').write(json.dumps(step) + '\\n')
'''
def again(call, *args):
    for _ in range(100):      # Windows refuses to replace or remove a file another process has open for reading
        try:
            return call(*args)
        except PermissionError:
            time.sleep(0.05)
    return call(*args)


FIRST = {'epoch': 1, 'batch_idx': 0, 'global_step': 0}
sha = lambda b: hashlib.sha256(b).hexdigest()


class Case:
    def __init__(self, name, terminal='finished', done=40, attempt='a0001', step=FIRST, rc=0):
        b = self.b = BASE / name
        self.p = b.as_posix()
        for d in ('state', 'control', 'proc/self', 'nas07', 'ctrl07', 'runs07/%s/checkpoints' % attempt, 'runs07/%s/runs/r1' % attempt):
            (b / d).mkdir(parents=True)
        self.ck = '%s/runs07/%s/checkpoints/epoch=040-b.ckpt' % (self.p, attempt)
        self.rep = self.p + '/nas07/epoch=040-b.ckpt.replica'
        for f in (self.ck, self.rep):
            Path(f).write_bytes(b'weights')
        self.receipt = json.dumps({'checkpoint': self.ck, 'replica': self.rep, 'components': {}}).encode()
        for f in (self.ck, self.rep):
            Path(f + '.tensor_digests.json').write_bytes(self.receipt)
        self.record = b / ('runs07/%s/runs/r1/run_end_record.json' % attempt)
        self.end = json.dumps({'terminal_state': terminal, 'target_epochs': 40, 'completed_epochs': done, 'run_identity': 'seed07-' + attempt,
                               'last_complete_checkpoint': {'epoch': done, 'checkpoint_path': self.ck, 'checkpoint_sha256': sha(b'weights')}})
        self.put('proc/self/mountinfo', '1 1 0:1 / %s rw - fuse.sshfs lab:/home rw\n' % (self.p + '/mnt'))
        self.put('gpu_apps', '')
        self.put('gpu_mem', '1, 0')
        for n in ('config.json', 'launcher.py', 'application.json', 'registration.json'):
            self.put('control/' + n, n)
        self.put('smi.py', SMI % self.p)
        self.put('drive.py', DRIVE % (self.p + '/nas07'))
        self.put('launch.py', LAUNCH % (self.p, step, rc))
        inst = {'%s/control/%s' % (self.p, n): sha((b / 'control' / n).read_bytes()) for n in ('config.json', 'launcher.py', 'application.json', 'registration.json')}
        self.facts = {'attempt': 'seed08-a0002', 'state': self.p + '/state', 'release': self.p + '/control/RELEASE_S08_A0002.json', 'config': self.p + '/control/config.json',
                      'launcher': self.p + '/control/launcher.py', 'installed': inst, 'output': self.p + '/new_out', 'job': self.p + '/control/runner-seed08-a0002', 'gpu_uuid': 'GPU-x',
                      'proc': self.p + '/proc', 'nvidia_smi': PY + [self.p + '/smi.py'], 'drive_test': PY + [self.p + '/drive.py'],
                      'nas_mount': {'path': self.p + '/mnt', 'fstype': 'fuse.sshfs', 'source': 'lab:/home'}, 'launch': PY + [self.p + '/launch.py'],
                      'poll': 0.15, 'heartbeat': 60.0, 'first_step': 10.0,
                      'previous': {'identity': 'seed07', 'epochs': 40, 'records': self.p + '/runs07/a*/runs/*/run_end_record.json', 'control': self.p + '/ctrl07', 'nas': self.p + '/nas07'}}
        self.put('facts.json', json.dumps(self.facts, sort_keys=True))

    def put(self, name, text):
        tmp = self.b / (name + '.tmp')
        tmp.parent.mkdir(parents=True, exist_ok=True)
        tmp.write_text(text, encoding='utf-8')
        again(os.replace, str(tmp), str(self.b / name))

    def ended(self):
        tmp = Path(str(self.record) + '.tmp')
        tmp.write_text(self.end)
        again(os.replace, str(tmp), str(self.record))

    def proc07(self):
        (self.b / 'proc/4242').mkdir()
        (self.b / 'proc/4242/cmdline').write_bytes(b'\0'.join([b'/venv/bin/python', b'-B', b'/entry/train_entry.py', b'--config', (self.p + '/ctrl07/cfg.json').encode(), b'']))

    def released(self, **bad):
        d = {'schema': 'mtr08-gpu1-release-v1', 'attempt': 'seed08-a0002', 'config_sha256': self.facts['installed'][self.facts['config']], 'launcher_sha256': self.facts['installed'][self.facts['launcher']],
             'program_sha256': sha(Path(A.chain).read_bytes()), 'facts_sha256': sha((self.b / 'facts.json').read_bytes()), 'release_doc': 'x', 'release_doc_sha256': '0' * 64}
        self.put('control/RELEASE_S08_A0002.json', json.dumps(dict(d, **bad)))

    def start(self):
        with open(str(self.b / 'err.txt'), 'ab') as e:
            return subprocess.Popen(RUN + ['--facts', self.p + '/facts.json', '--facts-sha256', sha((self.b / 'facts.json').read_bytes())], stdout=subprocess.DEVNULL, stderr=e)

    def events(self):
        p = self.b / 'state/chain.log'
        return [json.loads(x) for x in p.read_text(encoding='utf-8').splitlines()] if p.is_file() else []

    def outcome(self):
        e = self.events()
        return e[-1].get('outcome') if e else None

    def saw(self, key, word, limit=20):
        t = time.time()
        while time.time() - t < limit:
            if any(word in str(e.get(key)) for e in self.events()):
                return True
            time.sleep(0.1)
        return False

    def calls(self):
        p = self.b / 'launch_count'
        return len(p.read_text()) if p.is_file() else 0

    def holds_still(self, p, key, word, settle=2.0):
        """It names the missing condition, then keeps waiting for a further `settle` seconds without calling the launcher."""
        seen = self.saw(key, word)
        time.sleep(settle)
        return seen and p.poll() is None and self.calls() == 0

    def stop(self, p):
        self.put('state/STOP', '')
        rc = p.wait(30)
        return rc == 1 and self.outcome() == 'STOPPED_BY_FILE' and self.calls() == 0


def wait_then_go(name, key, word, before, repair, **kw):
    """The condition `name` alone is missing: the chain must wait; after `repair` it must start exactly once."""
    c = Case(name, **kw)
    c.released()
    before(c)
    p = c.start()
    waited = c.holds_still(p, key, word)
    repair(c)
    p.wait(40)
    return [(name + ': waits while this one condition is missing', waited, word), (name + ': starts exactly once after it holds', c.outcome() == 'TRAINING_STARTED' and c.calls() == 1, str(c.outcome()))]


def never(name, key, word, before, **kw):
    """The chain must keep waiting; ended by its STOP file."""
    c = Case(name, **kw)
    c.released()
    before(c)
    p = c.start()
    waited = c.holds_still(p, key, word)
    return [(name + ': never starts', waited, word), (name + ': the STOP file ends the waiting chain, no launch', c.stop(p), str(c.outcome()))]


def unlink_receipt(c):
    c.ended()
    os.remove(c.rep + '.tensor_digests.json')


def other_receipt(c):
    c.ended()
    Path(c.rep + '.tensor_digests.json').write_bytes(b'{}')


def busy(c):
    c.ended()
    c.put('gpu_apps', '777')


def alive(c):
    c.ended()
    c.proc07()


def no_drive(c):
    c.ended()
    c.put('proc/self/mountinfo', '1 1 0:1 / /elsewhere rw - ext4 /dev/sda rw\n')


def old_release(c):
    c.ended()
    c.put('control/RELEASE_S08_A0002.json', json.dumps({'schema': 'cl1017-19-mtr-release-v1', 'seed': 20261008, 'config_sha256': '775b' * 16, 'launcher_sha256': '89bb' * 16, 'release_doc_sha256': '0' * 64}))


def no_release(c):
    c.ended()
    os.remove(str(c.b / 'control/RELEASE_S08_A0002.json'))


def once():
    c = Case('second_call')
    c.ended()
    c.released()
    p = c.start()
    p.wait(40)
    first = (c.b / 'state/CHAIN_DONE.json').read_bytes()
    ok = c.outcome() == 'TRAINING_STARTED' and c.calls() == 1
    p = c.start()
    rc = p.wait(40)
    return [('second_call: first instance starts once', ok, ''), ('second_call: a second start of the chain does not call the launcher, first record untouched',
            rc == 1 and c.outcome() == 'LAUNCH_ALREADY_CALLED' and c.calls() == 1 and (c.b / 'state/CHAIN_DONE.json').read_bytes() == first, str(c.outcome()))]


def two_at_once():
    c = Case('two_at_once')
    p = c.start()
    c.saw('event', 'WAIT')
    q = c.start()
    rc = q.wait(30)
    return [('two_at_once: the second instance exits 2, the first goes on', rc == 2 and p.poll() is None, 'rc %s' % rc), ('two_at_once: STOP', c.stop(p), '')]


def changed():
    c = Case('changed_config')
    c.put('control/config.json', 'other bytes')
    c.ended()
    c.released()
    p = c.start()
    p.wait(40)
    return [('changed_config: installed file changed, never launched', c.outcome() == 'INSTALLED_FILES_CHANGED' and c.calls() == 0, str(c.outcome()))]


def exists():
    c = Case('attempt_exists')
    (c.b / 'new_out').mkdir()
    c.ended()
    c.released()
    p = c.start()
    p.wait(40)
    return [('attempt_exists: the new run folder is already there, never launched', c.outcome() == 'NEW_ATTEMPT_ALREADY_EXISTS' and c.calls() == 0, str(c.outcome()))]


def not_from_zero():
    c = Case('resumed_start', step={'epoch': 2, 'batch_idx': 0, 'global_step': 2758})
    c.ended()
    c.released()
    p = c.start()
    rc = p.wait(40)
    return [('resumed_start: a first step of epoch 2, step 2758 is reported, not accepted', rc == 1 and c.outcome() == 'FIRST_STEP_UNEXPECTED', str(c.outcome()))]


def fails():
    c = Case('launcher_fails', rc=3)
    c.ended()
    c.released()
    p = c.start()
    p.wait(40)
    return [('launcher_fails: recorded, one call only', c.outcome() == 'LAUNCH_FAILED' and c.calls() == 1, str(c.outcome()))]


def wrong_facts():
    c = Case('wrong_facts')
    r = subprocess.run(RUN + ['--facts', c.p + '/facts.json', '--facts-sha256', 'f' * 64], stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    return [('wrong_facts: refused before anything', r.returncode == 1 and 'REFUSED' in r.stderr and not c.events(), r.stderr.strip()[-60:])]


JOBS = [
    lambda: wait_then_go('previous_running', 'previous', '0 finished', lambda c: None, lambda c: c.ended()),
    lambda: wait_then_go('process_alive', 'alone', '4242', alive, lambda c: again(os.remove, str(c.b / 'proc/4242/cmdline'))),
    lambda: wait_then_go('card_busy', 'card', 'busy', busy, lambda c: c.put('gpu_apps', '')),
    lambda: wait_then_go('memory_held', 'card', 'busy', lambda c: (c.ended(), c.put('gpu_mem', '500, 0')), lambda c: c.put('gpu_mem', '1, 0')),
    lambda: wait_then_go('no_receipt', 'receipts', 'absent', unlink_receipt, lambda c: Path(c.rep + '.tensor_digests.json').write_bytes(c.receipt)),
    lambda: wait_then_go('no_release', 'release', 'absent', no_release, lambda c: c.released()),
    lambda: wait_then_go('old_release', 'release', 'REFUSED', old_release, lambda c: c.released()),
    lambda: wait_then_go('wrong_release', 'release', 'REFUSED, wrong: config_sha256', lambda c: (c.ended(), c.released(config_sha256='f' * 64)), lambda c: c.released()),
    lambda: wait_then_go('no_drive', 'drive', 'not available', no_drive, lambda c: c.put('proc/self/mountinfo', '1 1 0:1 / %s rw - fuse.sshfs lab:/home rw\n' % (c.p + '/mnt'))),
    lambda: wait_then_go('previous_resumed', 'previous', '0 finished', lambda c: None, lambda c: c.ended(), attempt='a0002'),
    lambda: never('stopped_at_39', 'previous', '0 finished', lambda c: c.ended(), terminal='controlled_stopped', done=39),
    lambda: never('receipts_differ', 'receipts', 'differ', other_receipt),
    once, two_at_once, changed, exists, not_from_zero, fails, wrong_facts]
t0 = time.time()
with ThreadPoolExecutor(8) as pool:
    rows = [r for f in [pool.submit(j) for j in JOBS] for r in f.result()]
for name, ok, note in rows:
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, ('[' + note + ']') if note else ''))
print('REHEARSAL %s %d/%d in %.0f s' % ('PASS' if all(r[1] for r in rows) else 'FAIL', sum(bool(r[1]) for r in rows), len(rows), time.time() - t0))
sys.exit(0 if all(r[1] for r in rows) else 1)
