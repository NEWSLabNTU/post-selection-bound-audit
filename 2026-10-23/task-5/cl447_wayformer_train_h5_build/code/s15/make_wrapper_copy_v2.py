#!/usr/bin/env python3
"""CL447 supplement 15 step 1: a copy of ssh_log.py whose ALLOWED_RM has exactly the dispatch's two literal paths added.

v2, supersedes make_wrapper_copy_v1.py, which never ran (SyntaxError: the shell heredoc that saved it turned a doubled
backslash into one, in the file name of the diff label).  Why changed: that one expression, now os.path.basename.
What is compared: the same four checks as v1, unchanged.  v1 and its output are kept.

The two paths are read from the dispatch.  The copy sits beside the original, so HERE (and the one shared log) is the same.
CHECKS (exit 1): exactly one line differs; undoing it gives the original's bytes; the evaluated tuple is the old one plus
the two paths; the original file is unchanged.   The original is never written.
argv: <dispatch> <original ssh_log.py> <copy out> <diff out>
"""
import ast
import difflib
import hashlib
import os
import re
import sys

sys.dont_write_bytecode = True
dispatch, src, dst, diff_out = sys.argv[1:5]
sha = lambda b: hashlib.sha256(b).hexdigest()
d = open(dispatch, encoding='utf-8').read()
line = [l for l in d.splitlines() if 'ALLOWED_RM' in l][0]
paths = re.findall(r'`(/mnt/evo/thsxw/[^`]+)`', line)
if len(paths) != 2:
    sys.exit('the dispatch does not name exactly two paths')
orig = open(src, 'rb').read()
lines = orig.split(b'\n')
hit = [i for i, l in enumerate(lines) if l.startswith(b'ALLOWED_RM = (')]
if len(hit) != 1:
    sys.exit('ALLOWED_RM line not unique')
old = lines[hit[0]]
eol = b'\r' if old.endswith(b'\r') else b''
body = old[:len(old) - len(eol)]
assert body.endswith(b')')
new = body[:-1] + b''.join(b", '%s'" % p.encode() for p in paths) + b')' + eol
out = b'\n'.join(lines[:hit[0]] + [new] + lines[hit[0] + 1:])
with open(dst, 'xb') as f:
    f.write(out)

got = open(dst, 'rb').read()
value = lambda b: ast.literal_eval(b.decode().strip().split(' = ', 1)[1])
glines = got.split(b'\n')
checks = {'one line differs': len(glines) == len(lines) and [i for i in range(len(lines)) if lines[i] != glines[i]] == hit,
          'undo gives the original': got.replace(new, old) == orig,
          'tuple = old + two paths': value(new) == value(old) + tuple(paths),
          'original unchanged': open(src, 'rb').read() == orig}
diff = ''.join(difflib.unified_diff(orig.decode().replace('\r\n', '\n').splitlines(True),
                                    got.decode().replace('\r\n', '\n').splitlines(True),
                                    'ssh_log.py', os.path.basename(dst), n=1))
with open(diff_out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(diff)
print('original', sha(orig))
print('copy    ', sha(got))
for k, v in checks.items():
    print('%-28s %s' % (k, 'OK' if v else 'STOP'))
sys.exit(0 if all(checks.values()) else 1)
