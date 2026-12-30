"""Only generated values and four local, pinned code or software-manifest sources."""
import ast
import csv
import hashlib
import io
import math
import random
import sys
import time
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
AB = 'cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/AB_29J_STAGE.tsv'
WF = 'cl1328_wf_origin/p12_29h/fit_h/29i/29k/WF_29K_STAGE.tsv'
PH = 'cl1329_keyan11/primary_29a/p12_29h/paired_h.py'
PL = 'cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py'
CODE = HERE / 'band_k.py'
PINS = {
    T5/AB: '3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776',
    T5/WF: '91d6144546573582bc5edbd9e3b80b4b0f60d1f78f42206e7792e98e4b384299',
    T5/PH: '27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b',
    T5/PL: '2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71',
    CODE: 'b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659',
}


def check(name, seen, want):
    print('CHECK', name, 'observed', seen, 'expected', want, flush=True)
    if seen != want:
        raise AssertionError(name)


def verified():
    texts = {}
    for path, pin in PINS.items():
        buf = path.read_bytes()
        check(str(path.relative_to(T5)), hashlib.sha256(buf).hexdigest(), pin)
        texts[path] = buf.decode('utf-8-sig')
    return texts


def function(tree, name):
    nodes = [t for t in tree.body if isinstance(t, ast.FunctionDef) and t.name == name]
    check(name + '-definition', len(nodes), 1)
    return nodes[0]


def sources():
    texts = verified()
    for path, field in ((AB, 'path'), (WF, 'source')):
        table = tuple(csv.DictReader(io.StringIO(texts[T5/path]), delimiter='\t'))
        for src in (PH, PL):
            check(path+'->'+src, [r['sha256'] for r in table if r[field] == src], [PINS[T5/src]])
    # Compile the unchanged require, q025 and local band definitions in isolation.
    plane = ast.parse(texts[T5/PL])
    paired = ast.parse(texts[T5/PH])
    require = function(plane, 'require')
    quantile = function(paired, 'q025')
    legacy = function(function(paired, 'paired'), 'band')
    count, = [t.value.value for t in paired.body if isinstance(t, ast.Assign)
              and isinstance(t.targets[0], ast.Name) and t.targets[0].id == 'N']
    check('N', count, 2000)
    space = dict(N=count, Q=Q, lru_cache=lru_cache)
    exec(compile(ast.Module([require, quantile], []), '<paired-helpers>', 'exec'), space)
    space['check'] = space['require']
    legacy_code = compile(ast.Module([legacy], []), '<paired-band>', 'exec')

    def old(rows, q):
        env = dict(space, freqs=rows, q025=q)
        exec(legacy_code, env)
        return env['band']

    candidate = {}
    exec(compile(texts[CODE], str(CODE), 'exec'), candidate)
    return count, old, candidate['make_band'], space['q025']


def outcome(fn, v):
    try:
        return ('ok', fn(v))
    except (ValueError, ZeroDivisionError) as err:
        return (type(err).__name__, str(err))


def run():
    print('runtime', sys.version, sys.executable, 'invocation', sys.argv)
    n, old, make, q025 = sources()
    check('python', sys.version_info[:2], (3, 9))

    def compare(name, rows, v, expected, changed, reject='value'):
        ref, got, bad = [], [], []

        def tap(out):
            def q(values):
                out.extend(values)
                return q025(values)
            return q
        ref_result = old(rows, tap(ref))(v)
        fn = lru_cache(maxsize=128)(make(rows, tap(got)))
        result = fn(v)
        check(name+'-count', (len(ref), len(got)), (n, n))
        check(name+'-all-draws', got == ref, True)
        check(name+'-exact-type', all(type(x) is Q for x in got), True)
        check(name+'-reference', ref_result == expected, True)
        check(name+'-quantile', result == expected, True)
        check(name+'-cache', (fn(v) == result, fn.cache_info().hits, len(got)), (True, 1, n))
        mismatch = make(rows, tap(bad))(changed)
        check(name+'-one-field-changed', sum(x != y for x, y in zip(v, changed)), 1)
        check(name+'-reject-change', (bad != ref, mismatch != expected), (True, reject == 'value'))

    # Equal count support is NOT assumed. These include counts zero and one.
    rows = [(1, 0)] * 50 + [(0, 7)] * (n-50)
    compare('low-varying', rows, (Q(3), Q(6)), Q(79, 40), (Q(3), Q(12)))
    compare('ties', [(1, 0)] * 51 + [(0, 1)] * (n-51),
            (Q(3), Q(6)), Q(1), (Q(3), Q(9)), 'order')
    compare('negative', [(1, 2)] * n, (Q(-9), Q(3)), Q(-1, 3), (Q(9), Q(3)))
    tiny = Q(math.ulp(0.0))
    huge = Q(sys.float_info.max)
    compare('subnormal-cancel', [(1, 1, 1)] * n, (huge, tiny, -huge), tiny/9,
            (huge, Q(0), -huge))
    m = 1 << 121
    compare('wide-product', [(m, m-1)] * n, (Q(m), Q(-m)), Q(m, 3*(2*m-1)),
            (Q(m), Q(-m+1)))
    compare('odd-denominator', [(1, 1)] * n, (Q(1, 3), Q(1, 7)), Q(5, 63),
            (Q(1, 3), Q(1, 5)))
    large = Q(1, 1 << 8200)
    compare('wide-lcm-fallback', [(1,)] * n, (large,), large/3, (-large,))
    for name, malformed, exc in (
        ('mass-zero', [(1,)]*(n-1)+[(0,)], 'ZeroDivisionError'),
        ('wrong-N', [(1,)]*(n-1), 'ValueError'),
    ):
        v = (Q(12),)
        valid = [(1,)]*n
        check(name+'-valid', make(valid, q025)(v), Q(4))
        expected = outcome(old(malformed, q025), v)
        check(name+'-exception-class', expected[0], exc)
        check(name+'-exception-match', outcome(make(malformed, q025), v), expected)

    # Three vectors use the same draw list, with a deterministic zero/tie tail.
    seed = 290406
    gen = random.Random(seed)
    width = 240
    rows = [tuple(gen.randrange(4) for _ in range(width)) for _ in range(n)]
    vectors = [tuple(Q(gen.randrange(-10**6, 10**6), 30 << gen.randrange(30, 150))
                     if j % 7 else Q(0) for j in range(width)) for _ in range(3)]
    print('BENCH seed', seed, 'rows', n, 'width', width, 'profiles', len(vectors))
    observed = []
    times = []
    for name, factory in (('original', old), ('candidate', make)):
        samples = []

        def tap(values):
            samples.append(values)
            return q025(values)

        start = time.perf_counter()
        fn = factory(rows, tap)
        values = [fn(v) for v in vectors]
        elapsed = time.perf_counter() - start
        times.append(elapsed)
        observed.append((values, samples))
        print('TIMING', name, 'seconds', repr(elapsed))
        check(name+'-profile-count', [len(s) for s in samples], [n]*len(vectors))
    check('benchmark-all-identical', observed[0] == observed[1], True)
    print('RATIO original/candidate', times[0] / times[1])
    verified()
    print('RESULT: PASS')


if __name__ == '__main__':
    run()
