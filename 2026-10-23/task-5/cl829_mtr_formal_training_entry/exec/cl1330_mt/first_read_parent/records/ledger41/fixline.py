from pathlib import Path
p = Path(__file__).with_name('fx41.py')
t = p.read_text('utf-8').splitlines(keepends=True)
k = [i for i, x in enumerate(t) if x.startswith('    h[:, 33:35] = ')]
assert len(k) == 1, k
del t[k[0]]
p.write_text(''.join(t), 'utf-8', newline='\n')
print('removed line', k[0] + 1)
