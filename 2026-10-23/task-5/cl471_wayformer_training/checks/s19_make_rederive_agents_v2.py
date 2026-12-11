"""Build checks/s19_rederive_agents_v2.py from v1 (reason: checks/s19_rederive_agents_v2.reason.txt).  One item's locator changes."""
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
t = (H / 'checks/s19_rederive_agents_v1.py').read_text(encoding='utf-8')
old = ("item('H step table: the tempfile fallback as a known defect with the alarms that see it (CL570 3)', 'tmp3_low' in step and 'home_zero' in step\n"
       "     and 'START_R3-5' in step)\n")
new = ("k1 = [x for x in step.splitlines() if x.startswith('| K1 |') and 'formal_tmp' in x]  # v2: the row, not the review id\n"
       "item('H step table: the tempfile fallback as a known defect with the alarms that see it (CL570 3)', len(k1) == 1 and 'tmp3_low' in k1[0]\n"
       "     and 'home_zero' in k1[0], [x[:80] for x in k1])\n")
assert t.count(old) == 1
t = t.replace(old, new)
head = '"""CL565 section 4: re-derive,'
assert t.count(head) == 1
t = t.replace(head, '"""v2 (reason: checks/s19_rederive_agents_v2.reason.txt).  CL565 section 4: re-derive,')
compile(t, 'checks/s19_rederive_agents_v2.py', 'exec')
with open(H / 'checks/s19_rederive_agents_v2.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('GENERATED %s checks/s19_rederive_agents_v2.py' % hashlib.sha256(t.encode('utf-8')).hexdigest())
