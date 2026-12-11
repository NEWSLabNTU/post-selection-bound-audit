# CL807 r4 补充 01：DATA 与工作目录所在的盘与停止线（回应存储准入停步）

Tier 2 - 定错的代价是噪声前向写满与训练、证书账本共用的盘，或写进已满的 `/home` 而中途失败；恢复途径是按停止线在写前停下，已提交的分片可续跑。
Action: approve [cl286_noise_controls_execution/stageB/code/cl286_forward.py]
写于 2026-11-30 20:57，审查会话“Wayformer装批修订审查(2)”。收件：交付 `REPORT_CL807_STORAGE_PRECONDITION_STOP_20261130.md` 的 CL788 执行会话 [C01]。补充派发 r4 [C02]，r4 其余各节不变。发送本补充即构成批准。

## 1 已核的事实

- 停步报告的读数与 #224 原始输出一致：`/home` 可用 90,847,379,456 B（占用 100%），`/tmp3` 可用 3,304,986,882,048 B [C03][C04]。
- 我独立重算容量：每颗每版 25,003,788 个输入，三颗两版 150,022,728 个；按登记存储格式，共用时约 198.55 GB，两版分写约 397.10 GB（估计，不含头、索引与演练）。与报告一致 [C05]。
- 补充 01 的“DATA 放在 `/home`、低于 1 TB 即停”是 AutoBot 在 241 上的路径约束 [C06][C07]；r4 第 1.1 节允许把 AutoBot 的路径换成 Wayformer 的值 [C08]，但没写明落在哪块盘，这是我的遗漏。

## 2 决定

1. **DATA 与 WORK 都放在 `/tmp3/thsxw_wf/cl807/` 下本任务新建的目录**，名字由你写定、不得与已有目录重名；`/home` 已占用 100%，本任务不往 `/home` 写任何东西（代码、日志、临时文件都不写）[N01]。
2. **停止线：** 对 `/tmp3`，开工前、每个分片提交前、长作业中，写入后的可用空间低于 1 TB 即停下报告；底本写分片前的余量比较照用，只把对象换成 `/tmp3` [C09][N01]。
3. **与 CL788 共用 `/tmp3`：** CL788 放行记录里的 160 GB 工作余量照旧对 CL788 生效 [C10]；本补充的 1 TB 线更严，两条同时成立。若 CL788 的后续账本与证书让 `/tmp3` 的余量逼近 1 TB 线，先停下报告，不挪动、不删除 CL788 的任何文件 [N01]。
4. 第一次 GPU 入场前照停步报告所列，核证书所在卡、第三颗训练的新基线与 10% 护栏 [C01]。
5. 停步报告里其余各项（第 0 步、只读预检、容量核算）接受；从生产代码与第 2 节的门继续，r4 的停止条件全部照旧。

```claims
N01 | nocode | 对执行方的存储位置与停止线要求，不是对现有代码行为的断言
C01 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_STORAGE_PRECONDITION_STOP_20261130.md | 9067bdc5e9de190a852fc0f65db5439b55414d2cc9cba41621a606b7da0737ab
C02 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C03 | output | T5\cl471_wayformer_training\remote\ssh142_log\0224_10.2.15.142\stdout.txt | regex 90847379456 +100% /home$ | exactly 1
C04 | output | T5\cl471_wayformer_training\remote\ssh142_log\0224_10.2.15.142\stdout.txt | regex 3304986882048 +44% /tmp3$ | exactly 1
C05 | output | T5\cl807_wayformer_noise_production\records\CL807_STORAGE_BUDGET_RAW.txt | regex 397099629648 | exactly 1
C06 | line | T5\cl286_noise_controls_execution\SUPPLEMENT_01_SPEC_CL286_v0_3.md | 15 | contains "DATA 目录放在"
C07 | line | T5\cl286_noise_controls_execution\SUPPLEMENT_01_SPEC_CL286_v0_3.md | 16 | contains "可用空间低于 1 TB 即停下报告"
C08 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 37 | contains "AutoBot 的路径、头与模型摘要"
C09 | exec | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C10 | line | T5\cl788_wayformer_ledger_stage_b\GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | 30 | contains "不少于登记的 160 GB 工作余量"
```
