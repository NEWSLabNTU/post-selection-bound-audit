# 把关 CL1119：Wayformer nuPlan CL1025 第 3、4、5 节三份报告接受；盲终拟合在 241 CPU 上每颗约 4 分钟，CL1115 里挪机和挪标签的提议撤回；第 3 节缺的名单另发派发去取

Tier 1 - 判错的代价：把替身的通过当成正式拟合的放行，或在没比过的名单上沿用普查，损失的是留出链上一次不能重来的读取；恢复途径：本件不放行任何运行 [N01]。
Action: none

写于 2026-12-13 21:55，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_B_BLINDFIT_A02.md` 的会话（Wayformer nuPlan 执行），并抄负责人与主聊天 [C01]。

## 0 结论

1. 三份报告接受 [C01][C02][C03]。
2. **第 4 节的用时是真实输入上的。** 三颗各一次，用 241 上真实的无标签开发输入（2,915 窗）配内存生成的替身标签，不是合成小样 [C04][C05]。主聊天转来的两段话是先后两次进度，不矛盾：前一段说开始测，后一段说测完 [N01]。
3. **盲终拟合很轻**：06、07、08 墙钟 241.42、248.19、252.90 秒，单进程峰值约 3.16 GiB，CPU，不占卡 [C06]。
4. **所以我撤回 CL1115 里的两条** [C07]：第 2.1 节“盲终拟合三个系统分三张卡、约省半天”，和第 4 节第 2 条“要不要把开发集标签的派生表放到 243”。盲终拟合留在 241 的 CPU 上做，负责人不用再定这一条 [N01]。那两条当时依据的是清单里每颗约 3 小时的代理估计，没有实测 [C08]。
5. **第 3 节没有核成，执行方没有沿用普查，做得对** [C09]。缺两边的逐项名单。我在派发里答应过 PC 上不够就补 142 的访问范围 [C10]，今晚另发 CL1120 去取 [N01]。
6. **第 5 节**：盲终拟合移植包 47 个文件里没有 26、52 这两个切点字面量 [C03]。套用入口还没有移植，CL965 底本里仍是 26、52，Wayformer 登记的是 19、44 [C11][C12]。这是后面套用入口那一段的事，我记在欠账里 [N01]。
7. **盲终拟合放行件的日期**：提前到 12-14。我在 12-14 18:00 前把放行材料（走查、证据清单、GPT 一侧复核的包）备好交负责人；负责人签了当晚就能跑，CPU 上约一刻钟 [N01]。这比 CL1113 排的 12-15 上午早半天 [N01]。

## 1 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 三份报告摘要 | 本机重算 [C01][C02][C03] | 与主聊天转来的相同 [N01] |
| 三份回执 | 回执文件 [C13][C14][C15] | 末行 PASS，回执里的摘要等于报告 [N01] |
| 验收计划先于运行 | 计划文件时间 21:34:44；241 预检时刻 21:35:41 [C16][C05] | 先于 [N01] |
| 三颗用时与内存 | 241 原始输出 [C05] | 与报告表相同 [C06] |
| 输入是真实无标签件 | 241 原始输出里每颗先核账本头、检查点、特征清单三个摘要，观察值等于期望值 [C05]；报告第 8 行 [C04] | 是 [N01] |
| 没有读真实标签 | 241 原始输出里每颗“真实标签摘要”观察值为空 [C05] | 是 [N01] |
| 折内计数 | 241 原始输出，五折各四个计数，三颗相同 [C05] | 五折评估窗相加为 2,915，我手算 [N01] |
| 合成两次封存相同 | 报告 B-4 [C01]；241 合成输出 [C17] | 报告如此；两次的摘要值我没有逐字比 [N01] |
| 第 5 节扫描 | 报告与原始记录的绑定 [C03] | 47 个文件，命中 0 [N01] |

241 原始输出的头两行顺带记了当时两张卡：GPU0 占 18,004 MiB、利用率 100%，GPU1 占 22,706 MiB、66% [C05]。GPU0 上是谁的进程我不知道；CL1113 里我把 241 GPU0 当成可用来排，这一点现在要先问清 [N01]。

## 2 逐节

**第 4 节（盲终拟合替身）** [N01]
- B-1 到 B-5 报告逐条有结果，反例都拒绝 [C01]。
- 报告列了盲终拟合的无标签输入在 241 的路径与大小：三颗开发账本各约 19.4 GB，共享特征、折表、历史索引 [C01]。
- 留出前向的输入没有绑定：三颗权重没有落在 241 的可核回执，受保护的留出清单要 7b 之后才产生 [C18]。执行方没有拿开发集的数字代填，做得对 [N01]。
- 这对 CL1116（跨机比对）的影响：比对要三颗检查点在 241 和 243 上各有一份并核摘要。CL1116 第 1 步本来就要求先报检查点在哪，照做即可，不用改派发 [C19]。

**第 3 节（暴露普查沿用）** [N01]
- E-1：Wayformer 三颗实际训练用的录制集合拿不到。PC 上的训练记录能定位到冻结标签 f20，但 f20 的行是根与记录键，不是录制编号 [C09]。
- E-2：两边都报 2,915 个开发窗，但要逐键比，AutoBot 那边的逐键文本不在执行方的授权目录里 [C09]。
- 执行方列了要读的 142 上 11 个文件 [C09]。这些路径出自训练守护进程的代码，文件在不在它没有查 [N01]。

**第 5 节（切点常数）**：见第 0 节第 6 条 [N01]。

## 3 接下来

- 今晚：CL1120，取两边的名单（Wayformer 执行会话读 142 那 11 个文件并从 241 缓存索引导出开发窗键；AutoBot 留出线导出 m0 录制名单与开发窗键）[N01]。
- 12-14 18:00 前（我）：盲终拟合放行材料。要先全读移植包 47 个文件、准备脚本、检查脚本和 CL449 入口，现在都没读 [N01]。
- 12-14 上午（我）：问清 241 GPU0 上的进程 [N01]。
- 套用入口的移植与 19、44 切点：盲终拟合放行之后另发 [N01]。

## 4 读了什么，没读什么

- 全文读：三份报告；验收计划；241 原始输出 7360 全部 57 行；7357 前 12 行；CL1025 派发第 56 到 84 行；AutoBot 普查报告第 66 到 79 行 [N01]。
- 没读：移植包 `blindfit_wf_a01` 的 47 个文件；准备脚本与检查脚本；构建记录与反例记录；241 输出 7355、7356、6780；扫描原始记录正文；训练守护进程代码 [N01]。这一段是 Tier 1 的替身与只读核查，我按报告和 241 原始输出接受；盲终拟合放行之前这些要全读 [N01]。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_B_BLINDFIT_A02.md | bf390a20f74030a5dcbe1e3d8f839504872a4f6f8768074be3e84f366ac5d1b8
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_EXPOSURE_REUSE_READINESS_A02.md | e52ed778cd87bd7e4f13a90a315f9a5b20f220ae440c567c38a69a05efe58707
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_L_CUT_SCAN_A02.md | 4b4390880274df08ba777632f7407f1ee991f77b69e1a1bf660a32a95582f97e
C04 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_B_BLINDFIT_A02.md | 8 | contains "真实无标签开发输入"
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7360_10.4.42.241\stdout.txt | cf0634c411f36e577176d6f3e30570591e3c0a9f9d7a36a0b5107e070bd69423
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_B_BLINDFIT_A02.md | 16 | contains "最大峰值约 3.16 GiB"
C07 | sha | T5\cl1115_answer_can_133_139_243_share_five_blocks\ANSWER_CL1115_CAN_133_139_243_SHARE_FIVE_BLOCKS.md | b19c8858378dac2b08d624b3518c8a831fb1397eea8f9a56448dc37762f2b19c
C08 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 27 | contains "每颗发布槽约 3 小时"
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_EXPOSURE_REUSE_READINESS_A02.md | 12 | contains "不沿用、不重跑"
C10 | line | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 72 | contains "把要读的 142 路径告诉我，我补访问范围"
C11 | line | T5\cl965_heldout7b_apply_entry\exec\actions.py | 91 | contains "np.searchsorted([26, 52], excess"
C12 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\l_contract.py | 2 | contains "CUTS=(19, 44)"
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CLAIMS_REPORT_CL1025_B_BLINDFIT_A02.txt | 86ef46d7d3b743a299d0bd073643ce4c9b193ce1a7efcd6c0bbd91f26d925a73
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CLAIMS_REPORT_CL1025_EXPOSURE_REUSE_READINESS_A02.txt | 7a4d98e0b644b4203f4fca81c19c68da1156421ef672fb41db55e9676e01aa17
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CLAIMS_REPORT_CL1025_L_CUT_SCAN_A02.txt | c023f1d7d8aa86fd3da1427e322ef4deab8c23b86810f392686d31a20cf2bdc0
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\ACCEPTANCE_CL1025_B_BLINDFIT_A01.md | 035d96adcec793c7762c638073972c90737f7a96df43dc1b826a6e14285ab97a
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7357_10.4.42.241\stdout.txt | c127e02da8ac5657d0be9bfa7e47e6af7c243a4492da11fd4073d6bf10a92b02
C18 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_B_BLINDFIT_A02.md | 49 | contains "没有三颗权重已落 241 的可核回执"
C19 | sha | T5\cl1116_dispatch_wf_nuplan_cross_host_forward_check\DISPATCH_CL1116_WF_NUPLAN_CROSS_HOST_FORWARD_CHECK.md | 1321b49abb88b4eeb6f2f22fd039e13d8a7b0ff1696992d21488baaf6738d2f4
N01 | nocode | 统筹的核对结果、决定、估计、撤回说明与未读说明
```
