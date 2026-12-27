"""test_drive_pc.py: the borrowed fixtures of test_move_pc_r2.py are cut by line starts (imports and constants up to def case, then the worlds up to the first case that uses them)."""
from pathlib import Path
p = Path(__file__).resolve().parent / "test_drive_pc.py"
t = p.read_bytes().decode()
a, b = t.index("exec(compile("), t.index("world, claims = ns")
new = 'cut = [src.index("\\ndef case("), src.index("\\n# ---- worlds"), src.index("\\nfor name, change in ")]\nexec(compile(src[:cut[0]] + src[cut[1]:cut[2]], "fixtures", "exec"), ns)\n'
p.write_bytes((t[:a] + new + t[b:]).encode())
