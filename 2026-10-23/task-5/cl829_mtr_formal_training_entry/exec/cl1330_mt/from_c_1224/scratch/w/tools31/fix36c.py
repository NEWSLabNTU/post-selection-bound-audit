from pathlib import Path
p = Path('make36b.py')
t = p.read_text('utf-8')
def sub(old, new, n=1):
    global t
    assert t.count(old) == n, (t.count(old), old[:80])
    t = t.replace(old, new)
sub('''another folder, name both, with a comma between. Exit 0 complete;''', '''another folder, name both, with a comma between. The folder that holds fit29 must be on PYTHONPATH. Exit 0 complete;''')
sub('''Exit 0 accepted, 1 refused, each reason named."""''', '''The folder that holds fit29 must be on PYTHONPATH. Exit 0 accepted, 1 refused, each reason named."""''')
p.write_text(t, 'utf-8', newline='\n')
