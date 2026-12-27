"""Joins stops2.tsv with the lines that ran (trace47): merge.py <code folder> <stops2.tsv> <out.tsv> <trace folder> ...
A row counts as reached when the statement that decides it ran: for a raise the if, try or loop around it, else the statement itself."""
import ast, collections, csv, json, sys
from pathlib import Path
code, table, out = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
ran = collections.defaultdict(set)
for d in sys.argv[4:]:
    for f in Path(d).glob('*.json'):
        step, x = f.name.split('_')[0], json.loads(f.read_text('utf-8'))
        for part in ('before', 'after'):
            for a, n in x[part]:
                ran[a, n].add(dict(prelabel='P', seed='b' if part == 'before' else 'S', joint='J')[step])
def owner(path):
    tree = ast.parse(path.read_text('utf-8'))
    up = {}
    for n in ast.walk(tree):
        for c in ast.iter_child_nodes(n):
            up[c] = n
    best = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.stmt):
            for k in range(n.lineno, n.end_lineno + 1):
                if k not in best or n.lineno >= best[k].lineno and (n.end_lineno - n.lineno) <= (best[k].end_lineno - best[k].lineno):
                    best[k] = n
    return up, best
rows = list(csv.reader(open(table, encoding='utf-8'), delimiter='\t'))
head = rows[0] if rows[0][0] in ('file', 'File') else None
rows = rows[1:] if head else rows
cache, count, res = {}, collections.Counter(), []
for r in rows:
    f, n = r[0], int(r[1])
    if f not in cache:
        cache[f] = owner(code / f)
    up, best = cache[f]
    s = best.get(n)
    def hits(s):
        end = s.lineno if isinstance(s, (ast.If, ast.For, ast.While, ast.With, ast.Try, ast.FunctionDef, ast.ExceptHandler)) else s.end_lineno
        if isinstance(s, ast.If): end = s.test.end_lineno
        return set().union(*(ran.get((f.lower(), k), set()) for k in range(s.lineno, end + 1)))
    h = hits(s) if s is not None else set()
    at = s
    if isinstance(s, ast.Raise) and not h:
        while at in up and not h:
            at = up[at]
            if isinstance(at, ast.FunctionDef): break
            if isinstance(at, ast.stmt): h = hits(at)
    res.append(r + [''.join(sorted(h)) or '-', str(getattr(at, 'lineno', ''))])
    count[f, 'S' in h, 'J' in h, 'P' in h or 'b' in h] += 1
with open(out, 'w', encoding='utf-8', newline='') as g:
    w = csv.writer(g, delimiter='\t', lineterminator='\n')
    w.writerow((head or ['file', 'line', 'function', 'kind', 'text']) + ['ran_in', 'deciding_line'])
    w.writerows(res)
by = collections.defaultdict(lambda: [0, 0, 0, 0])
for (f, s, j, p), n in count.items():
    by[f][0] += n; by[f][1] += n * s; by[f][2] += n * j; by[f][3] += n * (not (s or j or p))
for f, v in sorted(by.items()): print('%-44s rows %3d  after labels %3d  joint %3d  never in these runs %3d' % (f, *v))
print('rows', len(res), 'after labels', sum('S' in r[-2] for r in res), 'joint', sum('J' in r[-2] for r in res))
