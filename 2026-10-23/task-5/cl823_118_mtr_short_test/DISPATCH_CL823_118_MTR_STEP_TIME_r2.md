# CL823 派发：118 的 4090 上测 MTR 方案乙的每步时间与显存峰值

级别 1 - 写错的代价是按错的每步时间比较 WOMD 的训练主机；恢复途径是重测。只占一张空卡几十步，不训练正式模型，不留任何运行。
Action: run [C02]
写于 2026-12-01 01:42，CL776 审查会话（118 与 lab drive 线），skills 发布 `T5\cl635_skills_release_active`。收件：交出 `D:\Codex\2026-10-23\task-5\cl820_labdrive_loader\exec\DELIVERY_CL820_LABDRIVE_LOADER_20261201.md` 的执行会话 [C01]。负责人 12-01 01:39 已同意 [C03]，发出本派发即为批准。写入目标：118 上 `/home/thsxw/cl820/` 下新建的 `cl823/` 子目录；本机 `T5\cl823_118_mtr_short_test\exec\`。可能的花费：118 一张空闲 4090 约几十分钟。

## 0 这份工作支持什么

负责人同意在 118 上做 MTR 短测，只测每步时间和显存峰值 [C03]。CL820 已经测过加载速度：两个训练同时读 lab drive 时，每个训练约每 8.5 ms 能拿到一条样本（审查方推断，见 [C04]）。现在缺 4090 上每条样本的计算时间，有了它才能比较 WOMD 在 118、241、142 训完的日期。确定性验收不在本派发内，由 MTR 的审查会话另定。

## 1 做法（照已写好的 241 短测脚本改成 118 版）

参照脚本是 `T5\cl722_mtr_trial_dispatch\supp04_train_241.py` [C02]。这个脚本原本要在 241 上跑，因为 241 的卡被占没有跑成。你另写一份 118 版，以下各项照原样保留，不得改动：
- 训练步调用 `trial_train_r5.py` 的 `train` [C05]；
- 方案乙：768 折线、微批 64 [C06]；
- 24 步，其中前 4 步为预热，8 个 worker，`expandable_segments:True`，循环读取 1,024 行子集 [C07]；
- 配置层与读取配置的摘要核对照原脚本做 [C08][C09]；
- 加载类 `ExistingTrainingCache` [C10]。

需要改的只有三处：
- 路径改成 118 上的目录；
- 数据读 lab drive 上已校验过的 `/home/thsxw/labdrive_home/cl820_sample1024/`；
- 显卡守卫改成 118 的一张 4090。

**构建。** 需要为 4090（sm_89）编译 MTR 的两个 CUDA 算子。算子源码从 142 的 `/tmp3/thsxw_cl722_mtr_trial_20261128/src` 只读取得：只读算子与配置所需的文件，不写 142。编译工具装在 118 自己的目录里。这些都是工程问题，你自己解决。

**读法。** `train` 的结果里有每步的等待时间与计算时间，以及显存峰值，原样报出，并对照这张卡的总显存。数据从 lab drive 读，所以等待时间就是 lab drive 的实际供数速度，单独列出。

## 2 显卡规则

- 第一条命令是 `nvidia-smi`。只用一张当时没有任何计算进程的 4090；两张都有人用就停下，不等、不排队 [N02]。
- 跑完确认本任务的进程都已退出，卡上没有留下本任务的东西。

## 3 科学约束（不可变）

- 不读任何真值、标签、开发集或留出集的分数；子集只是训练集产物，规则与 CL820 相同。
- 不保存模型权重与检查点（原训练步已关闭检查点 [C12]），不训练任何正式模型。
- 不改 `train`、加载类、配置与上面列出的各项参数。
- 不碰别人的进程，不 sudo，不挂载、不卸载；lab drive 挂载断了就停下请负责人重挂。

## 4 验收（审查方列性质，执行方写验收计划，随交付回来）

按纪律 C 节写验收计划，第一次运行前记下计划摘要 [C11]。
- P1 训练步、加载类与第 1 节列出的各项设置都与参照脚本相同。必须失败的情形：任何一项被改动。
- P2 跑的那张卡在开始前没有任何计算进程，结束后没有本任务的进程。必须失败的情形：开始前卡上已有计算进程，或结束后留有本任务进程。
- P3 报出的每步时间与显存峰值可以由原始输出重算出来。必须失败的情形：报告中某个数与原始输出不符。
- P4 全部写入都在第 0 节点名的写入目标之内。必须失败的情形：命令记录里出现写到点名目录之外的命令。

## 5 授权与停下

- 工程问题在约束内自己解决，事后记录；纪律 E 节适用 [C11]。
- 停下照纪律 A 节。另外：两张卡都被占、挂载断开、需要 sudo，就停下问负责人。
- 子代理与工作流可以用：代理的结论不直接采用，进交付的每一点由保存的脚本重新得出；交付附代理工具调用的范围记录 [C11]。

## 6 交付

交付写在 `T5\cl823_118_mtr_short_test\exec\DELIVERY_CL823_118_MTR_STEP_TIME_<日期>.md`，一份。内容：每步等待与计算时间表、显存峰值（占总显存的比例）、算子构建记录、118 版脚本与参照脚本的 diff、验收计划与结果、纪律 C 节的前提文件节与破坏性命令扫描、所有脚本的路径与 SHA-256。不需要你给建议。交付后停下 [N01]。

```claims
C01 | sha | cl820_labdrive_loader\exec\DELIVERY_CL820_LABDRIVE_LOADER_20261201.md | c08f0592625c1a47166e24e26fc5fdcad88ffc1592cf33add9270569d5191499
C02 | exec | cl722_mtr_trial_dispatch\supp04_train_241.py | 39c9b266edcc027cb038bd2a6c0adfafcee0c123188c9f7c2bbcb2601f20a850
C03 | sha | cl823_118_mtr_short_test\RULINGS_2026-12-01_0139_118_mtr_short_test.md | 399f381e3185e86469d23abd736e14641a0d7d64acdeb9f608d97684a1bd3194
C04 | sha | cl820_labdrive_loader\GATE_CL820_LABDRIVE_LOADER.md | 83c4959a9e14ff15ac1aeba1019316dcf11dce2daa21cc8833e10927bfda55b8
C05 | sha | cl722_mtr_trial_dispatch\trial_train_r5.py | 4f844dc4d0bbeea09893cea77dd27deb0a92f53e777a5742bab086be12994b7a
C06 | line | cl722_mtr_trial_dispatch\supp04_train_241.py | 64 | contains "batch, cap = {'768': (64, 768)"
C07 | line | cl722_mtr_trial_dispatch\supp04_train_241.py | 118 | contains "Cycle(real_input, 24 * batch), str(output), batch, cap, 8, 24, 4,"
C08 | line | cl722_mtr_trial_dispatch\supp04_train_241.py | 95 | contains "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b"
C09 | line | cl722_mtr_trial_dispatch\supp04_train_241.py | 99 | contains "c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b"
C10 | sha | cl722_mtr_trial_dispatch\trial_data.py | 3d6af5d10f212456a44d0daf58eb6ee7c7d8b57883e2dc4b8c21f0ffffa3a393
C11 | sha | cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C12 | line | cl722_mtr_trial_dispatch\trial_train_r5.py | 125 | contains "enable_checkpointing=False"
N01 | nocode | 交付格式要求，不是对代码行为的断言
N02 | nocode | 给执行方的显卡使用规则，不是对代码行为的断言
```
