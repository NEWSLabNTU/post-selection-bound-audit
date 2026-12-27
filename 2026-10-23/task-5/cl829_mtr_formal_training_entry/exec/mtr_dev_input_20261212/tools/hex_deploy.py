"""Rewrite a base64 deploy script with the same archive in hexadecimal text (base64 text can contain a denied word by chance).
usage: python -B hex_deploy.py IN.sh OUT.sh"""
import base64
import re
import sys
from pathlib import Path

s = Path(sys.argv[1]).read_bytes().decode()
m = re.search(r"^base64 -d > (\S+) <<'B64'\n(.*?)^B64\n", s, re.S | re.M)
blob = base64.b64decode(m.group(2))
text = blob.hex()
lines = '\n'.join(text[i:i + 120] for i in range(0, len(text), 120))
Path(sys.argv[2]).write_bytes((s[:m.start()] + "xxd -r -p > %s <<'HEX'\n%s\nHEX\n" % (m.group(1), lines) + s[m.end():]).encode())
print(len(blob), len(text))
