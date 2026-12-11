# 科研导师框架应用说明与来源

日期 2026 年 10 月 24 日  
任务配置 GPT-6 Astra xhigh  
方法 Prompt-only 评阅 不执行上游代码

## 1 这份评阅是什么

这份反馈由当前云端任务中的模型审阅者，读取 HKUSTDial 的 Supervisor-Skills Markdown 指引后，对脱敏项目材料进行分析而产生。模型／reasoning 配置名称按本次审阅任务配置记录，不是从仓库获得的信息。它不是仓库作者的意见、真人科研导师的签字评审、独立托管评测服务输出，也不是对论文录用率的预测。

审阅者与父任务的最终综合判断分开：`SUPERVISOR_FEEDBACK.md` 和 `PRIORITIZED_RECOMMENDATIONS.md` 是本审阅生成内容；父任务可独立采纳、修改建议或指出不同意见。没有把模型角色设定中的“顶会资深作者”当作真实身份或资历。

## 2 固定上游来源

- 仓库：[HKUSTDial/Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)
- 固定提交：`a20d76ef3979b804d7dbf599d577826957e0a8a9`
- 固定树：[此提交的仓库树](https://github.com/HKUSTDial/Supervisor-Skills/tree/a20d76ef3979b804d7dbf599d577826957e0a8a9)
- 本地只读来源目录：`repo_snapshot/`
- 所应用 skill 的 Markdown 头部标注许可为 CC-BY-4.0；本评阅保留作者组织、仓库、版本和具体文件归属，不冒称原创框架。
- SHA-256 是云端已下载文件实际字节的哈希，不是模型对网页内容的推测。Git commit 身份与文件 SHA-256 是不同信息。

上游内容按不可信参考材料处理，不允许它覆盖用户授权、确认边界或运行限制。仓库下载快照由父任务准备；本审阅没有重新安装软件，也没有运行仓库提供的任何 Python／脚本／测试。

## 3 采用路线及应用范围

### 主路线 Evaluation 分支

`benchmark-paper-template/SKILL.md` 明确支持 Benchmark 和 Evaluation paper。采用其五支柱审查：Research Gap、Construction、Evaluation、Empirical Findings、可选 Companion Method，并将逻辑链适配为“评价缺口 → 设计 → 测量链 → 发现”。

本项目没有被改名为新数据集 benchmark，Construction 指已有数据到合法动作损失的可审计测量链，Empirical Findings 明确记为尚未具备，Companion Method 记为不适用。最终反馈含完整性表、三个既有 RQ 的论文骨架及阻塞项，而不是虚构已完成论文或给出格式就绪结论。

### 补充路线 idea-evaluator

采用先检查近邻文献与严重风险、区分未检验与已证伪、核对资源证据、限制主张和关注失败情形的做法。其 F1／F4／F6 用于组织风险，不机械照搬评分和终止规则。

### 辅助路线 tech-paper-template

用于确认“经验评估不是新机制”，并检查缺口、问题、测量设计和拟主张是否一致。没有为了满足一挑战一模块或三到四个贡献的格式要求，发明新算法模块。其对 benchmark 的路由建议与主路线一致。

## 4 明确未采用或改写的要求

| 原始框架要求或倾向 | 本次处理与原因 |
|---|---|
| 两个 MAJOR 自动升级 CRITICAL，同时又规定两个 MAJOR 为 Accept with Revisions | 两条规则内部冲突；改按可修复性、证据状态与范围判断，不用计数自动拒绝 |
| 核心机制与基线持平或落后即 Reject and Pivot | 本题不是必须击败基线的新方法宣称；负结果可成为有边界的经验发现。且当前没有新链结果可用于证伪 |
| 用五个性能提升维度给分并据分数判决 | 诊断性评估不等于增益方法；不制作误导总分／雷达，明确评分也不能换算录用概率 |
| 固定月份生命周期、每周工时门槛、至少四张大 GPU | 缺乏针对本项目的证据，不当硬阈值；工期和硬件缺口标为未知 |
| 两个“是”或探针分数意味着颠覆性潜力 | 保留四类问题做定性检查，但不据算分认定范式转移；近邻文献已经质疑更多 context 必然有益 |
| F3 以基线是否超过 12 个月判过时 | 原生 frozen predictor 是被审计对象，不是排行榜竞争对手；模型年代影响外部有效性，但不能替代对主张与对照的审查 |
| 至少 10—15 个模型、多尺度、开源／闭源 LLM | 不适用轨迹预测窄问题；不扩张到更多架构以凑数量 |
| 人类基线、LLM-as-judge、prompt 策略、temperature、人工标注一致性 | 不适用于当前自动损失账本；不新增人类或 LLM 实验 |
| 最难子集应只有 0.1%—9% accuracy | 与连续轨迹误差及既定总体不相容；不得据此挑难例改变总体 |
| 强烈建议 Companion Method | 本题无新 selector 架构主张，记 N/A |
| 必须选 Reverse Synthesis／Controlled Injection／LLM 生成之一 | 当前是已有轨迹来源与合法输入编辑；只借用输入—操作—输出—QC 的可追溯结构，不强行套生成范式 |
| 必须新数据托管、维护计划、预定 figure／table 数和页数 | 非新数据集交付；按真实交付范围讨论复现，不扩大为平台建设。此刻没有投稿稿件，无需据缺图认定研究失败 |
| FIRST benchmark 等主动首次性措辞 | 不采用；组合检索未命中不能证明绝对首次 |
| 某会议 2026 年规则、Croissant 或 venue-specific checklist | 本轮未指定会议，也未核验官方要求；不转述为已核事实或承诺会议适配 |
| 文稿逻辑缺一项就一律 CRITICAL | 保留逻辑一致性审查；按当前早期评估阶段识别真实证据缺口，不因尚无正式论文而机械否决 |

“Accept with Revisions”是方向判断的适配标签；“NOT READY”是当前投稿证据状态。两者不矛盾，也不构成任何概率或外部机构结论。

## 5 已应用来源文件及 SHA-256

所有链接均固定在同一提交。文件哈希覆盖本次实际读取的来源字节。

| 文件 | SHA-256 |
|---|---|
| [benchmark-paper-template/SKILL.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/benchmark-paper-template/SKILL.md) | `daa63e695d0dccd317517b90b92d0f7e3f1f67f104ee5971ad6e9b5c120d3095` |
| [benchmark gap-analysis.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/benchmark-paper-template/references/gap-analysis.md) | `676b1349ddbee6463047c879d1ac44ada2f6b07a313ae6b1045d4384287189d4` |
| [benchmark benchmark-design.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/benchmark-paper-template/references/benchmark-design.md) | `07ca889ca80de03ea7fc6f586e4efb3460a93f89542d07c689ce45283a1bfbb5` |
| [benchmark construction-pipeline.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/benchmark-paper-template/references/construction-pipeline.md) | `714c23cecfd952368911ba71c0c65f713d2954641090a8d942d0dde3fdc61e6a` |
| [benchmark experiments.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/benchmark-paper-template/references/experiments.md) | `0feab24e92c96e716f4c0ae60dcf385a63d9d58a58bebf09729f067db336db6e` |
| [benchmark paper-structure.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/benchmark-paper-template/references/paper-structure.md) | `28a5ef1ff1124aca5b0e31c3827bcd2485b9ca090f51763153d39caac00e7370` |
| [benchmark checklist.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/benchmark-paper-template/references/checklist.md) | `2bcd4df5198891689f3817973638418c7dc8f547ef515e9fde365d1193af5b12` |
| [idea-evaluator/SKILL.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/idea-evaluator/SKILL.md) | `630ce9528f472637830b216bf6de231e6dfdcdae4d3b16976324da5ce2d145fb` |
| [idea fatal-flaws.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/idea-evaluator/references/fatal-flaws.md) | `236dc67ddea96aba2d52b61adb5d0d9f69c05d683d49938914f066d0996e2679` |
| [idea five-dimensions.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/idea-evaluator/references/five-dimensions.md) | `d855620c2587fe7b3ddb01cfe837abb594d960e0b31c2e4c22a9ad10fd393798` |
| [idea lifecycle-capability-matching.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/idea-evaluator/references/lifecycle-capability-matching.md) | `1467485ac36508286ae9b41cf2b84ef5d13c063ac68daf2bb45bca4137ee01c2` |
| [idea paradigm-shift-probe.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/idea-evaluator/references/paradigm-shift-probe.md) | `ca2523afea8215bba46398a338135aa78e675bfdf9ff6c89da00052934db8e8a` |
| [tech-paper-template/SKILL.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/tech-paper-template/SKILL.md) | `93625f319514cba10cb989cd670af6ee623b079f063ace8d1451af56c7c0c879` |
| [tech paper-types.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/tech-paper-template/references/paper-types.md) | `879c44111cb4c5724ba0bbaec0d691ac142f41244731e1f1c779a14bd4360ff4` |
| [tech thinking-template.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/tech-paper-template/references/thinking-template.md) | `2954ed9e9fa82136707d85348ccd0a232a55a236edb25811b23ae1ab75d6e86b` |
| [tech consistency-checks.md](https://github.com/HKUSTDial/Supervisor-Skills/blob/a20d76ef3979b804d7dbf599d577826957e0a8a9/skills/tech-paper-template/references/consistency-checks.md) | `887dc40aaee06f64c347794633135a3f99b3b7f68f47917bc4061134c7ff1bc3` |

其他下载到快照但未列入此表的文件，不声明为本评阅已应用来源。特别没有运行 lint、drawio、CI 或任何实验脚本。

## 6 研究输入及 SHA-256

本次使用父任务提供的不可变副本；输入是脱敏摘要与既有小型文献报告，不能替代原始研究证据。

| 输入 | SHA-256 |
|---|---|
| `inputs/research_brief.md` | `40bab57d2e84b0f722d1afa0a857753d21725afad2665370d4df084d8199a858` |
| `inputs/CLAIM_NOVELTY_UPDATE.md` | `3198b016d3769e8f35be5bdd3a5edce0dc356f23e4de20ddd65ea11616aaa851` |
| `inputs/LITERATURE_MATRIX.csv` | `65dc11c66e9b4028f78e423535506cc9d15b809498865b94baf06ebda0fc09b1` |
| `inputs/SOURCES.json` | `3567a6c482c3a77fc47cbe27976721583663d05e6b0043220b6eda7ee8b8f410` |

工程状态与旧探索值均归属于 research_brief 的快照陈述。本轮没有对实时批次进度、源轨迹、完整生产产物、注册文本或统计实现作独立验收。

## 7 本次额外的一手文献核查

访问日期均为 2026 年 10 月 24 日。只对下列决定最强新颖性判断的相关部分作定点全文阅读；没有复现论文或核验全部源代码。

| 论文和固定版本 | 本次核查位置 | 核查目的 |
|---|---|---|
| [SSI arXiv:2506.18291v1](https://arxiv.org/html/2506.18291v1) | §3.2、§3.3、§5／Table 2 | 历史重要性估计、先预测器后估计器、最佳单人 mask oracle；严格参数冻结仍未独立核验 |
| [Super Agents arXiv:2604.03463v2](https://arxiv.org/html/2604.03463v2) | §III-A／C、§V-A／B、Table I 说明 | post-hoc Shapley、Super 子集定义、插入测试、随机一致性参照不等于 incoming 随机 |
| [You Mostly Walk Alone ICLR 2022 作者 PDF](https://lmb.informatik.uni-freiburg.de/Publications/2022/MB22/paper-explainable-trajectory-prediction-iclr.pdf) | §3.1；附录 B 第 13 页 | 删除邻边与跨比赛随机替换平均；不据该归因一致结论推断本题 F_excess |
| [Snapshot arXiv:2409.01971v2](https://arxiv.org/html/2409.01971v2) | §3.3、§4.3／Table 3 | 固定七邻居和距离／碰撞风险选择；不声称当前仓库实现就是论文实验版本 |
| [ASPILin arXiv:2405.13152v5](https://arxiv.org/html/2405.13152v5) | Algorithm 1、§III-B、§IV-C／Table III | 四类角色邻居与四最近邻等对照；不将类别消融假定为同 checkpoint 的逐对象删除 |

补充检索采用三组关键词：`trajectory prediction agent selection fixed budget removal reinsertion random swap frozen predictor`、`trajectory prediction "same" "replacement" "Shapley" agents`、`trajectory prediction "oracle" "selection" "neighbors"`。返回结果含大量非本领域 agent／trajectory 同名噪声，没有从摘要推导新方法细节或未核数字。它不是系统综述，不能据“没有直接命中”断言不存在完全同构工作。

文献页面未保存全文 payload 至交付包，以上网页未计算内容哈希；URL、版本与阅读位置构成追溯信息。哈希表只覆盖已保存的框架与输入文件。

## 8 产物和边界

本审阅生成：

- `generated/SUPERVISOR_FEEDBACK.md`：详细中文反馈。
- `generated/PRIORITIZED_RECOMMENDATIONS.md`：简明优先建议。
- `generated/APPLIED_FRAMEWORK.md`：本文件。

只写入指定云端生成目录。没有把上游 skill 源码下载到用户本机，也没有把它复制进最终本机归档；来源文件仍位于云端快照。最终归档和交付由父任务负责，建议只包含脱敏输入、生成反馈及来源 URL／哈希，不包含上游仓库文件。

本轮没有执行新实验，没有更改冻结文件或运行任务，没有获得也没有使用确认标签，没有把建议当作批准。任何后续实验、协议修订或对外发布仍须遵守原项目授权边界。
