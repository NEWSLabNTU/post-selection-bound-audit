"""make_arm.py: the process number may be two numbers, card 0 and card 1 ('1 2')."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'make_arm.py'; a = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
for x, y in (("assert procs in ('1', '2', '3')", "assert procs in ('1', '2', '3', '1 2')"), ("<processes per card: 1, 2 or 3>", "<processes per card: 1, 2, 3 or '1 2' for card 0 and card 1>")):
    assert a.count(x) == 1, x; a = a.replace(x, y)
p.write_bytes(a.encode('utf-8')); print('done')
