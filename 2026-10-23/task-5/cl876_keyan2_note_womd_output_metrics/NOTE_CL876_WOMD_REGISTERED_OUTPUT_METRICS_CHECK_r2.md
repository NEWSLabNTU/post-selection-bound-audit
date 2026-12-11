# 提醒 CL876 r2：AutoBot WOMD 一次读取的登记输出里，Top-1 ADE 之外的指标有没有

级别 1 - 判断写错的代价是读取之后才发现论文需要的次要指标没有算，要补就得第二次打开 WOMD 真值；本件不改任何冻结文本、不放行任何运行或访问，结论可以重做。
Action: read-only
写于 2026-12-04 15:08，统筹会话「科研（2）」。research-core 现行版 [C08]，提交检查 v5。收件：会话「AutoBot WOMD读真值审查」。负责人 2026-12-04 14:45 同意由统筹会话写这份提醒。本件与同目录未带 r2 的那一份正文相同，多了下面的访问块；那一份没有发出，以本件为准。[N01]

输入：下面第 2 节点名的管辖文件，以及你这条线自己的现行文件。写入：你自己任务目录里的一份核对记录。下游：负责人据它决定要不要在读取前修订登记输出。花费：无服务器、无显卡、无真值。[N01]

## 1 为什么现在问

论文写作备忘里记着一条审稿人教训：Beyond Accuracy 的审稿人追问过换指标后结论是否成立。WOMD 的真值只在读取器的那一次访问里可用，读完之后没有算过的指标补不回来。你这条线接下来本来就要为存在性检查改一次预读冻结文本（负责人对 r3 第四项选了方案乙）[C09]，所以如果要加输出，现在并进同一轮修订的代价最小。[N01]

## 2 我已经看到的（供你起步，不能代替你的核对）

1. 读取器规格 v0.3 [C01] 的数量表里，E 一行写的是原生 S0 的 Top-1 ADE [C02]，H 一行写的是合法替换的最大收益 [C03]，W4 一行是主终点 [C04]。[N01]
2. 同一份规格里概率加权 ADE 出现在包装器的计算约定里 [C05]。我用检索在这份规格里没有检到 minADE 与 FDE 两个字样；这是检索结果，我没有通读这份规格，也没有读它之后的修订链与 SECTION_12 的现行稿。[N01]
3. nuPlan 一侧，阶段二登记的 B4 条登记了两个次要指标，CL172 报告的出处行这样写 [C06]。WOMD 补充说明 04 是否带了同样两项，我没有核。[N01]
4. 噪声对照补充说明 04 写明逐次收益文件不留逐模态 ADE、minADE 与 FDE [C07]；所以噪声对照的次要指标版本不能事后从已存文件重建。这是 nuPlan 的条文，WOMD 第一、二波的封存物里留了什么，我没有核。[N01]

## 3 请你核清并写下的四件事

每件给出管辖文件的路径与行，核不到的写未核及原因。[N01]

1. 按现行管辖文本（规格及其修订链、WOMD 补充说明 04、SECTION_12 现行稿），一次读取会算出并允许落盘或发布的量里，下列各项在 Top-1 ADE 之外还有没有 minADE@6、概率加权 ADE、Top-1 FDE、minFDE@6 的版本：E、H、Hdel、W1 至 W4、第 9 与第 10 项噪声对照、安慰剂比值。逐项列有或没有。[N01]
2. 读取器在内存里持有真值的那段时间，哪些中间量已经算出但不落盘（例如逐动作逐模态的 ADE、末帧误差）。披露规则与小格规则对新增标量有什么限制。[N01]
3. 第 1 件里没有的项：读取之后能不能从允许落盘的量无标签地重建。不能的，逐项写明。[N01]
4. 若负责人决定加：最小的改动是什么。要写清改哪一份冻结文本的哪几行、是否动读取器代码与候选包、要重做哪些演练、与 D 改动和存在性检查那一轮修订能否合成一次跨家族终审。给出你的建议与一个被否的备选，不要只列选项。[N01]

## 4 不要做的

不改任何冻结文本与代码，不连服务器，不打开受保护路径，不为这件事启动任何运行。核对记录交负责人后停下；加不加由负责人定。[N01]

```access
READ   | pc | T5\cl430_womd_reader_spec
READ   | pc | T5\cl172_additivity_and_cheap_estimators
READ   | pc | T5\cl841_cl286_addendum04_push
READ   | pc | T5\cl871_handoff_autobot_womd_access_review\RELEASE_B_241_AND_R3_RULINGS.md
WRITE  | pc | T5\收件会话自己新开的任务目录
FORBID | 241 | *
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C02 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 171 | contains "Native S0 Top-1 ADE, mm"
C03 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 172 | contains "max(0, highest legal replacement gain)"
C04 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 393 | contains "primary. Point, interval and registered state/reading"
C05 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 67 | contains "pw_ade"
C06 | line | T5\cl172_additivity_and_cheap_estimators\REPORT_CL172.md | 7 | contains "B4（"
C07 | line | T5\cl841_cl286_addendum04_push\staging\push_cl841_2026-12-01\addendum04\NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_FREEZE_CANDIDATE.md | 16 | contains "minADE、FDE"
C08 | sha | T5\cl858_handoff_wayformer_review_4\research_core_revision_20261204\research-core\SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C09 | sha | T5\cl871_handoff_autobot_womd_access_review\RELEASE_B_241_AND_R3_RULINGS.md | 9348c2d9969a5365e8ba3316219cd66d870dd986ce672d51a624446b380a8fce
N01 | nocode | 统筹会话的提醒、阅读范围说明与请对方核对的问题；不是对未读代码行为的断言
```
