import re
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'report/build_supp01.py'
s = p.read_text(encoding='utf-8')
a = "def c_out(cid, p, regex, n):\n"
s = s.replace(a, '''def c_seed(cid, seed, want):
    """A line of the final record inside the part of one seed."""
    x = lines(rec)
    i = x.index('== ' + seed)
    j = min([k for k in range(i + 1, len(x)) if x[k].startswith('== s0')] or [len(x)])
    hit = [k + 1 for k in range(i, j) if want in x[k]]
    if len(hit) != 1:
        raise SystemExit('%s: %d lines of %s hold %r' % (cid, len(hit), seed, want))
    put(cid, 'line', win(rec), str(hit[0]), 'contains "%s"' % esc(want))


''' + a, 1)
for x, y in (("('C13', a), ('C14', b)", "('C13', 's07'), ('C14', 's06')"), ("('C15', a), ('C16', b)", "('C15', 's07'), ('C16', 's06')"), ("('C19', a), ('C28', b)", "('C19', 's07'), ('C28', 's06')"),
             ("('C29', a), ('C35', b)", "('C29', 's07'), ('C35', 's06')"), ("('C36', a), ('C37', b)", "('C36', 's07'), ('C37', 's06')")):
    k = "for cid, q in (%s):\n    c_line(cid, rec, " % x
    assert s.count(k) == 1, x
    s = s.replace(k, "for cid, w in (%s):\n    q = z[w]\n    c_seed(cid, w, " % y)
p.write_bytes(s.encode())
