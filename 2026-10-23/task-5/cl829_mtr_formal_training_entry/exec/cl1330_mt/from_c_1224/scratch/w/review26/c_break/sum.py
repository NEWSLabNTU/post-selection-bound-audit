import re, sys
from pathlib import Path
for p in sorted(Path('.').glob('sw_*.txt'), key=lambda p: (int(re.findall(r'\d+', p.name)[0]), p.name)):
    t = p.read_text('utf-8')
    l = t.splitlines()
    ex = [x.split('entry ')[1].split(' ')[0] for x in l if x.startswith('exit of')]
    st = [x for x in l if x.startswith('line last')]
    ha = [x for x in l if ' HANDED ' in x]
    print(p.stem, 'exits', ex[1:], '\n   ', st[-1][10:260] if st else '', '\n   ', ha[-1][:330] if ha else 'no HANDED', '| receipts', set(x.strip() for x in l if 'receipts = files' in x), '|', [x for x in l if x.startswith(('label files', 'records seen'))])
