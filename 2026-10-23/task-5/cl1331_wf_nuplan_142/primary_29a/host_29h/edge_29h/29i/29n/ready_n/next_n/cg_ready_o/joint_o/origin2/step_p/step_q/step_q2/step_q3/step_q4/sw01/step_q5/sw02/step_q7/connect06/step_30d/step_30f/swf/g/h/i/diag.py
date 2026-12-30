import sys
from pathlib import Path
print(sys.version)
print(zip.__doc__)
for i,line in enumerate(Path(__file__).with_name('check.py').read_text('utf-8').splitlines(),1):
    if 'strict=True' in line or 'inputs=' in line:
        print(i,line)
