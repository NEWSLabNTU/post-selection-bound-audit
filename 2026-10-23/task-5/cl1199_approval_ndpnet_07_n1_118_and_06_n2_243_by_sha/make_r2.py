"""CL1199: makes check_cl1199_r2.py from check_cl1199.py. Why: two rows of the first run failed and both were mistakes of my script, not of the packages (CHECK_CL1199_01_FAIL.txt).
1. I looked for the formal S0 file of seed 07 in the SUMS of the 243 job; that list never held the S0 files. The same question (are the bytes on 118 those from 243) is answered by the record of the transfer; the row now reads that record.
2. I asked for a gap of 1e-3 between the two highest scores without any basis. The proposal CL1197 (line 33) calls a row a near tie up to 1e-4; the row now uses that line. The gaps are printed as before.
One row is added: what the switch on 243 reads when N1 has no end line."""
from pathlib import Path
D = Path(__file__).resolve().parent; s = (D / 'check_cl1199.py').read_text(encoding='utf-8')
def sub(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
sub("243 SUMS is the approved one; entry, lists and formal S0 file of 07 are the same on both hosts'", "243 SUMS is the approved one; entry and lists are the same on both hosts; the formal S0 file of 07 on 118 was sent and read back with the digest 118 asks for'")
sub("[v == S['s0/formal_s0_20261007.npz'] for k, v in s3.items() if k.endswith('formal_s0_20261007.npz')])", "len(re.findall(r'(?m)^formal_s0_20261007\\.(?:npz|json) \\d+ (?:%s|%s) rc 0 SAME ' % (S['s0/formal_s0_20261007.npz'], S['s0/formal_s0_20261007.json']), txt(REC / 'cl1187_ndp07_put_s0'))))")
sub("True, True, [True]))", "True, True, 2))")
sub("row('start windows with a gap under 1e-3', [w for w, x in g.items() if x < 1e-3], [])", "row('start windows that are near ties by the line 1e-4 of CL1197', [w for w, x in g.items() if x <= 1e-4], [])")
sub("print('N1_RC_WITHOUT_AN_END_LINE the real log has no end line of N1; the switch would read', repr(m), 'from', last[:120])", "row('243 KNOWN GAP: the real log has no end line of N1 yet and the switch would read 0', (m, ' CONDITIONS_MET ' in last), ('0', True))")
with (D / 'check_cl1199_r2.py').open('x', encoding='utf-8') as f: f.write(s)
