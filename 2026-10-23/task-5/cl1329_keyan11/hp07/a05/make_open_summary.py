# -*- coding: utf-8 -*-
"""PC, research 11. Wraps open_summary_body.py, unchanged, into the shell script that is sent to 241 once.
usage: python -I -B make_open_summary.py <folder>"""
import hashlib, sys
from pathlib import Path

H = Path(sys.argv[1])
body = (H / 'open_summary_body.py').read_bytes().replace(b'\r\n', b'\n')
pin = hashlib.sha256(body).hexdigest()
assert pin == 'adb792ab56f7c7dd6fb8596539fc3bd10d7d3d700080d8c337935bbfad5018ab'  # the tested bytes
assert b'K11EOF' not in body and body.endswith(b'\n')
head = ("set -u\n# 241, research 11: the one read-only opening of the joint summary of HP07-a05 (owner rulings b02a88d6 and 02, 2026-12-20).\n"
        "# Sent once. Only closed.json is opened; the marker folder is mine. Whatever happens, it is not sent again.\ndate -Is\n"
        "/usr/bin/python3 -IBS - /home/thsxw/cl131/cl1005_multiobj/heldout/pair1303_a05/HP07-a05/closed.json /home/thsxw/KEYAN11_HP07_A05_SUMMARY ALL <<'K11EOF'\n").encode()
raw = head + body + b'K11EOF\necho "RC $?"\ndate -Is\n'
out = H / 'open_summary_241.sh'
with out.open('xb') as f:
    f.write(raw)
back = out.read_bytes().split(b"<<'K11EOF'\n", 1)[1].split(b'K11EOF\n', 1)[0]
print('embedded bytes equal', hashlib.sha256(back).hexdigest() == pin, 'script', hashlib.sha256(raw).hexdigest())
