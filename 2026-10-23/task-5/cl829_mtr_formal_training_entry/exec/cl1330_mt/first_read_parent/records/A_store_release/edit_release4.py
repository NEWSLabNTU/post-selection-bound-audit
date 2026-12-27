import ast
from pathlib import Path
p = Path(__file__).with_name('release41.txt')
t = p.read_text('utf-8')
a = """  - a made-up release keeps its data, ledgers, tables, labels and folders below rehearsal.root, links resolved, and says made-up
"""
b = """  - a made-up release keeps its data, ledgers, tables and folders below rehearsal.root, links resolved, and the names of its label
    files too, by the names alone; its tables and labels say made-up
"""
assert t.count(a) == 1
p.write_text(t.replace(a, b), 'utf-8', newline='\n')
