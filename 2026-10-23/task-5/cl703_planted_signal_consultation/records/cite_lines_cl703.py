"""CL703: line numbers for every citation in PRE_SEND_REVIEW_CL703.md, read by script (dispatch section 1 item 2: "审查文件里引源文件
行号时由脚本读出"). A phrase must occur on exactly one line of its file; when a row repeats across per-policy tables, an anchor is
given and the first hit after the anchor line is taken (all hits are reported). Writes JSON + text.
Derived from cl689 records_r4/cite_lines_r4.py (2d07d2a9): citation list replaced; anchor option added.
usage: python -I -B cite_lines_cl703.py <new json> <new txt>
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PK = 'cl703_planted_signal_consultation/PACKET_PLANTED_SIGNAL_r2.md'
C61 = 'cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md'
C63 = 'cl162_policy_pipeline_code/REPORT_CL162.md'
C64 = 'cl231_policy_stage_real_run/REPORT_CL231.md'
C65 = 'cl693_wayformer_amendment_02_draft/u_bands_cl693_run1.txt'
CITES = [  # (id, file under T5, phrase, anchor or None)
    ('P_title', PK, 'whose registered policies realised no gain', None),
    ('P_abstain', PK, 'or abstains (gain 0)', None),
    ('P_op', PK, 'the registration calls it an operational reference', None),
    ('P_runtime', PK, 'One full-scale run of all policies took 3 h 08 min', None),
    ('P_limits', PK, 'This test used one signal strength', None),
    ('P_smooth', PK, 'one smooth form in four feature columns', None),
    ('P_noise40', PK, 'independent Gaussian noise of standard deviation 40 mm per action', None),
    ('P_means', PK, 'Three-system means and nominal 98.75% bands', None),
    ('P_headroom', PK, 'The mean hindsight headroom on one system is about 64 mm', None),
    ('P_heavy', PK, 'Real gains are heavy-tailed and clustered by window and day', None),
    ('P_median', PK, 'a window has a median of several hundred candidate actions', None),
    ('P_k31', PK, 'For the second and third predictor (K = 31)', None),
    ('P_q2', PK, 'comparable with Delta and with the realised gains in section 4', None),
    ('P_q4', PK, 'is a harder form needed, and what is a suitable negative form', None),
    ('P_q5', PK, 'what may the paper write about the real-label result in section 4', None),
    ('B_gd', C65, 'systems_with_upper_at_or_above_DELTA=[2, 3]', None),
    ('B_hcv', C65, 'systems_with_upper_at_or_above_DELTA=[2]', None),
    ('B_total', C65, 'SYSTEM_BANDS_REACHING_DELTA total=3 of 12', None),
    ('R_gd_band2', C64, '[-12.256687380291858, 9.901839850477916]', None),
    ('R_gd_band3', C64, '[-8.469795836413901, 5.301843250481422]', None),
    ('R_hcv_U', C64, '| 1_U | -0.01637370855341815 | 1.6199088450400445', None),
    ('R_hcv_band2', C64, '[-2.761777618202066, 6.001595308282155]', None),
    ('R_own_time', C64, '| R-own | 11-16 13:36:29 – 22:19:19 | 8:42:49', None),
    ('R_add_time', C64, '| R-add | 11-16 22:19:19 – 11-17 03:34:06 | 5:14:46', None),
    ('R_loso_time', C64, '| R-loso | 11-17 03:34:10 – 08:28:23 | 4:54:13', None),
    ('R_load', C64, '负载在 21–140 之间', None),
    ('R_sw_gt', C64, '| share_D>Delta | 0.19499059511663913', None),
    ('R_sw_lt', C64, '| share_D<-Delta | 0.19798903379607297', None),
    ('R_sw_neg', C64, '| share_D<0 | 0.4299368868894324', None),
    ('R_gd_q01', C64, '| 5_quantiles_acted.q0.01 | -527.3497541407706', None),
    ('R_oracle', C64, '| 3_oracle_mean | 57.35374316482015 | 63.99400844873285 | 70.34919138811323 | 63.89898100055541', '#### G_direct'),
    ('R_pred', C64, '| 9_pred_mean_acted | 68.84053271513459', None),
    ('R_real', C64, '| 9_real_mean_acted | -86.71278888200601', None),
    ('G_repl', C61, '**可替换窗口**：评估窗口中 N_w > K 的子集，dev 上 2,455 个', None),
    ('G_zero', C61, '有评估窗口但没有可替换窗口的 vehicle-day 留在全部窗口的均值里，策略收益为 0', None),
    ('G_nw', C61, 'N_w ≤ K 的窗口没有合法替换，策略弃权、收益记 0', None),
    ('G_persys', C61, '每个量按系统分别报，另报三系统的算术平均', None),
    ('G_p7', C61, '## P7. dev 上报告的量', None),
    ('G_p7_9', C61, '9. 所选动作的预测均值对实现均值', None),
    ('S_indicator', C63, '15·z(ho11_speed_last2)·1[z(hi11_speed_last2) > 0]', None),
    ('S_gdel30', C63, 'G_del = 25·tanh(z(ho05_dist_last)) − 10·z(ho11_speed_last2) − 20 + N(0, 30²)', None),
    ('S_hcv0', C63, '| H_cv（调） | 0（三系统都选全弃权）', None),
    ('S_rswap', C63, '| R_swap（精确期望） | −20.34', None),
    ('S_nest', C63, '系统 3 不成立（15.44 对 15.24）', None),
    ('S_same', C63, '真实运行的计算量与 T8 相同（只换标签表）', None),
    ('S_steps', C63, '| G_direct（31 次拟合） | 1,538 s | 1,077 s | 1,482 s |', None),
    ('S_rows', C63, '| `x_oi.npy` | 9faa8ace60be1201 | float64 (1,647,996, 111) |', None),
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
