"""CL713: line numbers for every citation in PRE_SEND_REVIEW_CL713.md, read by script (dispatch section 1 item 2: "审查文件里引
源文件行号时由脚本读出"). A phrase must occur on exactly one line of its file. Writes JSON + text.
Tags follow the packet's section 7: C067 REPORT_CL131_B, C068 ledger.py, C071 stage-2 amendment, C073 CODE_FREEZE_CL286,
C074 noise addendum 01, C075 held-out round-2 registration, C076 Wayformer plan candidate 2, C078 rulings 08:52.
Derived from cl703_planted_signal_consultation/records_r7/cite_lines_r7.py: citation list replaced.
usage: python -I -B cite_lines_cl713.py <new json> <new txt>
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PK = 'cl713_batch_position_consultation/PACKET_BATCH_POSITION_r1.md'
C067 = 'cl131_post_seed2_tools/REPORT_CL131_B.md'
C068 = 'cl131_post_seed2_tools/tools/cl131/ledger.py'
C071 = 'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md'
C073 = 'cl286_noise_controls_execution/amendment02/authority/CODE_FREEZE_CL286.md'
C074 = 'cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md'
C075 = 'cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md'
C076 = 'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md'
C078 = 'cl685_design_r8_handoff/RULINGS_2026-11-28_0852_three_items.md'
CITES = [  # (id, file under T5, phrase)
    ('P_128', PK, 'The formal development ledgers of the three systems used batch size 128 (our description)'),
    ('P_signed', PK, 'The signed plan of the second model carries the same two lines'),
    ('P_repeat', PK, 'So repeating the formal batching reproduces the formal ledger bit for bit'),
    ('P_rbatch', PK, 'sit at many batch positions in batches of many sizes'),
    ('P_notmeas', PK, 'Not measured (our description of the record as far as we have read it)'),
    ('P_shift', PK, 'A deviation on the original-input row therefore shifts all gains of the window by the same amount'),
    ('P_sizes', PK, 'the largest single-coordinate differences measured are at the 0.1 mm scale'),
    ('P_winner', PK, 'the median gap between the best and the second-best action is quoted in [C022]'),
    ('P_cross', PK, 'Registered cross-seed readings: [C015][C016]'),
    ('P_hyp', PK, 'A hypothesis raised inside the project, untested'),
    ('P_later', PK, 'For later models the owner has ruled (our description)'),
    ('P_third', PK, 'For the third model the choice between one action per batch and batched forwards is open'),
    ('P_tool', PK, "every shard stores each action's output with its identity"),
    ('P_q1', PK, 'grouped by what (position, batch number, action type, slot, system)'),
    ('P_q4', PK, '(b) readings near zero, (c) cross-seed agreement readings'),
    ('P_c004', PK, "a window's output depends only on (window, batch size,"),
    ('L_env', C068, 'checkpoint, environment) - a resumed run reproduces an uninterrupted one'),
    ('L_dir', C068, 'was written with another header (checkpoint/cache/batch/tools); use a new dir'),
    ('B_tput', C067, '| 64 | 36.1 | 335 |'),
    ('B_nonmono', C067, '吞吐随批大小不单调'),
    ('A_h', C071, '1. **H 的窗口级一致性**'),
    ('A_sel', C071, '4. **选择器的迁移**'),
    ('F_rows', C073, '同一批形下结果逐位可复现'),
    ('F_dist', C073, '| 20261006 | 1.48e-5 | 0.00150 |'),
    ('F_frames', C073, '差值集中在打分不用的后 30 帧'),
    ('F_modes', C073, '各窗最大差值多落在概率最低的两个模态'),
    ('F_top', C073, '它们都是末批只有 6–28 行的窗'),
    ('F_stop', C073, '"不远小于 1 mm 即在冻结前停"的条件不成立'),
    ('N_batch', C074, '同一窗口的抽取按 q 的顺序连续装批'),
    ('H_conc', C075, '均值从 +5.118 降到 +0.264 mm'),
    ('W_cand', C076, '本文件为第二份冻结候选稿'),
    ('W_128', C076, '两颗均须 batch 128、full store、highest 与确定性'),
    ('W_delta', C076, 'Δ = 3.185 mm (1% of development native error'),
    ('R_tput', C078, 'Wayformer 的单样本前向吞吐与 MTR 的一并测'),
    ('R_open', C078, '评估装批在单样本前向与批量前向之间选哪个，他没有定，等吞吐读数'),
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
