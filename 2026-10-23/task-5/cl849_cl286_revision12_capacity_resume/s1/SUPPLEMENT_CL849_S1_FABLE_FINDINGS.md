# CL849 补充 S1：修订 12 增补四条性质、改上限 B 的定法、加两个演练情形
Tier 1 - 写错的代价是：修订 12 仍留着让运行接不上或让已花访问作废的路径，或者改动越出必要范围；恢复途径是只在新候选目录改、在 241 上合成演练，改后做跨家族确认。
Action: run [与 CL849 r2 相同的演练驱动副本] [C03]
写于 2026-12-01 16:03，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。依据：对 CL849 r2 的跨家族派发审查（CONFIRM，附实施要点）[C04]；Fable 对修订 12 容量处置的独立问询 [C05]；我的把关记录 CL852 [N01]。

**收件：** 正在执行 CL849 r2 的 Codex 会话“CL286修订12” [C02]。本补充与 r2 一起适用；冲突处以本补充为准。你已经做了的部分不必推倒，按本补充补齐即可；补不齐就停下报告。

**发送条件：** 负责人发送本文件，即批准下面增加的改动与演练；仍不批准构建、冻结、安装、预检或任何开发集访问 [N02]。

## 1 增补的性质（科学约束不变：访问记录与实际一致；15 次的次序与次数、登记计算、两条容量线的数值不变）

- **性质 4（接续资格由证据决定，不由终态名称决定）：** 真值模式下，终态记为 failed 本身不再挡住接续；能不能接续，只由现有的证据检查决定：凡留下草稿、打开标记、中断回执或 actual 的角色，都必须有 completed 的 actual、已发布的回执和有效应答，否则照旧拒绝。终态为 completed 的运行照旧不能接续；预检模式不变。这样，没有角色在途时发生的故障（准备阶段读盘出错、CL168 事务写盘失败、心跳写失败、核验时读盘出错、15 次全部完成后汇总失败）都可以接续，已完成的角色走恢复分支、不重开 [N03][C02]。
  必须失败：只有草稿的角色、actual 为 stopped 的角色、终态 completed 的运行，接续都要被拒绝。
- **性质 1 的补充（实现约束）：** 容量拒绝用专门的异常类型，只在父进程里、阶段开始时和派生新角色之前抛出；终态如实写为容量拒绝 [N03]。修订 12 的任何代码都不得删除、改名或覆盖草稿、打开标记、actual、中断回执、续跑载荷与其引用；停止报告里列出腾空间时不得动的路径。
- **性质 5（开访前为本角色的写入留出余量）：** 父进程在派生新角色之前，以及阶段开始时，判“可用字节减去预留量”是否低于容量线，运行目录与 DATA 所在文件系统各判一次。预留量取全规模下单个角色全部写入（续跑三份、逐次收益 NPZ、B/C 角色的打分与描述产物）实测最大值的 5 倍。实测用 N 演练在 241 上留下的全规模合成产物，只读取大小 [N04]；测法与数值写进验收计划。读后那条有上限的完成写入照 r2 保留。
- **性质 2 的改动（上限 B 的定法）：** B 改为固定常量 64 MiB，不再取实测最大值的两倍。理由：合成数据的窗口 ID 与浮点位数可能比真实的短，按合成实测定 B 会偏小，超过 B 判 stopped 就会白花一次访问；读后容量不过线时多写几十 MB 与 1 TB 相比可以忽略 [N05]。验收计划写出全规模实测值，实测值超过 B 的五分之一就停下报告。
- **性质 6（读后写失败时保留原始错误）：** 角色读完后续跑写入失败、回执改为 stopped 时，原来记下的错误原样保留，新错误另记，不覆盖 [N06]。
- **性质 7（意图与打开标记连目录一起落盘）：** 草稿与打开标记写完后，所在目录也要 fsync，与原子写入的做法一致 [N07]。为此范围放宽到 `cl286_runtime.py` 的这一处写入函数及其测试；其余文件仍然一字节不变。

## 2 演练（在 r2 的 F4a–F4c 之外）

- **F4d：** B1、C1 完成并应答之后，在第一次 CL168 事务写入时让写盘失败（只在测试外壳里注入）。判据：运行停下，终态 failed；接续时 CL168 的半截产物按现有归档逻辑移走，事务重做，B1、C1 不重开，15 个角色全部走完。
- **F4e：** 一次容量拒绝之后，第一次接续时容量仍不足。判据：在阶段开始处再次被拒、终态如实；再次接续后走完；整个运行里每个角色只派生一次。
- **单元判例：** 可用字节恰等于容量线加预留量；续跑三份恰等于 B；只有运行目录不足；只有 DATA 不足；一个 C 角色读后不过线（续跑载荷为空记录）。

## 3 驱动的日志钩子（派发审查的实施要点）

审计钩子必须在驱动第一次碰正式日志路径之前装好，原驱动第 51 行那次摘要读取也算在内 [C06]；用合成基准日志的正向运行与钩子拦下的那次反例，在记录里要分得开。

## 4 交付与停止

交付照 r2，另加：性质 4–7 的单元判例与必须失败情形；F4d、F4e 的原始输出；B 的全规模实测值；预留量的测法与数值。停止情形照 r2。

```access
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision11_candidate
READ   | pc | T5\cl286_noise_controls_execution\c827_go
READ   | pc | T5\cl849_cl286_revision12_capacity_resume
READ   | pc | T5\cl851_cl286_fable_rev12\fable\r4\RESPONSE_CL851_r4.md
READ   | 241 | /home/thsxw/cl131/cl286_noise_controls_execution/cl579a_p14_n_r2c_01
WRITE  | pc | T5\cl286_noise_controls_execution\amendment04_revision12_candidate
WRITE  | pc | T5\cl286_noise_controls_execution\c849
WRITE  | 241 | /home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01
RUN    | pc | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py
FORBID | pc | T5\cl149_seed2_usability_gate
FORBID | pc | T5\cl846s_cl286_rev11_release_judgement
FORBID | pc | T5\cl851s_cl286_fable_rev12_judgement
FORBID | 241 | /home/thsxw/cl131/cl286_noise_controls_execution/truth_run_01
NAMED-OK | pc | cl286_noise_controls_execution/c827_go/p14_small_payload_cl562/PLAN.json:9   # 源副本不运行；r2 要求副本改用合成基准日志 [C06]
NAMED-OK | 241 | cl286_noise_controls_execution/c827_go/p14_small_payload_cl562/candidate/config.json:3   # 候选配置的生产路径；p14_prepare_remote.py:14 改为用例根下的路径 [C07]
NAMED-OK | 241 | cl286_noise_controls_execution/c827_go/p14_small_payload_cl562/production_config.json:3   # 同上 [C07]
```

```claims
N01 | nocode | 本补充的处置依据见同批的把关记录 CL852，两者同时交付
N02 | nocode | 发送即批准的范围
N03 | nocode | 修订 11 cl286_truth.py：第 327-329 行接续只接受三种终态；第 439 行把其余异常记为 failed；第 321-326、336-339、993、1023-1024 行是按证据的检查；第 988-992 行已有“无角色证据则重做准备”的分支，但 failed 之后到不了；审查方 16:00 前在设备上打印过；文件名含受保护词，不能绑定
N04 | nocode | N 演练 r2c 的远端根取自其包内 PLAN.json 第 2 行，审查方 16:00 在设备上读过
N05 | nocode | 性质改动的理由来自 Fable 的意见第 3 问第 1 条，审查方已核对其依据（续跑载荷按缩进 JSON 写出，见 cl286_truth.py 第 25-26 行；每窗一条记录，见 cl286_roles.py 第 234 行）
N06 | nocode | 修订 11 cl286_truth.py 第 751 行记原错误，第 773 行用新错误覆盖；审查方在设备上打印过；文件名含受保护词，不能绑定
N07 | nocode | 修订 11 cl286_runtime.py 第 36-46 行写入后只 fsync 文件，不 fsync 目录；cl286_truth.py 第 47-51 行的原子写入会 fsync 目录；审查方在设备上打印过
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl849_cl286_revision12_capacity_resume\DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md | e43eca24d9f488cccf8ff0f5e0d2eda1f3c6d4c53eb990100f83209490834bd9
C03 | exec | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py | 181bdd7404dcdc2af11e38e90a988732a468fc9c88312fc9014f7925c8dd549a
C04 | sha | T5\cl849_cl286_revision12_capacity_resume\REVIEW_CL849_DISPATCH_r2_checked.md | 6c97e1f01ad1e08f1477257b94d210ea0470f56a1fa11f112370756f034c77c6
C05 | sha | T5\cl851_cl286_fable_rev12\fable\r4\RESPONSE_CL851_r4.md | 9b23194373007f5b5733430ce5f4e21d30389454b354897639a96bcc5df3f824
C06 | line | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py | 51 | contains "before=sha(formal)"
C07 | line | T5\cl286_noise_controls_execution\c827_go\p14_small_payload_cl562\p14_prepare_remote.py | 14 | contains "cfg['paths']['run']=str(case/'truth_run_01')"
```
