# CL193：WOMD oracle 层复现可行性核查

核查日期：2026-11-14（Asia/Taipei）。范围：公开代码、论文、网页和指定本地 UniTraj 源码；未下载任何数据集、标注记录、扰动副本或权重，未登录、接受条款、使用本机认证、连接实验服务器、安装软件或运行训练／推理。

## 首页：五问答案与需要纠正的前提

**[未能确认] 当前不能确认存在可直接使用的 WOMD AutoBot checkpoint。** UniTraj 官方未发布可确认的 WOMD AutoBot 权重；Beyond Accuracy 只公布了拟用文件名并写明稍后发布；TAROT 有 AutoBot 链接，但训练数据、WOMD 版本及训练配置未明。证据见 Q1。

**[读到] CausalAgents 的标注对象确实是相对于 AV／SDC 的其他交通参与者。** 但它是对验证集来源的 **20 秒段中任意时刻** 的判断，并非对当前 3 秒评估窗的专门标注；论文采用五人标注的并集。精确发布记录数和标签对应的 WOMD 小版本没有从作者材料得到完整确认。见 Q2。

**[未能确认] v1.1 标签与 v1.2／v1.3.x 的 scenario_id、Track.id 能否全部直接对齐，公开材料没有保证。** ScenarioNet 明确面向 v1.2，代码结构可能兼容其他版本，但不等于已验证兼容；验证集磁盘体积位于需登录的下载链路，本次未读。见 Q3。

**[未能确认] 可确定截断规则，不能确定 K=14、31 的真实截断率。** 原始论文报告 46% 的场景超过 32 个 agents，但没有证明这等同于“当前帧有效、非 SDC”的候选数；本地代码的类型过滤针对预测中心，`map_range` 针对地图，不是上下文对象过滤。见 Q4。

**[推断] 链路是 scenario TFRecord → ScenarioNet → AutoBotDataset／BaseDataset → HDF5 cache。** 本地及当前上游通用默认为 `past_len=21,future_len=60`，没有按 WOMD 自动切成 11／80；直接沿用会把预测中心时间从原始索引 10 移到 20。见 Q5。

**[读到] 另外两个不可混用的概念：** `max_num_agents` 包含目标槽位，因此 K=14／31 对应 15／32 个总槽位（Q4）；CausalAgents 扰动副本是 **tf.Example**，不能当成 ScenarioNet 要求的 **Scenario proto** 输入（Q2、Q5）。

---

## 证据记号与版本定位

- **[读到]**：来源直接陈述，或代码的静态行为；不代表本次已经执行验证。
- **[推断]**：由所列事实或代码推导，明确保留前提。
- **[未能确认]**：缺少公开证据，或触及本任务的登录／下载停止条件。
- GitHub 链接固定在提交哈希。Issues／网页是访问时快照，不能伪称属于某次代码提交。每个已获取来源的 URL、UTC 与台北访问时间、提交和内容 SHA-256 见 `SOURCES_CL193.md`；原文保存在 `sources/`。

| 记号 | 仓库 | 本次固定提交 |
|---|---|---|
| U | vita-epfl/UniTraj | `0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1` |
| B | beyond-accuracy/beyond-accuracy | `6432c5996e7700051f8b2b62020d8bfa0a38d363` |
| C | google-research/causal-agents | `737b438211e44167fbc2eac1484e8a68da50e1be` |
| S | metadriverse/scenarionet | `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170` |
| A | roggirg/AutoBots | `0ceb8f7f4c6e011ed0af879bc9cc3e9c1ad53351` |
| T | vita-epfl/TAROT | `bbb6ce273e58c07b8cfca0b6f18a8c7025d727e8` |
| W | waymo-research/waymo-open-dataset | `99a4cb3ff07e2fe06c2ce73da001f850f628e45a` |
| P | Beyond Accuracy 项目页源仓库 | `8bea27810c48d99cbe833ca853e842770aa9dbf0` |
| H | Beyond Accuracy HF 数据卡 | `d0b62cc3ed0b651dfe3056fefbbd80952f273b44` |

**[读到] 本地源文件的身份单独处理。** 指定副本的 `datasets/base_dataset.py` SHA-256 为 `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3`，不能把它直接说成 U 提交的原文件。逐行比较发现仅两处差异：本地 L65–67 要求显式正整数 `load_data_workers`；本地 L441 直接索引 `remove_outliers`，上游使用带 False 默认值的 `.get`。其余正文相同，上游在第一处以后行号比本地少 2。本地 `config.yaml`、`autobot.yaml`、`autobot_dataset.py`、`models/autobot/autobot.py` 与 U 对应文件逐字节相同。副本原始提交未附在允许读取的文件中，**[未能确认]**；这里用内容哈希和本地行号定位，不捏造原始提交。

## Q1：公开 WOMD AutoBot checkpoint

### 1. 三处的明确结论

| 检查范围 | 结论 | 证据及限定 |
|---|---|---|
| UniTraj 官方 README、releases、issues | **没有（本次所查官方发布渠道）[读到]** | README 给训练／评估方法，未提供权重下载；公开 releases API 返回空数组。Issue #17 的维护者在 2024-08-28 说明因 Waymo 许可限制当时不能公开 checkpoint；Issue #63 是请求发布权重，没有评论或权重链接。该结论不是“全网绝不存在”。 |
| Beyond Accuracy 仓库及项目页 | **没有（尚未公开）[读到]** | README L28 明确说训练好的 checkpoints 将添加到项目页；L73–77 是预期本地路径表，不是可下载资产。仓库树无这些 `.ckpt`，releases 为空；项目页只链接代码、LOO 分数，未给权重链接。 |
| AutoBot 原作者与追加来源 | **原作者没有 [读到]；其他来源未能确认 WOMD 权重 [未能确认]** | 原作者支持数据集列表不含 WOMD，README／项目页／releases 未见 WOMD checkpoint。TAROT 的 `autobot.ckpt` 确有公开落地页，但训练来源不明。PerReg README 的 checkpoint 项仍在 Coming Soon。 |

定位：[U README.md L48–153](https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/README.md#L48-L153)；[UniTraj releases](https://api.github.com/repos/vita-epfl/UniTraj/releases?per_page=100)；[Issue #17 维护者原评论](https://github.com/vita-epfl/UniTraj/issues/17#issuecomment-2315624893)；[Issue #63](https://github.com/vita-epfl/UniTraj/issues/63)；[B README.md L25–28](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/README.md#L25-L28)、[B README.md L66–81](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/README.md#L66-L81)；[P index.html L118–135](https://github.com/beyond-accuracy/beyond-accuracy.github.io/blob/8bea27810c48d99cbe833ca853e842770aa9dbf0/index.html#L118-L135)；[A README.md L1–10](https://github.com/roggirg/AutoBots/blob/0ceb8f7f4c6e011ed0af879bc9cc3e9c1ad53351/README.md#L1-L10)；[原作者项目页](https://fgolemo.github.io/autobots/)；[R README.md L65–69](https://github.com/vita-epfl/PerReg/blob/319fb727f716178ef9019aa1a759b63934c4b88d/README.md#L65-L69)。

**[读到] 许可时间不能混用。** Issue #17 是 2024 年的维护者发布决定。当前公开的 Waymo 非商业协议（March 2025）§2(c) 已明文允许附带协议、署名和非商业限制发布训练模型；因此不能把旧 issue 推广成“当前协议一律禁止权重公开”。它也不证明作者已经发布权重。[Waymo 条款](https://waymo.com/open/terms/)

### 2. 找到的权重线索逐项登记（未下载）

| 线索 | 是否已有下载／登录要求 | 研究许可 | 数据、K、帧数 |
|---|---|---|---|
| B：`ckpts/WOMD/Autobot_WOMD.ckpt`，epoch 90 | **[读到]** 仅文件名，尚无发布链接；**[未能确认]** 未来是否需登录 | **[读到]** 代码 LICENSE 为 AGPLv3-or-later，并写 personal/research；**[未能确认]** 尚未发布的权重自身许可 | **[读到]** README 将 Waymo 数据流程标为 v1.1；方法配置总槽 32，故 **[推断] K=31**；全局配置 21／60。**[未能确认]** 实际训练时是否有 CLI overrides、同版本训练集和最终 resolved config。 |
| B：`ckpts/WOMD/Wayformer_WOMD.ckpt`，epoch 114 | 同上 | 同上；不能以代码许可替代权重／WOMD 数据许可 | 同上：方法总槽 32→K=31；配置 21／60。训练 artifact 未提供，不能认证实际权重长度。 |
| T：Drive 上 `autobot.ckpt` | **[读到]** README L24 有链接，匿名 HTML 显示文件名与下载入口；未打开下载接口。**[未能确认]** 实际下载能否无登录完成 | **[读到]** TAROT 代码 MIT；**[未能确认]** Drive 权重的单独许可及训练数据附加条款 | **[未能确认]** 数据集、WOMD 版本、K、past/future 全部未绑定到该文件；不能用 UniTraj 当前默认值替代。 |

来源：[B README.md L43–77](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/README.md#L43-L77)、[B LICENSE L1–9](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/LICENSE#L1-L9)、[B unitraj/configs/config.yaml L31–38](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/unitraj/configs/config.yaml#L31-L38)、[B unitraj/configs/method/autobot.yaml L25–34](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/unitraj/configs/method/autobot.yaml#L25-L34)、[B unitraj/configs/method/wayformer.yaml L33–42](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/unitraj/configs/method/wayformer.yaml#L33-L42)；[T examples/motion_prediction/README.md L15–25](https://github.com/vita-epfl/TAROT/blob/bbb6ce273e58c07b8cfca0b6f18a8c7025d727e8/examples/motion_prediction/README.md#L15-L25)、[T examples/motion_prediction/tarot_config.yaml L1–12](https://github.com/vita-epfl/TAROT/blob/bbb6ce273e58c07b8cfca0b6f18a8c7025d727e8/examples/motion_prediction/tarot_config.yaml#L1-L12)、[T LICENSE L1–21](https://github.com/vita-epfl/TAROT/blob/bbb6ce273e58c07b8cfca0b6f18a8c7025d727e8/LICENSE#L1-L21)；[TAROT 权重落地页，仅 HTML](https://drive.google.com/file/d/19Ak1Is2JEzI8QNusV2j2Z2i3cFzxyCVP/view?usp=sharing)。

**[读到] B 还列了 AV2 AutoBot／Wayformer 的路径，但也未发布；它们不是 WOMD 训练权重。** B 的 Hugging Face 仓库发布的是 LOO 分数表，数据卡没有将其称作 checkpoints；本次只读卡片及元数据，没有读取 parquet。[B README.md L71–77](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/README.md#L71-L77)；[H README.md L59–85](https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores/blob/d0b62cc3ed0b651dfe3056fefbbd80952f273b44/README.md#L59)。

**[读到] 配置不一致。** 本地及 U `autobot.yaml` 为 `max_num_agents=15,map_range=100`；B 为 `32,150`。两者主干架构值虽可在 YAML 中对照，但无权重附带的最终训练配置，**[未能确认]** 二进制可直接载入、训练 K 和时长与任一当前 YAML 一致。[本地 configs/method/autobot.yaml L1–34](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/configs/method/autobot.yaml:1)；[B unitraj/configs/method/autobot.yaml L1–34](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/unitraj/configs/method/autobot.yaml#L1-L34)。

**[读到] 原作者代码 LICENSE 是 BSD-3-Clause，支持 nuScenes、Argoverse、TrajNet++、Interaction；这不能构成 WOMD 权重的研究授权。** [A README.md L1–10](https://github.com/roggirg/AutoBots/blob/0ceb8f7f4c6e011ed0af879bc9cc3e9c1ad53351/README.md#L1-L10)；[A LICENSE L1–28](https://github.com/roggirg/AutoBots/blob/0ceb8f7f4c6e011ed0af879bc9cc3e9c1ad53351/LICENSE#L1-L28)。

## Q2：CausalAgents 标注的确切范围

### 1. 相对于谁，以及时间范围

**[读到] 相对于 AV／SDC。** 论文附录 A 的原句是：“A causal agent is one whose presence would modify or influence human driver behavior in any way.”§3.1 说明对象包括车、行人、骑行者，判定范围为完整 20 秒段任意时刻；采用验证集来源的长段，供 regular 和 interactive 的重叠短窗使用。[论文 v2 §3.1，PDF p.4；附录 A，p.16](https://arxiv.org/pdf/2207.03586)。官方 proto 也将其定义为影响 AV 真值轨迹的对象：[C protos/causal_labels.proto L29–34](https://github.com/google-research/causal-agents/blob/737b438211e44167fbc2eac1484e8a68da50e1be/protos/causal_labels.proto#L29-L34)。

**[推断]** 标签可以在主体上与“只评 ego”对应，但不能解释成“该对象必然影响这一个 3 秒未来窗”。推导依据就是上述长段、任意时刻的标注口径；不是新实验结论。

### 2. 划分、数量、版本

| 项目 | 核查结果 |
|---|---|
| 划分 | **[读到]** WOMD validation 的来源长段；论文称 regular、interactive validation 均可使用，README 发布验证集扰动副本。不是训练集和测试集的全量人工标签。论文 §3.1 p.4；[C README.md L3–8](https://github.com/google-research/causal-agents/blob/737b438211e44167fbc2eac1484e8a68da50e1be/README.md#L3-L8)。 |
| 精确覆盖数量 | **[未能确认]** 作者 README／proto／论文未给可核验的标签 TFRecord 总记录数、唯一 scenario_id 数以及长段→短窗映射总量。不能将 WOMD 全验证集数直接当作标签数。论文 §4.3 p.9 的约 30k、约 70% 是数据增强抽样说明，不是精确覆盖清单。 |
| v1.0／v1.1／v1.2 | **[读到]** 官方仓库 Issue #1 的用户报告引用了 `...causal_agents/v1.1/validation/...` 的扰动文件路径；**[推断]** 公开发布线索指向 v1.1，且 2022 年论文早于 2023 年 v1.2。**[未能确认]** 作者没有在 README／proto 中明确把独立标签文件绑定到 v1.1 的某个具体发布；不能排除其标签来源为更早版本后沿用。 |

版本线索：[CausalAgents Issue #1](https://github.com/google-research/causal-agents/issues/1)（仅阅读 issue 的文字，未访问其存储桶链接）；[W LOG.md L139–148](https://github.com/waymo-research/waymo-open-dataset/blob/99a4cb3ff07e2fe06c2ce73da001f850f628e45a/LOG.md#L139-L148)、[W LOG.md L210–222](https://github.com/waymo-research/waymo-open-dataset/blob/99a4cb3ff07e2fe06c2ce73da001f850f628e45a/LOG.md#L210-L222)。**[读到]** Beyond Accuracy 的 44,058 是它自己处理后用于审计的 SDC 场景数，不是 CausalAgents 官方标签总数：[B README.md L100–103](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/README.md#L100-L103)、[H README.md L68–74](https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores/blob/d0b62cc3ed0b651dfe3056fefbbd80952f273b44/README.md#L68)。

### 3. 文件、键与对象覆盖

**[读到]** 标签是 TFRecord，record 内容为 `waymo.causal_agents.CausalLabels`，不是 `tf.train.Example`。`scenario_id` 是 string、字段号 2；`labeler_results` 是重复子消息、字段号 1；子消息的 `causal_agent_ids` 是重复 string、字段号 1。官方发布 proto 没有单独 `labeler_id` 字段，也没有逐帧、距离或每个对象的显式负标签字段。[C protos/causal_labels.proto L16–34](https://github.com/google-research/causal-agents/blob/737b438211e44167fbc2eac1484e8a68da50e1be/protos/causal_labels.proto#L16-L34)。

**[读到]** 对象字符串对应 Scenario 中的 **Track.id**，不是 `tracks` 下标、`sdc_track_index`，也不是排序后的模型槽位；README 提醒可能有重复 ID 和无法解析的输入。[C README.md L30–45](https://github.com/google-research/causal-agents/blob/737b438211e44167fbc2eac1484e8a68da50e1be/README.md#L30-L45)；[W src/waymo_open_dataset/protos/scenario.proto L62–66](https://github.com/waymo-research/waymo-open-dataset/blob/99a4cb3ff07e2fe06c2ce73da001f850f628e45a/src/waymo_open_dataset/protos/scenario.proto#L62-L66)。

**[读到]** 标注任务要求寻找所有影响 AV 的三类交通参与者；公开政策未给“只标最近 K 个”或固定半径。**[未能确认]** UI 实际可见范围和所有原始 tracks 是否都被完整审查。**[推断]** 在已确认覆盖的场景中，“未入任何正标签列表”可按论文并集规则视作非因果；但缺失整个场景标签、无法解析的 ID、不能匹配到当前版本的 ID，不能据此视为非因果。依据：论文 §3.1／附录 A；上述 proto 和 README。

### 4. 标注者与聚合

**[读到]** 论文每段 5 人，任何一人选中即进入 causal 并集；README 更谨慎地写每场景至少 5 人。不是多数票。模糊情形尽量纳入正标签。[论文 §3.1，p.5](https://arxiv.org/pdf/2207.03586)；[C README.md L32–35](https://github.com/google-research/causal-agents/blob/737b438211e44167fbc2eac1484e8a68da50e1be/README.md#L32-L35)。

**[推断]** B 的解析器同时生成 `union`、`majority`，后者不是 CausalAgents 论文默认。其计数循环没有先在每位标注者内去重，所以在 README 已警告重复 ID 的条件下，`cnt>=3` 不能无条件等价于“三个不同的人”。这是静态代码推断，未读取标签验证发生率。[B tools/parse_causal_labels.py L90–101](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/tools/parse_causal_labels.py#L90-L101)。

### 5. 获取方式与体积

**[读到]** 官网注册、Google 登录及接受 Waymo 数据协议后，才按 README 指引访问 `waymo_open_dataset_causal_agents`。本次没有登录、访问该桶或列举对象。**[未能确认]** 标签文件和四套扰动副本的字节数／GB 数：README 和论文没有可引用的明确容量，登录后清单未读。[C README.md L12–19](https://github.com/google-research/causal-agents/blob/737b438211e44167fbc2eac1484e8a68da50e1be/README.md#L12-L19)。

**[读到]** 四种扰动是 RemoveNoncausal、RemoveNoncausalEqual、RemoveStatic、RemoveCausal；删除采用所有时间步 valid=False。副本格式为分片 TFRecord 中的 WOMD **tf.Example**。因此与原始 **scenario** 格式不能互换。[C README.md L49–84](https://github.com/google-research/causal-agents/blob/737b438211e44167fbc2eac1484e8a68da50e1be/README.md#L49-L84)。

### 6. 论文统计结果相关许可

**[读到]** 代码 Apache-2.0；数据获取受 Waymo 协议约束，不能把代码许可当作数据许可。README 另要求引用 CausalAgents。[C README.md L14–18](https://github.com/google-research/causal-agents/blob/737b438211e44167fbc2eac1484e8a68da50e1be/README.md#L14-L18)、[C README.md L86–98](https://github.com/google-research/causal-agents/blob/737b438211e44167fbc2eac1484e8a68da50e1be/README.md#L86-L98)。

**[读到]** 当前 Waymo 协议的非商业用途明确包括研究、科学发表和研究性 benchmarking；§1 要求归属声明／指定引用；§2(a) 允许论文示意所需的小量数据摘录，§2(b) 限制数据及其修改副本仅向已注册并同意条款者分发。§3 涉及隐私，§4 禁止车辆运行、生产系统及主要商业用途，§5 含 Limited Non-Assert。FAQ 明确将大学研究者发布算法 benchmark 结果、附小量示例并正确署名列为允许使用。[协议（March 2025）](https://waymo.com/open/terms/)；[官方 FAQ 的 acceptable use 示例](https://waymo.com/open/faq/)。

**[推断]** 在这些条件下报告基于标签的汇总统计属于被列举的研究发表用途；这并不授权公开全量标签／扰动数据。**[未能确认]** 登录后标签包是否另附补充条款，本次没有读到。无需把参加 leaderboard 的比赛条款误套成普通论文必须参赛的要求。

## Q3：数据版本能否对上

### 1. 转换器与 UniTraj 的实际假设

| 层 | [读到] 代码证据 | 兼容结论 |
|---|---|---|
| ScenarioNet CLI | `--version` 默认 `v1.2`，被作为输出 dataset_version 传入，没有据此选择不同 reader；[S scenarionet/convert_waymo.py L19–49](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/convert_waymo.py#L19-L49)、[S scenarionet/convert_waymo.py L77–85](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/convert_waymo.py#L77-L85)。 | **[读到]** v1.2 是标注默认值；**[推断]** 单纯更改此参数不会升级 proto 或证明兼容。 |
| 文件读取 | `os.listdir` 后按索引截取；无按版本匹配的文件名正则；实际只要求路径含 `tfrecord` 且为文件。`TFRecordDataset(...,compression_type="")` 后用自带 Scenario proto 解析；[S scenarionet/converter/waymo/utils.py L428–469](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/converter/waymo/utils.py#L428-L469)。 | **[读到]** 预期未压缩 TFRecord／Scenario，不能直接喂 tf.Example 或压缩流。文件列表没有排序，指定第 1 个文件不保证就是编号 00000。 |
| proto 字段 | 用 timestamps、tracks、states、map_features、dynamic_map_states、SDC 下标、tracks_to_predict 等；driveway 用 `HasField` 判断；[S scenarionet/converter/waymo/utils.py L150–208](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/converter/waymo/utils.py#L150-L208)、[S scenarionet/converter/waymo/utils.py L211–237](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/converter/waymo/utils.py#L211-L237)、[S scenarionet/converter/waymo/utils.py L360–420](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/converter/waymo/utils.py#L360-L420)。 | **[推断]** 旧版缺可选字段或新版增加未使用字段时，所需子集可能仍可解析；**[未能确认]** v1.0／v1.1／v1.3.x 全链路兼容，未做数据实测。 |
| UniTraj | 读取 ScenarioNet summary/mapping 和场景字典，不按 WOMD 版本分支；[本地 datasets/base_dataset.py L46–60](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:46)、[本地 datasets/base_dataset.py L122–129](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:122)、[本地 datasets/base_dataset.py L154–198](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:154)。 | **[读到]** 没有官方版本白名单；**[未能确认]** 任意 WOMD 版本转换成功就一定适配训练好的权重。 |

**[读到] 文档／使用证据：** S 文档明确用 v1.2.0；UniTraj Issue #18 的用户给出 v1.2.1 转换命令和实际缓存问题，维护者回复容量。这是使用报告，不是维护者的完整兼容矩阵。B README 对 v1.1 给出 ScenarioNet 流程，也是该项目的使用说明。[S documentation/waymo.rst L41–86](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/documentation/waymo.rst#L41-L86)；[U Issue #18](https://github.com/vita-epfl/UniTraj/issues/18)；[B README.md L43–57](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/README.md#L43-L57)。

### 2. checkpoint 对应版本

**[未能确认]** Q1 没有认证通过的公开 WOMD 权重。B 的数据流程／LOO 卡明确 v1.1，但不能将此提升为未发布权重中记录的精确训练数据版本；TAROT 全部未明；U 和 A 没有相应公开 artifact。不得根据发布时间或当前 `--version` 默认值猜训练版本。

### 3. 版本变更与 ID 稳定性

| Motion 版本 | [读到] 公开变更 | 对本任务的含义 |
|---|---|---|
| v1.0 | 2021 年初始发布；W `LOG.md` March 2021。 | 没有跨版 ID 保证。 |
| v1.1 | 增加 lane connections、boundaries、neighbors；提高 timestamp 精度、调整 stop-sign Z。代码日志写 September 2021，官网搜索索引版本表写 August 2021；保留这个日期差异。 | 地图增强不是“ID 一定未变”的声明。 |
| v1.2.0 | 2023-03：训练窗口首秒 lidar、driveway、road-edge 高度调整；tf.Example 地图上限 30k 点、1m 采样。 | 注意 scenario 与 tf.Example 地图表示变化。 |
| v1.2.1 | 2024-03：相机 token／embedding，lidar 时间戳与 pose 对齐修复。 | 不应将其当作原始轨迹和全部 ID 已经核对一致。 |
| v1.3.0 | 2024-10：改善交通灯时间对齐。 | 公开日志没有 ID 稳定承诺。 |
| v1.3.1 | **[读到]（仅官网公开搜索索引片段）** 2025-10 加入 `sdc_paths`，示例有效 SDC 未来路线。 | 完整下载页需登录，未读；公开索引和派发前提一致。 |

来源：[W LOG.md L51–86](https://github.com/waymo-research/waymo-open-dataset/blob/99a4cb3ff07e2fe06c2ce73da001f850f628e45a/LOG.md#L51-L86)、[W LOG.md L139–148](https://github.com/waymo-research/waymo-open-dataset/blob/99a4cb3ff07e2fe06c2ce73da001f850f628e45a/LOG.md#L139-L148)、[W LOG.md L210–228](https://github.com/waymo-research/waymo-open-dataset/blob/99a4cb3ff07e2fe06c2ce73da001f850f628e45a/LOG.md#L210-L228)；[Waymo 官网版本表的公开索引来源](https://waymo.com/intl/de/open/download/)。该索引还写 Motion Prediction leaderboard 基于 v1.2。本次没有借其他语言页面登录或绕过认证，索引证据单独记录于 `sources/waymo_version_search_note.md`。

**[读到]** proto 只说 scenario_id 为场景唯一标识、Track.id 为所跟踪对象的非负唯一标识；并未说跨发行版或跨短窗稳定。ScenarioNet 把 Track.id 转为 string，保留 scenario_id；`|source_file` 是读取时临时拼接，转换时又拆开。[W src/waymo_open_dataset/protos/scenario.proto L62–66](https://github.com/waymo-research/waymo-open-dataset/blob/99a4cb3ff07e2fe06c2ce73da001f850f628e45a/src/waymo_open_dataset/protos/scenario.proto#L62-L66)、[W src/waymo_open_dataset/protos/scenario.proto L99–112](https://github.com/waymo-research/waymo-open-dataset/blob/99a4cb3ff07e2fe06c2ce73da001f850f628e45a/src/waymo_open_dataset/protos/scenario.proto#L99-L112)；[S scenarionet/converter/waymo/utils.py L170–208](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/converter/waymo/utils.py#L170-L208)、[S scenarionet/converter/waymo/utils.py L364–398](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/converter/waymo/utils.py#L364-L398)、[S scenarionet/converter/waymo/utils.py L464–468](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/converter/waymo/utils.py#L464-L468)。

**[未能确认]** CausalAgents 对 v1.2、v1.3.0、v1.3.1 的标签 join 成功率、对象身份及时间窗口一致性，均无充分公开证据。**[推断] 最小验证量：** 若已经知道同一带标签场景在各版本的位置，1 个标签记录＋各版同一场景记录足以做一个匹配实例；实际分发以分片为单位时，可从各版至少 1 个含重合场景的验证分片与标签记录开始。要比较对象语义，还须核对 SDC、对象类型、时间戳和轨迹，不只看 ID 数字。一个分片只能验证样本，不能证明全集稳定；若无 ID→分片映射，无法保证随意读一个分片就能找到匹配，可能需要扫描标签和各版验证集的全部 ID。

### 4. 最小数据及验证集体积

**[推断]** 只做所述 oracle 评估不需要 WOMD 训练集；输入至少是原始 scenario 格式的所选 validation 场景、相应标签及可用模型权重。单纯计算轨迹／地图输入，不要求读取额外原始 lidar／相机。依据是 S 实际读取字段和 U 模型输入；这不是对整个下载包体积的估算。

**[未能确认]** scenario validation 全集、CausalAgents 重合子集的确切 GB 数。英文下载页和 motion 文档页返回登录跳转，本次停止；可读 README 没有对应容量。没有用训练集、感知数据集、tf.Example、LOO 分数文件或 HDF5 缓存的大小冒充 validation scenario 大小。需用户未来自行查看已登录页对应版本与目录的容量说明；本任务未进行该动作。

## Q4：K=14、31 的截断率

### 1. 不下数据能读到的对象统计

| 来源及口径 | [读到] 数字 | 能否直接回答截断率 |
|---|---|---|
| WOMD 原始论文 §3.2／Fig.2，PDF p.4 | 场景总 agents 的分布：46% >32，11% >64；包括 vehicles、pedestrians、cyclists。 | **[未能确认]** 图和正文未明确等同于当前帧有效非目标对象，未报告本地候选规则下 >14、>31 的比例；不可写成“K=31 截断率 46%”。 |
| 官方 About／S 文档的长段总量 | 103,354 个 20 秒段，10.8M 个带 track ID 对象。 | **[推断]** 粗除约 104.5 对象／长段；原数经过四舍五入，且不是短窗或当前帧分布。不能据此算截断率。 |
| CausalAgents §3.2／Fig.3，PDF p.5 | 场景平均 causal 比例 13%，93% 场景 causal 比例 <30%。 | 描述标签比例而不是当前候选对象数；不能反推出 K 截断概率。 |
| B 的公开 HF 数据卡 | 5,573,080 个 agent-score 行，220,290 个 model-scene 行，5 个模型，共 44,058 个 Waymo SDC 场景；总槽 32，slot 0 不列出。 | **[推断]** 已入模非目标对象平均 `5573080/220290≈25.30`；这是截断后、卡片定义的非空槽计数，不是完整场景人数，也不保证全部当前有效；无法识别恰好 31 与超过 31。 |

来源：[WOMD 原始论文 §3.2／Fig.2](https://arxiv.org/pdf/2104.10133)；[Waymo About](https://waymo.com/open/about/)；[S documentation/waymo.rst L9–20](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/documentation/waymo.rst#L9-L20)；[CausalAgents §3.2／Fig.3](https://arxiv.org/pdf/2207.03586)；[H README.md L61–92](https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores/blob/d0b62cc3ed0b651dfe3056fefbbd80952f273b44/README.md#L61)。未下载／遍历 B 的分数表来构造分布。B 论文链接返回 HTTP 403，项目页 Paper 标为 soon，全文未读；只引用其公开仓库与卡片。

### 2. 本地 `base_dataset.py` 的候选、排序、截断规则

以下均为 **[读到] 静态代码**，行号为指定本地副本。

1. **全部 tracks 进入轨迹数组。** 遍历 `scenario['tracks']`，切 `starting_frame : starting_frame+past_len+future_len`；长度不足时在前面补零，再乘采样 mask。此处没有按 vehicle/pedestrian/cyclist 删除上下文。[本地 datasets/base_dataset.py L156–198](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:156)。
2. **中心筛选与上下文筛选分开。** `get_interested_agents` 只筛 `track_index_to_predict`，要求中心当前帧 valid、中心类型在配置 `object_type`。这不会删除其他类型的邻居。[本地 datasets/base_dataset.py L652–674](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:652)。
3. **转换到中心坐标并处理 valid。** 历史无效帧的特征置零；未来无效帧也置零，但上下文是否入选不以“未来完整有效”为条件。[本地 datasets/base_dataset.py L544–598](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:544)。
4. **真正删除历史全无效对象。** `valid_past_mask = ~(sum(valid_history)==0)`，仅保留历史中至少一帧有效的对象，包括目标自身。[本地 datasets/base_dataset.py L600–606](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:600)。
5. **按当前帧二维欧氏距离排序。** 以最后一个历史帧相对中心的 x,y 求范数；当前无效对象的排序距离改为 `1e10`，再 `np.argsort(...)[...,:max_num_agents]`。**当前无效是排到尾部，不是硬删除**；若当前有效对象不足，它们仍可能作为历史有效对象被选入。[本地 datasets/base_dataset.py L620–634](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:620)。
6. **总槽位包含目标。** 中心当前有效且相对距离为零，代码将新目标索引硬设为 0；不足总槽位数时补零。正常目标居首的条件下，`max_num_agents=15/32` 分别容纳 K=14/31 个非目标对象。代码没有为距离同为零的重复／重合对象单独规定稳定 tie-break，因此“目标必在 0”是实现假定，未在数据上验证。[本地 datasets/base_dataset.py L620–645](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:620)。
7. **没有对象到 SDC 的半径阈值。** 此截断阶段只按距离排序；`map_range` 在地图 polyline 的范围裁切中使用，不能当作 100m／150m agent 半径。[本地 datasets/base_dataset.py L620–645](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:620)、[本地 datasets/base_dataset.py L736–755](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:736)。
8. **可选后置 outlier mask。** 若 `remove_outliers=True`，在已截断的非目标槽位上，以距地图 lane samples ≥5m 将历史 mask 清零；不重新排序、不补入下一个对象。它减少有效输入，但不改变“截断前 candidates”集合。本地直接索引该配置，通用 YAML 没有此键；未经其他 overrides 补齐会出错。[本地 datasets/base_dataset.py L441–448](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:441)、[本地 configs/config.yaml L1–34](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/configs/config.yaml:1)。

**[推断] 对计数口径的具体影响：** 场景内仅在未来出现的对象会被历史全无效规则去掉；“当前有效候选数”还排除历史曾出现而当前无效者，而原代码保留其尾部排序资格。类型配置与地图范围不能作为上下文排除条件。应分别记录 `N_history`（非目标、历史至少一次有效）和 `N_current`（非目标、当前有效）；用户所问“合格”若指当前可替换对象，应明确采用 `N_current`，不能和 `N_history` 混算。依据为上述 L600–624。

### 3. WOMD 的预测中心及 SDC 设置

**[读到]** S 将 WOMD `tracks_to_predict.track_index` 解析成 Track.id 键的 metadata；同时从 `sdc_track_index` 得到 `sdc_id`。U 默认 `only_train_on_ego=False`，若 metadata 有 `tracks_to_predict`，用其键选中心；只有字段为 None／不存在才走 `trajectory_filter`，空字典不会触发这个 fallback。[S scenarionet/converter/waymo/utils.py L375–420](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/converter/waymo/utils.py#L375-L420)；[本地 datasets/base_dataset.py L313–343](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:313)。

**[读到] 设 `only_train_on_ego=True` 即可选 SDC，不需修改中心选择代码。** 该分支没有 `is_validation` 限定，所以名称虽叫 only_train，也影响 validation；中心仍须通过当前有效和类型检查。已有 cache 可能被直接复用，配置改变须让预处理重新产生对应记录；否则 switch 未必作用于旧缓存。[本地 datasets/base_dataset.py L28–34](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:28)、[本地 datasets/base_dataset.py L52–60](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:52)、[本地 datasets/base_dataset.py L315–323](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:315)、[本地 datasets/base_dataset.py L652–674](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:652)。这里没有实际改配置或创建数据 cache。

**[读到]** fallback 的类型、50% 有效比例、vehicle 移动距离 ≥2m 等属于中心候选筛选，不能套给全部上下文；WOMD 正常 `tracks_to_predict`／SDC 分支绕过该函数。[本地 datasets/base_dataset.py L324–343](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:324)、[本地 datasets/base_dataset.py L993–1010](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:993)。

### 4. 最少读取多少才能实测

**[未能确认]** 本次不能给 K=14 或 K=31 的百分比，也没有用分布图目测编造数值。

**[推断]** 只要 1 个含有效 SDC 的 scenario 就能算一个实例；实用的最小试读单位是 1 个原始 validation TFRecord 分片，不需要推理。对于选定起始帧和 past_len，逐场景计 `N_current`／`N_history`、累计 `N>K`，即可得到**该分片**的截断率；若只看有 CausalAgents 标注的交集，还必须读对应标签 ID。没有样本代表性假设，单分片结果不能当作全集估计。

**[读到]** 一个具体可引用的规模例子：2023 WOSAC 参赛者技术报告 §3.1 说明 WOMD v1.2 validation 共 44,097 场景，其首个 TFRecord 有 **287 场景**；这是作者实际使用的 v1.2 分片报告，不保证所有分片或 v1.3.1 都是 287。[技术报告 §3.1](https://arxiv.org/html/2306.15914v1#S3.SS1)。S 文档的 validation 文件名也显示 `of-00150`。[S documentation/waymo.rst L63–75](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/documentation/waymo.rst#L63-L75)。

## Q5：预处理链路、环境与时间结构

### 1. 从 scenario 到模型输入

| 步骤 | [读到] 工具／输出 | 代码定位 |
|---|---|---|
| 原始输入 | 用户另行获取的未压缩 scenario TFRecord；TensorFlow record reader，自带 Scenario proto 解析 | [S scenarionet/converter/waymo/utils.py L454–469](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/converter/waymo/utils.py#L454-L469) |
| ScenarioNet 转换 | `python -m scenarionet.convert_waymo`，得到每场景 pickle 和 summary/mapping | [S scenarionet/convert_waymo.py L19–49](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/convert_waymo.py#L19-L49)、[S scenarionet/convert_waymo.py L77–85](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/convert_waymo.py#L77-L85)、[S scenarionet/converter/utils.py L216–256](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/converter/utils.py#L216-L256) |
| UniTraj 数据集 | `build_dataset` 根据 `method.model_name` 选择 `AutoBotDataset`；该类仅继承 `BaseDataset` | [本地 datasets/__init__.py L8–22](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/__init__.py:8)、[本地 datasets/autobot_dataset.py L1–7](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/autobot_dataset.py:1) |
| 中心化／裁切／缓存 | `preprocess → process → postprocess`，HDF5 每个目标一条记录；SDC-only 情形每合格场景对应一个中心 | [本地 datasets/base_dataset.py L111–148](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:111)、[本地 datasets/base_dataset.py L313–343](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:313)、[本地 datasets/base_dataset.py L453–469](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:453) |

**[推断]（供将来已获数据后使用的命令形式，本次未执行）** 以下是把官方训练目录示例替换为验证目录、并显式限定一个文件的转换命令；其中版本必须据实际数据填写，不应仅为了输出文件名写 v1.2：

```bash
python -m scenarionet.convert_waymo \
  -d /path/to/converted_validation \
  --raw_data_path /path/to/uncompressed/scenario/validation \
  --version v1.2 --num_workers 1 --num_files 1
```

**[读到]** `--num_files 1` 按 `os.listdir` 返回顺序截取，并不保证选编号 00000；原始目录只放拟转换文件才能确保该命令指向已选分片。[S scenarionet/converter/waymo/utils.py L428–442](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/converter/waymo/utils.py#L428-L442)。

**[读到] ID 保存的局限：** S 保留原始 Track.id；本地 U `ret_dict` 保存中心 ID，但不保存排序后所有上下文对象 ID。**[推断]** 要把 oracle 换入／换出槽位与 CausalAgents 精确 join，预处理需同步保留 `valid_past_mask` 与 `topk_idxs` 对应的 ID 映射及截断外对象 ID，不能把模型槽号当 Track.id。B 已有同类 `obj_trajs_ids` 映射，可作为公开证据而非本次移植。[本地 datasets/base_dataset.py L387–405](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:387)、[本地 datasets/base_dataset.py L600–634](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:600)；[B unitraj/datasets/base_dataset.py L632–646](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/unitraj/datasets/base_dataset.py#L632-L646)。

### 2. Python 与关键依赖

| 部分 | [读到] 版本／依赖 | 证据与局限 |
|---|---|---|
| ScenarioNet 文档 | 推荐 Python 3.8–3.9，示例 3.9；Waymo 转换 TensorFlow 2.11.0、protobuf 3.20 | [S documentation/install.rst L8–14](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/documentation/install.rst#L8-L14)、[S documentation/waymo.rst L29–38](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/documentation/waymo.rst#L29-L38)。 |
| ScenarioNet 安装元数据 | `python_requires>=3.8`；另有 assert Python ≥3.6,<3.12；NumPy≥1.23、MetaDrive≥0.4.1.2、geopandas<1.0 等 | **[推断]** 两项版本检查交集为 3.8–3.11，但不等于这一范围都已与 TF 2.11 验证。[S setup.py L18–39](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/setup.py#L18-L39)、[S setup.py L75–84](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/setup.py#L75-L84)。 |
| `waymo-open-dataset` 对转换是否必需 | 当前 S 使用仓库自带 `scenario_pb2`，不导入官方 WOD wheel；setup 中 `waymo-open-dataset-tf-2-11-0` 是注释掉的旧 extras | **[读到]** 当前转换不必为了 proto 单独装 WOD 包。[S scenarionet/converter/waymo/utils.py L14–25](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/scenarionet/converter/waymo/utils.py#L14-L25)、[S setup.py L58–61](https://github.com/metadriverse/scenarionet/blob/d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170/setup.py#L58-L61)。 |
| UniTraj | README 使用 Python 3.9；requirements 包括 torch、pytorch-lightning、hydra-core、h5py、einops 等，关键训练库未锁版本 | [U README.md L48–65](https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/README.md#L48-L65)、[U requirements.txt L1–12](https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/requirements.txt#L1-L12)。不能从未锁版本文件得出唯一可重现环境。 |
| UniTraj 官方 Waymo metrics | evaluator 导入 TensorFlow、`waymo_open_dataset.metrics` 和 proto；base_model 在 Waymo 评估函数内导入它 | [U unitraj/models/base_model/waymo_eval.py L7–22](https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/base_model/waymo_eval.py#L7-L22)、[U unitraj/models/base_model/base_model.py L69–100](https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/base_model/base_model.py#L69-L100)。Issue #57 用户建议 `waymo-open-dataset-tf-2-12-0==1.6.7` 并获成功回复；这是单次环境线索，不是 TF2.11 与 TF2.12 可混装保证。 |
| Beyond Accuracy | README 声明测试过 Python3.10、PyTorch2.1.1／CUDA11.8；标签解析建议独立 TF 环境 | [B README.md L30–41](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/README.md#L30-L41)、[B README.md L59–63](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/README.md#L59-L63)。解析器本身手工读 proto wire format，只直接导入 TensorFlow，不必把 README 的 WOD 包建议误读为该脚本的实际 import。[B tools/parse_causal_labels.py L29–33](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/tools/parse_causal_labels.py#L29-L33)、[B tools/parse_causal_labels.py L78–86](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/tools/parse_causal_labels.py#L78-L86)。 |

**[读到]** 本地额外要求 `load_data_workers` 为显式正整数、配置提供 `remove_outliers`；原始通用 YAML 不含这两个键。标准 U `setup.py` 还构建 MTR CUDA 扩展，因此完整安装脚本与“仅阅读／转换／AutoBot”的依赖范围不同。本次没有安装或测试这些环境。[本地 datasets/base_dataset.py L65–67](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:65)、[本地 datasets/base_dataset.py L441–448](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:441)；[U setup.py L3–4](https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/setup.py#L3-L4)、[U setup.py L24–50](https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/setup.py#L24-L50)。

### 3. 历史、未来与中心时间

| 设定 | 历史（含当前） | 未来 | [推断] 解释 |
|---|---:|---:|---|
| WOMD 标准 prediction 窗 | 10 个 past＋1 个 current＝11 帧 | 80 帧 | **[读到]** 10Hz，91 个采样，论文称 9.1s 窗；当前为索引10。首尾时间差9.0s，不要把采样个数×0.1s和端点间隔混淆。 |
| 本地及 U 通用默认 | 21 帧 | 60 帧 | **[读到]** `starting_frame=[0]`，当前强制设21−1=20；默认路径其实是 nuScenes sample，没有 WOMD 专属默认覆盖。 |
| 派发中的 nuPlan 审计 | 2秒／21帧 | 6秒／60帧，只评前3秒 | **[读到]（派发设定）** 这是输入 brief 的设定，不是本次重新运行确认的结果。 |
| B 当前公开配置 | 21帧 | 60帧 | **[读到]** dataset/waymo.yaml 仅数据路径，无时长覆盖；**[未能确认]** 未发布权重训练时的 resolved config。 |

来源：[WOMD 论文 Appendix B，PDF p.12](https://arxiv.org/pdf/2104.10133)；[本地 configs/config.yaml L10–22](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/configs/config.yaml:10)、[本地 datasets/base_dataset.py L160–187](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:160)、[本地 datasets/base_dataset.py L313–365](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:313)；[B unitraj/configs/config.yaml L31–38](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/unitraj/configs/config.yaml#L31-L38)、[B unitraj/configs/dataset/waymo.yaml L1–7](https://github.com/beyond-accuracy/beyond-accuracy/blob/6432c5996e7700051f8b2b62020d8bfa0a38d363/unitraj/configs/dataset/waymo.yaml#L1-L7)。

**[推断] 时间对齐有两种不同含义，不能混称。** 以 WOMD 官方当前为0，记录索引0为−1s、索引10为0：沿用本地21／60且从0开始，会观察到索引20（官方+1s），预测索引21–80（官方+1.1至+7.0s），是**后移1秒后的2秒历史／6秒未来**。若坚持官方当前索引10，现有窗口只有11帧历史；不能凭空得到更早的10帧。要保留官方时间点需11／80，或11／60等明确裁未来的设定；这些都是时间结构说明，不是已验证的 checkpoint 配置。前3秒在10Hz未来序列中是30帧，这个评分切片不会自动补足历史。

**[推断]** AutoBot 把 `future_len` 用于可学习 query `Q` 的时间维，所以60帧权重直接改80帧不是单纯修改评分范围；是否兼容须核对 checkpoint 形状。代码有 `past_len` 参数，但本次未测试任何权重。[本地 models/autobot/autobot.py L175–176](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/models/autobot/autobot.py:175)、[本地 models/autobot/autobot.py L212–213](D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/models/autobot/autobot.py:212)。Issue #18 示例中的10／80仅是该用户配置，不是标准11／80的证据。

### 4. 转换后的磁盘量

**[读到]** UniTraj Issue #18（2024-08）的用户报告：WOMD v1.2.1 training 原始约350GB，AutoBot cache约1.3TB，Wayformer cache增长到数TB；维护者回复确认其所述约1.3T的存储需求。[原 issue](https://github.com/vita-epfl/UniTraj/issues/18)；[维护者回复](https://github.com/vita-epfl/UniTraj/issues/18#issuecomment-2317437789)。

**[未能确认]** 这不是“ScenarioNet每场景pickle大小”，也不是当前版本SDC-only validation HDF5每场景大小。原始文件、ScenarioNet文件、按预测中心展开的模型cache是三个层次；没有明确场景／中心数及配置、格式一致性，不能拿1.3TB除以其他来源的场景数得到可靠均值。所读S文档没有每场景磁盘数。最小实测可在未来获授权后转换一个已知场景或一个分片，分别统计上述层次字节数与有效中心数；本次未做。

## 核查停止点与交付校验

**[读到]（本次执行记录）** 英文 Waymo download／motion 页面进入认证跳转即停止；CausalAgents bucket 未访问；Beyond Accuracy PDF HTTP403 未继续认证；TAROT只读Drive落地HTML；HF只读元数据和README。公开仓库采用匿名HTTP按白名单获取文本，未克隆数据目录、下载权重、安装包或执行第三方研究代码。所有显式写入位于本任务目录，指定本地源码保持不变。

**[未能确认] 清单：** 可直接用的WOMD AutoBot权重及其训练配置；CausalAgents精确标签记录数、作者确认的绑定小版本／附加条款／容量；跨版ID全量稳定性；validation scenario容量；两种K的真实截断率；本机环境可运行性与每场景转换容量。每项所缺最小证据分别写在对应问题中，没有把这些空缺用推测填成事实。

交付：`REPORT_CL193.md`、`SOURCES_CL193.md`、`SHA256SUMS_CL193.txt`。清单包含报告、来源登记和证据快照等文件的SHA-256；不将清单自身放入自身形成循环。派发原文哈希重新核验为 `ad2bb687995d6e6f2bb5b337881ccfe478df894300a29159b06d0d42c739a14c`。
