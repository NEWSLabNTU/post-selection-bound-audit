from pathlib import Path
p = Path(__file__).resolve().parents[2] / 'first_read_s_donor/rehearsal/with_without43.py'
t = p.read_text('utf-8')
for a, b in (("""            more.append((""", """            if not g['gate']['pass']:                    # nothing of the policies is stored then, with or without the column
                same_head.append(a[s, 'F_statistics'].read_bytes() == b[s, 'F_statistics'].read_bytes())
                continue
            more.append(("""), ("    more = []\n", "    more, same_head = [], []\n"), ("for m in more)\n", "for m in more) and all(same_head)\n"),
             ("len(more), 'times', more[:1]", "len(more), 'times', more[:1], 'seeds that did not pass', same_head")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
