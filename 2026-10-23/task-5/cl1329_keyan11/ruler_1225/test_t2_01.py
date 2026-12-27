"""Local tests of t2_01.py (research 11, 2026-12-25).  Fixtures only; no server, no real record.
Each case writes its own fixture tree under ruler_1225/t2_fix/<run label>/<case> (new folders only).
  V1  selftest mode passes
  V2  run over fixture trees of all four cells: mutants DETECTED / DIFF, OPEN_CHECK PASS, END; no DenseTNT line on
      stdout except DT_FILE and MUTANT1 DT; the DenseTNT file holds the lines; known values for NDP
  V3  must fail: G1 that never counts (non-replaceable mask emptied) -> SELFTEST FAIL naming 'G1 must fail' and MUTANT1
  V4  must fail: G3 replaceable denominator replaced by all windows -> SELFTEST FAIL naming MUTANT2
  V5  must fail: the program also opens a file named truth.json -> OPEN_CHECK FAIL, rc 4
usage: python -I -B test_t2_01.py <run label>"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = (HERE / 't2_01.py').read_text(encoding='utf-8')


def load():
    spec = importlib.util.spec_from_file_location('t2mod', HERE / 't2_01.py')
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def run(src, args):
    p = subprocess.run([sys.executable, '-I', '-B', '-'] + args, input=src.encode('utf-8'), capture_output=True)
    return p.returncode, p.stdout.decode('utf-8', 'replace'), p.stderr.decode('utf-8', 'replace')


def write(path, text):
    with open(path, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)


def tree(m, root, truth=False):
    ndp, dt, ab, wf = (root / x for x in ('ndp', 'dt', 'ab', 'wf'))
    for base, flags in ((ndp, True), (dt, False)):
        for s in m.SEEDS:
            d = base / 'restricted' / s
            d.mkdir(parents=True)
            write(d / 'actions.jsonl', '\n'.join(m.t1_fixture(flags)) + '\n')
            write(d / 'seed.json', json.dumps({'gate': {'pass': True}}))
            if truth:
                write(d / 'truth.json', '{}')
    for s in m.SEEDS:
        d = ab / 'seed' / s
        d.mkdir(parents=True)
        a, w, agg = m.ab_fixture()
        write(d / 'ARM_GAINS.csv', a)
        write(d / 'window_quantities.csv', w)
        write(d / 'SEED_AGGREGATES.json', json.dumps(agg))
        d = wf / ('WF-MAIN-CL1313-%s-a01' % s[-2:]) / 'private'
        d.mkdir(parents=True)
        with open(d / 'REDUCED.bin', 'xb') as f:
            f.write(m.wf_fixture())
    return [str(ndp), str(dt), str(ab), str(wf), str(root / 'dt_out.json')]


def main(label):
    m = load()
    base = HERE / 't2_fix' / label
    base.mkdir(parents=True)
    out = []

    rc, so, se = run(SRC, ['selftest'])
    out.append(('V1', rc == 0 and so.startswith('SELFTEST PASS'), so.strip()[:80]))

    root = base / 'v2'
    root.mkdir()
    args = tree(m, root)
    rc, so, se = run(SRC, ['run'] + args)
    lines = so.splitlines()
    want = ['MUTANT1 NDP DETECTED', 'MUTANT2 NDP DIFF', 'MUTANT1 AB DETECTED', 'MUTANT2 AB DIFF',
            'MUTANT1 WF DETECTED', 'MUTANT2 WF DIFF', 'MUTANT1 DT DETECTED', 'END']
    dt_lines = [x for x in lines if ' DT ' in (' ' + x + ' ') and not x.startswith(('DT_FILE ', 'MUTANT1 DT '))]
    d = json.loads(Path(args[4]).read_text(encoding='ascii')) if Path(args[4]).exists() else {}
    ok = (rc == 0 and all(w in lines for w in want) and any(x.startswith('OPEN_CHECK PASS') for x in lines)
          and not dt_lines and any(x.startswith('DT_FILE ') for x in lines) and d.get('model') == 'DenseTNT'
          and any(x.startswith('CELL DT SEED') for x in d.get('lines', []))
          and 'G2 NDP joint W4 all 0.125 repl 0.25' in lines
          and all(x.endswith(' 0') for x in lines if x.startswith('G1 NDP')))
    out.append(('V2', ok, 'rc %d lines %d dt_on_stdout %d' % (rc, len(lines), len(dt_lines))))

    bad = SRC.replace('    nr = ~rec.repl\n', '    nr = np.zeros_like(rec.repl)\n')
    rc, so, se = run(bad, ['selftest'])
    out.append(('V3', bad != SRC and rc == 2 and 'SELFTEST_FAILED G1 must fail' in so and
                'SELFTEST_FAILED MUTANT1' in so, so.strip().replace('\n', ' | ')[:160]))

    bad = SRC.replace("repl=k / r if r else None", "repl=k / n if r else None")
    rc, so, se = run(bad, ['selftest'])
    out.append(('V4', bad != SRC and rc == 2 and 'SELFTEST_FAILED MUTANT2' in so,
                so.strip().replace('\n', ' | ')[:160]))

    root = base / 'v5'
    root.mkdir()
    args = tree(m, root, truth=True)
    old = "    with open(os.path.join(d, 'seed.json'), encoding='utf-8') as f:\n"
    bad = SRC.replace(old, "    open(os.path.join(d, 'truth.json')).close()\n" + old)
    rc, so, se = run(bad, ['run'] + args)
    out.append(('V5', bad != SRC and rc == 4 and any(x.startswith('OPEN_CHECK FAIL') and 'truth.json' in x
                                                     for x in so.splitlines()), 'rc %d' % rc))

    for name, ok, note in out:
        print('%s %s %s' % (name, 'PASS' if ok else 'FAIL', note))
    n = sum(ok for _, ok, _ in out)
    print('TESTS %d/%d %s' % (n, len(out), 'PASS' if n == len(out) else 'FAIL'))
    return 0 if n == len(out) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
