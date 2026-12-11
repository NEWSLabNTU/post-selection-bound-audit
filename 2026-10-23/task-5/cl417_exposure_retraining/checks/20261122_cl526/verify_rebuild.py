"""CL526 section 2: the expectations, fixed before any run.

part A (seed 2 alone, before the other two may run):
  seeded torch state == the one in M_X v2's event file (the saved copy, and the line read on 241 at the run, which must agree).
part AB (all three):
  each seeded torch state == that value; param_bytes_sha256 pairwise equal; initial_model_state_sha256 pairwise equal;
  cpu_capability, torch, num_threads recorded and pairwise equal.
Integrity, also required: remote rc 0; one DIAG per run; nocuda with no cuda record; ATEN unset; input and program SHAs; the file on
disk has the SHA diag_init printed; M_X's two processes are the same before and after each run.
rc 0 PASS; 10 FAIL (stop, no rerun); 20 ERROR (stop, no rerun).

usage: python -I -B verify_rebuild.py BUILT_JSON STDOUT_A [STDOUT_B]
       python -I -B verify_rebuild.py --rehearse BUILT_JSON"""
import copy, itertools, json, re, sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', newline='\n')
SAME = ('param_bytes_sha256', 'initial_model_state_sha256', 'cpu_capability', 'torch', 'num_threads')
MX_TICKS = {'3011940': '563436698', '3012027': '563436725'}  # job and entry, as read in the first 3.1 run
TORCH = 'torch_state_sha256'


def verdict(built, texts):
    tags = ['seed2'] if len(texts) == 1 else ['seed2', 'mx_v2', 'my']
    text = '\n'.join(texts)
    rows = [ln.split('|') for ln in text.splitlines()]
    rows_of = lambda *head: [r for r in rows if r[:len(head)] == list(head)]
    out, n = [], [0, 0]

    def check(name, ok, detail=''):
        n[0] += 1
        n[1] += not ok
        out.append('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))

    check('no RESULT_ERROR line', 'RESULT_ERROR' not in text)
    check('each part ended', [r[1] for r in rows_of('PART_END')] == (['A'] if len(texts) == 1 else ['A', 'B']))
    want = built['mx_v2_seeded'][TORCH]
    live = [json.loads('|'.join(r[1:])) for r in rows_of('MX_SEEDED')]
    check('M_X v2 event on 241 = the saved copy', len(live) == len(texts) and all(e == built['mx_v2_seeded'] for e in live), 'reads=%d' % len(live))
    got = {}
    for t in tags:
        lines = rows_of('DIAG', t)
        check('%s: exactly one DIAG' % t, len(lines) == 1)
        check('%s: exit 0' % t, rows_of('RUN_RC', t) == [['RUN_RC', t, '0']])
        check('%s: input SHA' % t, rows_of('INPUT', t) == [['INPUT', t, built['runs'][t]['input_sha256']]])
        for when in ('before', 'after'):
            check('%s: program bytes %s' % (t, when), rows_of('BYTES', '%s_%s' % (when, t)) == [['BYTES', '%s_%s' % (when, t), 'ok', built['diag_sha256']]])
            mx = {r[2]: (r[3], r[4]) for r in rows_of('MX', '%s_%s' % (when, t))}
            check('%s: M_X processes unchanged %s' % (t, when), mx == {p: ('thsxw', s) for p, s in MX_TICKS.items()})
        unset = sorted(r[2] for r in rows_of('CHILD_UNSET', t))
        check('%s: both CPU dispatch variables unset' % t, unset == ['ATEN_CPU_CAPABILITY', 'MKL_CBWR'])
        env = dict(r[2].split('=', 1) for r in rows_of('CHILD_ENV', t))
        check('%s: environment as CL117 ran nocuda, nothing added' % t, env == dict(built['runs'][t]['env'], LC_ALL='C'), json.dumps(env, sort_keys=True))
        if len(lines) != 1:
            continue
        d = json.loads('|'.join(lines[0][2:]))
        got[t] = d
        check('%s: nocuda, no cuda record, ATEN unset' % t, d.get('variant') == 'nocuda' and 'cuda' not in d and d.get('ATEN_CPU_CAPABILITY') is None)
        check('%s: seeded torch state = M_X v2 recorded' % t, d['seeded'][TORCH] == want, d['seeded'][TORCH])
        check('%s: saved file = printed SHA' % t, rows_of('STATE_FILE', t) == [['STATE_FILE', t, d['initial_model_state_sha256']]])
        out.append('RECORD %s cpu_capability=%s torch=%s num_threads=%s mkl=%s param_bytes_sha256=%s initial_model_state_sha256=%s torch_state_after_model=%s'
                   % (t, d['cpu_capability'], d['torch'], d['num_threads'], d.get('mkl'), d['param_bytes_sha256'], d['initial_model_state_sha256'], d.get('torch_state_after_model')))
        for k in ('seed', 'numpy_state_sha256', 'python_state_sha256'):
            out.append('RECORD %s seeded.%s=%s equals_M_X_v2=%s' % (t, k, d['seeded'].get(k), d['seeded'].get(k) == built['mx_v2_seeded'].get(k)))
    if len(tags) == 3 and len(got) == 3:
        for k in SAME:
            for a, b in itertools.combinations(tags, 2):
                check('%s: %s = %s' % (k, a, b), got[a][k] == got[b][k])
    out.append('RESULT %s part=%s checks=%d failed=%d' % ('PASS' if not n[1] else 'FAIL', 'A' if len(texts) == 1 else 'AB', n[0], n[1]))
    return 10 if n[1] else 0, out


def stand_in(built, tags, part, edit=None):
    out = ['MX_SEEDED|' + json.dumps(built['mx_v2_seeded'])]
    for t in tags:
        out.append('INPUT|%s|%s' % (t, built['runs'][t]['input_sha256']))
        for when in ('before', 'after'):
            out.append('BYTES|%s_%s|ok|%s' % (when, t, built['diag_sha256']))
            out += ['MX|%s_%s|%s|thsxw|%s' % (when, t, p, s) for p, s in MX_TICKS.items()]
        out += ['CHILD_UNSET|%s|%s' % (t, k) for k in ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')]
        out += ['CHILD_ENV|%s|%s=%s' % (t, k, v) for k, v in dict(built['runs'][t]['env'], LC_ALL='C').items()]
        d = {'variant': 'nocuda', 'ATEN_CPU_CAPABILITY': None, 'cpu_capability': 'AVX2', 'torch': 'x', 'num_threads': 24,
             'param_bytes_sha256': 'p', 'initial_model_state_sha256': 's', 'seeded': copy.deepcopy(built['mx_v2_seeded'])}
        if edit:
            edit(t, d)
        out += ['RUN_RC|%s|0' % t, 'DIAG|%s|%s' % (t, json.dumps(d)), 'STATE_FILE|%s|%s' % (t, d['initial_model_state_sha256'])]
    return '\n'.join(out + ['PART_END|%s|t' % part])


def rehearse(built):
    a = lambda edit=None: stand_in(built, ['seed2'], 'A', edit)
    b = lambda edit=None: stand_in(built, ['mx_v2', 'my'], 'B', edit)

    def setter(tag, key, value):
        def edit(t, d):
            if t == tag:
                d[key] = value
        return edit

    def torch_state(tag):
        def edit(t, d):
            if t == tag:
                d['seeded'][TORCH] = 'other'
        return edit

    cases = [('A all as expected', [a()], 0), ('AB all as expected', [a(), b()], 0), ('A torch state differs', [a(torch_state('seed2'))], 10),
             ('M_X torch state differs', [a(), b(torch_state('mx_v2'))], 10), ('M_Y torch state differs', [a(), b(torch_state('my'))], 10)]
    cases += [('M_Y %s differs' % k, [a(), b(setter('my', k, 'other'))], 10) for k in SAME]
    cases += [('cuda record', [a(setter('seed2', 'cuda', {}))], 10), ('ATEN set', [a(setter('seed2', 'ATEN_CPU_CAPABILITY', 'default'))], 10),
              ('wrong variant', [a(setter('seed2', 'variant', 'entry'))], 10), ('error line', [a() + '\nRESULT_ERROR x'], 10),
              ('no DIAG', [re.sub(r'DIAG\|[^\n]*\n', '', a())], 10), ('rc 1', [a().replace('RUN_RC|seed2|0', 'RUN_RC|seed2|1')], 10),
              ('bytes changed', [a().replace('BYTES|after_seed2|ok|' + built['diag_sha256'], 'BYTES|after_seed2|ok|0')], 10),
              ('input changed', [a().replace(built['runs']['seed2']['input_sha256'], '0')], 10),
              ('M_X process gone', [a().replace('MX|after_seed2|3012027|thsxw|563436725', 'MX|after_seed2|3012027||')], 10),
              ('added environment', [a() + '\nCHILD_ENV|seed2|OMP_NUM_THREADS=1'], 10),
              ('event changed on 241', [a().replace('"seed": 20261007', '"seed": 20261006', 1)], 10), ('part B absent', [a(), 'PART_END|X|t'], 10)]
    failed = 0
    for name, texts, want in cases:
        try:
            got, _ = verdict(built, texts)
        except Exception as e:
            got = repr(e)
        failed += got != want
        print('%s rehearsal %s rc=%s expected=%s' % ('PASS' if got == want else 'FAIL', name, got, want))
    print('REHEARSAL cases=%d failed=%d' % (len(cases), failed))
    return 1 if failed else 0


def main(argv):
    if argv[0] == '--rehearse':
        with open(argv[1], encoding='utf-8') as f:
            return rehearse(json.load(f))
    with open(argv[0], encoding='utf-8') as f:
        built = json.load(f)
    texts = []
    for p in argv[1:]:
        with open(p, encoding='utf-8', errors='replace') as f:
            texts.append(f.read())
    code, out = verdict(built, texts)
    print('\n'.join(out))
    return code


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Exception as e:
        print('RESULT ERROR %r' % (e,))
        sys.exit(20)
