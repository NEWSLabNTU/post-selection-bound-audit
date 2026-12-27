from pathlib import Path
import sys
p = Path(sys.argv[1])
s = p.read_text('utf-8')
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep("features = [(n, g) for n, g in guards(f, data) if 'tol_feature' in g]", "features = [(n, g) for n, g in guards(f, data) if g == 'np.max(abs(r.X-x))<=tol_feature']")
a = s.index("    loop = [x for x in ast.walk(f)")
b = s.index("    print('     every condition of compare_fold:')")
s = s[:a] + '''    named = {squeeze(x.targets[0]): squeeze(x.value) for x in ast.walk(f) if isinstance(x, ast.Assign) and len(x.targets) == 1}
    loop = [x for x in ast.walk(f) if isinstance(x, ast.For) and squeeze(x.target) in ('key,value', '(key,value)') and isinstance(x.iter, ast.List)]
    pairs = {ast.literal_eval(x.elts[0]): (x.lineno, squeeze(x.elts[1])) for x in (loop[0].iter.elts if len(loop) == 1 else [])}
    close = [(n, g) for n, g in have if g == 'np.all(np.abs(value-expected)<=eps)']
    inside_ = len(loop) == 1 and len(close) == 1 and loop[0].lineno <= close[0][0] <= loop[0].end_lineno and named.get('expected') == 'reference[key]' and named.get('u') == 'observed.totals'
    for k, want in (('C', 'observed.baseline'), ('W4', "u['N6|F0']-observed.baseline"), ('W1', "u['S|F0']-observed.baseline"), ('W2', "u['S|F0']-u['N6|F0']")):
        say(inside_ and pairs.get(k, (0, ''))[1] == want, 'the series ' + k, 'independent.py:%d %s' % pairs.get(k, (0, 'missing')), *('compared at :%d %s' % x for x in close))
''' + s[b:]
p.write_text(s, 'utf-8', newline='\n')
