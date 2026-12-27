"""PC-only. Writes the closing-check script for a05 and one test script (a04's real failed state, a05's present
running state, synthetic states). Usage: python -I -B make_close05.py <accept folder>"""
import sys
from pathlib import Path
A = Path(sys.argv[1])
body, synth = (A / 'close05_body.py').read_text('utf-8'), (A / 'close05_synth.py').read_text('utf-8')
assert 'K11EOF' not in body + synth
H = '/home/thsxw/cl131/cl1005_multiobj/heldout'
a05 = '/home/thsxw/KEYAN11_HP07_A05_ORDER29 %s HP07-a05 pair1303_a05' % H
a04 = '/home/thsxw/KEYAN10_HP07_A04_ORDER29 %s HP07-a04 pair1303_a04' % H
run = "/usr/bin/python3 -IBS - %s <<'K11EOF'\n%s\nK11EOF\n"
head = 'set -u\n# Read-only closing check (research 11). Administrative records only.\ndate -Is\n'
(A / 'close05_01.sh').open('x', encoding='utf-8', newline='\n').write(head + run % (a05, body))
t = head + 'echo "== a04, known failed and locked"\n' + run % (a04, body) + 'echo "== a05, now"\n' + run % (a05, body)
t += ('echo "== synthetic states in a new folder of my own"\numask 077\nD=/home/thsxw/k11_k6_a03/close_test_01\nmkdir "$D"\n'
      "cat > \"$D/body.py\" <<'K11EOF'\n%s\nK11EOF\ncat > \"$D/synth.py\" <<'K11EOF'\n%s\nK11EOF\n"
      '/usr/bin/python3 -IBS "$D/synth.py" "$D/cases" "$D/body.py"\n') % (body, synth)
(A / 'close05_test_01.sh').open('x', encoding='utf-8', newline='\n').write(t)
