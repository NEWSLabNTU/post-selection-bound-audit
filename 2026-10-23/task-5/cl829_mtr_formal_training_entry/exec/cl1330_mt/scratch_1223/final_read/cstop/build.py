"""The made-up sets of varied41.py, 25 windows, in this folder. Usage: build.py <copy of first_read_parent> <data folder> <gates> [...]"""
import sys
from pathlib import Path

Q = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import varied41

for g in sys.argv[3:]:
    folder = Path(sys.argv[2]).resolve() / ('varied_' + g)
    if not (folder / 'parts.json').exists():
        print(g, varied41.build(folder, g)['counts'])
