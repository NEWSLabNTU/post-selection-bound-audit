# CL807 06 同次运行只读状态与异常退出回执

Tier 1 - 错报运行和进度会导致误判排期；只读核同一正式身份并保留原始错误，不改变运行或现场。[C01][N01]
Action: none

CL635 / reviewer-tools v5；应用本轮读取的 research-core 快照。[C09]

## 当前状态与预计时间

台北时间 2026-12-04 14:58:38 的同次运行读数：**06 已停止，完成 9/20 份**。已收尾为 N1 的全部 8 份以及 N1b_a0_R；本次核过这些份额索引的身份与计划窗口集合。[C01]

未收尾份为 **N1b_a0_S，已提交 524/1915 个有候选窗口，约 27.4%**。按已提交动作计，全任务为 23,033,155/50,007,576，约 46.1%。这些是提交进度，不把已前向而未提交的部分计入；该份守卫回执记录前向 673,458 个动作，已提交为 671,026。[C01][C02]

父层已有 exit.txt，内容为 1；原 stderr 明确该份子进程退出 75。launcher 已不活跃，最终预测清单不存在。**当前没有可成立的完成时点；此前运行中外推失效**。状态脚本没有在退出后继续给出日历 ETA。[C01][C02][C03]

## 原始退出依据与事件顺序

直接错误原文见保存的完整 stdout/stderr：[C03][C04]

```text
timing monitor failed: ValueError: training timing stream went stale
```

守卫回执的结束时刻为 **14:35:22.841**，原因字段与上文一致；绑定计时最后记录的更新时间为 **14:34:22.120**，两者相距约 **60.720465 秒**。父层退出文件修改时间为 **14:36:12.233**。原计时失鲜分支在超过 60 秒时抛错，原监测随异常退出。[C02][C07]

失鲜前最后几条样本的 ratio=1.1092606566815681、guard_exceeded=true，仍被连续记下；本次已授权的 10% 越线记录策略没有被撤回。实际停止回执给出的是计时失鲜错误，不能据此归因于资源争用或宣布 MTR 训练已经失败。为何计时源未更新，本次 CL807 只读证据尚未确定。[C02][C08]

原 GPU 守卫完整回执仍保留在 142：/tmp3/thsxw_wf/cl807/production_s20261006_r1/records/N1b_a0_S.gpu.json。完整原 stdout（9,272 字节）和 stderr（6,752 字节）已从本次读取重建为本机原始字节副本，逐字节摘要与服务器返回值相符；原服务器文件未改。[C02][C03][C04][N01]

## 范围与角色闭合

#1981 为同一 release、实际入口、份额索引、已有退出和计时的只读核对；#1982 读取本任务自己的原始守卫及日志。原 release、launcher、实际输出身份相符。本轮未重启、未恢复、未删除、未发信号，完成本次读数后结束聊天侧轮询。[C01][C02][N01]

前提：本次状态、原始退出依据、同一正式 release 和已加载入口；工具：两份执行前记录摘要的只读脚本及离线原日志提取；背景：原启动与上次 ETA。未重算已收尾份的全部预测载荷；未读取标签、MTR checkpoint 或其它作业的内部信息。由于 06 未完成，没有将 9 份索引视作 20 份最终验收。[C01][C02][C05][C06][N01]

```claims
C01 | output | cl807_wayformer_noise_production/records/CL807_S06_STATUS_20261204_01_RAW.txt | regex CL807_S06_UPDATED_STATUS_ETA | exactly 1
C02 | sha | cl807_wayformer_noise_production/records/S06_STOP_SUMMARY_20261204_01.json | 3c107eb9ffe8763c6f445bb0a0955d4529e1f3e18840e9385b423ab6f5e053b6
C03 | sha | cl807_wayformer_noise_production/records/S06_STOP_20261204_01_stderr.txt | 9474a247bc9befee9b3de0764df8a27cbac3060a6cacf436d4bd563a36800757
C04 | sha | cl807_wayformer_noise_production/records/S06_STOP_20261204_01_stdout.txt | c0cb05209d46169838bdad24a38b7ce82b12d7ece4b615303e39e4b7af7cd976
C05 | exec | cl807_wayformer_noise_production/records/read_s06_status_eta_20261204_01_142.sh | fbe536e490ba6fd3f58214ccb32645ce3f2aca8be07cefe4993657d7495e355a
C06 | exec | cl807_wayformer_noise_production/records/read_s06_exit_evidence_20261204_01_142.sh | 3590c43a733b09dd47e1d88b407457a29045b116bd5d3845e922854d670445e3
C07 | line | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | 167 | contains "if time.time() - window['source_mtime'] > 60:"
C08 | line | cl807_wayformer_noise_production/code/cl807_mtr_record_r4.py | 94 | contains "return False # threshold excess is not an abort decision for this 06 run"
C09 | sha | cl807_wayformer_noise_production/records/RESEARCH_CORE_STATUS_20261204_01_SNAPSHOT.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
N01 | nocode | 本轮用户授权限同次运行的只读状态、已有退出/错误与 ETA，异常时保留现场并交回；没有新的启动或恢复授权。
```
