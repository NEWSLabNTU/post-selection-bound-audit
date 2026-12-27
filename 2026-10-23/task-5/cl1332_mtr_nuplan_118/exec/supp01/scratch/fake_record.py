"""Invented final record for a dry run of build_supp01.py.  Not a result."""
import json
import re
import sys
from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records')
plan = (R / 'supp01_wait_plan_01.txt').read_text(encoding='utf-8', errors='replace')
out = ['INVENTED RECORD, DRY RUN ONLY']
for s, listed, near, parts in (('s07', 2475, 4954, 11), ('s06', 2127, 4263, 10)):
    seg = plan.split('== ' + s)[1].split('== s0')[0]
    out += ['== ' + s, '2026-12-24T07:23:32+08:00 begin ' + s, '2026-12-24T07:59:35+08:00 plan exit 0']
    for i in range(parts):
        out += ['2026-12-24T08:%02d:00+08:00 PART_%02d try 0 listed 1 companions 2 estimate 1500 s' % (i, i), '2026-12-24T09:%02d:00+08:00 PART_%02d exit 0 waits 0 failures 0' % (i, i)]
    out += ['2026-12-24T11:59:59+08:00 CAUSE_END %s JUDGE_EXIT 0' % s, 'MERGED %d actions of %d parts, listed %d, companions %d; recomputed gap against the stored ledgers differs by at most 0 mm' % (listed + near, parts, listed, near),
            'FACT companions: 11 above 0.1 mm, largest 0.9111 mm, with a changed selection 5']
    for d in re.findall(r'(?m)^MARGIN HOLDS (\{.*\})$', seg):
        d = json.loads(d)
        out.append('CHANGED_TOP1 ' + json.dumps(dict(window=d['window'], row=d['row'], listed_over=d['listed'], A_is_stored=True, B_is_stored=True, gap32_mm=d['gap_mm'], gap64_mm=1e-10, changed32=int(d['listed']), changed64=0, prob_gap64=1e-15, same_top1_64=True), sort_keys=True))
    out += ['SHA256 0'] + ['PASS F%d x' % i for i in range(1, 6)] + ['FACT tested %d listed %d' % (listed + near, listed), 'FACT largest gap between the packings, mm: single %s double 1.%se-10' % ('181.4566' if s == 's07' else '355.1496', s[-1]),
            'FACT changed selections: single %d actions, double 0 actions' % (listed + 7), 'FACT above 1 mm in single: %d, of these with a changed selection %d' % (listed, listed), 'FACT above 0.1 mm in single without changed selection: %s, largest 0.1234 mm' % s[-1],
            'FACT distance of single from double, mm, largest: first packing 1.0000 second packing 1.0000', 'FACT distance of single from double, mm, median: 0.0297 0.0297', 'FACT double: largest probability gap 1e-15, Top-1 equal True',
            'VERDICT cause established: single-precision rounding, amplified by map selection', 'SELFTEST 5/5']
Path(sys.argv[1]).write_bytes(('\n'.join(out) + '\n').encode('utf-8'))
