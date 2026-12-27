from pathlib import Path
Q = Path(__file__).resolve().parents[2]
p = Q / 'rehearsal/makeup41.py'
t = p.read_text('utf-8')
a = "from fit29 import native                                 # Q/code first: made30.py puts other folders with the same names in front\n"
b = """# fit29 is a package without __init__, looked up again at every import: load it whole from Q/code before made30.py puts other folders in front.
from fit29 import cl247_core, independent, main, native
"""
assert t.count(a) == 1
p.write_text(t.replace(a, b), 'utf-8', newline='\n')
print('done')
