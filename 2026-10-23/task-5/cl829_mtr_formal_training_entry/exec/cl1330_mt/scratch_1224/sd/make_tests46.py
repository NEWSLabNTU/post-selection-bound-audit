from pathlib import Path
R = Path(__file__).resolve().parents[2] / 'first_read_s_donor/rehearsal'
t = (R / 'with_without45.py').read_text('utf-8')
for a, b in [
    ('with_without44.py (kept): a record written again under a name with a number, F_statistics_3, is the same record.',
     'with_without45.py (kept): a record written again has a name with a number, F_statistics_3, and may stand beside the first one; every one is compared under its own name.'),
    ('Usage: with_without45.py', 'Usage: with_without46.py'),
    ("            for x in Path(f).iterdir():\n                if '.' not in x.name:\n"
     "                    key = (p.name[7:15], re.sub(r'_\\d+$', '', x.name))\n                    need(key not in got, 'a_record_twice')\n                    got[key] = x\n",
     "            got.update({(p.name[7:15], x.name): x for x in Path(f).iterdir() if '.' not in x.name})\n"),
    ("    more, same_head = [], []\n    for s in ('20261006', '20261007', '20261008'):\n        if (s, 'F_statistics') in a and (s, 'F_statistics') in b:\n"
     "            (h, v), (g, w) = (K.record(x[s, 'F_statistics'].read_bytes()) for x in (a, b))\n",
     "    more, same_head, mine = [], [], sorted(k for k in set(a) & set(b) if re.fullmatch(r'F_statistics(_\\d+)?', k[1]))\n    for k in mine:\n        if True:\n"
     "            (h, v), (g, w) = (K.record(x[k].read_bytes()) for x in (a, b))\n"),
    ("same_head.append(a[s, 'F_statistics'].read_bytes() == b[s, 'F_statistics'].read_bytes())", "same_head.append(a[k].read_bytes() == b[k].read_bytes())"),
    ("[k for k in v if k not in w], [k for k in w if k not in v or v[k].tobytes() != w[k].tobytes()]", "[c for c in v if c not in w], [c for c in w if c not in v or v[c].tobytes() != w[c].tobytes()]"),
    ("(sorted(k for k in set(h) | set(g) if h.get(k) != g.get(k))", "(sorted(c for c in set(h) | set(g) if h.get(c) != g.get(c))"),
    ("differ == ['F_statistics'] * bool(more) and", "len({s for s, _ in mine}) == len({s for s, _ in a}) and set(differ) <= {n for _, n in mine} and bool(differ) == bool(more) and"),
]:
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
with open(R / 'with_without46.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
