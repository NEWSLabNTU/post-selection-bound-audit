"""CL689 r4: line numbers for every source citation in PRE_SEND_REVIEW_CL689_r4.md, read by script (supplement 01 section 2:
"审查文件里引源文件行号时由脚本读出，不手数"). Each phrase must occur on exactly one line of its named file; writes JSON + text.
usage: python -I -B cite_lines_r4.py <new json> <new txt>
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
CITES = [  # (id, file under T5, phrase)
    ('W13a', 'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', '评估使用同一 2,915 个 dev 锚点'),
    ('W13b', 'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', '留出侧同一 243 段录制'),
    ('W73', 'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', '在 confirmation 独立重复已登记的 H_d/U_d 表'),
    ('W85', 'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', '城市分层学生化日带'),
    ('W142', 'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', '本轮冻结的是 R 的留出问题'),
    ('H74a', 'cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md', '并存的原四参数族'),
    ('H74b', 'cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md', '有限点且两带均可用时按 Stage 2 判读'),
    ('P28', 'cl689_direction_reading_consultation/PACKET_DIRECTION_READING_r4.md', 'First round (development set).'),
    ('P29', 'cl689_direction_reading_consultation/PACKET_DIRECTION_READING_r4.md', 'Second round (held-out set).'),
    ('P44', 'cl689_direction_reading_consultation/PACKET_DIRECTION_READING_r4.md', 'q the multiplier printed beside it'),
]
out_json, out_txt = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
if out_json.exists() or out_txt.exists():
    print('STOP: output exists')
    sys.exit(2)
result, rows = {}, []
for cid, rel, phrase in CITES:
    hits = [n for n, s in enumerate((T5/rel).read_text(encoding='utf-8').splitlines(), 1) if phrase in s]
    result[cid] = dict(file=rel, phrase=phrase, lines=hits)
    rows.append('%s | %s | %r | lines %s | %s' % (cid, rel, phrase, hits, 'UNIQUE' if len(hits) == 1 else 'NOT UNIQUE'))
out_json.write_text(json.dumps(result, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
out_txt.write_text('\n'.join(rows) + '\n', encoding='utf-8')
print('\n'.join(rows))
