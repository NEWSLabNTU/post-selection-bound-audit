"""Draft edits to rehearse_recover118.py before its first run. Usage: <python> -B fix_draft_01.py"""
from pathlib import Path
p = Path(__file__).resolve().parent / 'rehearse_recover118.py'
t = p.read_text(encoding='utf-8')
for a, b in (
    ("        pathlib._normal_accessor.mkdir = staticmethod(mkdir_); pathlib._normal_accessor.link = staticmethod(link_)\n",
     "        pathlib._normal_accessor.mkdir = mkdir_  # Path.mkdir on Python 3.10\n"),
    ("    w = os.urandom(T['real_weight_bytes'])\n", "    w = os.urandom(T['real_weight_bytes'] if tag in ('P2', 'P4') else 65536)\n"),
    ("def recover_case(tag, ospec, rspec, want, must, left=None,", "def recover_case(tag, ospec, rspec, want, must, left='absent',"),
    ("    if left is not None:\n        left_now = None if", "    if True:\n        left_now = 'absent' if"),
    ("left=['handoff.json', R, W] if False else sorted(['handoff.json', R, W])", "left=sorted(['handoff.json', R, W])")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, encoding='utf-8', newline='\n')
print('5 draft edits')
