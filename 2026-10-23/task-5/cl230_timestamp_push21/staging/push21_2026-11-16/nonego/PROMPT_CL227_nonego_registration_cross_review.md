# CL227：非自车 oracle 层补充实验登记草稿 v0.2 的跨家族复审（只读，本机）

执行方：Codex（新会话）。审查方派发，2026-11-16；用户同日 12:16 要求登记"严谨清晰，不要有疏漏"，冻结前复审。

`T5` = `D:\Codex\2026-10-23\task-5\`。只写 `T5\cl227_nonego_registration_cross_review\`。

## 背景（只用于定位）

一项预先登记的研究，原登记只评估自车。现在要在看过自车结果之后、在策略阶段解锁真实标签之前，冻结一份非自车的 oracle 层补充实验登记，计算放到策略阶段之后。实施的主要风险在工程：现有工具链（缓存、账本、打分、描述量、跨种子分析）按自车写成，需要改成"指定中心"。登记必须写到执行方不需要自己做任何选择。

## 读这些文件（先逐个重算 SHA，不符就停）

| 文件 | SHA-256 |
|---|---|
| 待审：`T5\cl225_nonego_feasibility\NONEGO_ORACLE_REGISTRATION_v0_2_DRAFT.md` | `777c993d6c6882ee0d906e8b8f461b16bfa8606c357970cffbe9197e1c293426` |
| 用户裁定：`T5\cl225_nonego_feasibility\RULINGS_2026-11-16_1216_three_items.md` | `03876f813ff896f452e479449d381eb560e2435677666fed730341a57f61a598` |
| 可行性检查：`T5\cl225_nonego_feasibility\REPORT_CL225.md` 及其脚本 `s0_readonly_stats.sh` | `a63631045d4d21aff56e5ed423ffe604cf85a1082fc03e86844d7119290f80aa` / `aa5c52c4acb690f7c42531dc61cdf63724232b97e670448b49a7592ce22c153b` |
| 自车工具链说明：`T5\cl131_post_seed2_tools\REPORT_CL131_A.md` | `5b368db303f6a3fc924ad686d847139c6dad8c2a6bfe45aba3db78cf2704d8e8` |
| 自车工具源码：`T5\cl131_post_seed2_tools\tools\cl131\`（尤其 `cache_build.py`、`native_rows.py`、`semantics.py`、`common.py`、`ledger.py`、`scoring.py`） | 开工时记下各文件 SHA |
| 种子 2 无标签运行：`T5\cl135_seed2_formal_labelfree\REPORT_CL135.md` | `0f5ac15aa2dfee736d65f3f20d948a76fdbc5445ab0cfb9ba13969dd08a5d974` |
| B6（非自车前向的先例）：`T5\cl178_b6_ego_vs_nonego\REPORT_CL178.md` 与 `cl178_b6.py` | `4d5ed9573bf6c1bce29da967a948c027e1f1261a7111aca80237b5824125945f` / `ad152d17a84eff6983999817a932c8e1cc4f05a0f99ed749408f31a296bba495` |
| 可加性定义：`T5\cl172_additivity_and_cheap_estimators\REPORT_CL172.md` | `4e71e829470c9b4253ba96df60bed892b9f97afcad91fe2a237e70573ab0df83` |
| 跨种子定义：`T5\cl168_cross_seed_s2_s3\REPORT_CL168.md`、`T5\cl176_cross_seed_additivity\REPORT_CL176.md` | `db732e331bca89b1a605b064d09872137fe3a5ccc28587a1fe0de8ba1f262dce` / `076dcd28ae433d816763fad11a27c30fa8216846a1882cf2476ec64af2aae073` |
| 外部意见：`T5\cl223_external_view_pending_decisions\REPLY_CL223.md` | `07fbaeb8722cfc1ef12c407dd98e095db5bf1421247ce4c00ddc6d526d30646a` |

## 只回答这些问题

1. **能否照写实施**：逐节对照自车工具源码与先例报告，指出执行方仍需自行选择、或与现有代码行为冲突的地方（例如：S0 与 H5 组的对应、候选池定义在"指定中心"下是否唯一、T-b 退回原生模式的触发与记录、L_w = 0 与只有删除的窗口、评分掩码的读取时机、对账 B6 的对应关系、各报告量的定义域与零扩展、速度分层的帧号与单位）。
2. **未来信息与真值访问**：除登记已披露的合格条件与原生模式 `object_summary` 外，还有没有任何步骤会让未来信息进入抽样、输入或有效性判断；第 7 节第 2 条的掩码读取安排是否与"经 `check_split` 读真值、逐次记录"的既有规则相容。
3. **停止条件与修复规则**是否完整，是否存在可在看到收益后改变总体或规则的漏洞。
4. **报告**：第 6 节各量是否与自车的对应定义一致、可直接复用现有代码或需改动；带的范围是否与冻结的统计规则一致；与自车的同窗对照是否定义清楚。
5. **遗漏**：对一个以"严谨无疏漏"为要求的补充实验，还缺哪些必须预先写定的事项。

## 分级与格式

- 甲：照现文会导致实施分歧、未来信息泄漏、可事后挑选或无法计算；乙：文字不清但不改变结果；丙：无法确认。
- 每项给出文件与行号证据；甲、乙项给出原文与建议的替换文字。
- 不评价是否值得做（用户已裁定），不改变用户已确认的规则组合（R1、E-c、T-b、V-a、历史照收、停止阈值 2,400）；若认为其中某项有实质问题，单列说明理由，不改写。

## 约束

- 只读本机文件；不联网，不连接服务器，不运行任何训练、前向、账本或评分代码（可以读源码、用 Python 解析）。
- 不读任何真值或真实标签；不修改任何已有文件。

## 回报

写 `T5\cl227_nonego_registration_cross_review\REVIEW_CL227.md`：一页结论（可冻结 / 改后可冻结 / 不可冻结）、分级发现、读过的文件及 SHA 清单。回复里给出该文件的完整 SHA-256。
