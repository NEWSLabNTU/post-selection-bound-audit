# CL770 接续：历史锚点普查与 tight/wide 剔窗敏感性
Tier 1 - 错误会影响共同观测的描述与剔窗点值；保留源和既有评分后可重算。
Action: run cl770_cl417_eval_implementation/cl770_production_binding_fix_01/amendment01/reporting.py

收件：当前 CL770 执行会话。沿用 research-core、research-analysis；本件在既有设计内补齐缺项，不改变方法。采用 ENVIRONMENT 的 v5 文稿核验；本机技能摘要前缀分别为 2c40ce9e8df2、c1a08d440bc3。本轮不新建测试、检查器或防护，不重跑训练、前向、F3、评分或已交付主分析。普通数据连接和调用适配由执行方自行解决并在交付中说明。[C01][C02][C03][N01]

SUPERSEDED-OK reporting.py reporting_helpers.py 是被前者导入的支持模块，并非替代版本；沿当前已交付模块调用。[C15][C16]

## 目标与查源结论

回答原登记问题：实际训练名单与 dev 是否存在历史锚点时空邻近；剔除核实邻近窗后，首对比较的点值如何变化。交付冻结 §3、§4 的两档普查和首对剔窗敏感性，并把结果并入终局报告附录。不能用本项选择阈值、改变两对主分析或另加种子。[C01][C02][N01]

已经查阅在线台账、研究日志的相关段落，保存搜索摘录；并检索本机本线设计、原训练派发、成员溯源、历史输入投影、终局交付及原始回执。所查材料未定位到可直接复用的真实两档命中安全键及完整普查回执；这不等于证明服务器从未产生过它。日志中“训练锚点资格普查”及 Wayformer 的普查安排不是本项的完成凭据。[C04][C05][C06][N01]

| 已定位来源 | 可复用内容 | 尚未由该来源证明的内容 |
|---|---|---|
| P1_P2_RESULT.json、原 Stage A 报告 | 原名单和两臂保留名单的身份，实际样本到场景、录制、车日的溯源；逐根转换清单和配置路径、摘要 | 历史 ego 绝对位置、城市地图坐标认证和完整普查结果 [C07][C08] |
| terminal_bindings.json 及其 analysis 投影 | dev 安全窗键、录制、绝对锚时、车日、块身份及首对评分来源 | 不把身份表当成绝对坐标表 [C09][N01] |
| 原回执 5240 的历史输入投影 | 403 条新旧输入对照的九项输入字段 | 非本项全体 dev；字段不包括 center_objects_world，不能作为本项完整绝对 ego 锚点源 [C10] |
| accept_cl133.py | 可追查场景锚帧历史 ego 位置的生产关系 | 此实现先反序列化整个场景；不能为提取历史锚点而直接重跑它。场景容器含未来信息，另受 §4 来源授权约束 [C11][C12][N01] |

已读角色：冻结定义及现行修订/确认链、现有消费代码、上述来源报告与相关生产代码段、在线台账日志相关段落。未读取：服务器当前文件、真实标签、留出数据、原场景内容；未证实纯历史绝对位置源当前在何处。该现场定位列入下面同一轮工作，不再要求先交一份工程准备报告。[C01][C02][C03][C04][N01]

## 一轮接续范围

1. 先核本件及相邻 PASS 回执，查有无文件或原始回执反驳上述来源判断。按下面已定位链在现场查找本项目已有纯历史源、普查安全键与普查回执；如果已有且满足冻结定义，直接复用。不要重新从全盘开始搜索，也不要求另建来源系统。[N01]
2. 如果没有现成命中表，但完整、已授权、可验证的纯历史源可用，直接在 CPU 上完成原 §4 普查，随后用既有评分切片完成剔窗点值；无需在这两步之间再请批。记录来源摘要、字段、split、用途、实际读钟时间、范围和输出，沿用既有 check_split 与访问记录。[C01][N01]
3. 若实际缺少完整纯历史源，或必须启用含真值的容器才能提取，则停在这个具体来源依赖，交回源路径、生产者、所需字段、覆盖范围、为何现有安全投影不足及最小授权范围。不得将来源缺失记成零命中，也不借本件重开已关闭的四项用途。此处保留的是原冻结来源条件，不是新增工程门。[C01][N01]

输入和现场定位（以下远端路径来自原记录；执行方在第 1 步只读确认当前位置和迁移血缘）：[C07][C09][C13]

```text
PC 主分析交付目录：
D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff

243 原训练样本溯源：
/mnt/disk1/thsxw/cl417_exposure/p1/SAMPLE_PROVENANCE_INDEX.tsv.gz
SHA-256：取已绑定 P1_P2_RESULT.json 的 index 字段。
/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/frozen_h_manifest.jsonl
SHA-256：取同文件 formal_manifest 字段。

241 已交付分析输入：
/home/thsxw/cl131/cl770_first_pair_20261007/compute_input/decision_inputs/analysis_inputs.json
SHA-256：取已绑定 terminal_bindings.json 的 analysis 字段。
/home/thsxw/cl131/cl770_first_pair_20261007/formal_output/first_pair_index.json
SHA-256：取同文件 first.index 字段。

首对既有窗口切片，摘要沿上述 index、reconcile 回执解析，不重新评分：
/home/thsxw/cl131/cl770_first_pair_20261007/formal_output/first/M_X/reconcile/slice/window_metrics.json
/home/thsxw/cl131/cl770_first_pair_20261007/formal_output/first/M_Y/reconcile/slice/window_metrics.json
```

训练侧沿本机 P1_P2_RESULT.json 的 per_root 表逐项追查：实际 file_list / provenance → 验收配置 → scene_manifest → 场景和录制 → 纯历史锚点源。配置、场景清单的确切路径和摘要已在该表内；无需重新生成训练名单或重跑 p1_index.py。原索引提供名单血缘，不假定它自带位置字段。保留名单沿既有冻结清单绑定，不能用计划删表推测实际成员。[C07][C14][N01]

dev 侧从 analysis_inputs 的 authority、roster、identity_fields 和 frozen_sources 追查历史锚点；沿既有城市认证，不以目录名、城市昵称或字段名 world 代替坐标系认证。已有原始转换代码可用来核实字段含义，但本件不准打开场景 pickle、训练/评分 H5 或原始数据库来抽取坐标；需要这种来源时按第 3 步呈交范围。[C01][C09][N01]

## 原冻结方法，照此执行

- 同一认证城市、同一米制地图平面，历史 ego 锚点欧氏距离与统一绝对秒差同时满足：tight 为 ≤100 m 且 ≤10 s；wide 为 ≤300 m 且 ≤60 s，含等号，直接按存储精度比较。两档并列，不指定主档；跨午夜仍以绝对时间搜索，并标记日期标签不同的命中。本车相对坐标、名义历史时间网格不用于跨车匹配。[C01]
- 每个 dev 窗分别对原实际训练名单、M_X 保留名单、M_Y 保留名单求 m0、mX、mY。先核实际归属，再按场景与同一历史 ego 锚帧去重，保留三份名单归属。一个核实命中即记 1；无核实命中但尚有可能匹配的未决候选记不可判定；其余记 0。完整总体来源中的个别缺失依原条款处理，不把整份来源覆盖不足混作个别不可判定。[C01][N01]
- 车日内有 1 即命中，否则有不可判定即不可判定，否则 0。按档、名单、X/Y/其余块列三态窗数、日数、分母与占比；车日设计分母为 16/10/14，窗分母用冻结设计全部评估窗。另列不同命中训练录制数、X 块 mX=1 和 Y 块 mY=1 的残余命中。保留安全键及状态/名单归属，不导出轨迹或坐标。[C01][N01]
- 每档取 m0=1 的核实命中集合，含对照日；不可判定标志本身不造成剔除。在首对 20261007 原配对支持的两臂剔除同一集合。三指标 J、H、Hdel 各报 e、e_X、e_Y、c 的 mm 点值及覆盖，不加带、SE、显著性检验或新的终局判据。[C01][N01]
- 复用既有层次：窗→录制均值→日均值→有效日块内权重，e 仍按冻结等块对比；c 使用同样剔窗后的其余日。空录制退出，空日为 NA，所需目标块无有效日则相应点值为 NA。报告各档原支持、剔窗数、剩余有效窗/录制/车日及空日原因。[C01][C15][N01]

## 计算接入与交付

使用现有 reporting.py 中剔窗段的 subset、d5.daily_tables、reports_module.point、shared_ids、support_coverage 和 point_support 方法；该段明确取首对两模型并计算四个点值。Action 所列文件是可导入模块，不是现成命令行程序。执行方以现有调用方式或最小调用适配接入实际两档安全键；没有现成普查生产器时可实现上述冻结普查计算，不要求通用工具、测试套件或重构现有入口。[C15][C16][N01]

普查生产只读取纯历史源；评分切片在剔窗聚合阶段读取，不能参与决定时空命中。实际调用脚本、输入摘要、原始输出随交付保存；不再单独呈交工程派发或验收计划。工作为有界 CPU 分析，不占 GPU、不启动常驻服务，成本是历史元数据匹配与既有逐窗数值重聚合；实际规模与耗时由生产记录报告，不虚估期限。[C01][N01]

交付一次给齐：来源及覆盖凭据、普查回执、两档三名单三态表、安全键命中集合、首对三指标四点值与覆盖、生产脚本/调用及原始输出、更新的报告附录及索引。保留主报告原件和现有数值，续写新附录后合并展示；命中数、两档差和 c−δ 按冻结条款不触发停止或降级，也不作程度分级。[C01][C05][N01]

现场新增输出建议放在 241 原项目 results 下的 tight_wide_01，PC 回取至本件同目录的 executor_delivery；若纯历史源在 243，就地匹配并回取安全键和统计，不搬原始坐标。允许同一范围内处理工程适配和目录迁移。禁止改冻结方法、训练名单、原评分与已封存结果；禁止留出访问。若来源确实不可用，提交上述具体依赖即止，不用再堆检查项。[N01]

以下 READ 根允许读取本任务点名的代码、清单、既有结果、原始回执和纯历史源，不构成对根下所有数据的读取许可。[C01][N01]

```access
READ | pc | T5\cl417_exposure_retraining
READ | pc | T5\cl770_cl417_eval_implementation
READ | pc | T5\cl410_rulings_1539_freeze_exposure
READ | pc | T5\cl844_cl417_design_amendment_01
READ | pc | T5\cl857_cl417_handoff_session_2
READ | pc | T5\cl131_post_seed2_tools\phase_b
WRITE | pc | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | 241 | /home/thsxw/cl131/cl770_first_pair_20261007
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
WRITE | 241 | /home/thsxw/cl131/cl770_first_pair_20261007/results/tight_wide_01
RUN | 241 | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\amendment01\reporting.py
READ | 243 | /mnt/disk1/thsxw/cl417_exposure
READ | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/code
READ | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/runtime
READ | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/data
WRITE | 243 | /mnt/disk1/thsxw/cl417_exposure/tight_wide_01
```

```claims
C01 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C02 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C03 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C04 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\LEDGER_SOURCE_SEARCH.json | c7bcf7ecf9e55065db404f73187285ffa0c6ce478c9516f00788ad300e3bae1b
C05 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\TERMINAL_DELIVERY.json | aae08f57de6d93ea0c9c64f0ed77874efe80b806128ddaed2e28faa7cb8c9776
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5774_10.4.42.241\stdout.txt | a838cda2c33f320b83dde6b1ab5bde2dc45118363ad031c260cdc2f0faaaa944
C07 | sha | T5\cl417_exposure_retraining\lists\P1_P2_RESULT.json | 3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d
C08 | sha | T5\cl417_exposure_retraining\REPORT_CL417_STAGE_A.md | cd0da58a91d46bc9e8c85572d2e55ebf452a637217facc9a709e998bda9d2bca
C09 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_bindings.json | d85c2dea784677d9c70691dfbab557603cce6ffa474c5a5d42a8edef3449404c
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5240_10.4.42.241\stdout.txt | 4 | contains "dataset_fields"
C11 | line | T5\cl133_dev_to_241_and_783\tools\accept_cl133.py | 104 | contains "pickle.loads"
C12 | sha | T5\cl133_dev_to_241_and_783\tools\accept_cl133.py | a938822c611b738ad7a4a2b9693a730aefcd777fe6438b208e9aa2ebca6d7155
C13 | server | 纯历史源、原名单索引及已交付评分的当前现场位置和血缘 | executor verifies in step 1
C14 | sha | T5\cl417_exposure_retraining\remote\p1_index.py | d3f9ac257b9f0a1bb86141d146ff3c5a185bb2955e4f2838a356c53df6210418
C15 | line | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\amendment01\reporting.py | 52 | contains "points"
C16 | exec | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\amendment01\reporting.py | 79998131a54b01ba8f60f234014c0777baf4b633da324a0450c283756dca5f25
N01 | nocode | 冻结科学要求、查源范围和本次授权边界；不声称尚未定位的来源或尚未编写的适配已实现或运行。
```
