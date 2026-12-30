"""Independent print-only diagnostics of the mistaken extra hand expectation in my own pooling scratch file. No new test."""
from pathlib import Path
from fractions import Fraction
import sys
p=Path(__file__).resolve().parent
print('Python',sys.version)
for line in (p/'pooling.py').read_text().splitlines():
    if 'shifts=' in line or 'if k==0:' in line:print('Original local lines:',line)
for line in (p/'records'/'pooling.txt').read_text(encoding='utf8').splitlines():
    if 'within-group' in line:print('Original results:',line)
parts=[abs(d) for d in [-1,0,1]]
print('Unrestricted true center shift distances in three groups',parts,'mean of all groups',Fraction(sum(parts),len(parts)),'mean restricted to two groups with nonzero shift',Fraction(sum(parts),2))
print('Nothing from the later portion of pooling.py executed. Rotation evidence remains in worlds.py. No rerun of the draft scratch file.')