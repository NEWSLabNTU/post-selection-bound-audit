"""hooks41.py: the gain moved in F_statistics lies in a window where that arm acted. In the made-up set of 241 window 5 is one where it did not (seed 07), and there the acceptance refuses a gain
of its own, as it should: beside_gone ended in 241 on 2026-12-25 16:50 with REFUSED F_acted. Usage: make_tests53.py <folder with rehearsal>"""
import sys
from pathlib import Path
p = Path(sys.argv[1]) / 'rehearsal/hooks41.py'
t = p.read_bytes().decode('utf-8')
a = "                        arrays['N3|F0'][5] += 1e-9\n"
b = "                        arrays['N3|F0'][(arrays['N3|F0'] != arrays['baseline']).nonzero()[0][0]] += 1e-9      # where it acted: elsewhere the acceptance refuses a gain of its own\n"
if t.count(a) != 1:
    sys.exit('not once')
p.write_bytes(t.replace(a, b).encode('utf-8'))
print('ok')
