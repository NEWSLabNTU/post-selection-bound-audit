# CL691 把关记录：“同向 / 方向相反”读法问询的两份答复（Fable 一次调用；Codex 原答复与 r4 补充答复）

级别 1 - 写错的代价是按没有独立想过的意见定读法，或漏掉答复里成立的批评，论文里“结论依赖模型”一句的判据就不牢；恢复途径是登记修订冻结前的跨家族复审。
Action: none
写于 2026-11-28 10:02，审查方，skills 发布 `T5\cl635_skills_release_active`。输入：发送前审查与报告 [C01][C02]、Fable 的答复 [C03]、Codex 的原答复与补充答复 [C04][C05]、问询包 r4 [C06]、我的概率重算 [C07]。写入目标：本文件与给 Codex 的反驳 [C08]。下游：负责人裁读法；之后写 Wayformer 计划的修订与设计页 r9。可能的花费：无。

## 1 两份交付的核对

| 项 | 依据 | 结果 |
|---|---|---|
| 各文件摘要 | 本机重算 [C01][C02][C03][C04][C05] | 与所报相同；r4 轮摘要清单 57 项全部相符 |
| r4 的发送前审查结论 | 审查文件全文 [C01] | CLEAN；上一轮七条逐条标明已解决；两条可补的说明不影响作答 |
| 调用次数与答复保存 | 响应文件里文本块的拼接与答复正文逐字节比较（我自己的脚本，本机运行）；响应里的用量字段 | 相同；输入 13,816、输出 20,945 个 token，正常结束 |
| 流式发送脚本 | 与我的发送脚本逐行比较 | 钉住的摘要、审查结论的判断、模型、上限、不给工具都没有变；多存了一份原始事件流 |
| Codex 补充答复的依据范围 | 它的报告所列打开的文件 | 问询包 r4、两份回执、补充派发；这是它的自述 |
| Codex 的四个反号概率 | 我的脚本从存下的输出重算 [C09][C10][C11][C12] | 相同 |
| Fable 表里的同号概率 | 同一脚本 [C13] | 与“两次估计之差”的算法相同（把 AutoBot 自己的估计误差也算进去），与它文字里写的假设不是同一个；两种算法都成立，量不同 |
| Fable 表里“带整条在 0 一侧”的两列 | 没有重算 | 不进入下面的判断 |

## 2 逐题对照（我封存的判断；两份答复；现在的判断；变或不变的理由）

| 题 | 我封存的 | Fable | Codex（含补充） | 现在 | 理由 |
|---|---|---|---|---|---|
| 1 字面含义 | 没有定义，点值符号与带的位置两种读法都说得通 | 最可能是点值符号；带的位置也说得通 | 点值符号是最好的读法 | 字面上最可能是点值符号 | 两份答复一致，依据是登记的比较都以点值为准；我原先把两种读法并列，说轻了 |
| 2 对抽样波动的敏感度 | 四个 θ 里至少一个反号约 0.6 至 0.7 | 四个全同号约 0.36，考虑相关后 0.45 至 0.55 | 逐个反号 0.9%、5.6%、27%、30% | 一次比较里至少一个反号约 0.5 至 0.64 [C14][C15] | 我的脚本重算：按 Codex 的假设 0.521，按 Fable 的算法 0.643。我原先的区间偏高端 |
| 3 规则 | 逐数据集、三系统平均；按 0 相对带的位置分三态；一方整条在 0 之上而另一方不是才算相反 | 逐个 θ、三系统平均；两个模型里至少一个的带不含 0 时才读方向；两个都含 0 时不写任何方向句 | 开发集按点值符号；留出集按登记的两带各行，不套这四格 | 见第 4 节 | 采纳 Fable 的“两个都含 0 不写方向句”与两方的“逐个 θ”；不采纳两方用“含 0 一方的点值符号”定混合情形 |
| 4 用不用方向 | 保留四行，用 0 与 Δ 的位置来定义 | 位置为主；这句话是近零结论，越真，符号一致越接近抛硬币 | 为忠于登记保留方向，并报告离 0 多近 | 位置为主，方向在带分得开时才读 | Fable 的理由成立，且有数支撑 |
| 5 怎么登记 | 首个 Wayformer 标签之前做带时间戳的修订 | 修订；同时印出字面读法的分类 | 修订；纯说明性的才用说明段 | 修订，并在每次比较旁印出字面的符号分类 | 两方一致；“两种都印”在这里是披露，判读以修订后的规则为准 |
| 适用范围 | 逐数据集比较，开发集对开发集，留出集对留出集 | 同类对同类；问这四格是否适用于留出集 | 这四格属第一轮（开发集）；留出集另有登记的各行，撤回套用 | 四格的规则限于第一轮；留出集不动 | 登记计划原文如此（上一份把关记录已核）；我封存的写法把四格也套到了留出集，错 |

## 3 封存概率的对照

| 封存的事件 | 我的概率 | 结果 |
|---|---|---|
| 两方都说点值符号读法噪声太大、担不起“结论依赖模型” | 0.85 | 没有发生：Fable 这样说，Codex 保留符号规则 |
| 至少一方主张不用方向、只用位置 | 0.60 | 没有发生：Fable 主张位置为主但保留有条件的方向 |
| 至少一方主张不改登记文本 | 0.40 | 没有发生：两方都主张修订 |
| 至少一方把“一方带整条在 0 之下、另一方含 0”与“相反”归为一格 | 0.20 | 有条件地发生：两方都按含 0 一方的点值符号定，点值为正时归“相反” |
| 至少一方主张逐系统判格 | 0.35 | 没有发生 |
| 我会改动自己规则的某条格子边界 | 0.50 | 发生：两个都含 0 时改为不写方向句；四格限于第一轮 |

我高估了外部意见与我一致的程度，尤其第一条。

## 4 我现在的规则（第一轮，开发集对开发集；待负责人裁）

逐个 θ，取三系统平均，各系统的值并列印出、不判格。每个模型按登记的名义带分三态：带整条在 0 之下、带含 0、带整条在 0 之上。

- 两个模型都含 0：不写方向句；并列报告带符号的点值、0 与各自 Δ 相对带的位置。
- 两个模型的带在 0 的同一侧：登记的同向两行，按对 Δ 的位置是否相同分。
- 一个在 0 之下、一个含 0：并列一行（大小不同），不看含 0 一方的点值符号。
- 一个在 0 之上，另一个含 0 或在 0 之下：写“结论依赖模型”的那一行。
- 每次比较旁印出字面的点值符号分类；修订写明规则写于 AutoBot 开发集数值已知之后。

与两份答复不同的一处及理由：两方在“一方带不含 0、另一方含 0”时都用含 0 一方的点值符号来定格，而这个符号正是第 2 题量出来不稳的量。两个例子。一方的带整条在 0 之上，另一方含 0 而点值略正：按符号写“同向”，可一个模型有分得开的兑现收益、另一个没有，这恰是与论文句子有关的差别。一方的带整条在 0 之下，另一方含 0 而点值略正：按符号写“方向相反”，可两个模型都没有兑现收益。我的规则在第一个例子里比两份答复更严，在第二个例子里更宽；它可能被看成事后偏向己方，这一点已写进给 Codex 的反驳 [C08] 请它指出。

## 5 答复里与读法无关、但要带走的三点

- 论文句子的措辞：登记的同向一行自己写着不写“得到验证”“普遍成立”；设计页第 1 节那句话里“在五个模型上成立”比登记行允许的强。r9 里改成登记行允许的写法，改之前请负责人确认这句话的出处与他的意思。
- 名义带是在三颗种子固定的条件下按车日重抽的。θ1 三颗种子之间的标准差约 1.17 mm，折成三颗平均的标准误约 0.67 mm [C16]，大于车日重抽的 0.42 mm。所以“带不含 0”对训练随机性而言偏容易；只有两个自由度，这个数很粗。修订里照实披露，不新设线。
- 阳性对照在 AutoBot 开发集没有通过，“没有超过 Δ”来自一个什么都没超过 Δ 的设置。这是已知的事，留出集的一次前向规则终点正是为此而设；跨模型的句子里要并列写明。

## 6 没有读的

流式脚本的十一项用例输出、发送前审查的引文核对输出、两份执行报告的破坏性命令扫描原文，我没有逐份打开；它们不进入读法的判断。Codex 第一份报告没有打开。

```claims
C01 | sha | T5\cl689_direction_reading_consultation\PRE_SEND_REVIEW_CL689_r4.md | 5efedb56b4bdbe2086da1bf69bd61cfb494033e86fcd94c8d575783a4cc3195a
C02 | sha | T5\cl689_direction_reading_consultation\REPORT_CL689_R4.md | 72ec3128b3ba1ce2c3eecbfdac555a85d0e8f34f1982f8f64d5f5e3fec1668b5
C03 | sha | T5\cl689_direction_reading_consultation\fable_response.md | 92e76e7e2f1e443b6b9a4bdec04001d74a687bedaa18a8adc32851335ddd1be7
C04 | sha | T5\cl690_direction_reading_codex_answer\ANSWER_CL690_CODEX.md | e477de8748d132eee9691207eb5270a6c15e5852b813ce972ba29e6906208955
C05 | sha | T5\cl690_direction_reading_codex_answer\ANSWER_CL690_CODEX_R4_ADDENDUM.md | 91c1422e730d4208495fa6bdd3b744d9a8dc41ac19a5ace250cfa18b220509e4
C06 | sha | T5\cl689_direction_reading_consultation\PACKET_DIRECTION_READING_r4.md | 368fbaa310355aaeb87ebfd19a6c105fd2ac44d1b8e167dec491769952be6118
C07 | sha | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | b41597fd7231f817e89e6fdd6a634ddb59f160b33450c7b6952d3afd1bcfc282
C08 | sha | T5\cl691_direction_reading_answers_gate\REBUTTAL_CL691_TO_CODEX.md | da1264c0c3eb2db38391fe8b02d25db4ee45b884e5ceec0db2d1225da097397c
C09 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex theta1 .*opposite_conditional=0\.009 | exactly 1
C10 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex theta2 .*opposite_conditional=0\.056 | exactly 1
C11 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex theta3 .*opposite_conditional=0\.270 | exactly 1
C12 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex theta4 .*opposite_conditional=0\.299 | exactly 1
C13 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex theta1 .*same_sign_predictive=0\.954 | exactly 1
C14 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex AT_LEAST_ONE_OPPOSITE conditional=0\.521 predictive=0\.643 | exactly 1
C15 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex ALL_FOUR_SAME_SIGN conditional=0\.479 predictive=0\.357 | exactly 1
C16 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex THETA1 between_seed_sd=1\.165 se_of_three_seed_mean=0\.673 | exactly 1
```
