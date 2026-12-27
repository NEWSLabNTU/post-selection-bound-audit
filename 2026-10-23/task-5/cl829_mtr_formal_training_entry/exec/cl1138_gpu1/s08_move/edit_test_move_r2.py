"""test_move_pc_r2.py: the case "slow241" of the first version had so much work left that one row does fit by hand (900 + 622731/58.8 = 11491 s against 15500 s and more). Now: the same speed with
the 80 rows gone (W = 12294492: one row gives 900 + 622731/58.8 = 11491 s against (12294492 - 622731)/1250 = 9337 s, so 0), and the first state kept as a case of its own with count 1."""
from pathlib import Path
H = Path(__file__).resolve().parent
t = (H / "test_move_pc.py").read_bytes().decode()
for old, new in (('("slow241", {"rate241": 60.0})', '("slow241", {"rate241": 60.0, "share_left": 0})'),
                 ('w, z, f, conf = world("all")\n', 'w, z, f, conf = world("slow241_much_left", rate241=60.0)\nrc, said = call(w, conf, "rec")\ncase("241 is slow but very much work is left: one row, by hand 11491 s against 15500 s and more, two rows would be too many", rc == 0 and "MOVE_COUNT 1 |" in said and json.loads(f.read_text())["rows"] == Z08[-1:], said)\nw, z, f, conf = world("all")\n')):
    assert t.count(old) == 1, old
    t = t.replace(old, new)
(H / "test_move_pc_r2.py").write_bytes(t.encode())
