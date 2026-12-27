"""Edits from chain_r2 to chain_r3 (noise release 83d99431, section 2: both zero gates V and R must have passed before any ledger with an amplitude).
The lane program, the noise programs, the job files and place_release.py stay byte for byte.  Each old text must occur once.  usage: python -B edit_r3.py"""
from pathlib import Path

H = Path(__file__).resolve().parent


def edit(name, pairs):
    p = H / name
    t = p.read_text(encoding='utf-8')
    for a, b in pairs:
        if t.count(a) != 1:
            raise SystemExit('%s: %d times %r' % (name, t.count(a), a[:70]))
        t = t.replace(a, b)
    p.write_bytes(t.encode('utf-8'))


edit('make_queue_s06.py', [
    ("Q = P + '/chain_r2'", "Q = P + '/chain_r3'"),
    ('"""r2 (release 5f4bbc7c):', '"""r3 (noise release 83d99431): every ledger with an amplitude needs both zero gates, N2 too.  r2 (release 5f4bbc7c):'),
    ("('noise_n2_01m', 'N2', 1, False, ['gate_v'])", "('noise_n2_01m', 'N2', 1, False, ['gate_v', 'gate_r'])"),
    ("('noise_n2_001m', 'N2', 0, False, ['gate_v'])", "('noise_n2_001m', 'N2', 0, False, ['gate_v', 'gate_r'])"),
])
edit('tools/test_chain118.py', [
    ('"""r2: the formal', '"""r3: every ledger with an amplitude waits for both zero gates.  r2: the formal'),
    ("check('zero gates before the ledgers that need them', min(t['noise_n2_01m'], t['noise_n2_001m']) > c['gate_v'] and min(t['noise_n1_01m'], t['noise_n1b_01m']) > max(c['gate_v'], c['gate_r'])",
     "check('both zero gates before every ledger with an amplitude', min(t[x] for x in six if 'zero' not in x) > max(c['gate_v'], c['gate_r'])"),
    ("check('gate R fails: N1 and N1b are not run, N2 is', sorted(x[0] for x in ran(w)) == ['noise_n1_zero', 'noise_n2_001m', 'noise_n2_01m', 'noise_n2_zero'])",
     "check('gate R fails: only the two zero ledgers ran', sorted(x[0] for x in ran(w)) == ['noise_n1_zero', 'noise_n2_zero'])\n"
     "w = World('15b_gate_r_late', behave={'prod_noise_n1_zero_s06': {'s': 5}}, release=every)\nw.start(*lanes)\ntime.sleep(3.5)\n"
     "early = 'gate_v' in cpu_done(w) and 'gate_r' not in cpu_done(w) and sorted(x[0] for x in ran(w)) == ['noise_n1_zero', 'noise_n2_zero']\nw.join()\n"
     "check('gate V passed and gate R still open: no ledger with an amplitude; after R all six', early and sorted(x[0] for x in ran(w)) == six)"),
])
edit('make_deploy.py', [
    ("'/chain_r2')", "'/chain_r3')"), ('final: to chain_r2', 'final: to chain_r3'),
    ("""'echo "CHAIN_RC $?"', 'date -Is',""", """'echo "CHAIN_RC $?"', 'echo "== the same cases on the r2 queue: the gate R cases must fail"', 'nice -n 10 python3 -B tools/test_chain118.py %s/chain_r2/QUEUE_S06.json $D/chain_work_r2 | grep -E "^FAIL|CHAIN_REHEARSAL"' % P, 'date -Is',"""),
])
p = H / 'test_place_release.py'
t = p.read_text(encoding='utf-8')
assert t.count('chain_r2') == 3
p.write_bytes(t.replace('chain_r2', 'chain_r3').encode('utf-8'))
print('EDITED')
