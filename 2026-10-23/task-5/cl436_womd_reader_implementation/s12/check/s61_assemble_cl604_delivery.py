"""CL436: assemble the CL604 delivery from s12/src/DELIVERY_CL604_BODY.md. Markers: @@CLOCK@@; @@SHA:path@@ (the file's
SHA-256); @@FILE:path@@ (the file's text); @@OUT:path@@ (the lines between '===== output' and '===== end' of a run_check
record); @@TAIL:path@@ (the last line starting with '## ' in such a record). Paths are relative to the implementation
root; '../' reaches the task root. Every marker must resolve; nothing may be left. Writes only the delivery, exclusively.
"""
import datetime
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
OUT = R / 'DELIVERY_CL436_CL604_PART3_PACKAGE.md'
assert not OUT.exists(), 'exists'
body = (S / 'src/DELIVERY_CL604_BODY.md').read_text(encoding='utf-8')


def text(p):
    return (R / p).read_text(encoding='utf-8').replace('\r', '')


def block(p):
    t = text(p)
    return t[t.index('===== output\n') + 13:t.index('\n===== end')]


def fill(m):
    kind, p = m.group(1), m.group(2)
    if kind == 'SHA':
        return hashlib.sha256((R / p).read_bytes()).hexdigest()
    if kind == 'FILE':
        return text(p).rstrip('\n')
    if kind == 'OUT':
        return block(p)
    return [x for x in block(p).split('\n') if x.startswith('## ')][-1]


body = body.replace('@@CLOCK@@', datetime.datetime.now().strftime('%Y-%m-%d %H:%M'))
body = re.sub(r'@@(SHA|FILE|OUT|TAIL):([^@]+)@@', fill, body)
left = re.findall(r'@@[^@\n]*@@', body)
if left:
    print('STOP: markers left', left)
    sys.exit(1)
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(OUT.name, hashlib.sha256(OUT.read_bytes()).hexdigest())
print('body', hashlib.sha256((S / 'src/DELIVERY_CL604_BODY.md').read_bytes()).hexdigest())
