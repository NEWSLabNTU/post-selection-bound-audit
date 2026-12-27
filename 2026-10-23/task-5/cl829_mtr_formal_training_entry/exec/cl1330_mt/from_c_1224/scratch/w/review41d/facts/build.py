import sys
from pathlib import Path
Q, base = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import run41 as R
p = R.data(base, 'ppp')
print(p['counts'])
