"""Write tools/test_chain118.py of r2 from the r1 file: the stand-in programs and the World class stay, the external jobs are added, the cases are those of r2.
usage: python -B make_test_r2.py"""
from pathlib import Path

H = Path(__file__).resolve().parent
t = (H.parent / 'chain_r1/tools/test_chain118.py').read_text(encoding='utf-8')


def sub(a, b):
    global t
    if t.count(a) != 1:
        raise SystemExit('%d times %r' % (t.count(a), a[:70]))
    t = t.replace(a, b)


sub('"""Rehearsal of chain118.py on 118 with stand-ins', '"""r2: the formal and the certificate ledger are external jobs.  Rehearsal of chain118.py on 118 with stand-ins')
sub('The task graph, the job files and the two double precision records are the real ones of QUEUE.json', 'The task graph and the job files are the real ones of QUEUE.json')
sub("receipt=True, log_change=False, receipt_fields=None):", "receipt=True, receipt_fields=None, formal='0', certificate='0'):")
a, b = t.index("                if t['kind'] == 'verdict':"), t.index("                elif t['kind'] == 'checks':")
t = t[:a] + t[b:].replace("                elif t['kind'] == 'checks':", "                if t['kind'] == 'checks':", 1)
sub("        for n in ('ledger.py', 'smi.py', 'checks.py', 'cpu.py'):\n", "        for t in q['tasks']:\n            if t['kind'] == 'external':\n                t['exit_code_file'] = at(t['name'] + '.rc')\n        for n in ('ledger.py', 'smi.py', 'checks.py', 'cpu.py'):\n")
sub("        self.p = {}\n        if receipt:", "        self.p = {}\n        self.outside(formal_s06=formal, certificate_s06=certificate)\n        if receipt:")
sub("    def receipt(self):", "    def outside(self, **codes):\n        for n, c in codes.items():\n            if c is not None:\n                (self.d / (n + '.rc')).write_text(c + '\\n')\n\n    def receipt(self):")
i = t.index("every = lambda n: True")
t = t[:i] + '''every = lambda n: True
lanes = ('gpu0', 'gpu1', 'cpu')
six = ['noise_n1_01m', 'noise_n1_zero', 'noise_n1b_01m', 'noise_n2_001m', 'noise_n2_01m', 'noise_n2_zero']
cpu_done = lambda w: {x['job']: x['t'] for x in w.trace('cpu')}

w = World('01_plan', release=every, formal=None, certificate=None, receipt=False, cards={'gpu0': [704281], 'gpu1': [2227552]})
w.start(*lanes)
time.sleep(1.5)
a = ran(w) == [] and not w.trace('k4') and not cpu_done(w)
w.outside(formal_s06='0')
time.sleep(1.5)
b = ran(w) == [] and list(cpu_done(w)) == ['readback_formal_s06']
w.cards(gpu1=[2227552])
time.sleep(1)
c = ran(w) == [] and not w.trace('k4')
w.receipt()
time.sleep(2.5)
first = ran(w)
w.cards()
w.outside(certificate_s06='0')
rc = w.join()
r = ran(w)
check('before the formal ledger has ended nothing runs; then only its read-back', a and b)
check('an empty GPU0 without the completion receipt is left alone', c)
check('after the receipt: K4, then noise on GPU0 while the certificate ledger has GPU1', w.trace('k4') and first and all(x[1] == 'gpu0' for x in first) and w.trace('k4')[0]['t'] < w.trace()[0]['t'], first)
check('after the certificate ledger GPU1 takes noise too; all six end PASS, each once', set(rc.values()) == {0} and sorted(x[0] for x in r) == six and any(x[1] == 'gpu1' for x in r) and set(w.result('cpu')[1].values()) == {'PASS'} and apart(w), r)
t, c = {x['job'].replace('prod_', '').replace('_s06', ''): x['t'] for x in w.trace()}, cpu_done(w)
check('zero gates before the ledgers that need them', min(t['noise_n2_01m'], t['noise_n2_001m']) > c['gate_v'] and min(t['noise_n1_01m'], t['noise_n1b_01m']) > max(c['gate_v'], c['gate_r']) and min(t.values()) > c['readback_formal_s06'])

for tag, behave in (('02_k4_fails', {'k4': {'differ': 1}}), ('03_k4_missing', {'k4': {'missing': 'K4c'}})):
    w = World(tag, behave=behave, release=every, certificate=None)
    w.start(*lanes)
    time.sleep(2)
    before = ran(w)
    w.outside(certificate_s06='0')
    w.join()
    r = ran(w)
    check(tag.replace('_', ' ') + ': GPU0 runs no ledger, the noise runs on GPU1 after the certificate ledger', before == [] and sorted(x[0] for x in r) == six and all(x[1] == 'gpu1' for x in r) and w.result('gpu0') [0] == 'NOTHING_LEFT' and apart(w), r)

for tag, kw, want in (('04_formal_failed', {'formal': '3'}, []), ('05_certificate_failed', {'certificate': '1'}, six)):
    w = World(tag, release=every, **kw)
    w.start(*lanes)
    w.join()
    r = ran(w)
    check(tag.replace('_', ' ') + (': no noise at all' if not want else ': GPU1 stays empty, GPU0 runs the noise'), sorted(x[0] for x in r) == want and all(x[1] == 'gpu0' for x in r) and w.result('gpu1')[0] == 'NOTHING_LEFT', r)

w = World('06_no_release')
w.start(*lanes)
time.sleep(3)
quiet = ran(w) == [] and all(p.poll() is None for p in w.p.values()) and len(w.trace('k4')) == 1
w.release(lambda n: 'zero' in n)
time.sleep(4)
r = ran(w)
check('without a release only K4 and the read-backs run, and the lanes wait', quiet)
check('a release of the two zero ledgers starts these two and nothing else', sorted(x[0] for x in r) == ['noise_n1_zero', 'noise_n2_zero'], r)
w.stop()
check('STOP ends every lane', {w.result(x)[0] for x in lanes} == {'STOP'})

for tag, kw in (('07_release_names_another_job', {'wrong_job': True}), ('08_document_changed', {'wrong_doc': True})):
    w = World(tag)
    w.release(every, **kw)
    w.start(*lanes)
    time.sleep(3)
    check(tag.replace('_', ' ') + ': nothing is started', ran(w) == [] and any('does not name this job' in json.dumps(x) for x in w.log('gpu1')))
    w.stop()

w = World('09_card_busy', release=every, cards={'gpu1': [999], 'gpu0': [704281]})
w.start(*lanes)
time.sleep(2)
busy = ran(w) == [] and w.trace('k4') == []
w.cards(mem1=100, mem0=100)
time.sleep(1.5)
memory = ran(w) == [] and w.trace('k4') == []
w.cards()
w.join()
check('another process on a card: wait; memory above 64 MiB without a process: wait; free: start', busy and memory and sorted(x[0] for x in ran(w)) == six and apart(w))

w = World('10_worker_fails_once', behave={'prod_noise_n2_zero_s06': {'rc': [3, 4, 0]}}, release=every)
w.start(*lanes)
w.join()
d = json.loads((w.d / 'state/noise_n2_zero.done.json').read_text())
check('exit 3 is continued, exit 4 is waited for, then PASS', d['pass'] and d['continued'] == 1 and d['waits'] == 1 and [x[0] for x in ran(w)].count('noise_n2_zero') == 3)
for tag, codes, n in (('11_worker_fails_always', [3], 3), ('12_refused', [2], 1)):
    w = World(tag, behave={'prod_noise_n2_zero_s06': {'rc': codes}}, release=every)
    w.start(*lanes)
    w.join()
    r = ran(w)
    ends = sorted(w.result(x)[0] for x in ('gpu0', 'gpu1'))
    check(tag.replace('_', ' ') + ': tried %d time(s), that lane ends, only the other zero ledger still runs' % n, [x[0] for x in r].count('noise_n2_zero') == n and {x[0] for x in r} == {'noise_n2_zero', 'noise_n1_zero'} and ends == ['LEDGER_FAILED', 'NOTHING_LEFT'], r)

w = World('13_readback_fails', behave={'readback_formal_s06': {'rc': 1}}, release=every)
w.start(*lanes)
w.join()
check('a failed read-back of the formal ledger stops all noise', ran(w) == [] and w.result('gpu1')[0] == 'NOTHING_LEFT')
w = World('14_gate_v_fails', behave={'gate_v': {'rc': 1}}, release=every)
w.start(*lanes)
w.join()
check('gate V fails: only the two zero ledgers ran', sorted(x[0] for x in ran(w)) == ['noise_n1_zero', 'noise_n2_zero'])
w = World('15_gate_r_fails', behave={'gate_r': {'rc': 1}}, release=every)
w.start(*lanes)
w.join()
check('gate R fails: N1 and N1b are not run, N2 is', sorted(x[0] for x in ran(w)) == ['noise_n1_zero', 'noise_n2_001m', 'noise_n2_01m', 'noise_n2_zero'])

w = World('16_restart', behave={'prod_noise_n2_zero_s06': {'s': 2}}, release=every)
w.start('gpu1', 'cpu')
time.sleep(1.8)
second = subprocess.run(PYTHON + [str(HERE / 'chain118.py'), str(w.d / 'QUEUE.json'), w.sha, 'gpu1'], capture_output=True, text=True)
w.p['gpu1'].kill()
w.p['gpu1'].wait()
time.sleep(1.8)
w.start('gpu1')
w.join()
r = ran(w)
check('a second process of one lane is refused', second.returncode != 0 and 'running already' in second.stderr, second.stderr.strip())
check('a lane that died continues its own claimed ledger after a restart', [x for x in r if x[0] == 'noise_n2_zero'] == [('noise_n2_zero', 'gpu1')] * 2 and sorted({x[0] for x in r}) == six)

w = World('17_digests', release=every)
bad = subprocess.run(PYTHON + [str(HERE / 'chain118.py'), str(w.d / 'QUEUE.json'), '0' * 64, 'gpu1'], capture_output=True, text=True)
with open(w.d / 'prod_noise_n2_zero_s06_gpu1.json', 'ab') as f:
    f.write(b'\\n')
bad2 = subprocess.run(PYTHON + [str(HERE / 'chain118.py'), str(w.d / 'QUEUE.json'), w.sha, 'gpu1'], capture_output=True, text=True)
check('a wrong queue digest and a changed job file are refused', 'queue digest' in bad.stderr and 'file digest' in bad2.stderr and ran(w) == [])
w = World('18_receipt_other', release=every, certificate=None, receipt_fields={'exit_code': 1})
w.start('gpu0', 'cpu')
time.sleep(2)
check('a completion receipt with another exit code does not hand the card over', w.trace('k4') == [] and ran(w) == [])
w.stop()
print('CHAIN_REHEARSAL %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))
sys.exit(0 if all(ok) else 1)
'''
(H / 'tools/test_chain118.py').write_bytes(t.encode('utf-8'))
print('WRITTEN')
