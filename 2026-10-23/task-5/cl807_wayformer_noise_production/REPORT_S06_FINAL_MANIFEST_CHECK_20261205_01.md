# 06 最终清单只读核对

Tier 1 - 错报最终完成会影响下游接收；以同一次运行的退出和落地清单重新核对纠正。[C01]
Action: none

CL635 / reviewer-tools v5；research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2。[C04]

## 当前结论

台北时间 **2026-12-05 12:29:36.858**，同一次 s06_resume_memory_v5/attempt01 的最终清单尚未生成，不能宣布整体完成。[C01]

| 用户要求核对项 | 当前实际读数 |
|---|---|
| 总退出码 | attempt01/exit.txt 尚未出现；manifest_exit.txt 也未出现 [C01] |
| 20 份索引 | 20/20 齐备；科学身份和 release 绑定、各份预期窗口集合、文件集合、配对存在性和预测文件大小均匹配 [C01] |
| 最终预测清单 | records/PRODUCTION_PREDICTION_MANIFEST.json 不存在，stdout 也没有最终清单完成事件 [C01] |
| 当前父流程 | PID 3702357 的启动 ticks 与命令匹配，仍在运行 [C01] |
| 续跑份额退出 | 新续跑实际执行的 11 份退出码均为 0 [C01] |

stdout 最后记录仍是 12:18:04.628 的 manifest 入口，PID 2187194；没有 EXECUTION_COMPLETED.json。本次未独立确认该子 PID 存活，因此不把入口记录本身当成子进程当前存活证明。旧 production_exec_01 的退出码 1 继续保留为历史失败，与本次父流程退出判定分开。[C01]

N1/N1b 每份 1915 窗口，N2 每份 2915 窗口。此次成功核对的是 20 份已完成索引和现有文件元数据；尚不存在的最终清单无从核对摘要或全量成员。本轮没有重新遍历预测载荷做完整哈希，没有改写或重新提交运行。[C01][C03][N01]

## 读取范围和证据

本次仅一次目标机请求：SSH #1993，142，远端 rc=0。执行前已读取保存请求的摘要。脚本的预期性质为同一运行身份、20 份正确索引、最终清单与退出的一致性；若摘要、身份、窗口集合或文件大小不一致便失败，若最终文件缺失便记录未完成。没有增加 GPU 前向、评分、重试或守护项目。[C01][C02][C03][N01]

原始回执：records/READ_S06_FINAL_MANIFEST_20261205_01_RAW.txt，SHA-256 fef6331da922d364dc627566de980a315ef6ef1925cb5c1519b1ade28fd6a92a。[C02]

前提：本轮用户授权和本次目标读取，已闭合到当前 launch、continuation、原 release、NAS INDEX、20 份索引和当前日志。工具：保存的 reader 和 SSH #1993 request/stdout/meta。上下文：前次 REPORT_S06_MTR_STATUS_ETA_20261205_01.md 用于定位；当前结论使用本次实际回执。未读：标签、checkpoint 载荷、MTR 新状态、全量预测载荷；最终清单与总退出当前缺失。没有据不存在的文件作完成结论。[C01][C02][C03][N01]

```claims
C01 | output | cl807_wayformer_noise_production/records/READ_S06_FINAL_MANIFEST_20261205_01_RAW.txt | regex CL807_S06_FINAL_MANIFEST_READBACK | exactly 1
C02 | sha | cl807_wayformer_noise_production/records/READ_S06_FINAL_MANIFEST_20261205_01_RAW.txt | fef6331da922d364dc627566de980a315ef6ef1925cb5c1519b1ade28fd6a92a
C03 | exec | cl807_wayformer_noise_production/records/read_s06_final_manifest_20261205_01_142.sh | d272ac6ffa6441d433800c88b644ababc80482dc0e2d8eadc7941cdd225db5e6
C04 | sha | cl807_wayformer_noise_production/records/research_core_status_20261205_SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
N01 | nocode | 按本轮只读授权报告观察结果，不追加任务或重提；本次未把旧失败、入口事件或索引完成冒充总流程成功退出。
```
