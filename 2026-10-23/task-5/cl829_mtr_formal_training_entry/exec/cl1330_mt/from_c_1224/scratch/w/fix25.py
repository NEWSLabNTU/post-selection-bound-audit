from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records')
p = R / 'edit25.py'
t = p.read_text('utf-8')
for a, b in (
 ("""    folders, seen = found[0]
    for f, s in found[1:] if not states else ():         # a stage given again that died early: the one before may hold more of the same
        same = all(s[staged.kept(s, a)] == seen[staged.kept(seen, a)] for a in ('F', 'F_product') if staged.kept(s, a) and staged.kept(seen, a))
        if same and len(s) > len(seen):
            folders, seen = f, s

    def fit(path):
""", """
    def fit(path):                                       # (state, its folders, what lies there)
"""),
 ("""            against = [a for a, d in h['receipts'].items() if a in seen and seen[a][1] != d and seen[a][1] in logged.get(a, [])]
            return x if right and not against and all(digest(d) for d in h['receipts'].values()) else None
        except (OSError, Refused, KeyError, TypeError, AttributeError):
            return None
    x, over = None, []
    for p in reversed(states):
        x = fit(p)
        if x:
            break
        over.append(p.name)
""", """            f, s = [y for y in found if str(y[0][0]) == x['folders'][0]][0]
            against = [a for a, d in h['receipts'].items() if a in s and s[a][1] != d and s[a][1] in logged.get(a, [])]
            return (x, f, s) if right and not against and all(digest(d) for d in h['receipts'].values()) else None
        except (OSError, Refused, KeyError, TypeError, AttributeError, IndexError):
            return None
    over = []
    for p in reversed(states):
        if fit(p):
            x, folders, seen = fit(p)
            break
        over.append(p.name)
    else:
        x, (folders, seen) = None, found[0]
        for f, s in found[1:]:                           # a stage given again that died early: the one before may hold more of the same
            if len(s) > len(seen) and all(s[staged.kept(s, a)] == seen[staged.kept(seen, a)] for a in ('F', 'F_product') if staged.kept(s, a) and staged.kept(seen, a)):
                folders, seen = f, s
"""),
):
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
u = (R / 'unit24.py').read_text('utf-8')
for a, b in (("Usage: unit24.py", "edit25 reads the index of the prelabel receipt. Usage: unit25.py"),
             ("    store41.put(r.path('ACCESS', S), wire(dict(made='up')))\n", "    store41.put(r.path('ACCESS', S), wire(dict(made='up')))\n    store41.put(r.path('PRELABEL', S), wire(dict(index='x')))\n")):
    assert u.count(a) == 1, a
    u = u.replace(a, b)
(R / 'unit25.py').write_text(u, 'utf-8', newline='\n')
