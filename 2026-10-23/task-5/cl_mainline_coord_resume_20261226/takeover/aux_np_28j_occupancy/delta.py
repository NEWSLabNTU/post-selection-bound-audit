from pathlib import Path
from difflib import unified_diff
root = Path(__file__).parent
old = root.parent/'aux_np_28j'/'bridge.py'
new = root/'bridge_occupancy.py'
print(''.join(unified_diff(old.read_text(encoding='utf8').splitlines(True),
                           new.read_text(encoding='utf8').splitlines(True),
                           fromfile='aux_np_28j/bridge.py',tofile='bridge_occupancy.py')),end='')
