# CL870 派发：241 的 5090 上 MTR 只测工程的短测（编译、每步时间、本地盘供数）

Tier 1 - 写错的代价是按错的数字给 MTR 的 WOMD 选训练主机；恢复途径是重测。只占一张空卡几个小时，不训练正式模型，不留任何运行。
Action: run [cl722_mtr_trial_dispatch/supp04_train_241.py]
写于 2026-12-02 11:11，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交出 `T5\cl823_118_mtr_short_test\exec\DELIVERY_CL823_118_MTR_STEP_TIME_20261201.md` [C02] 的执行会话（118 的 MTR 短测）。写入：`T5\cl870_mtr_241_5090_short_test\exec\` 与 241 上新建的 `/home/thsxw/cl870_mtr_5090_short/`。

## 0 为什么做

负责人 12-02 11:09：MTR 的 WOMD 仍按 118 推进验收；241 交给 CL417 第二对之前，先在 241 做一次只测工程的短测，几个小时以内，据结果在第一颗开训前定主机。118 的对照数已有：4090 每条样本计算 5.752 ms [C03]。本派发只量三件事：
1. 两个自编 CUDA 算子能否为 5090（sm_120）编译并正确运行；
2. 5090 上方案乙（768 折线、微批 64）的每步计算时间与显存峰值；
3. 从 241 本地盘读 WOMD 的 MTR 产物时，取批等待是否拖慢训练。

## 1 做法

- 以 241 原版短测脚本 [C04] 和你的 118 版 [C05] 为底，写一份 241 版；原版把输出写在它自己的根目录下，所以不原样运行它，241 版的根目录改为本任务新建目录。训练步、加载类、方案乙的参数与预热照原样，不改 [C06]。
- **测 2（计算）：** 与 CL823 同样的 24 步、1,024 行循环子集，数字才能与 118 直接比 [N01]。241 上若已有原版脚本的 `sample1024`（`/home/thsxw/cl722_supp04_20261129/` 下），只读使用；没有就从 WOMD 的 MTR 产物按文件顺序取前 1,024 行，拷进本任务目录。
- **测 3（供数）：** 同一训练步，8 个 worker，按文件顺序连续读 WOMD 的 MTR 产物 `/home/thsxw/cl722_supp06_20261129/` 下的训练产物，不循环，跑到墙钟 30 分钟或读完 128,000 条为止，先到为准 [N01]。逐步报取批等待与计算时间。
  - 不能清页缓存（不 sudo），所以报出：所读文件的总字节、机器内存与空闲内存、这些文件近一天是否被别的进程读过（能查到就报）。
  - 结论写成“供数快于计算”或“供数慢于计算”，附中位数与 90 分位。
- **测 1（编译）：** 算子与编译工具装在本任务目录自己的环境里，不改 241 上已有的环境与源码。编译后用 CL829 的双精度小夹具办法，或你自己的等价测试，核四个梯度与正向输出正确 [N01]。
- 环境、编译、路径之类的工程问题你自己解决，事后记录；不为它停下。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是 CL447 第 15 步专用版本，CL829 等现行派发仍用 ssh_log.py。

## 2 显卡与主机规则

- 连 241 用 `T5\cl131_post_seed2_tools\phase_b\ssh_log.py` [C07]。第一条命令 `nvidia-smi`。只用一张当时没有任何计算进程的 5090；两张都有人用就停下，不等。
- 跑测 3 时同时报 241 上其他进程的磁盘读写（`iostat` 或等价），说明是否有别的负载。
- 结束确认本任务进程全部退出、卡上无残留。nice 19，不碰别人的进程，不 sudo，不挂载。

## 3 科学约束（不可变）

- 只读 WOMD 训练集的 MTR 产物（训练步会用到训练样本的未来轨迹，与 CL823 相同，属训练集）；不读开发集、留出集、评估数据或任何分数 [N01]。
- 不保存权重与检查点，不训练正式模型，不改 `train`、加载类与方案乙参数。
- 不写本任务两个目录以外的任何地方。

## 4 验收（性质；验收计划由你写，随交付回来）

- P1 训练步、加载类、方案乙参数与参照脚本相同。必须失败：任一项被改。
- P2 卡在开始前无计算进程，结束后无本任务进程。必须失败：开始前已有计算进程。
- P3 报出的每步数字可由原始逐步记录重算。必须失败：报告中某数与原始输出不符。
- P4 算子正确性测试能拒绝单索引错误。必须失败：改一个索引后测试仍通过。

## 5 交付

`T5\cl870_mtr_241_5090_short_test\exec\DELIVERY_CL870_241_5090.md` 一份：
- 测 1 的编译记录与正确性结果；
- 测 2 每步计算时间表、显存峰值（占总显存比例），与 118 的 5.752 ms/条并列；
- 测 3 的等待与计算的中位数和 90 分位、文件字节与内存；
- 验收计划与结果、前提文件节、破坏性命令扫描、所有脚本路径与 SHA-256。

不需要你给建议，交付后停下。看不懂或拿不准就停下问，不要猜。提交检查对你自己未交付草稿的标注类拒绝（缺 C/N 标注、期望词或代码断言未标注、手写时间）属工程：补标注或在不改实质的前提下改措辞，重送检，保留拒绝回执；声明与原文不符仍停。

```access
READ   | pc  | T5\cl722_mtr_trial_dispatch
READ   | pc  | T5\cl823_118_mtr_short_test
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
READ   | pc  | T5\cl649_three_model_tech_survey\repos\UniTraj
READ   | pc  | T5\cl131_post_seed2_tools\phase_b
WRITE  | pc  | T5\cl870_mtr_241_5090_short_test\exec
READ   | 241 | /home/thsxw/cl722_supp06_20261129
READ   | 241 | /home/thsxw/cl722_supp04_20261129
WRITE  | 241 | /home/thsxw/cl870_mtr_5090_short
FORBID | 241 | /home/thsxw/womd_training
```

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl823_118_mtr_short_test\exec\DELIVERY_CL823_118_MTR_STEP_TIME_20261201.md | c526b6b1d4932c9b9e43193222ffb563b53c3300441c68d41a56d3fc061de38f
C03 | line | T5\cl823_118_mtr_short_test\GATE_CL823_118_MTR_STEP_TIME_r2.md | 10 | contains "5.752 ms"
C04 | exec | T5\cl722_mtr_trial_dispatch\supp04_train_241.py | 39c9b266edcc027cb038bd2a6c0adfafcee0c123188c9f7c2bbcb2601f20a850
C05 | sha | T5\cl823_118_mtr_short_test\exec\supp04_train_118.py | 742738314760d46c9a423f17ed0623755709c7b7da4650797c054cd2785aef18
C06 | sha | T5\cl722_mtr_trial_dispatch\trial_train_r5.py | 4f844dc4d0bbeea09893cea77dd27deb0a92f53e777a5742bab086be12994b7a
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 测量设计与范围说明，不是对现有代码行为的断言
```
