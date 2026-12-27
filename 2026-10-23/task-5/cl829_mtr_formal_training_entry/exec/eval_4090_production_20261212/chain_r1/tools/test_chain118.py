"""Rehearsal of chain118.py on 118 with stand-ins: fake nvidia-smi, ledger program, check chain and CPU programs.  Uses no GPU and reads no ledger.
usage: python3 -B test_chain118.py QUEUE.json WORK_DIR(new)
The task graph, the job files and the two double precision records are the real ones of QUEUE.json; only paths, programs and waiting times are replaced."""
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUEUE, WORK = json.loads(Path(sys.argv[1]).read_bytes()), Path(sys.argv[2])
WORK.mkdir(parents=True)
PYTHON = [sys.executable, '-B']
sha = lambda b: hashlib.sha256(b).hexdigest()
ok = []

SMI = '''import json, sys
from pathlib import Path
c = json.loads((Path(__file__).parent / "cards.json").read_text())[sys.argv[2]]
if "compute-apps" in " ".join(sys.argv):
    print("\\n".join("%d, 100 MiB" % p for p in c["apps"]))
else:
    print(c["memory"])
'''
LEDGER = '''import fcntl, json, os, sys, time
from pathlib import Path
W = Path(__file__).parent
job = json.loads(Path(sys.argv[3]).read_text())
b = json.loads((W / "behave.json").read_text()).get(job["name"], {})
def note(**k):
    with open(W / "trace.jsonl", "a") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.write(json.dumps(dict(k, job=job["name"], gpu=job["gpu_uuid"], t=time.time())) + "\\n")
n = sum(1 for x in (W / "trace.jsonl").read_text().splitlines() if json.loads(x)["job"] == job["name"] and json.loads(x)["what"] == "start") if (W / "trace.jsonl").exists() else 0
rc = (b.get("rc") or [0])[min(n, len(b.get("rc") or [0]) - 1)]
note(what="start", card_matches=os.environ["CUDA_VISIBLE_DEVICES"] == job["gpu_uuid"], release=Path(json.loads((W / "where.json").read_text())[sys.argv[5]]).is_file())
time.sleep(b.get("s", 0.4))
note(what="end", rc=rc)
sys.exit(rc)
'''
CHECKS = '''import json, sys, time
from pathlib import Path
W = Path(__file__).parent
b = json.loads((W / "behave.json").read_text()).get("k4", {})
with open(W / "trace.jsonl", "a") as f:
    f.write(json.dumps({"what": "k4", "job": "k4", "gpu": "gpu0", "t": time.time()}) + "\\n")
time.sleep(b.get("s", 0.3))
for k in ("K4f", "K4c"):
    if b.get("missing") != k:
        eq = 18832 - b.get("differ", 0)
        (W / (k + ".json")).write_text(json.dumps({"pair": k, "comparable": True, "all_equal": eq == 18832, "actions": 18832, "bitwise_equal_actions": eq, "max_xy_gap_m": 0, "top1_changes": 0}))
'''
CPU = '''import json, sys, time
from pathlib import Path
W = Path(__file__).parent
with open(W / "trace.jsonl", "a") as f:
    f.write(json.dumps({"what": "cpu", "job": sys.argv[1], "gpu": "", "t": time.time()}) + "\\n")
time.sleep(0.05)
sys.exit(json.loads((W / "behave.json").read_text()).get(sys.argv[1], {}).get("rc", 0))
'''


class World:
    def __init__(self, name, behave=None, release=None, cards=None, receipt=True, log_change=False, receipt_fields=None):
        self.d = WORK / name
        self.d.mkdir()
        w = lambda n, b: (self.d / n).write_bytes(b if isinstance(b, bytes) else b.encode())
        w('smi.py', SMI), w('ledger.py', LEDGER), w('checks.py', CHECKS), w('cpu.py', CPU)
        w('behave.json', json.dumps(behave or {}))
        self.cards(**(cards or {}))
        q = json.loads(json.dumps(QUEUE))
        at = lambda n: str(self.d / n)
        q.update(cwd=str(self.d), state=at('state'), python=PYTHON[:1], nvidia_smi=PYTHON + [at('smi.py')], poll_s=0.1, card_gap_s=0.05, heartbeat_s=3600, waits_max=3)
        (self.d / 'release').mkdir()
        files, where = {}, {}
        for t in q['tasks']:
            for lane, v in t['on'].items():
                if t['kind'] == 'verdict':
                    for i, f in enumerate(v['files']):
                        data = Path(f['path']).read_bytes()
                        if log_change:
                            data = data.replace(b'PASS F3', b'FAIL F3', 1)
                            f['sha256'] = sha(data)
                        w('record%d.log' % i, data)
                        f['path'] = at('record%d.log' % i)
                elif t['kind'] == 'checks':
                    v['after_receipt']['path'] = at('complete.json')
                    v['cmd'] = PYTHON + [at('checks.py')]
                    v['comparisons'] = [at('K4f.json'), at('K4c.json')]
                    self.fields = dict(v['after_receipt']['fields'], **(receipt_fields or {}))
                elif t['kind'] == 'ledger':
                    n = Path(v['job']).name
                    w(n, (HERE.parent / 'jobs' / n).read_bytes())
                    v.update(job=at(n), program=at('ledger.py'), release=at('release/' + Path(v['release']).name))
                    files[at(n)] = v['job_sha256']
                    where[v['job_sha256']] = v['release']
                else:
                    v['cmd'] = PYTHON + [at('cpu.py'), t['name']]
        for n in ('ledger.py', 'smi.py', 'checks.py', 'cpu.py'):
            files[at(n)] = sha((self.d / n).read_bytes())
        q['files'] = files
        self.q = q
        w('where.json', json.dumps(where))
        data = json.dumps(q).encode()
        w('QUEUE.json', data)
        self.sha = sha(data)
        self.p = {}
        if receipt:
            self.receipt()
        if release:
            self.release(release)

    def cards(self, gpu0=(), gpu1=(), mem0=24, mem1=24):
        c = QUEUE['cards']
        tmp = self.d / 'cards.tmp'
        tmp.write_text(json.dumps({c['gpu0']: {'apps': list(gpu0), 'memory': mem0}, c['gpu1']: {'apps': list(gpu1), 'memory': mem1}}))
        tmp.replace(self.d / 'cards.json')

    def receipt(self):
        (self.d / 'complete.tmp').write_text(json.dumps(self.fields))
        (self.d / 'complete.tmp').replace(self.d / 'complete.json')

    def release(self, which, wrong_job=False, wrong_doc=False):
        """which: function(task name) -> bool"""
        v = [(t['name'], x) for t in self.q['tasks'] for x in t['on'].values() if t['kind'] == 'ledger' and which(t['name'])]
        doc = ('release\n' + '\n'.join(x['job_sha256'] if not wrong_job else '0' * 64 for _, x in v) + '\n').encode()
        (self.d / 'release/DOC.md').write_bytes(doc + (b'changed' if wrong_doc else b''))
        for _, x in v:
            Path(x['release']).write_text(json.dumps({'schema': 'cl829-mtr-ledger-release-v1', 'seed': 20261006, 'job_core_sha256': x['job_core_sha256'], 'release_doc': 'DOC.md', 'release_doc_sha256': sha(doc)}))

    def start(self, *lanes):
        for x in lanes:
            self.p[x] = subprocess.Popen(PYTHON + [str(HERE / 'chain118.py'), str(self.d / 'QUEUE.json'), self.sha, x], stdout=open(self.d / (x + '.stdout'), 'ab'), stderr=subprocess.STDOUT)

    def join(self, s=60):
        end = time.time() + s
        for p in self.p.values():
            p.wait(max(0.1, end - time.time()))
        return {x: p.returncode for x, p in self.p.items()}

    def stop(self):
        (self.d / 'state/STOP').write_text('x')
        self.join()

    def trace(self, what='start'):
        p = self.d / 'trace.jsonl'
        return [x for x in map(json.loads, p.read_text().splitlines()) if x['what'] == what] if p.exists() else []

    def log(self, lane):
        return [json.loads(x) for x in (self.d / 'state' / (lane + '.log')).read_text().splitlines()]

    def result(self, lane):
        e = [x for x in self.log(lane) if x['event'] == 'END']
        return (e[-1]['why'], e[-1]['tasks']) if e else (None, {})


def check(name, good, note=''):
    ok.append(bool(good))
    print('PASS' if good else 'FAIL', name, note, flush=True)


def ran(w):
    g = {v: k for k, v in QUEUE['cards'].items()}
    return [(x['job'].replace('prod_', '').replace('_s06', ''), g[x['gpu']]) for x in w.trace()]


def apart(w):
    """No card ever has two ledgers at once, every start had its card and its release."""
    t = sorted(w.trace() + w.trace('end'), key=lambda x: x['t'])
    open_ = {}
    for x in t:
        if x['what'] == 'start':
            if open_.get(x['gpu']) or not x['card_matches'] or not x['release']:
                return False
            open_[x['gpu']] = x['job']
        else:
            open_[x['gpu']] = None
    return True


every = lambda n: True
lanes = ('gpu0', 'gpu1', 'cpu')
main_line = lambda n: not n.startswith('noise')

w = World('01_k4_early', behave={'prod_formal_s06': {'s': 2.5}, 'prod_certificate_s06': {'s': 4}}, release=every)
w.start(*lanes)
rc = w.join()
r = ran(w)
t = {x['job']: x['t'] for x in w.trace()}
e = {x['job']: x['t'] for x in w.trace('end')}
check('K4 passes early: the certificate runs on GPU0 beside the formal ledger on GPU1, everything ends PASS', set(rc.values()) == {0} and r[0] == ('formal', 'gpu1') and r[1] == ('certificate', 'gpu0')
      and t['prod_certificate_s06'] < e['prod_formal_s06'] and len(r) == 8 and len({x[0] for x in r}) == 8 and set(w.result('cpu')[1].values()) == {'PASS'} and apart(w), r)
c = {x['job']: x['t'] for x in w.trace('cpu')}
check('noise starts after the read-back of the formal ledger; zero gates run before any 0.1 m ledger that needs them', min(v for k, v in t.items() if 'noise' in k) > c['readback_formal_s06'] and t['prod_noise_n2_01m_s06'] > c['gate_v']
      and min(t['prod_noise_n1_01m_s06'], t['prod_noise_n1b_01m_s06']) > max(c['gate_v'], c['gate_r']))
first = min(x['t'] for x in w.trace() if x['gpu'] == QUEUE['cards']['gpu0'])
check('GPU0 starts with K4', w.trace('k4') and w.trace('k4')[0]['t'] < first)

w = World('02_k4_late', behave={'prod_formal_s06': {'s': 0.5}, 'prod_certificate_s06': {'s': 4}}, release=every, receipt=False, cards={'gpu0': [704281]})
w.start(*lanes)
time.sleep(3)
early = ran(w), len(w.trace('k4'))
w.cards()
time.sleep(1.5)
gap = len(w.trace('k4'))
w.receipt()
rc = w.join()
r = ran(w)
check('K4 late: the certificate stays on GPU1 after the formal ledger, GPU0 takes noise', r[:2] == [('formal', 'gpu1'), ('certificate', 'gpu1')] and any(x[1] == 'gpu0' for x in r) and len(r) == 8 and apart(w), r)
check('nothing starts on GPU0 while the training has it, nor when its card is empty without the completion receipt', early[1] == 0 and gap == 0 and not any(x[1] == 'gpu0' for x in early[0]) and len(w.trace('k4')) == 1)

w = World('03_k4_fails', behave={'k4': {'differ': 1}}, release=every)
w.start(*lanes)
w.join()
r = ran(w)
check('one differing action fails K4: nothing else runs on GPU0, both ledgers and the noise stay on GPU1', all(x[1] == 'gpu1' for x in r) and len(r) == 8 and w.result('gpu0')[1]['k4_two_cards'] == 'FAIL' and apart(w), r)
w = World('04_k4_missing', behave={'k4': {'missing': 'K4c'}}, release=every)
w.start(*lanes)
w.join()
check('a missing comparison is not a pass', w.result('gpu0')[1]['k4_two_cards'] == 'FAIL' and all(x[1] == 'gpu1' for x in ran(w)))

w = World('05_verdict_fails', release=every, log_change=True)
w.start(*lanes)
w.join()
check('a failed double precision line: no ledger is started on either card, the lanes end and say why', ran(w) == [] and w.result('gpu1') [0] == 'NOTHING_LEFT' and w.result('cpu')[1]['double_precision'] == 'FAIL' and w.result('gpu1')[1]['formal_s06'] == 'blocked')
w = World('06_record_changed', release=every)
with open(w.d / 'record1.log', 'ab') as f:
    f.write(b'\n')
w.start(*lanes)
w.join()
check('a changed byte in a double precision record: no ledger is started', ran(w) == [] and w.result('cpu')[1]['double_precision'] == 'FAIL')

w = World('07_no_release')
w.start(*lanes)
time.sleep(3)
quiet = ran(w) == [] and all(p.poll() is None for p in w.p.values()) and len(w.trace('k4')) == 1
w.release(main_line)
time.sleep(4)
r = ran(w)
check('without a release only K4 runs and the lanes wait', quiet)
check('a release of the two ledgers starts these two and no noise', sorted(x[0] for x in r) == ['certificate', 'formal'], r)
w.stop()
check('STOP ends every lane', {w.result(x)[0] for x in lanes} == {'STOP'})

for tag, kw in (('08_release_names_another_job', {'wrong_job': True}), ('09_document_changed', {'wrong_doc': True})):
    w = World(tag)
    w.release(every, **kw)
    w.start(*lanes)
    time.sleep(2.5)
    check(tag.replace('_', ' ') + ': nothing is started', ran(w) == [] and any('does not name this job' in json.dumps(x) for x in w.log('gpu1')))
    w.stop()

w = World('10_card_busy', release=every, cards={'gpu1': [999], 'gpu0': [704281]})
w.start(*lanes)
time.sleep(2)
busy = ran(w) == [] and w.trace('k4') == []
w.cards(mem1=100, mem0=100)
time.sleep(1.5)
memory = ran(w) == [] and w.trace('k4') == []
w.cards()
w.join()
check('another process on a card: wait; memory above 64 MiB without a process: wait; free: start', busy and memory and len(ran(w)) == 8 and apart(w))

w = World('11_worker_fails_once', behave={'prod_formal_s06': {'rc': [3, 4, 0]}}, release=every)
w.start(*lanes)
w.join()
d = json.loads((w.d / 'state/formal_s06.done.json').read_text())
check('exit 3 is continued, exit 4 is waited for, then PASS', d['pass'] and d['continued'] == 1 and d['waits'] == 1 and [x[0] for x in ran(w)].count('formal') == 3)
w = World('12_worker_fails_always', behave={'prod_formal_s06': {'rc': [3]}, 'prod_certificate_s06': {'s': 1}}, release=every)
w.start(*lanes)
w.join()
r = ran(w)
check('three failures end GPU1; GPU0 finishes the certificate, which does not need the formal ledger, and starts no noise', w.result('gpu1')[0] == 'LEDGER_FAILED' and [x[0] for x in r].count('formal') == 3 and ('certificate', 'gpu0') in r
      and not any('noise' in x[0] for x in r) and w.result('gpu0')[0] == 'NOTHING_LEFT', r)
w = World('13_refused', behave={'prod_formal_s06': {'rc': [2]}}, release=every)
w.start(*lanes)
w.join()
check('a refusal of the ledger program is not repeated', [x[0] for x in ran(w)].count('formal') == 1 and w.result('gpu1')[0] == 'LEDGER_FAILED')

w = World('14_readback_fails', behave={'readback_formal_s06': {'rc': 1}}, release=every)
w.start(*lanes)
w.join()
check('a failed read-back of the formal ledger stops all noise, not the certificate', sorted(x[0] for x in ran(w)) == ['certificate', 'formal'])
w = World('15_gate_v_fails', behave={'gate_v': {'rc': 1}}, release=every)
w.start(*lanes)
w.join()
check('gate V fails: only the two zero ledgers of the noise ran', sorted(x[0] for x in ran(w)) == ['certificate', 'formal', 'noise_n1_zero', 'noise_n2_zero'])
w = World('16_gate_r_fails', behave={'gate_r': {'rc': 1}}, release=every)
w.start(*lanes)
w.join()
check('gate R fails: N1 and N1b are not run, N2 is', sorted(x[0] for x in ran(w)) == ['certificate', 'formal', 'noise_n1_zero', 'noise_n2_001m', 'noise_n2_01m', 'noise_n2_zero'])

w = World('17_restart', behave={'prod_formal_s06': {'s': 2}}, release=every)
w.start('gpu1', 'cpu')
time.sleep(1.5)
second = subprocess.run(PYTHON + [str(HERE / 'chain118.py'), str(w.d / 'QUEUE.json'), w.sha, 'gpu1'], capture_output=True, text=True)
w.p['gpu1'].kill()
w.p['gpu1'].wait()
time.sleep(1.5)
w.start('gpu1')
time.sleep(0.2)
w.start('gpu0')
w.join()
r = ran(w)
check('a second process of one lane is refused', second.returncode != 0 and 'running already' in second.stderr, second.stderr.strip())
check('a lane that died continues its own claimed ledger after a restart', [x for x in r if x[0] == 'formal'] == [('formal', 'gpu1')] * 2 and w.result('gpu1')[1]['formal_s06'] == 'PASS' and len({x[0] for x in r}) == 8)

w = World('18_digests', release=every)
bad = subprocess.run(PYTHON + [str(HERE / 'chain118.py'), str(w.d / 'QUEUE.json'), '0' * 64, 'gpu1'], capture_output=True, text=True)
with open(w.d / 'prod_formal_s06.json', 'ab') as f:
    f.write(b'\n')
bad2 = subprocess.run(PYTHON + [str(HERE / 'chain118.py'), str(w.d / 'QUEUE.json'), w.sha, 'gpu1'], capture_output=True, text=True)
check('a wrong queue digest and a changed job file are refused', 'queue digest' in bad.stderr and 'file digest' in bad2.stderr and ran(w) == [])
w = World('19_receipt_other', release=every, receipt_fields={'exit_code': 1})
w.start('gpu0', 'cpu')
time.sleep(2)
check('a completion receipt with another exit code does not hand the card over', w.trace('k4') == [])
w.stop()
w = World('20_one_release_each', behave={'prod_certificate_s06': {'s': 3}}, release=every)
w.start(*lanes)
w.join()
claims = sorted((w.d / 'state').glob('*.claim.json'))
check('every ledger has one claim and ran on the lane that claimed it', len(claims) == 20 and all(dict(ran(w)).get(p.name.split('.')[0].replace('_s06', ''), json.loads(p.read_text())['lane']) == json.loads(p.read_text())['lane'] for p in claims), len(claims))
print('CHAIN_REHEARSAL %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))
sys.exit(0 if all(ok) else 1)
