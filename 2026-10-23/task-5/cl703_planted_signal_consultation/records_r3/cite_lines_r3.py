"""CL703 r3: line numbers for every citation in PRE_SEND_REVIEW_CL703_r3.md, read by script (dispatch section 2 item 2: "行号由
脚本读出"). A phrase must occur on exactly one line of its file; when a row repeats, an anchor is given and the first hit after the
anchor line is taken (all hits are reported). Writes JSON + text.
Tags follow packet r3: C61 = stage-2 amendment, C62 = policy-stage registration, C63 = pipeline-code dispatch, C64 = REPORT_CL162,
C65 = REPORT_CL231.
Derived from records/cite_lines_cl703.py (557da6c1): citation list replaced.
usage: python -I -B cite_lines_r3.py <new json> <new txt>
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PK = 'cl703_planted_signal_consultation/PACKET_PLANTED_SIGNAL_r3.md'
C61 = 'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md'
C62 = 'cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md'
C64 = 'cl162_policy_pipeline_code/REPORT_CL162.md'
C65 = 'cl231_policy_stage_real_run/REPORT_CL231.md'
CITES = [  # (id, file under T5, phrase, anchor or None)
    ('P_untagged', PK, 'Sentences without a tag are our own description of the project and its plans', None),
    ('P_title', PK, 'a planted-signal sensitivity control for a selection-policy pipeline', None),
    ('P_repl', PK, '2,455 of them have a legal swap, and the others count as gain 0 for every policy', None),
    ('P_delta', PK, "Delta is 1% of the predictor's native error on the development set, 3.185 mm [C28]", None),
    ('P_purpose', PK, 'The paper will report what the registered selection policies realised against the hindsight headroom', None),
    ('P_reg', PK, 'Quantities registered for every run include', None),
    ('P_synth', PK, 'tested on synthetic labels generated from the real feature table', None),
    ('P_rows', PK, 'which has 1,647,996 (in-context agent, candidate) rows', None),
    ('P_planted', PK, 'the tuned H_cv abstained everywhere and the random swap read minus 20.34 mm', None),
    ('P_est', PK, 'The same report estimated 3 to 3.5 h for the real-label run', None),
    ('P_form', PK, 'a function of four feature columns that includes one thresholded interaction term', None),
    ('P_noise', PK, '(30 mm for the deletion label, which uses two columns)', None),
    ('P_table', PK, 'Realised gain U per system and as the three-system mean', None),
    ('P_counts', PK, 'Per-system bands with upper end at or above Delta: 3 of 12', None),
    ('P_headroom', PK, 'Mean hindsight headroom of the best swap per window', None),
    ('P_shares', PK, 'Shares of legal swaps with D above Delta, below minus Delta and below 0', None),
    ('P_acted', PK, 'G_direct on the windows where it acted', None),
    ('P_time', PK, 'took 8 h 43 min on a shared server', None),
    ('P_c1', PK, 'The planted control would run on stored development labels that the policy stage has already used', None),
    ('P_k31', PK, 'Two further predictors with a larger context (31 agent slots instead of 14)', None),
    ('P_c2', PK, 'For them the control would be specified before their development labels exist and run on their own gains', None),
    ('P_q1', PK, 'fully synthetic noise as in section 3, the real gains with the signal added', None),
    ('P_q2', PK, 'Say which reference quantity or quantities you would use and why', None),
    ('P_q4', PK, 'is a negative form (one the pipeline must not recover) needed, and if so which', None),
    ('P_q5', PK, 'what may the paper write about the real-label result in section 4, and what may it not write', None),
    ('P_q6', PK, 'Does running it on the already-used development labels count as a new development experiment', None),
    ('P_c28', PK, '保守因子 c 及其规则在策略结果解盲前确定', None),
    ('A_c1', C61, 'c 只出现在 v0.70 §8 的"精度驱动筛选"里', None),
    ('A_c2', C61, '精度筛选不启用（A0），c 没有用处', None),
    ('A_pres', C61, '与 0、Δ 的比较写成"超过／未超过"，不写"显著"，不叫置信区间，不给 p 值', None),
    ('A_b1', C61, '不能说：这个差距全部是"可学而未学到"的', None),
    ('A_b2', C61, '下面四个量与 H̄ 并列报告', None),
    ('G_p10a', C62, '固定 OOF 表上的重抽带不含重新拟合的不确定性，也不处理车辆与日期的依赖', None),
    ('G_p10b', C62, '策略拿不到收益，只说明这个策略族、这组特征（无地图、单次前向）在这个设定下拿不到，不说明 headroom 原则上不可学', None),
    ('R_hdel', C65, '| 3_oracle_mean | 27.708335410948035', None),
    ('R_pdel_pred', C65, '| 9_pred_mean_acted | 413.7596436908994', None),
    ('R_pdel_real', C65, '| 9_real_mean_acted | -94.69183776462629', None),
    ('S_full', C64, '**全量表**（241 `policy_pipeline_v1_0/features/`', None),
]
out_json, out_txt = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
if out_json.exists() or out_txt.exists():
    print('STOP: output exists')
    sys.exit(2)
result, rows, bad = {}, [], []
for cid, rel, phrase, anchor in CITES:
    text = (T5/rel).read_text(encoding='utf-8').splitlines()
    hits = [n for n, s in enumerate(text, 1) if phrase in s]
    if anchor is None:
        chosen = hits[0] if len(hits) == 1 else None
        note = 'UNIQUE' if len(hits) == 1 else 'NOT UNIQUE'
    else:
        starts = [n for n, s in enumerate(text, 1) if s.strip() == anchor]
        after = [n for n in hits if starts and n > starts[0]]
        chosen = after[0] if len(starts) == 1 and after else None
        note = 'FIRST AFTER ANCHOR %r (line %s)' % (anchor, starts) if chosen else 'ANCHOR PROBLEM'
    bad += [] if chosen else [cid]
    result[cid] = dict(file=rel, phrase=phrase, anchor=anchor, all_hits=hits, line=chosen)
    rows.append('%s | %s | %r | hits %s | cited line %s | %s' % (cid, rel, phrase, hits, chosen, note))
rows.append('citations %d; unresolved %s' % (len(CITES), bad))
out_json.write_text(json.dumps(result, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
out_txt.write_text('\n'.join(rows) + '\n', encoding='utf-8')
print('\n'.join(rows))
