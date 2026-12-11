# CL722 补充 07｜MTR 输入状态读回

Tier 1 - 这些读数用于下一份搬运与验收派发。收据和实测速度可复查。
Action: read-only

2026-12-01，台北，PC 观察 10:26:15。派发摘要与相邻 PASS 回执一致，沿用两路的任务边界。 [C01][C02][C12]

| 项目 | 观察时间与结果 |
| --- | --- |
| **1. nuPlan 243** | **10:27:56**，**20/20 批，705,832 笔**。0001 沿用已核验产物，0002–0020 各有构建证书，计数与 Wayformer 对照一致。最后一批证书时间为 11/30 17:51:32（243 服务器时钟）。启动器 2828105、构建 2828108 均已退出。逐批表覆盖 0001–0020。 [C03][C09][C11] |
| **2. nuPlan 142 与 PC** | **10:26:14**，**0001–0008 已落地并通过整文件校验**，三文件的证书值与 243 一致。0009 有 **22 个分块回执、2,952,790,016 B**，首个欠缺 HDF5 偏移 **2,952,790,016 B**。0010–0020 尚未落地。142 接收进程 0 个，PC 中转进程 0 个，最后 PID **67116** 已退出。 [C04][C06][C09][C11] |
| **3. WOMD 241** | **10:27:11**，11/30 05:03:21 完成 **100/100 片，486,991 笔**。LZF HDF5 **207,510,681,779 B**，含清单与逐笔摘要 **207,770,522,588 B**。原始 HDF5 **957,743,811,039 B**，含原始清单 **957,943,249,978 B**。启动器 819759、构建 819767 均已退出。可用空间为产物盘 `/home` **2,882,164,162,560 B**、来源盘 `/mnt/evo` **38,058,995,712 B**、`/mnt/toshiba` **3,358,261,108,736 B**。 [C05][C09] |

**4. 停步与剩余工时。** 最后一条 PC 事件为 11/30 **13:23:45**，0009 一轮分块写入 512 MiB。**13:29:51** 的退出日志显示发端 243 SSH 无响应（255），142 收到短流（1）。0009–0020 仍需发送 **185.85 GB**，全文件校验覆盖 **188.80 GB**。估算自恢复后起算：用 0002–0008 实测发送 **11.15 MB/s**、校验 **12.57 MB/s**，约 **9.2 h**。若发送维持 0009 的 **6.27 MB/s**，约 **12.8 h**。两种估算都含批间等待，进一步断线的停顿另计。 [C07][C08][C09][C20]

**5. Wayformer 护栏。** **10:29:11** 第三颗种子仍在 GPU1 运行，训练 PID **1040823**（R），守护 PID **365346**（S）。训练结束前中转受步时中位数 **+10%** 降速线约束。当前 96 步中位数 **0.39770 s**，对应参考线 **0.43747 s**。最后一轮实际中转由 **0.39473** 到 **0.38796 s**（-1.72%）。曾在 0005 测到 **+14.26%**（6 步），上限从 16 降至 12 MiB/s。 [C04][C08][C09][C10]

**前提与范围。** 第 1–3 项用证书、文件大小和本账户进程读回，第 4–5 项用中转原始记录和定点训练时序。243 沿用 `cl131_post_seed2_tools/phase_b/ssh_log.py`，SHA-256 `a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2` [C13]，241 用同一包装器，142 用 `cl471_wayformer_training/remote/ssh142.py`。`records/supp07_20261201` 保存各 wrapper 请求、原始输出及回执，逐批表和估算可复算。243 首次读回的终止总数漏计沿用的 0001，已凭原始终止行修正。估算工具的 Python 3.9 兼容性修正在同份原始输出上复跑。范围扫描覆盖本轮六个远端请求及本机读回。本轮执行限于只读状态，交付后停步。 [C03][C04][C05][C06][C09][C11][C12][C13][C14][C15][C16][C17][C18][C19]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_07_CL722_STATUS_READBACK.md | 8afde8705c175683376910c5a520d9a33854adda200283d6fadb9d4e100cc48d
C02 | sha | T5\cl722_mtr_trial_dispatch\CLAIMS_SUPPLEMENT_07_CL722_STATUS_READBACK.txt | 8dc08e92dfe942d686974e6f33d50cd20d25978ad6bdd051d38d3099b54249ad
C03 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\243_r2_stdout.txt | a161fca59da8fed9c842325a7c41ed65a7a67ec5b05554549fcc650c5f17f42f
C04 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\142_stdout.txt | b5ceaa34c783e1d4a3a7b7569433bba6faeb32781be09991c68fc8b4a8571009
C05 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\241_stdout.txt | 829f98cad55c2476a8b33f4f74918fdc7d6470979e5e99030e69d3e91ce63139
C06 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\pc_stdout.txt | 7ef4da3230f79489625ebca1b98d10dd38ed4a942b71e27fe236f0c0f5dd5d1b
C07 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\pc_relay_last_stderr.txt | 8a271282d679083893adb148f2f31d7f6def97b0a6e2f7c261fdd63eaca1f8ab
C08 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\pc_relay_events_snapshot.jsonl | b8aa5dc856718cb60ce36bb83866d6e5afe620fd56a160cfaee189a379784b77
C09 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\readback_summary.json | e22caa2a6215b11fd5b5d29e75f203eb2a27c180b5bffdff34a6a03e903605eb
C10 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\142_guard_stdout.txt | a2b406eaea8d8bd96c97d099162c745e2f831c5906a2dcd5277cc4a0dc3372d4
C11 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\nuplan_batches.tsv | 791aef60d87acee537e4458a514b74b63ce2b4dce2ede38156feb448800c302f
C12 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\READBACK_PLAN.md | 70c99df045c0ce524f8f6049f88676e271e78d65ca58d3acef1a84a5adefc970
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C14 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C15 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\243_stderr.txt | 70aa68ae0d3022477793ad4fad0ba5d696bdb566580b4d54387ad4bcf2e6277a
C16 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\243_diagnostic_stdout.txt | 76882a1f2838583063bb522bdc33b888658033651656b1461e026393d9360bdd
C17 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\243_observer_correction.diff | 67902ed2cbb214e3492cf6de95b7edec8cb3f37c6452d89721b111560f329562
C18 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\derive_python39_diagnosis.txt | 9721511f562905ac23aecdee6c91044a16dd1e15fc4b619fc0227df090c298f6
C19 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\scope_scan.txt | 558cb1b39dc370e56966ef713859a212b307ca7e42fd5160b63501ad3e8c30f6
C20 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\derive_readback_r2.py | 70b463821a7de97f19d1b8fc459f62049a9ffe72bca50ee3c125215332264ef4
```
