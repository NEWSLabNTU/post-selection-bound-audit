# CL417 台账追加原文
Tier 1 - 记录错误会影响结果解释；依据原始交付订正。
Action: none

CL417 两对结果入账与 tight/wide 接续（记录时间：2026-12-05 12:52:20，台北）
状态：两对主分析已形成终局，原写入者于 2026-12-05T12:25:33.831263+08:00 关闭，最后写入者之后的 P6 为 pass。本次登记依据已交付数据，未再次连接服务器、读取标签或重新评分。[C01]
第二对 r2 的两臂 F3 和评分均已交付关闭回执；关闭原时间（UTC）分别为：M_X f3 2026-12-05T03:18:56.783544+00:00；M_X scoring 2026-12-05T03:38:30.289539+00:00；M_Y f3 2026-12-05T03:23:30.289565+00:00；M_Y scoring 2026-12-05T03:58:23.588676+00:00。评分收尾包括持久化、T6、同臂对账和封存，精确产物绑定见第二对交付索引。[C12]
方法与支持：同窗 M_X−M_Y，录制内窗等权、日内录制等权，X 保留原向、Y 翻号，目标两块等权；合并先取同一车日两种子差的均值，再使用冻结 D5。名义 95% 日级学生化带，单位 mm。首对原支持与四模型共同支持一致；X=915 窗/46 录制/16 车日；Y=700 窗/35 录制/10 车日；other=1300 窗/65 录制/14 车日，合计 2,915 窗、146 录制、40 车日。两种子不增加独立车日。[C02][C09]
主结果（从全精度 JSON 提取，不使用报告三位小数回填）：[C02]
J：首对 e=-2.590457144649771；第二对 e=8.441002687229947；合并 e=2.9252727712900874；带=[-5.848621685945902, 9.842438216775985]；半宽=7.845529951360944；第二对减首对=11.031459831879719；终局=在登记的设计日、两对种子下未达精度目标。[C02][C08]
H：首对 e=-2.512119510774311；第二对 e=5.200024329407951；合并 e=1.3439524093168187；带=[-1.5978670538528152, 4.866962874351522]；半宽=3.2324149641021687；第二对减首对=7.712143840182262；终局=在登记的设计日、两对种子下未达精度目标。[C02][C08]
Hdel：首对 e=-1.4417331670233566；第二对 e=1.9924561203766329；合并 e=0.27536147667663774；带=[-2.24157433287607, 3.413426170313562]；半宽=2.827500251594816；第二对减首对=3.4341892873999895；终局=方向未定。[C02][C08]
冻结半宽阈值 Δ=3.1852250056378315 mm。J、H 未达精度目标；Hdel 达精度目标但方向未定。原首对触发 append=true，原因为 j_wide，J 原半宽=6.591870164612102 mm。判读使用全精度。[C02][C09]
分析：相同支持上三项 e 均由首对负点值变为第二对正点值，两对各自的名义带均跨零。两次训练实现未形成一致的点值方向，现有结果没有支持稳定的联合删表方向。第二对提供的是当前设计对训练随机路径敏感性的直接检验；两对不足以充分刻画训练随机性，也没有增加独立车辆或日期，不能据此单独归因于暴露机制。训练正对照 FAIL、已确认 r5 的两项让步和第二对两臂共卡 disturbed=true / continue_disclose 保留披露。[C02][C09][N01]
数值复核依据：原独立复算从 480 行有符号车日数据开始，主分析带、同日种子合并、车号刀切 SE、已知城市及 84 行留一结果的记录最大绝对差均为 0 mm。本轮核对该复算绑定的七份输入摘要未变，并将 72 条主分析带的点值及两端逐项对照原全精度结果和复算输出，完全一致。原始逐窗误差没有在本轮重算，安慰剂带沿已审原交付，不写作本轮独立复算。[C08][C09][N01]
当前缺项与接续：tight/wide 普查及剔窗结果仍待交付，不能记成零命中或 dev 全部完成。用户本轮表示“我把这份接续说明发给执行方”，并再次明确沿冻结方法和已有证据，来源齐全直接完成普查及剔窗分析，不增加无关工程项目；尚无执行方接收或开跑回执。已查台账、日志和本机本线来源，未定位到可直接复用的真实命中表及普查完成回执；已定位实际名单、转换清单与 dev 身份链，完整纯历史绝对位置源待现场定位。已有合格普查就复用，否则在合格纯历史源上按原条款计算，再复用首对评分切片重聚合。[C10][N01]
本次未修改冻结设计、主结果和访问边界；未新增训练、测试、检查器或防护。[N01]

数据层级与原件定位（路径与 SHA-256 成对记录）
逐窗评分原件、评分/store/转换及关闭回执：仍由首对和第二对交付索引绑定服务器私有产物。本条保存精确索引，不声称已经把远端逐窗原件下载到在线台账。
effective_days.csv 是有符号车日派生表；window_supports.json.gz 是支持窗键；leave_one.csv 是留一派生结果；terminal_report.json 是全精度统计汇总，均不冒充原始逐窗观测。
TERMINAL_DELIVERY.json：D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\TERMINAL_DELIVERY.json
SHA-256 aae08f57de6d93ea0c9c64f0ed77874efe80b806128ddaed2e28faa7cb8c9776 [C01]
terminal_report.json：D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_report.json
SHA-256 69afbf4895a37d86a949f6f3d750446ef2e2052b181b0a77a7ab1ebbebd5641a [C02]
effective_days.csv：D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\effective_days.csv
SHA-256 1c1db1b5b0c58abb07b530842d9852b677bf94257fa0b390dc48fbec6c8ccdce [C03]
leave_one.csv：D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\leave_one.csv
SHA-256 36d7aaf6b0c30022d1ab9fac3d46783b14334522d120ecbe513b94cfd80bc41e [C04]
window_supports.json.gz：D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\window_supports.json.gz
SHA-256 b1e185f12481e40ce0b48f183a939e67fe0e0ce86ff48bd4bb7cd6e31b68b023 [C05]
terminal_bindings.json：D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_bindings.json
SHA-256 d85c2dea784677d9c70691dfbab557603cce6ffa474c5a5d42a8edef3449404c [C06]
P6_after_terminal.json：D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\P6_after_terminal.json
SHA-256 af197c1286712d32dfe34b2d384bca82e2d3bd1a80083f54b952040c1d265a72 [C07]
review_01/recomputation.json：D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\recomputation.json
SHA-256 562e8a228816360d8b74daf75e1d1e6ddbbbae9a171a0a2fdd154f2fe06f5e2e [C08]
review_01/REVIEW_CL417_TWO_PAIR_TERMINAL.md：D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\REVIEW_CL417_TWO_PAIR_TERMINAL.md
SHA-256 d5da8c27a990557f31fdb560b08591906caf490706f30e4bd87ccaf4210e9b6d [C09]
tight_wide_continuation/CONTINUE_CL770_TIGHT_WIDE.md：D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\CONTINUE_CL770_TIGHT_WIDE.md
SHA-256 058014a34f4b3e3f01b489c081265233f8ce55fd1428143ca84c0cd7c95f32ec [C10]
first_pair_evidence：D:\Codex\2026-10-23\task-5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\FORMAL_BINDINGS_RECOVERY_DRAFT.json
SHA-256 8ef6b02f38d6e6cfc4f0cb4b78e3df629f8c08fe1ad7b6e684e9de027a94de95 [C11]
second_pair_delivery：D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\CL417_SECOND_PAIR_R2_DELIVERY.json
SHA-256 949f6a32841c801e332b5af87f395b468372e3d3262f01ac76be79148bbeef7e [C12]

```claims
C01 | sha | D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\TERMINAL_DELIVERY.json | aae08f57de6d93ea0c9c64f0ed77874efe80b806128ddaed2e28faa7cb8c9776
C02 | sha | D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_report.json | 69afbf4895a37d86a949f6f3d750446ef2e2052b181b0a77a7ab1ebbebd5641a
C03 | sha | D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\effective_days.csv | 1c1db1b5b0c58abb07b530842d9852b677bf94257fa0b390dc48fbec6c8ccdce
C04 | sha | D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\leave_one.csv | 36d7aaf6b0c30022d1ab9fac3d46783b14334522d120ecbe513b94cfd80bc41e
C05 | sha | D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\window_supports.json.gz | b1e185f12481e40ce0b48f183a939e67fe0e0ce86ff48bd4bb7cd6e31b68b023
C06 | sha | D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_bindings.json | d85c2dea784677d9c70691dfbab557603cce6ffa474c5a5d42a8edef3449404c
C07 | sha | D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\P6_after_terminal.json | af197c1286712d32dfe34b2d384bca82e2d3bd1a80083f54b952040c1d265a72
C08 | sha | D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\recomputation.json | 562e8a228816360d8b74daf75e1d1e6ddbbbae9a171a0a2fdd154f2fe06f5e2e
C09 | sha | D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\REVIEW_CL417_TWO_PAIR_TERMINAL.md | d5da8c27a990557f31fdb560b08591906caf490706f30e4bd87ccaf4210e9b6d
C10 | sha | D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\CONTINUE_CL770_TIGHT_WIDE.md | 058014a34f4b3e3f01b489c081265233f8ce55fd1428143ca84c0cd7c95f32ec
C11 | sha | D:\Codex\2026-10-23\task-5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\FORMAL_BINDINGS_RECOVERY_DRAFT.json | 8ef6b02f38d6e6cfc4f0cb4b78e3df629f8c08fe1ad7b6e684e9de027a94de95
C12 | sha | D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\CL417_SECOND_PAIR_R2_DELIVERY.json | 949f6a32841c801e332b5af87f395b468372e3d3262f01ac76be79148bbeef7e
N01 | nocode | 入账的科学解释、用户本轮指示及数值转录范围，不声称现场工作已经执行。
```
