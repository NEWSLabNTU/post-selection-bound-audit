"""PC-only. Writes the test variant of watch241_a03_01.sh: same reader, pointed at the closed a02 folder (its
process is gone and its outer record exists, so the reader must take one sample and end by itself).
Usage: python -I -B make_watch_test_01.py <a03 folder>"""
import sys
from pathlib import Path
K = Path(sys.argv[1])
t = (K / 'watch241_a03_01.sh').read_text('utf-8')
for old, new in (('D=/home/thsxw/k11_k6_a03/watch_01\n', 'D=/home/thsxw/k11_k6_a03/watch_test_01\n'),
                 ('R=/home/thsxw/womd_recv_v1/DenseTNT_CL1329_E9_a03\n', 'R=/home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9_a02\n'),
                 ('head -c 900 "$D/samples.jsonl"\n', 'head -c 900 "$D/samples.jsonl"; echo; cat "$D/peak.json"; echo; /usr/bin/tmux -S "$D/tmux" ls 2>&1 || true\n')):
    assert t.count(old) == 1, old
    t = t.replace(old, new)
with (K / 'watch241_test_01.sh').open('x', encoding='utf-8', newline='\n') as f:
    f.write(t)
