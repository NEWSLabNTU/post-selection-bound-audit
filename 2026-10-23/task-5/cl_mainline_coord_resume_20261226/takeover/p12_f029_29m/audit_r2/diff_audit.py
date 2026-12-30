from pathlib import Path
from difflib import unified_diff
d=Path(__file__).resolve().parent
a=d.parent/'audit_stage.py'
b=d/'audit_stage_r2.py'
print(''.join(unified_diff(a.read_text(encoding='utf-8').splitlines(True),b.read_text(encoding='utf-8').splitlines(True),a.name,b.name)))
