"""CL689 diagnostic (raw values only) for records/check_review_quotes_run1.txt: on which line numbers of the cited files do the
quoted phrases actually occur? Prints every matching line number with the first 160 characters of the line.
usage: python -I -B diag_line_numbers_cl689.py <new output file>
"""
import pathlib
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PHRASES = [
    ('cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',
     ['第一轮保留 v0.2 第 6 节五行', '第二轮点读数', '| 两带外且同侧', '| 只在日级带外', '| 在两带内', '| 只在聚类带外', '| 单带与缺带',
      '6. 启封前须补办的登记及办理情况']),
    ('cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md', ['先按系统配对', 'systems {a}, {b}, {c}', 'three separatel']),
    ('cl686_design_r8/theta_bands_cl686_run2.txt', ['q=8.397', 'q=2.534']),
]
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
rows = []
for rel, phrases in PHRASES:
    lines = (T5/rel).read_text(encoding='utf-8').splitlines()
    for phrase in phrases:
        hits = [(n, s) for n, s in enumerate(lines, 1) if phrase in s]
        rows.append('%s | %r | hits %s' % (rel, phrase, [n for n, _ in hits]))
        for n, s in hits:
            rows.append('    %d: %s' % (n, s[:160]))
print('\n'.join(rows))
out.write_text('\n'.join(rows) + '\n', encoding='utf-8')
