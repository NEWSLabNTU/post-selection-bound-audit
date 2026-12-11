"""CL436: print-only diagnostic for the S41 failure (item J). Prints every line of dev33 womdr/joint_main.py that starts
an import statement, with its number, and the digest of the file. No judgement is printed.
"""
import hashlib
import pathlib
import re

D = pathlib.Path(__file__).resolve().parents[1] / 'stage/dev33'
p = D / 'womdr/joint_main.py'
print('file womdr/joint_main.py sha256 %s' % hashlib.sha256(p.read_bytes()).hexdigest())
for i, x in enumerate(p.read_text(encoding='utf-8').replace('\r\n', '\n').split('\n'), 1):
    if re.match(r'^\s*(import|from) \S', x):
        print('%4d| %s' % (i, x))
