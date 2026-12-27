from pathlib import Path
H = Path(__file__).resolve().parent
p = H / 'DRAFT_WALK_HELDOUT.md'
s = p.read_text(encoding='utf-8')
pairs = [
    ('- **两份来件有一处不一致：** Wayformer 补充计划写“无逐动作 FDE 长期副本” [C31]，候选稿要逐动作三秒终点误差 [C32]。我按候选稿准备，请在口径页写明 [N04]。',
     '- **三秒终点误差照留：** 负责人 13:43 已同意留四个指标的逐动作误差 [C78][C79]，候选稿第三节列的第四个就是它 [C32]。Wayformer 补充计划里“无逐动作 FDE 长期副本”那一句 [C31] 对 MTR 不套用，请在口径页写明 [N04]。'),
    ('2. 逐动作三秒终点误差存不存；严格数值界做不做（第四节）。', '2. 留出账本的严格数值界做不做（第四节）。'),
]
for a, b in pairs:
    assert s.count(a) == 1, a[:40]
    s = s.replace(a, b)
p.write_bytes(s.encode('utf-8'))
b = H / 'build_walk_heldout.py'
t = b.read_text(encoding='utf-8')
k = "FACTS = E / 'eval_4090_118_20261212/records/score_gates_facts_08.txt'\n"
assert t.count(k) == 1
t = t.replace(k, "c.line('C78', OWN / 'OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt', '我建议留逐窗逐动作的标量误差（四个指标）')\nc.line('C79', OWN / 'OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt', '同意，我们要出更多对论文和实验有价值的正式出数')\n" + k)
b.write_bytes(t.encode('utf-8'))
