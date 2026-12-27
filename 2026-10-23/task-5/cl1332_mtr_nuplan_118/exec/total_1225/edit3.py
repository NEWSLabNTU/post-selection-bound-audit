from pathlib import Path
p = Path('make_fill.py'); s = p.read_text(encoding='utf-8')
for a, b in ((r"alone_vs_(first_in_natural|last_in)_batch", r"alone_vs_[fl][a-z_]*_batch"), (r"COST (apply|join) (good|join_r2_good) rc 0 seconds ', 2)", r"COST [a-z]+ [a-z0-9_]*good rc 0 seconds ', 3)")):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
p.write_bytes(s.encode('utf-8'))
