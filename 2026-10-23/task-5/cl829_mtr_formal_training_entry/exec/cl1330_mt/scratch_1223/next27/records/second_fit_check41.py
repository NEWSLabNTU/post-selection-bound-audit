"""Supplement 01, section 4: is fit29/independent.py the untouched second calculation, and is the main fit really compared with it?
Reads source text only; imports and runs nothing of it.
1 every import of independent.py from its syntax tree, and every other way to reach another module; allowed: hashlib, math, itertools, numpy
2 byte for byte against the member readers39/independent.py of the zip; the other files of the folder: same, different, not in the zip
3 the chain main.summarize_one -> independent.review -> fit_view, compare_fold, and in compare_fold each comparison, with file:line
Exit 0 only if everything holds. Usage: second_fit_check41.py <fit29 folder> <WF21_tree.zip>"""
import ast
import sys
import zipfile
from hashlib import sha256
from pathlib import Path

ALLOWED = {'hashlib', 'math', 'itertools', 'numpy'}
REACH = {'__import__', 'import_module', 'exec', 'eval', 'compile', 'open', 'globals', 'vars', 'setattr', 'getattr', 'run_path', 'run_module', 'spec_from_file_location'}
BAD = []


def say(ok, *words):
    print('ok  ' if ok else 'FAIL', *words)
    if not ok:
        BAD.append(words)


def called(node):
    f = node.func
    return f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ''


def function(tree, name):
    found = [x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name == name]
    return found[0] if len(found) == 1 else None


def squeeze(node):
    return ast.unparse(node).replace(' ', '').replace('"', "'")


def guards(f, source):
    """Every condition whose failure raises: arguments of check()/need(), with its line. Each side of an 'and' on its own."""
    out = []
    for x in ast.walk(f):
        if isinstance(x, ast.Call) and called(x) in ('check', 'need') and x.args:
            t = x.args[0]
            out += [(x.lineno, squeeze(v)) for v in (t.values if isinstance(t, ast.BoolOp) and isinstance(t.op, ast.And) else [t])]
    return sorted(out)


def main(folder, archive):
    folder = Path(folder)
    path = folder / 'independent.py'
    data = path.read_bytes()
    tree = ast.parse(data)
    print('== 1 imports of', path, sha256(data).hexdigest(), len(data), 'bytes')
    names = set()
    for x in ast.walk(tree):
        if isinstance(x, ast.Import):
            for a in x.names:
                print('     :%d import %s%s' % (x.lineno, a.name, ' as ' + a.asname if a.asname else ''))
                names.add(a.name.split('.')[0])
        elif isinstance(x, ast.ImportFrom):
            print('     :%d from %s%s import %s' % (x.lineno, '.' * x.level, x.module or '', ', '.join(a.name for a in x.names)))
            names.add('.' if x.level else x.module.split('.')[0])
    say(names <= ALLOWED, 'imports', sorted(names), 'allowed', sorted(ALLOWED))
    reach = sorted({(x.lineno, called(x)) for x in ast.walk(tree) if isinstance(x, ast.Call) and called(x) in REACH} | {(x.lineno, x.id) for x in ast.walk(tree) if isinstance(x, ast.Name) and x.id in REACH | {'sys', 'importlib'}})
    say(not reach, 'no other way to another module or a file', reach)

    print('== 2 against', archive, sha256(Path(archive).read_bytes()).hexdigest())
    with zipfile.ZipFile(archive) as z:
        inside = {n.rsplit('/', 1)[1]: (n, z.read(n)) for n in z.namelist() if '/readers39/' in '/' + n and n.endswith('.py')}
    member, other = inside.get('independent.py', ('-', b''))
    say(data == other, 'independent.py byte for byte', member, sha256(other).hexdigest(), len(other), 'bytes')
    here = {p.name: p.read_bytes() for p in sorted(folder.glob('*.py'))}
    for word, some in (('same', [k for k in here if k in inside and inside[k][1] == here[k]]), ('different', [k for k in here if k in inside and inside[k][1] != here[k]]),
                       ('not in the zip', [k for k in here if k not in inside]), ('only in the zip', [k for k in inside if k not in here])):
        print('     %s %d: %s' % (word, len(some), ' '.join(some)))

    print('== 3 the comparisons')
    main_ = ast.parse(here['main.py'])
    f = function(main_, 'summarize_one')
    hit = [x for x in ast.walk(f) if isinstance(x, ast.Call) and squeeze(x.func) == 'independent.review'] if f else []
    say(len(hit) == 1, 'main.summarize_one calls independent.review', *('main.py:%d' % x.lineno for x in hit))
    before = [x for x in f.body if isinstance(x, ast.If)] if f else []
    for x in before:
        if any(isinstance(y, ast.Return) for y in x.body):
            print('     main.py:%d returns before it if %s' % (x.lineno, squeeze(x.test)))
    caught = [x.lineno for x in ast.walk(f) if isinstance(x, ast.Try) and any(y in list(ast.walk(x)) for y in hit)] if f else []
    say(not caught, 'not inside a try', caught)
    f = function(tree, 'review')
    fit = [x for x in ast.walk(f) if isinstance(x, ast.Call) and called(x) == 'fit_view']
    say(len(fit) == 1, 'review makes the second fit', *('independent.py:%d %s' % (x.lineno, squeeze(x)[:90]) for x in fit))
    ref = [squeeze(x.targets[0]) for x in ast.walk(f) if isinstance(x, ast.Assign) and x.value in fit]
    hit = [x for x in ast.walk(f) if isinstance(x, ast.Call) and called(x) == 'compare_fold']
    say(len(hit) == 1 and ref and [squeeze(a) for a in hit[0].args] == ['result.fit', ref[0], 'tol_mm'], 'review compares the main fit with it', *('independent.py:%d %s' % (x.lineno, squeeze(x)) for x in hit))
    features = [(n, g) for n, g in guards(f, data) if g == 'np.max(abs(r.X-x))<=tol_feature']
    say(len(features) == 1, 'the 36 features', *('independent.py:%d %s' % x for x in features))
    f = function(tree, 'compare_fold')
    have = guards(f, data)
    text = squeeze(f)
    for what, parts in (('the actions of N6 and S', ('observed.acted[', "reference['acted'][")), ('alpha, p or lambda, grid', ("'alpha'", "'grid'", 'v[:3]')), ('the thresholds', ("'tau'", 'eps')),
                        ('the choice of S', ('observed.s_choice', "reference['choice']"))):
        found = [(n, g) for n, g in have if all(p in g for p in parts)]
        say(len(found) == 1, what, *('independent.py:%d %s' % x for x in found))
    named = {squeeze(x.targets[0]): squeeze(x.value) for x in ast.walk(f) if isinstance(x, ast.Assign) and len(x.targets) == 1}
    loop = [x for x in ast.walk(f) if isinstance(x, ast.For) and squeeze(x.target) in ('key,value', '(key,value)') and isinstance(x.iter, ast.List)]
    pairs = {ast.literal_eval(x.elts[0]): (x.lineno, squeeze(x.elts[1])) for x in (loop[0].iter.elts if len(loop) == 1 else [])}
    close = [(n, g) for n, g in have if g == 'np.all(np.abs(value-expected)<=eps)']
    inside_ = len(loop) == 1 and len(close) == 1 and loop[0].lineno <= close[0][0] <= loop[0].end_lineno and named.get('expected') == 'reference[key]' and named.get('u') == 'observed.totals'
    for k, want in (('C', 'observed.baseline'), ('W4', "u['N6|F0']-observed.baseline"), ('W1', "u['S|F0']-observed.baseline"), ('W2', "u['S|F0']-u['N6|F0']")):
        say(inside_ and pairs.get(k, (0, ''))[1] == want, 'the series ' + k, 'independent.py:%d %s' % pairs.get(k, (0, 'missing')), *('compared at :%d %s' % x for x in close))
    print('     every condition of compare_fold:')
    for n, g in have:
        print('       :%d %s' % (n, g))
    say(not any(isinstance(x, ast.Try) for x in ast.walk(tree)), 'no try in independent.py')
    print('ALL HOLDS' if not BAD else 'DOES NOT HOLD: %d' % len(BAD))
    return 1 if BAD else 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:]))
