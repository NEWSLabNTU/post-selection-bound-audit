# -*- coding: utf-8 -*-
"""Compose the delivery report from the stored run evidence and identify all primary artifacts."""
from pathlib import Path
import hashlib
import json

O=Path(__file__).resolve().parents[1]
R=O/"records"
def data(file):
    return json.loads((R/file).read_text(encoding="utf8"))
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
files=["ACCEPTANCE_PLAN.md","CLAIMS_ACCEPTANCE_PLAN.txt","records/plan_revision.json","ACCEPTANCE_PLAN_r2.md",
       "CLAIMS_ACCEPTANCE_PLAN_r2.txt","records/A_before.json","records/A_after.json","records/A_first.txt",
       "records/B_admission.json","records/B_counts.json","records/B_run.json","records/B_validate_register.txt",
       "records/delivery_check.json","records/delivery_check_r2.json","records/renderer.diff","records/A_render_r2.txt",
       "records/render_after.json","RESULTS_REGISTER.csv","PROBLEMS.md","tables_r2/AutoBot_nuPlan_dev_zh.md",
       "tables_r2/AutoBot_nuPlan_dev_en.md","records/tool_scope_r2.json","records/B_before.json","records/B_after.json",
       "build_register.py","validate_register.py","make_tables_r2.py","records/phase_b.py",
       "../DISPATCH_CL804_CODEX_RESULTS_REGISTER.md","../INSTRUCTION_STEP1_RESULT_SOURCES_r2.md",
       "../CLAIMS_DISPATCH_CL804_CODEX_RESULTS_REGISTER.txt","records/render_before.json"]
a=data("delivery_check_r2.json")
b=data("B_counts.json")
r=data("B_run.json")
ad=data("B_admission.json")
counts=a["session_rows"]
bad=a["affected_sessions"]
n=b["problem_rows"]
plan=data("plan_revision.json")
both=a["tables"]
text=f"""# CL804 结果登记表交付报告 r2

Tier 1 - 登记或表述错误可从已交付的输入清单和原始结果重新核对。
Action: read-only

**1. A 段通过。B 段完成本批登记和有效行制表，全表校验有问题行。** 合成检查 {a['a_matching']}/{a['a_cases']} 项符合计划。收件 {len(counts)} 个会话，登记 {b['rows']} 行。两份表各收录 {b['admitted']} 个单元格。唯一的问题类别为 duplicate_current，共 {n} 行、{a['collision_groups']} 组；两份表均排除了这些行。[C08][C09][C10][C12][C14]

**2. 收件和问题归属。** 表中为提交行数及其中的冲突行数。会话来源与具体行号在 PROBLEMS.md，九组的组合键和成员在 records/delivery_check_r2.json。[C09][C14][C19]

| 会话 | 文件 | 登记行 | 冲突行 |
| --- | --- | ---: | ---: |
"""
    # The table is assembled solely from result records.
for session,rc in counts.items():
    text += f"| {session} | {'、'.join(ad['sessions'][session])} | {rc} | {bad.get(session,0)} |\n"
text+=f"""
**3. 逐行核验。** {b['statuses']['current']} 行标为 current，{b['statuses']['superseded']} 行标为 superseded。按 P6，用记号（缺记号时取中文白话名）、模型、数据集、划分与种子检查重复。验证入口退出 {r['cli_exit_codes']['validate_register']}，原始诊断的 {a['validator_line_count_excluding_summary']} 个行号与问题清单相符。定位或源摘要问题为零。完整登记表保留原状态、读出的原文和问题标记，历史行不进表。冲突行需要来源会话澄清量的身份或提交修订输入。[C10][C11][C12][C14][C18][C19][C29]

**4. 采用的表。** 使用 tables_r2 下的中文表与英文表。独立检查按单元格行号、列头与表内位置复核：中文 {both['zh']['rendered_cells']} 格、英文 {both['en']['rendered_cells']} 格，原文差异、量名差异和遗漏行号均为零。每份表采用源文件中给出的文本和汇总。第一版范围是 AutoBot、nuPlan、dev。[C14][C18][C20][C21][C30]

**5. 输入身份。** B 段涉及 {len(ad['references'])} 个引用源文件。来源目录文件与这些源文件合计 {r['input_files']} 个，前后逐项摘要差异为 {len(r['observed_input_changes'])}。渲染修订前后又对照了同一批输入及登记表。源文件、登记表和修订版计划的身份见保存的快照。[C09][C11][C17][C23][C24][C32]

## 第 0 步和修订记录

**6.** 使用与原派工回执绑定的派工和第 1 步 r2。原验收计划因第 20 行缺少引用被退回。按负责人本次授权另存修订版，差异为新增的五个 ASCII 字节 [C01]（此处方括号内文字指原派工标签）。逆向移除该标签可按字节还原首版。首版与拒绝回执的摘要核对相符。修订版提交检查通过，首次测试前保存了计划与执行文件的摘要，测试后摘要相符。[C01][C02][C03][C04][C05][C06][C07][C29][C30][C31]

**7.** 首次渲染在同一记号下沿用了第一个来源行的白话名，导致两种语言各有 19 个单元格量名与该行提交的文字有别。保存原始诊断、原表和差异文件，另存渲染入口。修订使两个语言的量名和单位共同决定排版行；P6 仍在排版前按原键排除冲突。使用原验收脚本在新合成目录回放成功，随后复核修订版纸面文字与行号。旧 tables 目录作为首轮证据保留。[C13][C14][C15][C16][C17][C27]

后续批次可在 out 下选择同一个新目录，依次运行 build_register.py、validate_register.py 和 make_tables_r2.py，各传入同一个 --output 路径。保留输入前后快照与验证输出。负责人本次授权允许仅涉引用标签、措辞或格式的退回另存修订版、记入交付后继续；需要更改判据、容差或输入时停下报告。[C25][C26][C27][C28][C29]

## 前提文件、产物与调用范围

| 角色 | 文件与用途 | 支撑 |
| --- | --- | --- |
| 前提 | 原派工与回执，第 1 步说明，原计划与拒绝回执，r2 计划和回执，plan_revision.json | 1、6 |
| 前提 | A_before.json、A_first.txt、A_after.json、A_render_r2.txt | 1、6、7 |
| 前提 | B_admission.json、B_counts.json、B_run.json、B_before.json、B_after.json、B_validate_register.txt，以及快照列出的来源文件和原始数值文件 | 1、2、3、5 |
| 前提 | 登记表、问题清单、首轮和修订表、两次 delivery_check 记录、renderer.diff、render_before.json 和 render_after.json | 1、3、4、5、7 |
| 工具 | 三个生产入口、合成测试、快照与复核脚本、phase_b.py、v5 提交检查；工具调用原文与生成关系见 records/tool_scope_r2.json | 1–7 |
| 背景与未读 | NOTES 的范围说明用于识别本批材料。未沿注册和把关引用打开其他研究材料。受保护路径不作结果输入，模拟负例的打开次数记录在 A_first.txt | 1–5 |

索引从此次会话自己的记录提取，含首次停止后续段及本次恢复段。写入集中在 CL804 的 out，包括自建样例、运行记录、程序、报告、清单和表格。未删除或移动文件，未调用子代理或服务器。未生成的正式项目为发生冲突的行对应的表格单元；排除原因已逐行交付。[C08][C12][C19][C22]

"""
paths=[(O/f).resolve() for f in files]
root=O.parents[1]
text+="\n".join(["\x60\x60\x60claims"] + [f"C{i:02d} | sha | T5\\{p.relative_to(root)} | {digest(p)}" for i,p in enumerate(paths,1)] + ["\x60\x60\x60",""])
with (O/"REPORT_CL804_r2.md").open("x",encoding="utf8",newline="\n") as f:
    f.write(text)
print("report_sha256",digest(O/"REPORT_CL804_r2.md"))

