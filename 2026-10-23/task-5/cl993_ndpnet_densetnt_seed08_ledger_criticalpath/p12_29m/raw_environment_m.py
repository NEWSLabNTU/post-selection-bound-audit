"""Print just the raw PC interpreter ABI, saved diagnostics and related source lines."""
from pathlib import Path
import sys
root = Path(__file__).resolve().parent
print(sys.version)
print(zip.__doc__)
for line in (root/'records/check_m.post').read_text('utf-8').splitlines():
    if line.startswith('post '):
        break
    print(line)
for src in (root/'dense_m.py',root/'verify_m.py',root/'../cl1330_dense/join30/tree/bridge/reader.py'):
    for i,line in enumerate(src.read_text('utf-8').splitlines(),1):
        if 'strict=True' in line:
            print(src.name,i,line)
