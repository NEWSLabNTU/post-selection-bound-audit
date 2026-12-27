"""Edit of my own draft test_checkers.py before its first run: the odd expression for the score bit."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'test_checkers.py'; s = p.read_bytes().decode(); a = "flip(s[:48] + bytes(60))[:48] if False else bytes([s[0] ^ 1]) + s[1:]"
assert s.count(a) == 1; p.write_bytes(s.replace(a, "bytes([s[0] ^ 1]) + s[1:]").encode()); print('ok')
