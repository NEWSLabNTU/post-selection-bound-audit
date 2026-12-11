"""CL689: every source quote in PRE_SEND_REVIEW_CL689.md is verbatim on the cited line, and appears in the review; the verdict line
occurs exactly once. Prints observed and expected per item.
usage: python -I -B check_review_quotes_cl689.py <new output file>
"""
import pathlib
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
HERE = T5/'cl689_direction_reading_consultation'
REVIEW = HERE/'PRE_SEND_REVIEW_CL689.md'
QUOTES = [
    ('cl689_direction_reading_consultation/PACKET_DIRECTION_READING_r2.md', 26,
     'The reading table of the Wayformer plan, as first drafted and as carried into the registered version, is in [C16] to [C20] and [C22] to [C24].'),
    ('cl689_direction_reading_consultation/PACKET_DIRECTION_READING_r2.md', 66,
     'The cell "opposite direction" leads to the sentence that the conclusion depends on the model and to narrowing the main conclusion to AutoBot [C19][C24].'),
    ('cl689_direction_reading_consultation/PACKET_DIRECTION_READING_r2.md', 72, 'using reading elements that are already registered and no new numeric line'),
    ('cl689_direction_reading_consultation/PACKET_DIRECTION_READING_r2.md', 39, 'is the registered theta of the report'),
    ('cl689_direction_reading_consultation/PACKET_DIRECTION_READING_r2.md', 86, 'verbatim lines'),
    ('cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', 377, '均不设数值新线'),
    ('cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', 377,
     '第一轮保留 v0.2 第 6 节五行。下表为可写范围，均不设数值新线；两模型配对的是评估窗口，研究不做跨模型检验。'),
    ('cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', 383,
     '第二轮点读数 | R:21–25,72–80,95,99 | 同。先报有合格窗的留出车日实现均值，按未舍入的 g 严格比较；分别报告每系统，均值不选优。点值 NA 只述原因。'),
    ('cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', 384, '两带外且同侧'),
    ('cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', 385, '只在日级带外'),
    ('cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', 386, '在两带内'),
    ('cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', 387, '只在聚类带外'),
    ('cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', 388, '单带与缺带'),
    ('cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', 340, '6. 启封前须补办的登记及办理情况'),
    ('cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md', 21, '先按系统配对'),
    ('cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md', 78, 'systems {a}, {b}, {c} mm'),
    ('cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md', 80, 'systems {a}, {b}, {c} mm'),
    ('cl686_design_r8/theta_bands_cl686_run2.txt', 18, 'q=8.397'),
    ('cl686_design_r8/theta_bands_cl686_run2.txt', 14, 'q=2.534'),
]
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
review = REVIEW.read_text(encoding='utf-8')
lines, bad = [], []
for rel, number, text in QUOTES:
    line = (T5/rel).read_text(encoding='utf-8').splitlines()[number - 1]
    in_source = text in line
    in_review = text.replace('q=', 'q = ') in review or text in review
    if not (in_source and in_review):
        bad.append('%s:%d' % (rel, number))
    lines.append('%s:%d | %r | in source line %s | in review %s | expected True True | %s'
                 % (rel, number, text[:50], in_source, in_review, 'PASS' if in_source and in_review else 'FAIL'))
verdicts = [s.strip() for s in review.splitlines() if s.strip().startswith('VERDICT:')]
lines.append('verdict lines %s | expected exactly one of VERDICT: CLEAN / VERDICT: REVISE | %s'
             % (verdicts, 'PASS' if len(verdicts) == 1 and verdicts[0] in ('VERDICT: CLEAN', 'VERDICT: REVISE') else 'FAIL'))
lines.append('quotes checked %d; failing %s' % (len(QUOTES), bad))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
