"""PC-only. Derives walk_a03_03.py, make_rehearsal_04.py and from their previous versions by counted replacements:
the placeholder verdict of the rehearsal builds gives way to the real verdict file of build r2.
Usage: python -I -B derive_r2_tools_01.py <a03 folder>"""
import hashlib, sys
from pathlib import Path

K = Path(sys.argv[1])


def edit(t, old, new, count=1):
    assert t.count(old) == count, (old, t.count(old))
    return t.replace(old, new)


w = (K / 'walk_a03_02.py').read_text('utf-8')
w = edit(w, "verdict = K / 'PLACEHOLDER_verdict.txt'\nif not verdict.exists():\n    verdict.write_bytes(b'PLACEHOLDER verdict for the PC walk of a rehearsal build. Not a review.\\n')\n",
         "verdict = K / sys.argv[4]\nrow(build['bundle'] in verdict.read_text('utf-8') and bind['numeric'] in verdict.read_text('utf-8'), 'the verdict file names this bundle and numeric tree', verdict.name)\n")
w = edit(w, "verdict='PLACEHOLDER_verdict.txt'", 'verdict=verdict.name')
w = edit(w, '<output text file (new)>', '<output text file (new)> <verdict file name in the build folder>')
m = (K / 'make_rehearsal_03.py').read_text('utf-8')
m = edit(m, "verdict = K / 'PLACEHOLDER_verdict.txt'", 'verdict = K / sys.argv[6]')
m = edit(m, '<output .sh (new)>', '<output .sh (new)> <verdict file name>')
for n, t in (('walk_a03_03.py', w), ('make_rehearsal_04.py', m)):
    compile(t, n, 'exec')
    with (K / n).open('x', encoding='utf-8', newline='\n') as f:
        f.write(t)
    print(n, hashlib.sha256(t.encode('utf-8')).hexdigest())
