from pathlib import Path
from difflib import unified_diff
print('old vs corrected')
folder=Path(__file__).parent
a,b=[(folder/f).read_text(encoding="utf8").splitlines() for f in ['verify.py','verify_r2.py']]
print('\n'.join(unified_diff(a,b,'verify.py','verify_r2.py',lineterm='')))
