"""b02_start.part with the design in its place. Usage: fill_design.py <design> <new file>"""
import re, sys
from pathlib import Path
t = (Path(__file__).resolve().parent / 'b02_start.part').read_text('utf-8')
assert re.fullmatch(r'before06,(along|across),\.?\d+(\.\d+)?,\d+,\.?\d+(\.\d+)?', sys.argv[1]) and t.count('@DESIGN@') == 1
with open(sys.argv[2], 'x', encoding='utf-8', newline='\n') as f:
    f.write(t.replace('@DESIGN@', sys.argv[1]))
print('design', sys.argv[1])
