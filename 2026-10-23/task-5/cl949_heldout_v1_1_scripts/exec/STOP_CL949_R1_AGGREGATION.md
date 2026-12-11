# CL949 第 0 步停止记录

级别 1 - 脚本和演练尚待执行。重新明确 R1 验收参照后可继续。
Action: none

## 第 0 步核对

1. 本机派发 SHA-256 与负责人提供值一致，相邻 CLAIMS 记录同一摘要、末行为 `RESULT: PASS`。派发声明中 11 项本机 SHA 或执行摘要全部匹配。版本页列出的 v1.0 与位移补充文本摘要也与派发绑定相同。[C01][C02][C03][C04][N01]
2. M5 日级统计入口的引用已对上。v1.0 §4.2 引 `cl162_policy_pipeline_code/code/cl162/report.py` 的历史报告器与 `stat_inference.py` 的 `analyze_effect`。该报告器的加载函数校验 `STAT_INFERENCE_SHA256`。其完整值与派发 C10、CL900 的加载入口以及实际 `stat_inference.py` 摘要一致。v1.0 §4.3 另行规定双向聚类公式与回退，尚未执行聚类计算。[C05][C06][C07][C08][C09][N01]

## R1 的验收冲突

3. CL949 §4 P2 要求三系统平均的两个份额与 CL900 JSON 相等。位移补充文本 §2 的「权重与报告口径」规定份额取三个系统各自份额的算术平均，窗口数按系统顺序并列。CL900 在平均行分别求分子与分母的平均后相除，窗口数为算术平均。两种平均口径适用于不同交付。[C10][C11][C12][C13][C14]

使用绑定的 CL900 JSON，`compare_r1_reference.py` 仅复算 S-PI-med 位移最高组两种汇总方式。下表为无单位的小数，区别来自冻结定义和已存参照，未执行 R1 或改写验收。[C12][C15][C16][N01]

| 量 | 按冻结 v1.1 复算 | CL900 存值 | 冻结口径减存值 |
| --- | --- | --- | --- |
| 权重份额 π′ | 0.203680555803036 | 0.203680428683515 | +0.000000127119520 |
| 位移份额 σ′ | 0.606890250572934 | 0.607163945912622 | −0.000273695339688 |

4. P3 另有一处验收文字需要明确。派发要求七项各用原文指定的负例。补充文本 §6 第 3 项规定假组抽取和封存，第 6 项规定描述性安慰剂重算并明确「不设通过线」；这两项没有指定负例。[C17][C18][C19][N01]

按派发 §0 的原文冲突条款停下。需要明确 R1 平均行是否按 CL900 原口径验收，同时让生产模块遵守 v1.1 的报告定义；也请明确第 3、6 项各需哪一个替身失败情形。五个生产模块、验收计划及 R1/R2 演练均未启动。无 241 SSH、CL247 逐窗收益读取、访问日志追加、真值或留出集访问。[C01][C10][C15][C17][N01]

## 前提清单与命令扫描

| 角色 | 文件或范围 | 对应内容 |
| --- | --- | --- |
| 前提 | CL949 派发与相邻 CLAIMS；声明中的 11 个本机绑定 | 陈述 1、3、4，摘要、验收和停报规则 |
| 前提 | v1.1 版本页及位移补充文本；v1.0 §4.2–4.3 | 陈述 1–4，组成、汇总口径、统计引用和七项核对条款 |
| 前提 | `report.py` 的加载函数、`stat_inference.py` 摘要、CL900 统计调用点及其绑定辅助脚本 | 陈述 2，M5 日级程序身份 |
| 前提 | CL900 报告、结果 JSON、计算脚本；本机对照脚本与 `records/r1_aggregation.txt` | 陈述 3，参照值来源、计算方式与原始结果 |
| 工具 | research-core、提交检查 v5 | 执行与留档 |
| 未取得 | 生产模块、接口说明、验收计划、R1/R2 回执 | 停在第 0 步 |

Codex 手工扫描覆盖本会话的本机命令及补丁。作业仅在 CL949 的 exec 内写入诊断脚本、输出和停止记录及回执。未使用子代理，未向远端发送请求。[C15][C16][N01]

```claims
C01 | sha | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 613dc5a4a7d40fa95926d73d4f548daf2babea305969609a2137344dfd0e7c6f
C02 | output | T5\cl949_heldout_v1_1_scripts\CLAIMS_DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.txt | regex ^RESULT: PASS$ | exactly 1
C03 | output | T5\cl949_heldout_v1_1_scripts\CLAIMS_DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.txt | regex ^draft sha256 after fill: 613dc5a4a7d40fa95926d73d4f548daf2babea305969609a2137344dfd0e7c6f$ | exactly 1
C04 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
C05 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 103 | contains "cl162_policy_pipeline_code/code/cl162/report.py:67–74、241–245"
C06 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 15 | contains "STAT_INFERENCE_SHA256"
C07 | line | T5\cl900_excess_over_displacement_bands\exec\excess_displacement.py | 109 | contains "load_stat_inference(registered.CODE / 'inputs/stat_inference.py')"
C08 | sha | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C09 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 42 | contains "hashlib.sha256(data).hexdigest() != STAT_INFERENCE_SHA256"
C10 | line | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 41 | contains "位移最高组的窗口数、两个份额"
C11 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 42 | contains "可显示的份额与效率取三个同名系统值的算术平均"
C12 | sha | T5\cl900_excess_over_displacement_bands\exec\RESULTS_CL900.json | 964f38de99f92ded95f75e06a20abc04fa6bc73b4616a5119b1dde221155cff8
C13 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 12 | contains "均为平均分子除以平均分母"
C14 | line | T5\cl900_excess_over_displacement_bands\exec\excess_displacement.py | 180 | contains "entry = render_ratios({k: means(e[k] for e in entries) for k in keys})"
C15 | sha | T5\cl949_heldout_v1_1_scripts\exec\compare_r1_reference.py | 7dc6892f74fd27877fdb0383409035b00cfd034e53734b963a4942b4561706e9
C16 | sha | T5\cl949_heldout_v1_1_scripts\exec\records\r1_aggregation.txt | 671e456fe3c3b3fcb2117d33dad322fb4ae502ccb4d32bd7d0ffb76d446c4b41
C17 | line | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 42 | contains "后者是补充文本在该项下写明的应失败情形"
C18 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 89 | contains "假组 200 次，成员封存"
C19 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 99 | contains "它是描述，不设通过线"
N01 | nocode | 操作范围、接收和暂停事实及尚未执行项
```
