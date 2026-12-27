from pathlib import Path
V = Path(__file__).resolve().parents[2] / 'first_read_s_donor/site241'
p = V / 'x02_start_b14.sh'
t = p.read_text('utf-8')
a = "let_again_01 let_once_01\n"
assert t.count(a) == 1
t = t.replace(a, a + "one with_without_dress rehearsal/with_without44.py $O/dress $OLD/dress read_converted read_tables\n")
p.write_text(t, 'utf-8', newline='\n')
(V / 'x03_b14.sh').write_text((V / 'x01_place_b14.sh').read_text('utf-8') + t, 'utf-8', newline='\n')
