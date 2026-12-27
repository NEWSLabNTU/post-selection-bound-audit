# 推进单 CL1130：六块主线，今晚到 12-14 每块的下一步、谁做、哪台机器、卡在哪、几点交回

Tier 1 - 判错的代价：某一块的下一步排错人或排错先后，读数晚到一天；恢复途径：本件不放行任何运行、读真值或占卡，每一步另有放行件，排错了改排即可 [N01]。
Action: none

写于 2026-12-13 22:58，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：负责人与主聊天（中转）[N01]。本件是统筹的排程记录，取代 CL1113 的第 3 节（今晚就能动的）；CL1113 的倒排表不动，其中日期以 CL1117 之后各件的更正为准 [C02][N01]。

## 0 依据与两条变动

- 负责人 22:54 的原话已存快照：不租，不用问了，先做完六块 [C01]。
- **租卡的事到此为止** [C01]。CL1129 里问“同学用 GPU0 几天”那一问撤回，不用答 [C03]。
- **我自己的欠件改了次序** [N01]：MTR nuPlan 08 的续训放行件不在六块里，从 12-14 12:00 挪到六块的件之后；卡还没还回，这一挪不耽误它 [C03]。CL1129 派的两次只读读数很小，执行会话顺手做即可，不排在六块任何一件之前 [C03]。
- 服务器上的状态全部来自执行方的交付或我的把关记录，我没有连服务器 [N01]。下面的钟点都是我的估计 [N01]。

## 1 六块

### 1.1 AutoBot 多对象 WOMD（离读数最近）

| 下一步 | 谁 | 机器 | 卡在哪 | 交回 |
|---|---|---|---|---|
| 开标签前的走查表、证据清单、签字单 | 我 | 无 | 我没写；交付 12-12 已到 [C04] | 12-14 10:00 交负责人 [N01] |
| 241 两张卡谁在用、多对象要多少显存（只读） | 多对象 WOMD 执行会话 | 241 | 派发 CL1121 已写，没见回件 [C05] | 转发后一小时内 [N01] |
| 正式运行（开一次 WOMD 标签） | 同上 | 241 GPU0，执行方估 30 到 45 分钟 [C04] | 负责人签字；GPU0 12-13 21:49 是满的，占用者不明 [C06] | 签字当天 [N01] |

### 1.2 AutoBot 多对象留出集

| 下一步 | 谁 | 机器 | 卡在哪 | 交回 |
|---|---|---|---|---|
| 派发（演练、前向、读一次） | 我 | 无 | 我没写；次序在 WOMD 之后 [N01] | 12-14 20:00 写出 [N01] |
| 演练与前向 | AutoBot 留出线会话 | 241 一张卡，该线估 2 到 3 小时 | 上一行；跨机不涉及，留在 241 [N01] | 12-15 [N01] |
| 读一次留出标签 | 同上 | 241 | 负责人签字 | 12-16 到 12-17 [N01] |

12-14 这一天它只动到“派发写出” [N01]。

### 1.3 DenseTNT WOMD

| 下一步 | 谁 | 机器 | 卡在哪 | 交回 |
|---|---|---|---|---|
| K31 特征生成器：写、在 PC 上试 | 读取线 | PC | 已定归它 [C07]；今晚就能做 | 12-14 12:00 报进度 [N01] |
| 读取规格修订候选（E-8）把关、全规模正对照方案（E-9）审定 | 我 | 无 | 规格 v0.3 与 R1 我没读完 | 12-14 12:00 [N01] |
| 传输派发：历史包与三颗抽取件到 241，抽取件在 133 落 `/mnt/p5plus` | 我 | 无 | 241 落点根要读完规格才定 [C07] | 12-14 12:00 [N01] |
| 抽取与传输 | DenseTNT 线 | 133 到 241，经实验室 NAS | 上一行 | 12-14 夜里 [N01] |
| 241 真值来源与新根的指定文字 | 我写，负责人指定 | 无 | 我没写 | 12-14 20:00 交 [N01] |

最早读数 12-16 到 12-17，不变 [C07]。

### 1.4 NDPNet WOMD

| 下一步 | 谁 | 机器 | 卡在哪 | 交回 |
|---|---|---|---|---|
| 08 主账本跑完，交最终交付 | NDPNet 线 | 243 | 在跑；22:12 的读数里它还在卡上 [C08] | 12-14 上午 [N01] |
| 无标签输入清单 N-1 到 N-5 | 同上 | 118、243，只读 | 派发 CL1118 已写，这一节没见回件 [C09] | 08 跑完后半天 [N01] |
| 读取线真实输入阶段的派发（三线共用） | 我 | 无 | 等上一行；DenseTNT 部分先走 | 12-14 20:00 [N01] |

最早读数 12-17 到 12-18 [N01]。

### 1.5 Wayformer nuPlan 留出集（链最长）

| 下一步 | 谁 | 机器 | 卡在哪 | 交回 |
|---|---|---|---|---|
| 盲终拟合放行包（走查表、证据清单、GPT 一侧复核包） | 我 | 无 | 移植包 47 个文件与入口我没读 | 12-14 18:00 交负责人 [C10] |
| 三颗全开发集盲终拟合 | Wayformer nuPlan 执行会话 | 241 CPU，替身实测每颗约 4 分钟 [C10] | 负责人签字 | 签字后一小时 [N01] |
| 留出前向原定在哪台机器；正对照做没做 | 我查 | 无 | 没查 | 12-14 12:00 [N01] |
| 跨机前向比对第 2 步 | 同一执行会话 | 待定 | 账本产自 142 的 MIG；243 卡上有人、环境没验 [C11] | 等上一行定机器 [N01] |

- 暴露普查的三项核对（E-1、E-2、E-3）今晚已经做完并接受 [C12]。
- 分担到别的机器仍不放行 [C11]。前向留在哪台，是这条链上最要紧的未定项 [N01]。

### 1.6 MTR WOMD

| 下一步 | 谁 | 机器 | 卡在哪 | 交回 |
|---|---|---|---|---|
| 80 行正幅噪声 | MTR WOMD 执行会话 | 133、139 | 在跑，执行方外推 12-14 14:31 到 17:36 结束 [C13] | 12-14 傍晚 [N01] |
| 08 证书账本合并回执 | 同上 | 139 | 自己会完成，约 12-14 01:30 [C14] | 12-14 上午随报 [N01] |
| 顺序对照账本三颗（主读数前必须有） | 同上 | 133、139，接在 80 行后 | 派发 CL1124 已写，没见回件 [C14] | 12-15 [N01] |
| 零幅三臂 V、R、K（噪声读数前必须有） | 同上 | 同上 | 派发 CL1123 已写，没见回件 [C15] | 12-15 到 12-16 [N01] |
| 三个只读问题（只读主读数行不行；顺序对照要不要证书孪生） | 读取线 | PC | 同上两件的乙节 [C14][C15] | 转发后当晚 [N01] |

最早读数 12-18 到 12-20，不变 [N01]。133、139 这两张卡在 12-15 之前都是它的，不借出 [N01]。

## 2 要负责人转给 Codex 的，按会话分

次序就是我建议的转发次序。标“没见回件”的，可能已经转过，没有回件我无从知道 [N01]。

| 目标会话 | 件 | 说明 |
|---|---|---|
| AutoBot 多对象 WOMD 执行会话 | CL1121 [C05] | 只读，241 两张卡的占用。最先转：它决定正式运行能不能和现有任务同卡 |
| MTR WOMD（241）执行会话 | CL1124 甲节 [C14]、CL1123 甲节 [C15] | 排在 80 行之后，现在转不耽误在跑的队列 |
| 读取线（AutoBot WOMD 读真值审查） | CL1123 乙节 [C15]、CL1124 乙节 [C14]；另请它今晚开始写 K31 特征生成器 [C07] | 都在 PC 上，不连服务器 |
| NDPNet 和 DenseTNT 训练准备（2） | CL1118 的 NDPNet 一节 [C09] | DenseTNT 一节已交已收 [C07] |
| MTR nuPlan 执行会话 | CL1129 [C03] | 不在六块里，两次小读数，不急 |

Wayformer nuPlan 执行会话今晚没有新件：CL1126 与补充 01 已做完 [C12]。

## 3 我自己 12-14 的次序

1. 10:00 前：多对象 WOMD 的走查表、证据清单、签字单 [N01]。
2. 12:00 前：E-8、E-9；DenseTNT 传输派发；Wayformer 留出前向的机器与正对照现状 [N01]。
3. 18:00 前：盲终拟合放行包 [N01]。
4. 20:00 前：241 真值来源指定文字；多对象留出集派发；读取线真实输入阶段派发 [N01]。
5. 之后：MTR nuPlan 08 续训放行件 [N01]。

各线的交付随到随审，不排队 [N01]。这张单子比我今晚实际做到的速度紧；哪一件晚了，我在晚的那一刻说，不等到截止时刻 [N01]。

## 4 12-14 要负责人做的

| 事 | 我几点交到你手上 |
|---|---|
| 多对象 WOMD 开标签的签字 | 10:00 [N01] |
| Wayformer nuPlan 盲终拟合的放行签字 | 18:00 [N01] |
| 241 上 WOMD 真值来源与新根的指定 | 20:00 [N01] |
| 241 GPU0 现在是谁在用：如果是你认识的人，告诉我一声 | 现在 [C06] |

## 5 读了什么，没读什么

- 读了：负责人原话；CL1113 全文；我今晚各份把关与派发记录的结论 [C01][C02][N01]。
- 没读（本件没有重新打开）：各线的原始交付；多对象 WOMD 的部署包；读取规格 v0.3 与 R1；盲终拟合移植包 [N01]。这些是第 3 节各件动笔前要读的 [N01]。

```claims
C01 | line | T5\cl1130_six_blocks_push_sheet_to_1214\USER_INSTRUCTION_20261213_2254_NO_RENT_SIX_BLOCKS.md | 7 | contains "我觉得不租了，不用问了，先把我刚才说的那些都做完先。"
C02 | sha | T5\cl1113_mainline_five_blocks_backward_plan\PLAN_CL1113_FIVE_BLOCKS_BACKWARD_TABLE_CARDS_SIGNOFFS.md | 242b24b62134fdcf67c4e654ba564b753644b4fb40739b4b9b48f62774950984
C03 | sha | T5\cl1129_gate_mtr08_delivery04_and_wf_womd_pace\GATE_CL1129_MTR08_DELIVERY_04_AND_WF_WOMD_PACE.md | d517902963c47ef04169151e16e908fbbd09749eecf3b2466ce4298f358c5b96
C04 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C05 | sha | T5\cl1121_dispatch_241_gpu_occupancy_read_only\DISPATCH_CL1121_241_GPU_OCCUPANCY_READ_ONLY.md | 20174aeaf3e8735764510c4b0ecfa9a84961129586df14fb04a21917b8e130d0
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\REPORT_CL1116_STEP1_READONLY_A01.md | 28 | contains "GPU0 18,004 MiB／100%"
C07 | sha | T5\cl1125_gate_densetnt_inputs_and_k31_feature_table\GATE_CL1125_DENSETNT_INPUTS_AND_K31_FEATURE_TABLE.md | aa1f10ed6475c4e16026306742c00e54bbc40b4eddd41a079af0af93bfdae4a1
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\REPORT_CL1116_STEP1_READONLY_A01.md | 22 | contains "计算进程有本线 NDPNet 08"
C09 | sha | T5\cl1118_dispatch_womd_label_free_inputs_three_lines\DISPATCH_CL1118_WOMD_LABEL_FREE_INPUTS_THREE_LINES_r2.md | b7b730e84564154f2bc9a4916c22772a2ae7e7cb2ef788cb4800ebc1b8163f5a
C10 | sha | T5\cl1119_gate_wf_nuplan_cl1025_sections_3_4_5\GATE_CL1119_WF_NUPLAN_CL1025_SECTIONS_3_4_5.md | 0b4127bdc18b843cfa6219abad97e3d27fbb581c8c8cea1352558234335f50ba
C11 | sha | T5\cl1126_gate_cl1120_rosters_and_e1_mapping_dispatch\DISPATCH_CL1126_CL1120_ROSTERS_GATE_AND_E1_MAPPING_r2.md | 1d65eea3d34cafa2a5a8f9dc713d19ac3d6777e165694f6b16269b2adc841b74
C12 | sha | T5\cl1128_gate_wf_e1_mapping_and_what_it_proves\GATE_CL1128_WF_E1_MAPPING_AND_WHAT_IT_PROVES.md | 1d1f6d2857a9038404fc7508f75a3390ea01fc8efa6713f37b319ab33ce9e6e7
C13 | sha | T5\cl1122_gate_mtr_m0_noise_ledgers_and_cl1117_correction\GATE_CL1122_MTR_M0_NOISE_LEDGERS_AND_CL1117_CORRECTION.md | b1fe68337446d301a5e1752b9710678447f0a445d0c746e600daff8b764edb1b
C14 | sha | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch\DISPATCH_CL1124_MTR_M1_M5_GATE_AND_ORDER_LEDGER.md | e62b1c882cf96021f816c4b3c93c1b052aef2b381f952457f1502e730800ff6c
C15 | sha | T5\cl1123_dispatch_mtr_womd_zero_arms_v_r_k\DISPATCH_CL1123_MTR_WOMD_ZERO_ARMS_V_R_K_r3.md | adcd14c2fea31f726d7403788d1ac932c4407e510456b43f82394c43b341c04d
N01 | nocode | 统筹的排程、估计、判断、欠件次序与未核说明
```
