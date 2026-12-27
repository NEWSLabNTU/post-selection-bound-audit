# -*- coding: utf-8 -*-
"""CL1202: own draft after the first refusal. Puts {{NOW}} back, replaces the alternation in the regex of claim C04 (the claims block splits on that character), renames the refused receipt. Nothing else changes."""
import re
from pathlib import Path

H = Path(__file__).resolve().parent
f = H / 'GATE_CL1202_DENSE06_118_VS_133_AND_NOISE_BASELINE.md'
t = f.read_bytes().decode('utf-8')
t, a = re.subn(r'^写于 [^，]+，', '写于 {{NOW}}，', t, count=1, flags=re.M)
old = r'regex ^OK   listed (rows|windows) of  | exactly 8'
b = t.count(old)
t = t.replace(old, r'regex ^OK   listed \w+ of  | exactly 8')
assert (a, b) == (1, 1), (a, b)
f.write_bytes(t.encode('utf-8'))
r = H / 'CLAIMS_GATE_CL1202_DENSE06_118_VS_133_AND_NOISE_BASELINE.txt'
r.rename(H / 'CLAIMS_GATE_CL1202_REFUSED_01.txt')
print('now lines', a, 'regex lines', b)
