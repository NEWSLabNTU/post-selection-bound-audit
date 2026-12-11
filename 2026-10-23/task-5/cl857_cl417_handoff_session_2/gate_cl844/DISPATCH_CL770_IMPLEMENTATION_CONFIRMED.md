# CL770 实现派发：按已确认修订 01 r5 接通正式放行入口

级别 1 — 本派发限本机可重做的实现与合成验收；错误可在真实放行前修正，不消费一次性标签访问。
Action: none
写于 2026-12-01 17:48。使用 research-core [C01]、CL635 纪律 v4 [C02]、提交检查 v5。收件会话为交付 REPORT_CL770_SUPP02B.md 的 CL770 执行会话 [C17]；较早 B/C 主交付作为历史基线 [C03]。依据独立把关 [C04]、已确认修订 r5 [C05][C16]、负责人 B4 改判 [C06]、冻结设计 [C07]。本件替代原实现派发草稿 [C18]，供负责人直接转交；输入为点名代码/条文，写入本机新目录，交回实现与合成证据及既有放行包草稿；预算为本机工作，不占 GPU 或服务器。[N01]

当前科学选择已经确认：S3 纳入，M1 单对不写方向保留，两个 r5 及解释/版本附记按 C16 生效。接件即可按本派发开展本机实现和合成验收，不必再次等待 S3 或版本选择。接件不构成训练、部署或真实评价授权。[C16][N01]

本轮服务的论文句：在登记的联合删表、固定拟合与共同设计日上，按已定精度/重复条件描述 e(J)、e(H)、e(Hdel)；保留灵敏度、选择及机制不可识别的限制。工程结构由执行方决定。[C05][C07][C16][N01]

## 1 范围与第 0 步

接件先核本派发和输入的确切摘要及旁置最终 PASS 回执。逐项指出能反驳本派发理由的代码或已观察原始记录；有具体矛盾先报告受影响项，其他独立工作继续。[C04][N01]

在新根 `T5\cl770_cl417_eval_implementation\cl770_amendment01_impl` 实现并保存合成验收。已有交付不覆盖。工程组织、接口、封装、依赖和本机环境问题由执行方自行处理；不因工程选择来回请示。不得改变估计量、支持、阈值、方向资格、访问额度、科学次序或候选身份。触及这些科学约束才交回决定。[C05][C07][N01]

正式候选配置绑定 C05 与 C16 的确切字节，按已确认的 S3 实现，不能再保留运行时按首对结果选择 J-only/S3 的自由。两个 r5 原件中的待签标签是历史状态，以 C16 的确认记录为准。本件不批准训练、远端部署、真实标签访问或任何现有一次性入口；不直接运行已有远端准备/冻结/启动脚本。[C05][C10][C16][N01]

旧草稿读取范围漏列 B4 接入需要的 store/converter 源码，本件补齐源代码许可与摘要，未增加真实数据许可。CL173 原入口只接受既定 SYSTEMS 的事实不能用冒用旧种子身份绕过；新臂入口仍遵守 B4 补充和 P7–P8，工程方案自行处理。[C06][C19][C20][C21][C22][N01]

资源停止等待的建议没有变成已授权的任意取消规则；本轮按 r5 的等待/已确定不可用边界实现。若正式放行需要资源/期限收口，交回事前约束方案，不自行填数字期限或读后决定。[C16][N01]

可使用子代理或工作流，但其结论进入交付前由保存的脚本核实；交回调用范围记录，并继承本派发的检索、数据及服务器限制。交付完成后停在本机交付，不自动进入真实流程。[C01][C02][N01]

## 2 要交回的科学性质

每行列出性质、所保护的条款、会使验收失败的情形；执行方决定代码与测试方案。下列失败情形是要求，不是对现有脚本输出格式的预测。[C01][N01]

| 项 | 性质与约束 | 必须失败的情形 |
|---|---|---|
| P1 触发 | 严格按 M3 六步优先级；J 科学无带不让辅助指标代为触发；J 宽带沿原规则；J 窄时按签字的可用指标排零规则；Δ 原值，未舍入，端点零不排零；oracle 独立实现，说明随代码同步。[C05][C07][C11][N01] | 把门未齐当不追加；J 无带但 H 排零仍追加；端点零当排零；把不可用辅助带当含零；S3 已签而 H/Hdel 单独排零不追加。 |
| P2 真实门和回执 | 两臂各自身份、F3、评分、T6、同臂对账及封存有效性可追溯；空序列、默认真或文件存在不能替代真实证据；回执绑定用途、实现、输入、时间、NumPy/随机流与 float64 算术约定。[C04][C07][C12][N01] | 交换一臂回执身份、缺失一臂回执、改一处摘要或封存失败仍能作决定。 |
| P3 公开信息 | 有效回执核验后才发布追加一位；状态不冒充科学决定；宽度、符号、可用性、比较和触发原因留在封存侧；两种追加原因在预终局公开日志中不可区分。[C05][C07][N01] | 用 trigger pass 推出追加位；伪造有效回执仍公开决定；异常路径把科学数值写入公开 stdout/stderr。 |
| P4 M2 四支持 | 每个 Q 分别计算首对原主域、四模型共同支持首对、第二对与逐日合并的有效车号刀切 SE；保留配对、层级权重、Y 反号，两种子同时删同号；严格按 n、空块及非有限性处理，支持不足 5 日不自动抹掉合法点；仅描述。[C05][C13][N01] | 名册无贡献车号计入 n；删掉空块留一后缩分母；将原支持 SE 抄到共同支持；两种子删不同号；把 SE 用于触发或区间。 |
| P5 终局 | 按修订有序表逐 Q 形成一句主句，单对/不可用不放方向；等待启动/训练/验收且未确定不可用为过程暂定；不可用已确定不能继续暂定；合并宽/无带先于符号检查；窄带方向同时要求严格排零和两个共同支持点都严格同向。[C05][N01] | 排队直接判不可用；已确定不可用仍暂定；合并宽却按点异号出另一主句；触零、点零/缺失/异号也写方向。 |
| P6 共同支持身份 | 同一窗口在四模型中对应同一录制与车日，并与冻结身份一致；在共同有效支持逐日两种子各半，不能增加日数；原首对支持另列。[C07][C14][N01] | 第二对两个臂一致把一窗换到另一录制、但保持计数和日集合不变仍获接受；合并把日数翻倍。 |
| P7 参考与 B4 | B3 正式历史切片核对在新标签读取前失败即停；每臂 store/独立切片与 J/H/Hdel 对账，键、顺序、结构零及 1e−9 容差分别消费，失败挡 T3。保留负责人改判，重训两臂不产生策略收益或新特征表。[C06][C07][C15][N01] | 单字段超差仍当通过；函数返回比较统计便算通过；用旧正式种子身份顶替新臂；为了省接入删掉 store/切片。 |
| P8 已花访问与离线恢复 | 先落盘评分、再落盘 store，再 convert；采集/转换失败只挡 T3，不把已花的访问作废或退回；能离线完成的工作不再次打开标签；正式种子既有入口字节保持。[C06][N01] | 转换失败后重开同一臂评分授权；失败时覆写原评分；给正式种子原路径引入未登记变更。 |
| P9 第二对 | 预绑定同删表/配方、种子 20261008、单一运行、epoch100 末轮件；首对触发不消费第二对可用性；触发后才启用作 dev 验收；未预训则触发后按绑定安排，逐臂 F3→全量→T6→同臂对账。无第三对，不重做第二对训练正对照。[C05][N01] | 换检查点/竞速挑先完成；首对根据第二对成功与否改决定；未触发就 F3/打分；为失败再换一对。 |
| P10 调度与事故 | M4 提前训练须签字、走查及当时空卡且无主线排队；本轮仅模拟这些状态。中断按事前恢复权限；身份/封存不明保全停报，创建新根不能绕过访问额度。[C05][C07][N01] | 有空卡但主线已排队仍预训；没有恢复授权却另起候选；未知访问状态被当“尚未消费”。 |
| P11 报告完整 | 主域与登记敏感性/安慰剂、原支持与共同支持、覆盖/缺带原因、失败原因按原范围交付。块别、δ/c/c−δ、敏感性与安慰剂均无方向资格；D5 名义带不校正选择、车辆聚类或训练波动。[C05][C07][N01] | 只报可写方向的 Q/种子；把块别符号解释为机制；把名义带写成覆盖已经验证；藏掉原首对或未达精度。 |

P7–P8 的生产者和消费者由负责人补充明确指定；本派发保留它们而不重释登记。正式走查交回时，执行方须把所用 store/convert 实际入口源码、调用身份与产物流逐项列为前提，不能以本轮静态审查代替该检查。[C06][N01]

## 3 验收与交付

执行方保存逐性质验收计划：脚本路径和摘要、预期值及出处、一条合法用例、一条单字段违例；在首次运行前记录计划摘要。覆盖 M3 的全部优先级、等号/零端点、辅助无带，M2 各类缺支持，四模型重映射、回执错臂、参考超差、终局宽窄/同异号/等待与不可用、日志边界及事故保全。可复用同摘要旧证据，明确其覆盖；新增规则不能只以旧宽度测试通过代替。最多提出三条未列性质并说明防止何种损失；自用工具的额外测试不自行扩成科学门。[C01][C04][N01]

交回：实现源码与差异；各性质验收计划、首次运行前摘要、原始输出和失败/修正记录；输入/实现/依赖摘要清单；生产者到消费者的前提表；把上述差异并入既有 DESIGN/WALK/EVIDENCE 的草稿。派发不规定内部函数名、进程布局、JSON 格式或恢复技术。只要科学性质不变，工程问题自行解决。[C01][C06][N01]

本轮用本机新生成的合成数据。服务器事实由以后已授权的真实启动步骤当场只读核实；本派发不给连接权限。未闭合的动态导入/远端包，在交付中列具体路径与身份缺口，不猜测已部署。正式训练或 dev 一次性访问仍须新的绑定执行入口、相应计划、既有跨家族终审与负责人放行。[C01][C05][C07][N01]

```access
READ | pc | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\DISPATCH_CL770_IMPLEMENTATION_CONFIRMED.md
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\GATE_CL844_CODE_REVIEW.md
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\DISPATCH_CL770_IMPLEMENTATION_DRAFT.md
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\records\prepare_dispatch_cl770.stdout.txt
READ | pc | T5\cl770_cl417_eval_implementation\cl770_supp02b\REPORT_CL770_SUPP02B.md
READ | pc | T5\cl169_seed3_posthoc_replication\cl169_store.py
READ | pc | T5\cl173_label_converter\code\cl173
READ | pc | T5\cl131_post_seed2_tools\tools\cl131
READ | pc | T5\cl149_seed2_usability_gate\cl149_gate.py
READ | pc | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md
READ | pc | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md
READ | pc | T5\cl770_cl417_eval_implementation\RULING_CL770_GATE_FOLLOWUP_20261130_ADDENDUM_01.md
READ | pc | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md
READ | pc | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md
READ | pc | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
WRITE | pc | T5\cl770_cl417_eval_implementation\cl770_amendment01_impl
CHECK | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\DISPATCH_CL770_IMPLEMENTATION_CONFIRMED.md
FORBID | 118 | /
FORBID | 142 | /
FORBID | 241 | /
FORBID | 243 | /
```

访问块的 B 目录许可限顶层源代码与四说明，CL131/CL173 目录限程序源代码，均不递归到运行产物；含 sealed 字样的包装源码是明确允许的代码，不是许可打开任何封存运行根。受保护标签、封存判断/数值目录及真实候选产物均不得打开、列举或改写；本轮没有指定可运行的现成脚本，验收运行的是执行方在新根保存并预绑的本地合成脚本。[C04][N01]

核对纪律的完整附文为 C02 绑定的现行文件，随本件一并适用；不把源码注释里的真实路径、历史报告的输入路径或代码的导入关系当成真实数据访问许可。本轮合成运行输入在新根生成，引用旧合成证据不等于获准打开其真实数据来源。[C02][C17][N01]

阅读/继承范围：原 P1–P11 的性质逐行保留，基线核对记录见 C23；先前已读的 b_eval 基线源码与四说明按同摘要继承，接入所需 store、convert 源码本轮全文复核；最新 02b 报告只作为收件会话识别及可复用合成证据的入口，不扩大为新规则或真实链验收。未打开服务器、真实 store/切片或受保护数据。[C04][C17][C19][C20][C23][N01]

SUPERSEDED-OK DISPATCH_CL770_IMPLEMENTATION_DRAFT.md 本件替代其待确认状态；旧稿保留作性质逐行差异基线
SUPERSEDED-OK d5.py 同目录 oracle/reports 为并存模块，不是替代版本

```claims
C01 | sha | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md | 977df852221160084cca8e11681a8d333837da04ac6c4116d929388470aa5180
C04 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\GATE_CL844_CODE_REVIEW.md | 1ed661a2e08ddf9f1031e072331206790f81e788978824e8746f3c652947e0e5
C05 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C06 | sha | T5\cl770_cl417_eval_implementation\RULING_CL770_GATE_FOLLOWUP_20261130_ADDENDUM_01.md | 7a8964b80fd7a509d5af20e8fd60205e2c3bdd79093878b4de43f7ef8dcbc903
C07 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C10 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\freeze_b7.py | 694d57230711bdf083126d0de78ebdffb555d6119c40d59c9092a50e0f8eb93f
C11 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 122 | contains "if width > DELTA_MM else"
C12 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_stages.py | 111 | contains "d5.decide((True, True), True, contrasts["J"]["e"])"
C13 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | 19 | contains "def omit_one"
C14 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | 75 | contains "if counts != second_counts or any(a.keys() != b.keys() for a, b in zip(first, second)):"
C15 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 99 | contains "def compare_reference"
C16 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C17 | sha | T5\cl770_cl417_eval_implementation\cl770_supp02b\REPORT_CL770_SUPP02B.md | 69dac5a0bc3186a86314f936f06bffe4a25202cec2ab85713e12b92dc6b01e3c
C18 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\DISPATCH_CL770_IMPLEMENTATION_DRAFT.md | 531e9b64b9c0d1438428e67be927f6281cc3246724561aac70762b976f0df684
C19 | sha | T5\cl169_seed3_posthoc_replication\cl169_store.py | cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959
C20 | sha | T5\cl173_label_converter\code\cl173\convert.py | 42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233
C21 | sha | T5\cl173_label_converter\code\cl173\common.py | 429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50
C22 | line | T5\cl173_label_converter\code\cl173\convert.py | 118 | contains "if system not in SYSTEMS:"
C23 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\records\prepare_dispatch_cl770.stdout.txt | 50fb7d5a81e7cfb27537d63c492a771d6a29408cd46f32fd90e3553abe10432d
N01 | nocode | Scientific acceptance properties and scope of a local implementation dispatch, not observations or predicted output strings of existing programs.
```
