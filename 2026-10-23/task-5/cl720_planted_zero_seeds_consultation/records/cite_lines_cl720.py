"""CL720: line numbers for every citation in PRE_SEND_REVIEW_CL720.md, read by script (dispatch section 1 item 2: "审查文件里引
源文件行号时由脚本读出"). A phrase must occur on exactly one line of its file. Writes JSON + text.
Tags: 问询包 = PACKET_ZERO_LEVEL_SEEDS_r1.md; r7 = PACKET_PLANTED_SIGNAL_r7.md; C133 = REPORT_CL231.md and C129 = addendum 04
(tags of r7 section 8); C11 = the 15:46 ruling record (dispatch claim C11).
Derived from cl713_batch_position_consultation/records/cite_lines_cl713.py (2a62907d): citation list replaced.
usage: python -I -B cite_lines_cl720.py <new json> <new txt>
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PK = 'cl720_planted_zero_seeds_consultation/PACKET_ZERO_LEVEL_SEEDS_r1.md'
R7 = 'cl703_planted_signal_consultation/PACKET_PLANTED_SIGNAL_r7.md'
C133 = 'cl231_policy_stage_real_run/REPORT_CL231.md'
C129 = 'cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md'
C11 = 'cl718_rulings_1546_and_trial_training_handoff/RULINGS_2026-11-28_1546_three_items.md'
CITES = [  # (id, file under T5, phrase)
    ('P_agreed', PK, 'our description of the agreed design; it is not yet a registered text'),
    ('P_recov', PK, "the zero-level fit's actions obtain on the same planted surface"),
    ('P_limit', PK, 'one draw can keep chance alignment'),
    ('P_u', PK, 'The three-system mean U of G_direct was -1.577 mm'),
    ('P_noise', PK, 'those labels were independent Gaussian noise, not permuted real gains'),
    ('P_spread', PK, 'The spread of U across permutation draws is not known'),
    ('P_notchk', PK, 'Whether two fits on the same label table give the same U (whether the fit is repeatable bit for bit) has not been checked by us'),
    ('P_seed', PK, 'how the frozen code seeds its fits we have not re-read for this packet'),
    ('P_cost', PK, 'one G_direct set of fits for three systems took 4,097 s and one P_del set 1,608 s'),
    ('P_side', PK, 'Whether several sets can run side by side on the available machine without slowing each other has not been measured'),
    ('P_plan', PK, 'with all levels and forms, 11 G_direct sets and 4 P_del sets [Z04]'),
    ('P_bands', PK, 'these describe day-to-day variation of one fitted table and are not a statement about permutation draws'),
    ('P_q1ex', PK, 'for example a rank among draws, a difference with an interval, a description'),
    ('P_q2', PK, 'or a run on the unpermuted gains made with the same code and settings as the zero-level runs'),
    ('P_q4', PK, 'If the fit is not repeatable, how should that enter?'),
    ('R_gd', R7, '| G_direct | three-system mean | -1.577 | -4.061 to 0.907 | 2.484 | no |'),
    ('R_pd', R7, '| P_del | three-system mean | -1.006 | -2.188 to 0.176 | 1.182 | no |'),
    ('R_c021', R7, '[C021] Policy-stage registration (frozen)'),
    ('R_c027', R7, '[C027] Pipeline-code report (synthetic labels)'),
    ('R_c045', R7, '[C045] Pipeline-code report (synthetic labels)'),
    ('R_c046', R7, '[C046] Pipeline-code report (synthetic labels), time by segment'),
    ('R_c047', R7, '[C047] Pipeline-code report (synthetic labels), time by segment'),
    ('R_c084', R7, '[C084] First-round report, run table'),
    ('R_c085', R7, '[C085] First-round report, run table'),
    ('R_c086', R7, '[C086] First-round report, run table'),
    ('R_63', R7, 'The policy stage was registered to run once on the real labels, and a rerun must be recorded with its reason'),
    ('R_src133', R7, '[C133] cl231_policy_stage_real_run/REPORT_CL231.md'),
    ('R_src129', R7, '[C129] cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md'),
    ('K_same', C133, '`add_main` 与 `loso_main` 的 `actions/G_direct_s{20261006,20261007,20261008}.csv`'),
    ('K_cfg', C133, '`device` cuda'),
    ('K_seed', C133, '| 策略 | 系统 | 外折 | outer_seed / final_seed |'),
    ('A_rng', C129, '`core.py` 按每次拟合重建随机流'),
    ('A_eq', C129, '既有输出按 v1.1 的同输入、同平台逐字节相同要求验收'),
    ('U_3', C11, '零档种子数送问询'),
    ('U_sig', C11, '第 3 条的“同意”不是登记补充说明的签字'),
    ('U_open', C11, '比的是哪个量、真实运行那一侧用已存的数还是在同一批里重跑'),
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
