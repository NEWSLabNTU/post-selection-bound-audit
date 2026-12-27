"""The case n1_fails: the N1 job runs to its end before the switch starts, so that its code is 41 every time."""
from pathlib import Path
p = Path(__file__).with_name('test_switch.py'); a = p.read_bytes().decode(); x = "dict(fail=f'N1_{B}_s00')); n1(J, S); p = switch(J)"; assert a.count(x) == 1; p.write_bytes(a.replace(x, "dict(fail=f'N1_{B}_s00')); n1(J, S); until(lambda: not alive(S)); p = switch(J)").encode())
