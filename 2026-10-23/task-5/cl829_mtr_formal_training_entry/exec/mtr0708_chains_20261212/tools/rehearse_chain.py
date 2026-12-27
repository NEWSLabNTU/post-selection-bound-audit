"""Rehearse chain_mtr.py on 142 with stand-ins only (no GPU, no training).  Cases A-I; each states what must and must not
happen.  usage: /usr/bin/python3 -I -S -B rehearse_chain.py CHAIN.py BASE   (BASE ends in mtr0708_chain_rehearsal)"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

CHAIN, BASE = sys.argv[1], Path(sys.argv[2])
BASE.mkdir(exist_ok=False)
OK = []


def setup(case, seed, accept='PASS', launch='ok', b1=None, wf=None, apps='123\n', nas=True):
    b = BASE / case
    ss = '%02d' % seed
    (b / 'control').mkdir(parents=True)
    (b / 'output').mkdir()
    if nas:
        (b / 'nas').mkdir()
    (b / 'control' / ('launch_%s_a0001.py' % ss)).write_text('# launcher stand-in ' + case + '\n')
    (b / 'control' / ('MTR_NUPLAN_S202610%s_CANDIDATE.json' % ss)).write_text('{"case": "%s"}\n' % case)
    (b / 'accept_file').write_text('# accept stand-in\n')
    (b / 'accept_standin.sh').write_text('echo x >> %s/accept_count\necho \'{"result": "%s", "stopped_at": null}\' > %s/accept_result_file\n' % (b, accept, b))
    run = b / 'output/runs/r1'
    (b / 'launch_standin.sh').write_text('echo x >> %s/launch_count\n%s' % (b, 'exit 3\n' if launch == 'fail' else 'mkdir -p %s\necho \'{"batch_idx": 0, "epoch": 1}\' > %s/step_log_rank0.jsonl\n' % (run, run)))
    (b / 'gpu_apps').write_text(apps)
    if b1 == 'done':
        (b / 'b1_done_file').write_text('{}')
    if b1 == 'abandon':
        (b / 'b1_log_file').write_text(json.dumps({'event': 'FINAL', 'outcome': 'ABANDON_DEADLINE', 'unix': time.time()}) + '\n')
    if wf:
        d = b / 'wf/womd-x/runs/r'
        d.mkdir(parents=True)
        (d / 'run_end_record.json').write_text(json.dumps(wf))
    return b


FIN = {'terminal_state': 'finished', 'target_epochs': 150, 'completed_epochs': 150}


def start(b, seed):
    return subprocess.Popen(['/usr/bin/python3', '-I', '-S', '-B', CHAIN, '--seed', str(seed), '--mode', 'rehearsal', '--base', str(b)],
                            stdout=subprocess.DEVNULL, stderr=open(b / 'chain.err', 'w'))


def events(b):
    p = b / 'state/chain.log'
    return [json.loads(x) for x in p.read_text().splitlines()] if p.is_file() else []


def until(b, test, limit=15):
    t = time.time()
    while time.time() - t < limit:
        if test(events(b)):
            return True
        time.sleep(0.1)
    return False


def names(b):
    return [e['event'] for e in events(b)]


def count(b, what):
    p = b / (what + '_count')
    return len(p.read_text().splitlines()) if p.is_file() else 0


def release(b, seed, **bad):
    ss = '%02d' % seed
    sha = lambda p: subprocess.run(['sha256sum', str(p)], capture_output=True, text=True).stdout.split()[0]
    d = {'schema': 'cl1017-19-mtr-release-v1', 'seed': 20261000 + seed, 'config_sha256': sha(b / 'control' / ('MTR_NUPLAN_S202610%s_CANDIDATE.json' % ss)),
         'launcher_sha256': sha(b / 'control' / ('launch_%s_a0001.py' % ss)), 'release_doc': 'x', 'release_doc_sha256': '0' * 64}
    d.update(bad)
    tmp = b / 'control/tmp'
    tmp.write_text(json.dumps(d))
    os.replace(tmp, b / ('control/RELEASE_S%s.json' % ss))


def row(name, ok, note=''):
    OK.append(bool(ok))
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, note), flush=True)


def last(b):
    e = events(b)
    return e[-1] if e else {}


# A: full seed-08 path, step by step
b = setup('A', 8)
p = start(b, 8)
time.sleep(1.5)
row('A1 nothing ready: waits, no acceptance', count(b, 'accept') == 0 and p.poll() is None)
(b / 'b1_done_file').write_text('{}')
d = b / 'wf/womd-x/runs/r'
d.mkdir(parents=True)
(d / 'run_end_record.json').write_text(json.dumps(FIN))
time.sleep(1.5)
row('A2 card busy: waits, no acceptance', count(b, 'accept') == 0)
(b / 'gpu_apps').write_text('')
ok = until(b, lambda e: any(x['event'] == 'WAIT_RELEASE' for x in e))
time.sleep(1.5)
row('A3 acceptance passed, no release: waits before training', ok and count(b, 'accept') == 1 and count(b, 'launch') == 0 and 'ACCEPTANCE_PASS' in names(b))
release(b, 8, config_sha256='f' * 64)
ok = until(b, lambda e: any('REFUSED' in str(x.get('detail')) for x in e))
time.sleep(1)
row('A4 release with a wrong config digest refused', ok and count(b, 'launch') == 0 and p.poll() is None)
release(b, 8)
p.wait(30)
row('A5 right release: training started once', last(b).get('outcome') == 'TRAINING_STARTED' and count(b, 'launch') == 1 and count(b, 'accept') == 1)
p = start(b, 8)
p.wait(30)
row('A6 restart does not launch or accept again', count(b, 'launch') == 1 and count(b, 'accept') == 1 and last(b).get('outcome') == 'LAUNCH_ALREADY_CALLED', str(last(b).get('outcome')))
# B: failed acceptance, release already there
b = setup('B', 8, accept='FAIL', b1='done', wf=FIN, apps='')
release(b, 8)
p = start(b, 8)
p.wait(30)
row('B failed acceptance blocks training although released', last(b).get('outcome') == 'ACCEPTANCE_FAIL' and count(b, 'launch') == 0)
# C: b1 abandoned
b = setup('C', 8, b1='abandon', wf=FIN, apps='')
release(b, 8)
p = start(b, 8)
time.sleep(1.5)
early = count(b, 'accept')
p.wait(30)
row('C b1 ended without a run: waits the repair window, then goes on', early == 0 and last(b).get('outcome') == 'TRAINING_STARTED')
# D: WF ended abnormally
b = setup('D', 8, b1='done', wf=dict(FIN, terminal_state='failed', completed_epochs=149), apps='')
release(b, 8)
p = start(b, 8)
time.sleep(4)
row('D unfinished Wayformer run: card not taken', p.poll() is None and count(b, 'accept') == 0)
p.terminate()
p.wait(10)
# E: second instance
b = setup('E', 8)
p = start(b, 8)
time.sleep(1)
q = start(b, 8)
row('E second instance exits 2', q.wait(15) == 2 and p.poll() is None)
p.terminate()
p.wait(10)
# F: launcher fails
b = setup('F', 8, launch='fail', b1='done', wf=FIN, apps='')
release(b, 8)
p = start(b, 8)
p.wait(30)
row('F launcher failure recorded', last(b).get('outcome') == 'LAUNCH_FAILED' and count(b, 'launch') == 1)
# G: installed config changed after the chain started
b = setup('G', 8, b1='done', wf=FIN)
release(b, 8)
p = start(b, 8)
until(b, lambda e: bool(e))
(b / 'control/MTR_NUPLAN_S20261008_CANDIDATE.json').write_text('changed')
(b / 'gpu_apps').write_text('')
p.wait(30)
row('G changed config never launched', last(b).get('outcome') == 'INSTALLED_FILES_CHANGED' and count(b, 'launch') == 0)
# H: lab drive missing, then back
b = setup('H', 8, b1='done', wf=FIN, apps='', nas=False)
release(b, 8)
p = start(b, 8)
time.sleep(1.5)
early = count(b, 'accept')
(b / 'nas').mkdir()
p.wait(30)
row('H no lab drive: waits, then goes on', early == 0 and last(b).get('outcome') == 'TRAINING_STARTED')
# I: seed 07, release first, then WF08 ends
b = setup('I', 7, apps='99\n')
release(b, 7)
p = start(b, 7)
time.sleep(1)
early = count(b, 'launch')
d = b / 'wf/womd-x/runs/r'
d.mkdir(parents=True)
(d / 'run_end_record.json').write_text(json.dumps(FIN))
time.sleep(1.5)
mid = count(b, 'launch')
(b / 'gpu_apps').write_text('')
p.wait(30)
row('I seed 07: starts when WF08 ended and GPU1 is free, without acceptance', early == 0 and mid == 0 and count(b, 'accept') == 0 and last(b).get('outcome') == 'TRAINING_STARTED')
# J: stop file while waiting
b = setup('J', 8)
p = start(b, 8)
until(b, lambda e: bool(e))
(b / 'state/STOP').write_text('')
row('J stop file ends a waiting chain', p.wait(15) == 1 and last(b).get('outcome') == 'STOPPED_BY_FILE' and count(b, 'launch') == 0)
print('REHEARSAL %s %d/%d' % ('PASS' if all(OK) else 'FAIL', sum(OK), len(OK)))
sys.exit(0 if all(OK) else 1)
