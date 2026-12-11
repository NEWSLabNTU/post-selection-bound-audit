"""CL703 r7: line numbers for every citation in PRE_SEND_REVIEW_CL703_r7.md, read by script (dispatch section 2 item 2: "行号由
脚本读出"). A phrase must occur on exactly one line of its file. Writes JSON + text.
Tags follow packet r7: C126 = stage-2 amendment, C129 = addendum 04, C130 = policy-stage registration, C133 = REPORT_CL231,
C134 = rulings of 11-17, C135 = REPORT_CL244, C136 = REPORT_CL259, C137 = held-out round-2 registration, C138 = protocol v0.70 draft.
Derived from records_r3/cite_lines_r3.py (e1539a05): citation list replaced; anchor option dropped (not needed).
usage: python -I -B cite_lines_r7.py <new json> <new txt>
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PK = 'cl703_planted_signal_consultation/PACKET_PLANTED_SIGNAL_r7.md'
C129 = 'cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md'
C130 = 'cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md'
C133 = 'cl231_policy_stage_real_run/REPORT_CL231.md'
C134 = 'cl238_post_policy_rulings_and_B/RULINGS_2026-11-17_0931_0933_venue_and_AB.md'
C135 = 'cl244_correction_cheap_spi_ensemble/REPORT_CL244.md'
C136 = 'cl259_direction_prior_selection_controls/REPORT_CL259.md'
C137 = 'cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md'
C138 = 'cl70_stage2_protocol/STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md'
CITES = [  # (id, file under T5, phrase)
    ('P_c008', PK, 'the conservative factor mentioned in that line was later ruled not applicable [C008]'),
    ('P_purpose', PK, 'The paper will report what the registered selection policies realised against the hindsight headroom'),
    ('P_grank', PK, 'G_rank is an exploratory pairwise-ranking variant of G_direct'),
    ('P_32', PK, 'Two diagnostics of G_direct were registered before the real-label run and were run with it [C051]'),
    ('P_hdel', PK, 'best deletion [C063]'),
    ('P_pdel', PK, 'P_del: windows acted on [C077]; mean predicted score [C078] against mean realised gain [C079]'),
    ('P_scales', PK, 'Reference scales of the oracle layer, system 2'),
    ('P_shared', PK, 'took 8 h 43 min on a shared server'),
    ('P_5intro', PK, 'None of them uses the first-round pipeline'),
    ('P_cmed', PK, "the native prediction is shifted by the median signed error of the window's ego-speed decile"),
    ('P_s', PK, 'it needs one forward per legal swap'),
    ('P_sel', PK, 'These arms were selected among variants on the same development days'),
    ('P_closed', PK, 'New development-set experiments on the selection-versus-one-forward-correction line were closed by the owner [C093]'),
    ('P_mech_src', PK, 'the path of that file is refused by our claims checker, so it is not excerpted'),
    ('P_mech', PK, "with another day's error of the same speed stratum substituted for the window's own, 78% of the hindsight headroom is still extracted"),
    ('P_mech_abs', PK, "G_direct's scores have within-window rank correlation near zero with the absolute size of the gains as well"),
    ('P_61', PK, 'Non-claims of the policy-stage registration: [C094][C095][C096][C097][C098][C099]'),
    ('P_c102', PK, 'Reading table of the stage-2 protocol of record (a draft that the frozen registrations cite)'),
    ('P_62a', PK, 'the first-round result is reported as registered, and policies are not retried on the development set in order to pass [C106]'),
    ('P_62b', PK, 'the correction reference C-med is not used as the sensitivity control'),
    ('P_62c', PK, 'the sensitivity statement has to rest on more than the headroom and the band half-widths'),
    ('P_rerun', PK, 'The policy stage was registered to run once on the real labels, and a rerun must be recorded with its reason'),
    ('P_heldout', PK, 'No held-out data may be read by this control.'),
    ('P_further', PK, 'the first-round policies are registered for the second and planned for the third'),
    ('P_k31', PK, 'For them the plan is to specify the control before their development-set policy results exist'),
    ('P_conds', PK, 'The label source of the control, the definition of signal size, the levels, the signal forms, the policies it is run on, and what is read from it are all open'),
    ('P_q1', PK, 'fully synthetic noise as in section 3.1, the real gains with the signal added'),
    ('P_q6', PK, 'Does the design you recommend use the stored real development gains of the first predictor in any way?'),
    ('P_q6b', PK, 'If it does not: what does the control then leave open about the real-label result?'),
    ('P_label', PK, 'Pipeline-code report (synthetic labels), feature-table list'),
    ('G_grank', C130, '**探索项：成对排序损失 G_rank**'),
    ('A4_time', C129, '外部时间戳须早于真实标签表解锁'),
    ('R_gpu', C133, '**同卡（GPU1）进程**'),
    ('V_dev', C134, '这是对已登记规则的偏离，发生在看到策略阶段结果之后'),
    ('V_scope', C134, '偏离的范围只限于**投稿目标**'),
    ('P70_10', C138, 'dev 阶段若无策略过阳性对照、或确认族中没有 θ 达到精度，论文目标降为 workshop/preprint，改口径不救'),
    ('K_best', C135, 'C-best = C-med|P10（三系统平均嵌套 U 最大）'),
    ('D_donor', C136, '| S_donor(F0) | +4.381 [+1.814, +6.949]'),
    ('D_perm', C136, '| S_perm(F0) | -0.445 [-1.214, +0.324]'),
    ('D_sperm', C136, '| S(F0) − S_perm(F0) | +8.065 [+4.974, +11.156]'),
    ('D_e7', C136, '| E7 | S(F0) − S_donor(F0) | +3.239 [+0.856, +5.622]'),
    ('H_sel', C137, '同一批 dev 天上，N6 是六个一次前向变体 N1–N6 中收益最高者'),
    ('H_once', C137, '之后才接入标签，只读一次'),
    ('H_cmed', C137, '在训练侧可替换窗口内按自车速度十分位，以窗口等权取有符号原生误差轨迹逐时刻、逐坐标的中位数'),
    ('H_s', C137, '以 λ 倍 F0 岭预测残差为先验，为本窗全部合法替换打分'),
    ('H_m2', C137, '用同 P3 速度层、不同车日、按速度排序键取秩近邻的首个供体之 r̂ 替代本窗预测'),
    ('H_conc', C137, '把 2,206 个非零窗口中加权贡献最大的 67 窗置零、保持分母，均值从 +5.118 降到 +0.264 mm'),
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
