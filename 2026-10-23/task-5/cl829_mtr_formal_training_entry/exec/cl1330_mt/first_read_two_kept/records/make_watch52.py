"""test_watch41.py: what the look says of a damaged F_gain and of one that lies in an earlier stage. Usage: make_watch52.py <folder with watch>"""
import sys
from pathlib import Path
p = Path(sys.argv[1]) / 'watch/test_watch41.py'
t = p.read_bytes().decode('utf-8')
c = "['seed 20261006: F_decision is absent', 'seed 20261006: F_pick is NOT TO BE USED']"
if t.count(c) != 1:
    sys.exit('not once')
t = t.replace(c, "['seed 20261006: F_decision is absent, but it was sealed: look for it in the folder of an earlier stage', 'seed 20261006: F_pick is NOT TO BE USED']")      # the run did seal it, only the text of CHECK is made up
a = """      ([4], ['seed 2026100%s: F_gain came out otherwise in the stage given again' % s for s in '67'], 3, True, True))
"""
b = a + """told = lambda text: [w.split('   <-')[0] for w in text.splitlines() if 'TELL THE OWNER, no reason to stop' in w]
x, text = all_of(cut('beside_gone', 'beside_gone_all'), set())
check('06 with a damaged F_gain passes its four points and is told; 07 and 08, let go by a person, do not pass', (told(text), [s for s in ('20261006', '20261007', '20261008') if any(s in w and 'STOP, REPORT' in w for w in text.splitlines())]),
      (['seed 20261006: F_gain is NOT TO BE USED', 'seed 20261006: F_gain was damaged or is gone since it was sealed'], ['20261007', '20261008']))      # the byte changed is the sign and exponent of the last gain
x, text = all_of(cut('beside_again', 'beside_again_all'), set())
check('F_gain that only the first stage has: told, and where to look', told(text),
      ['seed 20261006: F_gain came out otherwise in the stage given again', 'seed 20261007: F_gain is absent, but it was sealed: look for it in the folder of an earlier stage'])
"""
if t.count(a) != 1:
    sys.exit('not once')
p.write_bytes(t.replace(a, b).encode('utf-8'))
print('ok')
