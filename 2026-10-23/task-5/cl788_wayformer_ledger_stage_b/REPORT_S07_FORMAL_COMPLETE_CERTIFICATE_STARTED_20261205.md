# 07 正式账本完成与证书接续回执

Tier 1 - 错认完成会影响下游接收；以同次运行的实际索引、完成标记和终态纠正。[C01][C03]
Action: none

CL635 / reviewer-tools v5，research-core 以本轮保存副本为准。本轮一次只读核对原 07，没有重新提交或修改作业。[C02][C05][C07][N01]

## 正式账本已完成

台北时间 **2026-12-05 15:43:16.455**，正式步骤记为 **completed，rc=0**，GPU 回执 **pass**。共 **2915/2915 窗、2,563,170/2,563,170 个动作**；原 initial 流程在 15:43:17.230 完成。S07_FORMAL_READY.json 于 **15:43:19.530** 写出。[C01]

正式账本实际整步耗时 **6114.78 秒（约 1 小时 42 分）**，整步吞吐约 **419.18 动作/秒**。这是包含加载、供数、前向、写盘和完成检查的墙钟口径。[C01][C04]

可用正式索引为：

`/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal/INDEX.json`

其实际摘要与 S07_FORMAL_READY、formal.step 及 COMPLETE 的绑定一致，HEADER 与设备也匹配；完成窗数、动作数及同种子 checkpoint/config 已交叉核对。索引路径、完整摘要、HEADER/COMPLETE 引用和有效模型绑定在 [正式账本绑定快照](D:/Codex/2026-10-23/task-5/cl788_wayformer_ledger_stage_b/records/S07_FORMAL_AVAILABLE_BINDINGS_20261205.json)。该快照从本次保存的原始读回提取，不冒称目标 ready 文件的逐字节副本。[C01][C03][C04]

## 证书已自动接续

原证书 a01 于 **15:44:00.163** 启动，父 PID **3265985**，命令为原 r7、种子 20261007、workers=8；与正式账本沿用同一登记 MIG。**15:45:04** 读取时父进程仍在，证书尚无完整窗口配对（**0/2915 窗**），没有证书 COMPLETE、比较或最终 disposition。[C01]

此时证书尚无自身可用吞吐，不能用启动时间证明完成。沿用前次同卡八进程新算动作计时、串行抽验和发布成本，仍可粗估 **今晚约 23:00**；这是参考外推，不是当前 07 的稳定实测速率，也不包括后续 compare/access_check 或调查停步。[C01][C05][N01]

本轮确认的是正式账本完成和证书已接续，整条 07 流程尚未完成。父流程继续原序；没有为 08 提交任务。[C01][N01]

## 证据与范围

本轮目标读取是 SSH **#2131**，远端 rc=0。前提：同次启动、正式 step/GPU 结果、实际 INDEX/HEADER/COMPLETE、formal_ready、同颗最终 checkpoint 和证书 launch/进程状态。工具：已保存并预先核摘要的只读 reader；本机提取器交叉核对后生成绑定快照。上下文：前次启动回执用于定位。未读标签、真值、checkpoint 载荷，没有重做前向或重复哈希全部正式预测载荷；尚不存在的证书索引与后续裁定未作为完成证据。[C01][C02][C03][C04][C05][C06][N01]

```claims
C01 | output | cl788_wayformer_ledger_stage_b/records/S07_STATUS_ETA_20261205_02_RAW.txt | regex CL788_S07_STATUS_ETA | exactly 1
C02 | sha | cl788_wayformer_ledger_stage_b/records/S07_STATUS_ETA_20261205_02_RAW.txt | 1d24b357460ff69627c886ab8361b4b076381a12be00ba3acd0e645ac036c583
C03 | sha | cl788_wayformer_ledger_stage_b/records/S07_FORMAL_AVAILABLE_BINDINGS_20261205.json | 37728d09cc86370983e06b2e290ffd05a2cf64e1bfae60f525df468472571722
C04 | exec | cl788_wayformer_ledger_stage_b/records/extract_s07_formal_ready_20261205.py | dc165d161985a9dfc9cb189a1b23bf83ba827223d563f3d5635a8cc10f8baa29
C05 | exec | cl788_wayformer_ledger_stage_b/records/read_s07_status_eta_20261205_01_142.sh | 2e14a7b20fa6a7d25d4a8efb256e51cb2d0e9c762b41a2ecbba822dba6274a32
C06 | sha | cl788_wayformer_ledger_stage_b/REPORT_S07_LAUNCH_AND_TWO_SEED_INVENTORY_20261205.md | 1ff8d1ddbdf0a15c1852361c7f03271f06d3ed805d0e020aad5b79ef48d8fb05
C07 | sha | cl788_wayformer_ledger_stage_b/records/research_core_20261205_SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
N01 | nocode | 本轮只读确认正式完成和后续接续；不扩大生产或评分范围，不把未完成的证书及比较裁定宣布为通过。
```
