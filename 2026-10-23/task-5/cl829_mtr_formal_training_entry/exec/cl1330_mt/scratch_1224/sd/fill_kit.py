"""Puts one file into a script as base64. Usage: fill_kit.py <script with @KIT@ and @SHA@> <file>"""
import base64, hashlib, re, sys
from pathlib import Path
s, f = Path(sys.argv[1]), Path(sys.argv[2]).read_bytes()
t = s.read_text('utf-8')
assert t.count('@KIT@') == t.count('@SHA@') == 1
t = t.replace('@KIT@', base64.encodebytes(f).decode().strip()).replace('@SHA@', hashlib.sha256(f).hexdigest())
assert not re.search(r'\b(sudo|su|kill|pkill|rm)\b', t)
s.write_text(t, 'utf-8', newline='\n')
print(hashlib.sha256(f).hexdigest())
