"""Correct one heading of the undelivered CL1076 draft: the four windows are real scenes; only the predictor is a stand-in."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'template.md'; s = p.read_bytes().decode()
old, new = '（P、T、U、K、D，118 CPU，四个替身场景窗）', '（P、T、U、K、D；118 CPU，四个真实场景窗）'
assert s.count(old) == 1; p.write_bytes(s.replace(old, new).encode()); print('ok')
