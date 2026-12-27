from pathlib import Path
Q = Path(__file__).resolve().parents[1]
p = Q / 'rehearsal/hooks41.py'
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub('It also keeps a list of the label files opened, in args["note"]."""', '''It also keeps a list of the label files opened, in args["note"].
args["measure"], a file: how far the two separately written fits of a seed are apart, in mm, and the largest feature difference; nothing is
changed. The comparison itself stays the one of fit29/independent.py."""''')
sub('def files(doc, step):\n', '''def measure(path, step):
    import numpy as np
    from fit29 import independent
    right, rebuild, seen = independent.compare_fold, independent.rebuild, []
    add = lambda **k: open(path, 'a').write(json.dumps(dict(k, step=step), sort_keys=True) + '\\n')

    def compare_fold(observed, reference, eps):
        u, tau = observed.totals, []
        for arm, key in (('N6', 'N6|F0'), ('S', 'S|F0')):
            for a in range(5):
                x, y = observed.per_fold[key][a]['chosen']['tau'], reference['parameters'][arm, a][3]
                tau.append(0. if x == y else abs(x - y))
        far = {k: float(np.abs(v - reference[k]).max()) for k, v in (
            ('C', observed.baseline), ('W4', u['N6|F0'] - observed.baseline), ('W1', u['S|F0'] - observed.baseline), ('W2', u['S|F0'] - u['N6|F0']))}
        add(apart_mm=far, thresholds_mm=max(tau), tolerance_mm=eps, chosen=[[list(map(float, reference['parameters'][arm, a][:3])) for a in range(5)] for arm in ('N6', 'S')])
        return right(observed, reference, eps)
    independent.compare_fold = compare_fold


def files(doc, step):
''')
sub("    main = sys.modules['__main__']\n", "    main = sys.modules['__main__']\n    if args.get('measure') and step.startswith('seed'):\n        measure(args['measure'], step)\n")
p.write_text(t, 'utf-8', newline='\n')
print('ok')
