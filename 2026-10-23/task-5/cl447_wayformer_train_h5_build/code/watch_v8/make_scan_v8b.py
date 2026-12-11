#!/usr/bin/env python3
"""CL447: destructive-command scan v8 from v7 (kept), written before it runs.

v8b, supersedes make_scan_v8.py (kept; it failed at its own compile step and wrote nothing: the shell heredoc had
collapsed its doubled backslashes, so this file was written with the Write tool; note 02 B).
Why scan v8: code/watch_v8 and the 0016 delivery's SHA list are added.  Also the in-place write that v7's patterns could
not see (an update-mode open, a file object's truncate), which is how test_release_v2.py overwrote stand-ins.
Nothing is removed.
argv: <v7> <v8 out>
"""
import sys

sys.dont_write_bytecode = True
src, dst = sys.argv[1:3]
s = open(src, encoding='utf-8').read()


def put(old, new):
    global s
    if s.count(old) != 1:
        sys.exit('not exactly once: ' + old[:70])
    s = s.replace(old, new)


put("    ('COPY', re.compile(",
    r"""    ('OVERWRITE_FORM', re.compile(r'open\([^)\n]*,\s*[\'"]r[bt]?\+|\.truncat[e]\(')),""" + "\n"
    "    ('COPY', re.compile(")
put("'code/watch_0016'):", "'code/watch_0016', 'code/watch_v8'):")
put("'SHA256SUMS_WATCH_V7_20261122.txt'):  #", "'SHA256SUMS_WATCH_V7_20261122.txt', 'SHA256SUMS_0016_PASS_20261122_2353.txt'):  #")
compile(s, dst, 'exec')
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('WRITTEN', dst)
