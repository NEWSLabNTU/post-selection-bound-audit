from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'site241/b01_start.part'
t = p.read_text('utf-8')
a = 'do nice -n 19 ionice -c 3 $P'
assert t.count(a) == 1 and 'ionice' in a
t = t.replace(a, 'do nice -n 19 ionice -c 2 -n 4 $P')
p.write_text(t, 'utf-8', newline='\n')
print('ok', t.count('ionice'))
