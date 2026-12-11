"""Wrap a derived CPU script for 142 so it runs under nice 15 / ionice best-effort 7 after a /tmp3 free-space check.

Usage: wrap_nice.py <script> <output>. The wrapped bytes are embedded unchanged in a quoted here-document.
"""
from pathlib import Path
from hashlib import sha256
import sys

src, out = Path(sys.argv[1]), Path(sys.argv[2])
body = src.read_bytes().decode('utf-8')
END = 'CL807_SUPP01_NICE_EOF'
if END in body or not body.endswith('\n'):
    raise ValueError('delimiter present or no final newline')
text = ('#!/usr/bin/env bash\nset -eu\n'
        '# wraps %s sha256 %s\n' % (src.name, sha256(src.read_bytes()).hexdigest()) +
        'avail=$(df -B1 --output=avail /tmp3 | tail -1)\n'
        'echo "TMP3_AVAIL_BYTES $avail"\n'
        'if [ "$avail" -lt 1000000000000 ]; then echo "STOP /tmp3 below 1 TB"; exit 3; fi\n'
        "exec nice -n 15 ionice -c 2 -n 7 bash -s <<'" + END + "'\n" + body + END + '\n')
with out.open('x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('WRAPPED', src, '->', out, sha256(out.read_bytes()).hexdigest())
