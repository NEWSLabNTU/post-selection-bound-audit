"""CL689 review-quote check, r2 (supersedes check_review_quotes_cl689.py 34a3c3e1 for the rerun; its run1 output is kept).

Reason (discipline v4 C: a test the dispatch did not ask for is my own tool): run1 failed 11 of 19 items because the review draft
and this check cited wrong line numbers (counted by hand from sed ranges) and one wrong phrase location. The raw-value diagnostic
records/diag_line_numbers_run1.txt gives the true lines: C45 375, 384, 385-389 (not 377, 383, 384-388); C44 line 78 reads
"the mean of three separately trained systems ({a}, {b}, {c} mm)", line 80 "systems {a}, {b}, {c} mm"; cl686 output lines 20
(q=8.397) and 15 (q=2.534). The review draft was corrected (preserved copy records/PRE_SEND_REVIEW_CL689_draft1_preserved.md,
diff records/diff_review_draft1_to_final.patch). r2 changes only the cited line numbers and adds a separate review-side text for
the two numbers written with spaces in the review; no item dropped (19 + verdict), the test unchanged: the source text is on the
cited line AND the review text is in the review; verdict exactly once.
usage: python -I -B check_review_quotes_cl689_r2.py <new output file>
"""
import pathlib
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
HERE = T5/'cl689_direction_reading_consultation'
REVIEW = HERE/'PRE_SEND_REVIEW_CL689.md'
P = 'cl689_direction_reading_consultation/PACKET_DIRECTION_READING_r2.md'
W = 'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md'
H = 'cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md'
B = 'cl686_design_r8/theta_bands_cl686_run2.txt'
QUOTES = [  # (file, line, text on the source line, text in the review or None = same)
    (P, 26, 'The reading table of the Wayformer plan, as first drafted and as carried into the registered version, is in [C16] to [C20] and [C22] to [C24].', None),
    (P, 66, 'The cell "opposite direction" leads to the sentence that the conclusion depends on the model and to narrowing the main conclusion to AutoBot [C19][C24].', None),
    (P, 72, 'using reading elements that are already registered and no new numeric line', None),
    (P, 39, 'is the registered theta of the report', None),
    (P, 86, 'verbatim lines', None),
    (W, 375, '均不设数值新线', None),
    (W, 375, '第一轮保留 v0.2 第 6 节五行。下表为可写范围，均不设数值新线；两模型配对的是评估窗口，研究不做跨模型检验。', None),
    (W, 384, '第二轮点读数 | R:21–25,72–80,95,99 | 同。先报有合格窗的留出车日实现均值，按未舍入的 g 严格比较；分别报告每系统，均值不选优。点值 NA 只述原因。', None),
    (W, 385, '两带外且同侧', None),
    (W, 386, '只在日级带外', None),
    (W, 387, '在两带内', None),
    (W, 388, '只在聚类带外', None),
    (W, 389, '单带与缺带', None),
    (W, 340, '6. 启封前须补办的登记及办理情况', None),
    (H, 21, '先按系统配对', None),
    (H, 78, 'the mean of three separately trained systems ({a}, {b}, {c} mm)', None),
    (H, 80, 'systems {a}, {b}, {c} mm', None),
    (B, 20, 'q=8.397', 'q = 8.397'),
    (B, 15, 'q=2.534', '2.534'),
]
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
review = REVIEW.read_text(encoding='utf-8')
lines, bad = [], []
for rel, number, text, review_text in QUOTES:
    line = (T5/rel).read_text(encoding='utf-8').splitlines()[number - 1]
    in_source = text in line
    in_review = (review_text or text) in review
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
