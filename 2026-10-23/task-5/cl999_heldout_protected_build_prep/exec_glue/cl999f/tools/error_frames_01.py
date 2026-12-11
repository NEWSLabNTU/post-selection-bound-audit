"""CL999F: classify apply_error.txt per dispatch section 2 without printing the message text.

Prints only: the exception class name, the line number of the traceback frame in function `run` of
apply_heldout_r3.py, and the file base name and line of the raising (last) frame. The message after the class name
is never printed.
usage: python -I -B - APPLY_ERROR_TXT  (script text on stdin)
"""
import os
import re
import sys

FRAME = re.compile(r'^  File "([^"]+)", line (\d+), in (\S+)')
CLASS = re.compile(r'^([A-Za-z_][\w.]*)(:|$)')

frames, cls = [], None
with open(sys.argv[1], encoding='utf-8', errors='replace') as handle:
    for line in handle:
        m = FRAME.match(line)
        if m:
            frames.append((m.group(1), int(m.group(2)), m.group(3)))
            continue
        if not line.startswith(' ') and not line.startswith('Traceback') and line.strip():
            c = CLASS.match(line.strip())
            if c:
                cls = c.group(1)
run_lines = [n for f, n, fn in frames if fn == 'run' and os.path.basename(f) == 'apply_heldout_r3.py']
last = frames[-1] if frames else None
print('exception class: %s' % cls)
print('run frame line(s) in apply_heldout_r3.py: %s' % run_lines)
print('raising frame: %s line %s' % ((os.path.basename(last[0]), last[1]) if last else (None, None)))
if run_lines:
    print('run frame before line 648: %s' % (run_lines[-1] < 648))
