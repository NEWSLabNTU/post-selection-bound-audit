# CL952 三处修订与验收交付

级别 1 - 留出登记 v1.1 脚本与合成演练，可重做。
Action: none

CL952 派发摘要与负责人提供值相符，旁置回执为 PASS。CL949、CL950 v2、把关记录及所引本机摘要、代码位置和探针观察值已核对。修订整套位于 `exec_r2`，原 `exec` 交付保留。[C01][C02][C03][C04][C05][N01]

## 第 7 项闭合

期望端用 `read_after_connection` 读回的成员和份额、同一对评分增量和共同窗口映射复算。V′ 与 V 使用 G′ 和 σ′，V″ 使用 G″ 和 σ″。观察端取生产结果的 V 点值。正常与故障比较均使用 `1e-9 mm`。故障由替身在生产 V″ 时保留 G″、单独换成 σ′，随后将生产结果交给同一核对函数。[C01][C06][C07][C08][C09]

| 情形 | 量 | 观察点值（mm） | 封存参照（mm） | 观察判断 | 期望判断 |
| --- | --- | --- | --- | --- | --- |
| 正常 | V′ | −2.514162929746 | −2.514162929746 | 通过 | 通过 |
| 正常 | V″ | 1.712528770139 | 1.712528770139 | 通过 | 通过 |
| 正常 | V | 0.391783756851 | 0.391783756851 | 通过 | 通过 |
| V″ 生产误用 σ′ | V′ | −2.514162929746 | −2.514162929746 | 通过 | 通过 |
| V″ 生产误用 σ′ | V″ | 2.708450423518 | 1.712528770139 | 失败 | 失败 |
| V″ 生产误用 σ′ | V | 0.391783756851 | 0.391783756851 | 通过 | 通过 |

## 三级权重与合并位

在生成几何及份额前，从 `Windows.series` 所用的车日与录制身份复算 α。逐窗比较以复算权重为相对差分母，容差 `1e-12`。不符按输入完整性失败处理，明细写入每系统的私有 `weight_check`，外部仍只返回一个布尔合并位。[C01][C08][C10][C11][C12]

| 合成情形 | 合并位观察 / 期望 | 标准输出观察 / 期望（字节） | 标准错误观察 / 期望（字节） |
| --- | --- | --- | --- |
| 三级权重和映射一致 | True / True | 0 / 0 | 0 / 0 |
| 全部 S 弃权，输入有效 | True / True | 0 / 0 | 0 / 0 |
| 仅一系统改用窗口等权，映射相同 [C08] | False / False | 0 / 0 | 0 / 0 |

错误权重替身的私有件检测到输入完整性失败及逐窗不符明细，两项均为观察 True、期望 True。P4 旧负例沿用对手写公开对象的回执检查；植入成员数后拒绝属于该对象核对。[C08][C13][N01]

## 80% 分点并列

六个出手窗的替身经过原生产 `group_geometry`。分点为 4 mm，恰等于分点的窗口入组观察为 False、期望为 False。生产成员数为 1；仅把比较改为包含等号时成员数为 2，对照的观察／期望为 2／1，按期望报不等。生产分组文件原样保留。[C01][C08][C14][C15]

## R2 重跑与 R1 沿用

R2 在新版验收计划记录摘要后，于本机用合成数据整套重跑，墙钟 3.9845 秒、退出码 0。旧的第 1–5 项负例均检出；第 3 项 200 组逐组重现；第 6 项 200 次中 200 条有限、排除零比例为 0；零分母分支为 200 次、0 条有限、比例 NA。P5 的独立流摘要匹配，推进其他流后的摘要不同，零方差聚类走不可用分支。[C08][C16][C17][N01]

R1 沿用原结果。比较脚本从原入口三行导入的 13 个绑定开始，沿同模块与跨模块的名字引用检查。入口及 34 个可达源码绑定共 35 项逐字节一致，包含 `Windows` 整个定义、分组与聚合函数、带函数及其辅助函数，以及 `postlabel.close`。两版逐项 SHA-256 和结论见 `records/R1_SOURCE_COMPARISON.json`。两目录 `R1.json` 摘要一致。本轮没有 SSH、逐窗收益读取、真值读取、留出集访问或访问日志追加。[C01][C18][C19][C20][C21][N01]

## 四个生产文件摘要

| 文件 | 原 `exec` SHA-256 | 修订 `exec_r2` SHA-256 |
| --- | --- | --- |
| displacement.py | `7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6` [C14] | `7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6` [C15] |
| prelabel.py | `2e6e55c29c282ad94aaed242000a0adba51106df90a8cc492b478495e7a1551f` [C10] | `0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1` [C11] |
| postlabel.py | `9e8d8509fe1a2ce113c4a19d32494961c78ff00ee3af970def61c94c6152e6ba` [C06] | `1fadad15f1484a50f25398e8a6526c50421d8c8a0f6b29f04455ed8b0ff2eb66` [C07] |
| bands.py | `9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e` [C22] | `9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e` [C23] |

## 前提清单与交付

| 角色 | 文件 | 对应内容 |
| --- | --- | --- |
| 前提 | CL952 派发与回执、把关记录、原探针输出、CL949 与 CL950 派发、核对纪律 | 修订范围和故障来源 |
| 前提 | 原 `exec` 的生产模块、R1 入口和结果、R2 演练、接口、验收计划和 P4 回执 | 原版、R1 比较范围与 P4 沿用 |
| 前提 | 新 `exec_r2` 的生产模块、R1 入口、R2 脚本与新验收计划 | 修订与实测输入 |
| 前提 | `records/R2.jsonl`、`records/R2.runtime.txt`、`records/R1_SOURCE_COMPARISON.json` | 所列观察值、用时与 R1 沿用依据 |
| 工具 | research-core、本机 Python、提交检查 v5、已绑定统计模块与源码扫描读取的两份本地定义 | 执行和核对 |

接口说明更新了权重失败的私有字段和 `check_closure` 的入参。两路演练与报告文件均留在 `exec_r2`，后续接入以审查方的把关为准。首次提交检查指出权重故障表格行缺标签，已补该行的 C08，首份回执保留。Codex 手工扫描范围为本轮本机命令、补丁和两份核对脚本。文件写入限新目录；临时清理由合成演练的私有临时目录管理。未用子代理。[C09][C19][C24][N01]

```claims
C01 | sha | T5\cl952_gate_cl949_delivery\SUPPLEMENT_CL952_TO_CL949_CHECK7_AND_WEIGHTS.md | 4ba9f73d95b49ddea63887f3f594d8abcc2e6c8c3e0332cf9b635ac61e68908c
C02 | output | T5\cl952_gate_cl949_delivery\CLAIMS_SUPPLEMENT_CL952_TO_CL949_CHECK7_AND_WEIGHTS.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 613dc5a4a7d40fa95926d73d4f548daf2babea305969609a2137344dfd0e7c6f
C04 | sha | T5\cl950_keyan2_supplement_cl949_r1_p3\SUPPLEMENT_CL950_TO_CL949_R1_AND_P3_v2.md | 6975eac835b558d57bb6471d3500d93f7a6b0dd7ddeaef09e2d5dec6396f73b0
C05 | sha | T5\cl952_gate_cl949_delivery\GATE_CL952_CL949_DELIVERY.md | 89dd795ccc5ad8e7412471afd80e12431b7b7d136ff501fa314846d4b3d61d05
C06 | sha | T5\cl949_heldout_v1_1_scripts\exec\postlabel.py | 9e8d8509fe1a2ce113c4a19d32494961c78ff00ee3af970def61c94c6152e6ba
C07 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\postlabel.py | 1fadad15f1484a50f25398e8a6526c50421d8c8a0f6b29f04455ed8b0ff2eb66
C08 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\records\R2.jsonl | 76ba29d35cbeee358561faf2aee479a7fc5f131ac3ffc2b0189b453b0e720912
C09 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\run_r2.py | 7225fd4df4cfbaef59e67f82cee2fffc0ba7541a36e795751f1dbabe38ad7eb9
C10 | sha | T5\cl949_heldout_v1_1_scripts\exec\prelabel.py | 2e6e55c29c282ad94aaed242000a0adba51106df90a8cc492b478495e7a1551f
C11 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\prelabel.py | 0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1
C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "录制内窗口等权"
C13 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\records\P4_CL949.txt | cc3a0887eb1d664ec0a540061c48ea014022b59e076d7392a27aab18ca294030
C14 | sha | T5\cl949_heldout_v1_1_scripts\exec\displacement.py | 7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6
C15 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\displacement.py | 7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6
C16 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\ACCEPTANCE_PLAN.md | 0be0eecbb85e659dd8694e30da86e3302339cec036d306daa36df8487011fc46
C17 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\records\R2.runtime.txt | 4cb1afa17690b0341d58a7d3bf0c0d1f8652e93c82f92fa5931b0f2c0f6caf1a
C18 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\records\R1_SOURCE_COMPARISON.json | 9ec01c395557854d6ce20dbde13463d2cc54e12c9c0568f68ef73bce91b3bff3
C19 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\compare_r1_functions.py | a4df149ff86bd4886932c8cb8e700820e62265634ce091cd934365f22e1539d5
C20 | sha | T5\cl949_heldout_v1_1_scripts\exec\R1.json | 2f5be56b3cf6c4811b959b43f76adf174b748bb12ccc4167b1194d7432cc6646
C21 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\R1.json | 2f5be56b3cf6c4811b959b43f76adf174b748bb12ccc4167b1194d7432cc6646
C22 | sha | T5\cl949_heldout_v1_1_scripts\exec\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C23 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C24 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\INTERFACE.md | d079a4fdc2a90978bad9d927de18d1cfe8ad72b475bb354f97b5fb88b1ab41a0
C25 | output | T5\cl949_heldout_v1_1_scripts\exec_r2\records\R1_SOURCE_COMPARISON.json | regex ^  "all_equal": true$ | exactly 1
N01 | nocode | 执行范围和验收、交付记录
```
