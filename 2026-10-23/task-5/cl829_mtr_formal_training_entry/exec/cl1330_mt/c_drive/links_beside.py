"""Only looks. Links in the scratch folder that are not in the list (they stay): does one of them lead into an entry that goes? Usage: links_beside.py <deletion script>"""
import importlib.util, sys, time
spec = importlib.util.spec_from_file_location('d', sys.argv[1]); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
t = time.perf_counter(); others = d.rest(); links = [q for q, m in others.items() if m.startswith('link')]
bad = []
for q in links:
    to = d.leads(q)
    if any(d.same(x) == d.same(e[0]) or d.inside(x, e[0]) for x in to for e in d.ENTRIES):
        bad.append((q, to))
print('not in the list', len(others), 'links among them', len(links), 'that lead into the list', len(bad), '| seconds', round(time.perf_counter() - t, 1))
for x in bad[:10]: print(x)
