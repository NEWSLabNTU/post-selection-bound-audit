"""Research 11, CL1329. Harness debugging only: copy a code tree and replace the three
registered size literals in the five k6r3 files, so the driver can be exercised on a small
synthetic world. A probe tree is never timed for the report and never used with real input.
Usage: python3 -I -B mkprobe.py <source tree> <probe tree> <windows> <rows> <eligible>
"""
import re, shutil, sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
sizes = {'5858': sys.argv[3], '3299254': sys.argv[4], '3247': sys.argv[5]}
shutil.copytree(src, dst)
for name in ('targets19.py', 'bank19.py', 'refit19.py', 'fixed19.py', 'series19.py'):
    path = dst / 'k6r3' / name
    text = path.read_text()
    count = 0
    for old, new in sizes.items():
        text, n = re.subn(r'(?<![0-9a-zA-Z_.])' + old + r'(?![0-9a-zA-Z_.])', new, text)
        count += n
    path.write_text(text)
    print(name, 'replacements', count)
