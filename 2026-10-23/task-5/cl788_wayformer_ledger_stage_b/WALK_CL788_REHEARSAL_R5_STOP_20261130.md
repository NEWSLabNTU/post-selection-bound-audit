# WALK · CL788 四窗演练 r5 执行与停步记录

Tier 2 - 实机步骤按已绑定的四窗、模型和 GPU 放行核对。
Action: none
写于 2026-11-30 12:01（台北时间）。

本记录接续 r4。原四窗的缓存构建、迁移、接收及输入验收见 r4 WALK。补充 03 放行固定置换单项超线后的四窗账本步骤，补充 04 界定 I1 与 I3 的取证范围 [C01][C02][C03][C06]。

| 步骤 | 观察时段（台北） | 执行与结果 |
| --- | --- | --- |
| I1 [C04] | 11:38:21，142 #176 | 绑定模型与历史写入器的摘要对上，取回写入排序段。 |
| 前置只读 [C05] | 11:41:56，142 #177 | GPU 0 的 7g.40gb MIG 空闲，`/tmp3` 可用 3,363,216,965,632 B。GPU 1 上第三颗已完成 83 轮，第 84 轮在跑。最近 60 个完整步时的中位数为 0.388311 s。 |
| r5 验收与部署 [C07][C15][C16] | 本机 4 项替身通过，142 #178 部署校验完成 | 按补充 03 保留原固定置换 hold。部署目录在本任务原演练根内。 |
| I3 [C09] | 本机已接收四窗缓存 | 4 个 S0、239 个候选、124 个删除、7,409 个替换，逐窗均为 0 处槽序违反。 |
| I2 [C08][C14] | 11:45:56.350 至 11:46:07.139，142 #179 | 同一检查点的诊断副本完成 16 个同步置换，全部通过，最大 0.0038204 mm，Top-1 翻转 0。 |
| `formal` [C10][C14] | 11:46:40.560 至 11:47:04.078，142 #180 | GPU 0 MIG，57 个满 128 批加四个窗口尾批。账本完成回执为 4 窗、7,537 动作。 |
| `certificate` [C11][C14] | 11:47:05.153 至 11:53:29.360，142 #181 | 同一 MIG，单进程逐动作 7,537 个批 1。账本完成回执为 4 窗、7,537 动作。 |
| `compare` [C12] | 11:53:30.286 至 11:53:35.258，142 #182 | 两账本按窗口和动作身份逐项比较。最大坐标差 0.022892845 mm，Top-1 翻转 0，状态 ready。 |
| `access_check` [C13] | 11:53:36.291 至 11:53:38.286，142 #183 | 对账本身份与装批回执检查，返回 settled、include。 |

## 资源实测

前向吞吐用同步计时的适配器调用之和，步骤吞吐用 GPU 监护区间总时长，后者包含该区间的模型、输入处理及账本写入。落盘以账本目录的逻辑字节计。显存来自 PyTorch 逐批峰值 [C10][C11][C14]。

| 账本 | 前向计时及动作/s | 步骤计时及动作/s | 落盘 B | 峰值 allocated / reserved |
| --- | ---: | ---: | ---: | ---: |
| 正式批 128 | 10.461729 s，720.44 | 20.424817 s，369.01 | 57,041,069 | 21.335 / 25.990 GiB |
| 串行证书批 1 | 366.600546 s，20.56 | 381.011516 s，19.78 | 57,204,032 | 226.805 / 272.000 MiB |

| 步骤 | 20261008 入场基线 s/步 | 最高采样中位数 s/步 | 最大相对升幅 | 样本数 |
| --- | ---: | ---: | ---: | ---: |
| 正式 [C10][C14] | 0.387465 | 0.402617 | 3.9105% | 11 |
| 证书 [C11][C14] | 0.397928 | 0.404652 | 1.6898% | 191 |

证书按放行允许的单进程串行配置执行。两个账本均保留原固定置换 hold。后继步骤在 142 重算前序账本头的原控制内容摘要 [C02][C06][C11][C12][C13][C18]。

停步时，先前发出的串行指令已交回最后两步终态。三个本机检索操作的范围越界见停步报告。账本文件的独立字节回读、逐动作原表的本机复核及远端收尾探针待恢复 [C12][C13][C14][C17]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/WALK_CL788_REHEARSAL_R4_STOP_20261130.md | 640ff614a6c340b6269f108d950b78b80cc07abdc1dacdf316d05ffa62de8cfd
C02 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_03_CL788_PERMUTATION_HOLD.md | cf6226c8dbcd112d4a0c9dcf442a9791c33d807f0f19ace1b2a028dddcc98abd
C03 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_04_CL788_I1_I3_SCOPE.md | 3461fa4777a7de7fe6326ebe02087cf57c8f6c06bc3146db98f38561230ff777
C04 | sha | cl471_wayformer_training/remote/ssh142_log/0176_10.2.15.142/stdout.txt | 25eae52d2fc1c6f6f1403728a7fc856eb627d5455832a36580a4e2460d165f21
C05 | sha | cl471_wayformer_training/remote/ssh142_log/0177_10.2.15.142/stdout.txt | 45e8194c9f8b95e983ba12334824fa42e56baf194dfa517ac057d7ae413df751
C06 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.json | 1193500afc4f9c7fea6751181585f0d5d0388508273ac4ec13833c959f3ed6a8
C07 | sha | cl471_wayformer_training/remote/ssh142_log/0178_10.2.15.142/stdout.txt | 3c433c8ad861a58b375636f57aba5e2b668f073f35412cc3e466d2b8b5e2275e
C08 | sha | cl471_wayformer_training/remote/ssh142_log/0179_10.2.15.142/stdout.txt | 7960a6c552abf3ef2426df77bb2911cd35ea255445cf7f5230f547c0129e071e
C09 | sha | cl788_wayformer_ledger_stage_b/records/I3_R5_RAW.txt | 73acc7b9669eaa1fab46fc40d5412a31dbb6cf0aabb5b1808a44b9c0b1d88a26
C10 | sha | cl471_wayformer_training/remote/ssh142_log/0180_10.2.15.142/stdout.txt | 650f2e67b38605801e0ca86e98d46411a593b5a15a41a1fce8fe6f571df66951
C11 | sha | cl471_wayformer_training/remote/ssh142_log/0181_10.2.15.142/stdout.txt | 343ebf559bd2212798252b15d34e26849f99dda7f8d68fe1ed04b7a5403591d0
C12 | sha | cl471_wayformer_training/remote/ssh142_log/0182_10.2.15.142/stdout.txt | 04f17ec840f6ab191d77de4b41bbe0ec58c7268b569f36ab4533e721eab9ed1c
C13 | sha | cl471_wayformer_training/remote/ssh142_log/0183_10.2.15.142/stdout.txt | 45358e90e2c6601f3d827c7544a5b087eac58f1e3201dafeb40539c7b6e15617
C14 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_R5_TERMINAL_RAW.txt | cf9e99d1b339312ea9643ad2230e706148902b76aecb448247cc7a6bd0d13bcf
C15 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_REHEARSAL_R5.md | 88137fed01b09f1a3f628d3b052ba16521976fc95be96f427a4807fbe5791dea
C16 | sha | cl788_wayformer_ledger_stage_b/records/R5_TEST_RAW.txt | 7bcdda05d716548c324cd83ac2cce6eae6e02d91b5f05406c7fd5e5cce5f5264
C17 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_R5_CODEX_SCAN.txt | 06413274868069a7979ae560e3d841b037d7b4a6ff17f6d5071cdc68b41aeb48
C18 | sha | cl788_wayformer_ledger_stage_b/records/run_rehearsal_step_r5.py | ff5c98a9b51ac7392572920357af549f62ac79bcabd9e37968e47ad97a1748e3
```
