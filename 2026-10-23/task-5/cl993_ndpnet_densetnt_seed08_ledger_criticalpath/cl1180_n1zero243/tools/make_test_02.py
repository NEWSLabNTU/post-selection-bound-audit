"""test_runner_02.py: the two rate cases get longer stand-in windows (0.4 s), so that three measurements fit; nothing else. The measured rate is compared with 1/0.4."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]; t = (H / 'code/test_runner.py').read_text()
for a, b in (("J = case('full')", "J = case('full', dict(window_s=0.4))"), ("(v / 0.15)", "(v / 0.4)"), ("case('more_is_not_faster', dict(speed=", "case('more_is_not_faster', dict(window_s=0.4, speed="), ("set(r) == {'1', '2', '3'} and wanted", "set(r) == {'1', '2', '3'} and bool(wanted)"), ("all(abs(r[k] / ", "set(r) == {'1', '2', '3'} and all(abs(r[k] / ")):
    assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
compile(t, 't', 'exec'); (H / 'code/test_runner_02.py').open('xb').write(t.encode())
