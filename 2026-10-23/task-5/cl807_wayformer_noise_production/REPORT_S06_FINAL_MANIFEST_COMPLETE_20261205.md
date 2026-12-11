# 06 最终预测清单与正常退出回执

Tier 1 - 错认完成会影响下游接收；以保存的退出、20 份索引和最终清单读回纠正。[C01]
Action: none

CL635 / reviewer-tools v5；当前 research-core 摘要 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2。[C07]

## 完成结论

**06 同一次 v5 续跑及最终预测清单流程已正常完成。**台北时间 **2026-12-05 13:31:55.171** 的完整只读核对通过，complete=true。[C01]

| 验收项 | 实际结果 |
|---|---|
| 当前 attempt | /tmp3/thsxw_wf/cl807/s06_resume_memory_v5/attempt01；启动回执、continuation 和原科学预测 release 匹配 [C01] |
| 总退出码 | exit.txt=0，写出时间 13:31:15.709 [C01] |
| 清单步骤 | manifest_exit.txt=0；EXECUTION_COMPLETED.json 记录 13:31:15.011 完成 [C01] |
| 20 份索引 | 20/20；科学身份、release 绑定、窗口集合及实际文件集合均匹配，无缺失份 [C01] |
| 窗口数 | N1/N1b 每份 1915，N2 每份 2915；共 42,300 个预测分片及同数 JSON 配对 [C01] |
| 最终清单 | 84,640 个条目：42,300 个预测分片、42,300 个窗口 JSON、20 个 HEADER、20 个 INDEX [C01] |
| 清单与生产完成事件 | 实际清单摘要和条目数均与 CL807_PRODUCTION_MANIFEST 相同；所有条目的身份、成员集合及文件大小匹配 [C01] |
| 本次续跑份额 | 控制器实际接回的 11 份退出码均为 0；已有前 9 份通过当前索引和清单核对复用 [C01] |
| 进程 | 当前父流程 PID 3702357 已退出；聊天前台读取程序也已自然退出 0 [C01][C03] |

## 最终清单位置与核对范围

142:/tmp3/thsxw_wf/cl807/production_s20261006_r1/records/PRODUCTION_PREDICTION_MANIFEST.json。实际 SHA-256 在绑定原始回执的 prediction_manifest.sha256 字段中，与生产完成事件一致。[C01]

清单文件大小 135,192,442 字节，mtime 为 **13:31:13.253**；所列数据文件总量 141,663,396,018 字节。其精确成员集合与 20 份现有索引和目录一致。读回时核对了 42,340 项来自 INDEX 的预测摘要或实际 HEADER/INDEX 摘要，且所有条目的实际文件大小与清单一致。[C01]

本次复用生产清单步骤已经完成的全量载荷读回与摘要结果，没有再独立读取全部预测载荷做第二轮哈希。原生产入口的 manifest 分支调用 prediction_manifest；后者先经 Share.finish 读回校验已有预测，再为实际文件生成摘要清单。此完成证据限于 06 的预测与清单流程，不作评分或科学结论裁定。[C01][C08][C09][N01]

原 production_exec_01/exit.txt=1 仍作为历史失败；本次退出判断使用上述 v5 attempt 的 exit.txt=0。没有重新提交、恢复或重跑份额，没有改动现有运行。[C01][C03][C04][C05][C06][N01]

## 读取记录与角色闭合

按用户“跟进直到生成最终预测清单”的授权，在本聊天前台每 30 秒经既有包装器执行一次短暂只读请求，没有在服务器新增常驻 watcher。最后一次等待状态在 **13:31:33.133** 观察到清单存在、总退出 0，读取程序随即结束；之后用 SSH **#2108** 完成一次最终读回，远端 rc=0。[C01][C03][C04][C05][C06][N01]

前提闭合：本轮授权、同一次 v5 launch/continuation、原 release、NAS INDEX、20 份索引、实际文件元数据、最终清单和退出/完成记录。工具闭合：已预先读取摘要的前台读取程序、短请求和最终 reader；原始现场请求及输出由既有 SSH 包装器保存。上下文：前次 REPORT_S06_FINAL_MANIFEST_CHECK_20261205_01.md 已记录尚未完成，本次回执是后续完成证据。未读：标签、checkpoint 载荷、MTR 新状态和评分结果；预测载荷没有在本次读回中重复全量哈希。[C01][C02][C03][C04][C05][C06][N01]

```claims
C01 | output | cl807_wayformer_noise_production/records/READ_S06_FINAL_MANIFEST_20261205_02_RAW.txt | regex CL807_S06_FINAL_MANIFEST_READBACK | exactly 1
C02 | sha | cl807_wayformer_noise_production/records/READ_S06_FINAL_MANIFEST_20261205_02_RAW.txt | 0a605f64a2d84fa60c7655c0b4455d94de1670dc76ad0b23d5c36ebf5bd0f312
C03 | sha | cl807_wayformer_noise_production/records/WAIT_S06_MANIFEST_CHAT_20261205_01_RAW.txt | ee7b34ba0d531b5b7fe525ec4f1c0e78650d3e6b7b432a42f71520cd1d2a0ffb
C04 | exec | cl807_wayformer_noise_production/records/read_s06_final_manifest_20261205_01_142.sh | d272ac6ffa6441d433800c88b644ababc80482dc0e2d8eadc7941cdd225db5e6
C05 | exec | cl807_wayformer_noise_production/records/wait_s06_manifest_chat_20261205_01.py | b01216ecd9ba8d7d00fcbb90bcaf3e65473195ea71c8e4e2f03c8e76a7e772c2
C06 | exec | cl807_wayformer_noise_production/records/read_s06_manifest_wait_status_142.sh | d66e4d0de07e0704dd9d2123f237adc61405c3efc1a78b7ddb0309422935d597
C07 | sha | cl807_wayformer_noise_production/records/research_core_status_20261205_SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C08 | exec | cl807_wayformer_noise_production/code/run_cl807_production_nas_r4.py | a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c
C09 | sha | cl807_wayformer_noise_production/code/cl807_artifacts.py | c73aaa4f75ba9afbee505a574c73f73cf2da162a734e8d1dfddf7e3719f9000e
N01 | nocode | 本轮仅依授权等待和只读核对同一次运行；现结束聊天侧等待，不增加任务或扩展科学验收范围。
```
