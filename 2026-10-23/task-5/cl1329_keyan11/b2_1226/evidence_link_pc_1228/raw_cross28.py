from pathlib import Path
import re
d=Path(__file__).resolve().parent
for n,l in enumerate((d/'cross_admin28.py').read_text('utf-8-sig').splitlines(),1):
    if re.search(r'\bj\b',l): print(n,l)
print(*(d/'records/cross_admin28.txt').read_text('utf-8-sig').splitlines()[-8:],sep='\n')
