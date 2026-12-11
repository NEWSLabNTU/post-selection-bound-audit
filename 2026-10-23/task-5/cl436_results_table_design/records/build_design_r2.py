"""Create a new design version while preserving the first delivery."""

from pathlib import Path


out = Path(__file__).resolve().parents[1]
original = (out / "DESIGN_CL436_RESULTS_TABLES.md").read_text(encoding="utf-8")

changes = {
    "# CL436 WOMD 结果表设计草案": "# CL436 WOMD 结果表设计草案 r2",
    "供统筹复核。": "本版取代 DESIGN_CL436_RESULTS_TABLES.md，供统筹复核。第二次裁定恢复修订并细化第 145 行与发布白名单。[C14]",
    "FIELD_INDEX_CL436.md": "FIELD_INDEX_CL436_r2.md",
    "records/ACCEPTANCE_PLAN.md": "records/ACCEPTANCE_PLAN_r2.md",
    "records/SESSION_SCAN.txt": "records/SESSION_SCAN_r2.txt",
    "发现候选输出字段的两处呈现风险，见 §5。": "候选输出字段的发布口径和访问前差异见 §5。",
    "同动作分母全部可替换；native change 含 L_w=0，mm": "同动作分母全部可替换；排除数、用来遮蔽的可替换支持、全体重抽框分别展示；native change 含 L_w=0，mm",
}
for old, new in changes.items():
    original = original.replace(old, new)

lines = []
for line in original.splitlines():
    if line.startswith("1. **发布字段。"):
        line = ("1. **发布字段。** 见同目录 PUBLICATION_FIELD_ALLOWLIST_r2.md。"
                "四组分散行各用适用的候选 G 级叶子，先核身份、对应记录和支持，再做发布判断。"
                "缺入口、冲突或分类未知时待核，保留原因。版面汇集只采已验证的记录。[C03][C12][C13][C14]")
    if line.startswith("2. **N2 排除支持。"):
        line = ("2. **N2 排除支持。** 145 按 seed×ε 分列全体重抽框、可替换支持与排除事件数。"
                "从同一块的 H_vs_Hprime_spearman_support 核可替换场景数。"
                "D_agreement_exclusions.support 是全体重抽框。零排除为有效计数；"
                "支持未知扣住 A98，并写原因。全体大于四且可替换为四时隐藏 A98，"
                "可替换为五且排除为零时保留零并按身份和可用性决定是否列 A98。"
                "候选仍按 n 作 addendum_cell 遮蔽，交执行线在访问前处置。[C03][C12][C14]")
    lines.append(line)
closing = lines.pop()
lines.append("C14 | sha | RULING_CL436_TABLE_REVISION_02.md | 175727fa042c899824a29f71cd284a86715abadeeb11302da4fd5f0d5d06ae15")
lines.append(closing)
with (out / "DESIGN_CL436_RESULTS_TABLES_r2.md").open("x", encoding="utf-8", newline="\n") as result:
    result.write("\n".join(lines) + "\n")
