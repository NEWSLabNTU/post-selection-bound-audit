"""One more made-up fault in MY COPY of hooks41.py, and a third case in my probe."""
from pathlib import Path
here = Path(__file__).resolve().parent
p = here / 'pkg/rehearsal/hooks41.py'
assert 'r4_reading' in p.as_posix()
t = p.read_text('utf-8')
mark = "            elif name == 'receipt':\n"
assert t.count(mark) == 1
t = t.replace(mark, '''            elif name == 'late_gain':                            # from the second stage on one gain of F_gain is moved, and its first two writes and those of F_acted fail
                stage9, stages9, build9, begin9, left9 = staged_r11.seed_stage, [], staged_r11.kept43.BUILD['F_gain'], store41.Sink.begin_exclusive, {'F_gain': 2, 'F_acted': 2}

                def counted9(*a, **k):
                    stages9.append(1)
                    return stage9(*a, **k)

                def moved9(*a):
                    head, arrays = build9(*a)
                    if len(stages9) >= 2:
                        arrays['gain'][5] += 1e-6
                    return head, arrays

                def full9(self, seed, arm):
                    base = '_'.join(arm.split('_')[:2])
                    if len(stages9) >= 2 and left9.get(base):
                        left9[base] -= 1
                        raise OSError(28, 'made-up')
                    return begin9(self, seed, arm)
                staged_r11.seed_stage, store41.Sink.begin_exclusive = counted9, full9
                staged_r11.kept43.BUILD = dict(staged_r11.kept43.BUILD, F_gain=moved9)
''' + mark)
p.write_text(t, 'utf-8')
q = here / 'probe.py'
t = q.read_text('utf-8')
a = "faults, orders = FAULTS[case]"
assert t.count(a) == 1
t = t.replace(a, """FAULTS['rest'] = ({'seed_20261006': ['after_records', 'late_gain'], 'seed_20261007': ['after_records', 'moved_table', 'refuse:1'], 'seed_20261008': ['C_breaks:1', 'moved_gain', 'die']},
                  {'20261006': ['stage'], '20261007': ['stage', 'accept', 'accept'], '20261008': ['stage']})
""" + a)
a = "if case == 'counts':\n"
assert t.count(a) == 1
t = t.replace(a, """if case == 'rest':
    for h in sorted(a.glob('HOLD_*')):
        x = R.J(h)
        print(h.name, {k: x.get(k) for k in ('state', 'differs', 'counts', 'allowed')}, 'folders', [Path(f).name for f in x['folders']])
    handed('20261006'); handed('20261007'); places('20261006', 'F_gain')
    v = lambda f: R.H((root / 'records_20261006' / f).read_bytes().split(b'\\n', 1)[1])[:12]
    print('     arrays of F_gain:', {p.relative_to(root / 'records_20261006').as_posix(): v(p.relative_to(root / 'records_20261006')) for p in (root / 'records_20261006').glob('*/F_gain*') if '.' not in p.name})
    look('20261006')
    print('-- 08 died, stage_02 counts, F_gain came out otherwise in it; the F_gain of stage_01 is put in its place')
    places('20261008', 'F_gain')
    g = root / 'records_20261008/stage_02/F_gain'
    os.rename(g, here / 'F_gain.away'); g.write_bytes((root / 'records_20261008/stage_01/F_gain').read_bytes())
    line(); last('20261008'); handed('20261008')
elif case == 'counts':
""")
q.write_text(t, 'utf-8')
