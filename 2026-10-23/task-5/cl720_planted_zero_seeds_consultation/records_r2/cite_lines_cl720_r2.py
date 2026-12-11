"""CL720 r2: line numbers for every citation in PRE_SEND_REVIEW_CL720_r2.md, read by script. A phrase must occur on exactly one
line of its file. Writes JSON + text.
Tags: 问询包 = PACKET_ZERO_LEVEL_SEEDS_r2.md; r7 = PACKET_PLANTED_SIGNAL_r7.md; C133 = REPORT_CL231.md; C129 = addendum 04;
成本文件 = cl709_planted_signal_answers_gate/cost_levels_cl709_run1.txt (the one file opened under DISPATCH_CL720_R2 section 3).
Derived from records/cite_lines_cl720.py (9aab3d7c): citation list replaced.
usage: python -I -B cite_lines_cl720_r2.py <new json> <new txt>
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PK = 'cl720_planted_zero_seeds_consultation/PACKET_ZERO_LEVEL_SEEDS_r2.md'
R7 = 'cl703_planted_signal_consultation/PACKET_PLANTED_SIGNAL_r7.md'
C133 = 'cl231_policy_stage_real_run/REPORT_CL231.md'
C129 = 'cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md'
COST = 'cl709_planted_signal_answers_gate/cost_levels_cl709_run1.txt'
CITES = [  # (id, file under T5, phrase)
    ('P_title', PK, 'r1 was returned by the pre-send review for one missing fact and is void'),
    ('P_forms', PK, '(levels 4, 8, 16); a negative form whose sign flips per window'),
    ('P_rerun', PK, 'each re-ran the main G_direct (93 fits) on the same real label table [Z05]'),
    ('P_12', PK, 'for the three systems, 12 comparisons [Z06]'),
    ('P_seed', PK, 'lists a seed number for every outer fold and final fit of each policy and system [Z07]'),
    ('P_acc', PK, 'existing outputs are accepted under a requirement of byte-identical output for the same input on the same platform [Z09]'),
    ('P_pdel', PK, 'P_del was not re-run'),
    ('P_table', PK, 'it does not concern a changed label table'),
    ('P_cpu', PK, 'The synthetic run was reported as CPU-bound (r7, section 3.1)'),
    ('P_gpu', PK, 'names a GPU device and four threads [Z10]'),
    ('P_neg1', PK, 'the negative form at one level'),
    ('P_pd4', PK, 'P_del has 4: the main form at 0, 2, 4 and 8 Delta'),
    ('P_q2', PK, 'or a run on the unpermuted gains made with the same code and settings as the zero-level runs'),
    ('P_q4', PK, 'Given what section 2 records about repeatability and its scope, how should fit randomness enter?'),
    ('R_c045', R7, '[C045] Pipeline-code report (synthetic labels)'),
    ('K_tar', C133, 'v1.2 部署 tar'),
    ('K_label', C133, '`label_header` 与 241 上 `HEADER.json`'),
    ('K_same', C133, '12 项全部 SAME'),
    ('K_n93', C133, '变体主流程各 93 条'),
    ('K_seed', C133, '| 策略 | 系统 | 外折 | outer_seed / final_seed |'),
    ('A_off', C129, 'v1.2 关闭变体时，既有输出按 v1.1 的同输入、同平台逐字节相同要求验收'),
    ('A_on', C129, '开启变体时，另核对既有策略的动作、选择与数值报告不变'),
    ('X_plan', COST, 'PLAN reviewer_cl709 g_direct_sets=11 p_del_sets=4'),
]
out_json, out_txt = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
if out_json.exists() or out_txt.exists():
    print('STOP: output exists')
    sys.exit(2)
result, rows, bad = {}, [], []
for cid, rel, phrase in CITES:
    text = (T5/rel).read_text(encoding='utf-8').splitlines()
    hits = [n for n, s in enumerate(text, 1) if phrase in s]
    chosen = hits[0] if len(hits) == 1 else None
    bad += [] if chosen else [cid]
    result[cid] = dict(file=rel, phrase=phrase, all_hits=hits, line=chosen)
    rows.append('%s | %s | hits %s | cited line %s | %s' % (cid, rel, hits, chosen, 'UNIQUE' if chosen else 'NOT UNIQUE'))
rows.append('citations %d; unresolved %s' % (len(CITES), bad))
out_json.write_text(json.dumps(result, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
out_txt.write_text('\n'.join(rows) + '\n', encoding='utf-8')
print('\n'.join(rows))
