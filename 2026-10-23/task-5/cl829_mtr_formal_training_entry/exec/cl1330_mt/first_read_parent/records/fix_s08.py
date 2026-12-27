from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'site241/s08_start_a02.sh'
t = p.read_text('utf-8')
for a, b in (("for k in refuse person review; do", "for k in refuse person review lasting expires; do"), ("for k in by_itself no_C spent parents; do run $k; done ) &\n( for k in lasting expires numbers; do", "for k in by_itself no_C spent parents numbers; do")):
    assert t.count(a) == 1
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
print(t[t.index('( nice'):t.index('wait')])
