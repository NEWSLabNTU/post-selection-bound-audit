# 06 与 MTR 单次只读进度回执

Tier 1 - 错报会影响下一次检查安排；以保存的现场原始输出纠正，不据此启动或改动任务。[C01][C02]
Action: none

CL635 / reviewer-tools v5。当前 research-core 摘要为 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2。本轮依据用户“批准读取一次06和MTR训练的进度和预计完成时间”，执行一次组合现场读取。没有提交、恢复、修改任务或保持聊天轮询。[C03][C04][C05][N01]

## 06：预测完成，最终清单仍在生成

观测时间：台北时间 **2026-12-05 12:24:28**。实际对象为 s06_resume_memory_v5/attempt01，启动 PID 3702357 的启动 ticks 和命令匹配，父流程仍在。原 production_exec_01/exit.txt=1 是旧失败记录，本次没有用它判定新续跑状态。[C01]

- **20/20 份预测索引齐备**，每份索引身份、预期窗口集合、JSON/NPZ 配对集合及索引所指文件大小均通过此次读取核对。N1/N1b 每份 1915 个有效窗口，N2 每份 2915 个窗口；合计预测行动行数 **50,007,576/50,007,576**。[C01]
- 新续跑实际调用的 11 份 share_exit.txt 均为 **0**；复用的前 9 份由当前数据索引核对。最后一份 N2_a1_S 的最后窗口提交时间为 **12:17:07**，已完成 2915/2915 窗口。[C01]
- stdout 记录 **12:18:04.628** 进入 manifest，PID 2187194。读取时最终 PRODUCTION_PREDICTION_MANIFEST.json、manifest_exit.txt 和本 attempt 总 exit.txt 均尚未出现。当前份窗口进度已无未完成份额；当前阶段为最终清单生成/核验，不能宣布整条流程成功退出。[C01]
- **预计完成时间：模型预测已完成；最终收尾暂无可靠剩余时长。**现有输出没有 manifest 内部的处理比例，且本次没有对全量预测再做一轮独立哈希。不能把 20/20 份完成时间当作最终清单及总退出成功时间。[C01][N01]

后续若用户再次联系，应读取同一 attempt 的总退出码、manifest 退出码和最终清单；本轮不继续等候、不重新提交。[N01]

## MTR：完成 19/40 epoch，正在第 20 个

观测时间：台北时间 **2026-12-05 12:24:33**。对象为 GPU1 的 nuPlan seed 20261006 a0002，run_id=bb2dada56e5546769cbf5c08950e2de9，PID 632320，启动 ticks、命令、配置摘要与原绑定匹配；训练进程仍在，绑定计时文件 inode 匹配，最后计时年龄约 4.59 秒。[C02]

- 已发布完整 checkpoint **19 个 epoch / 目标 40**；最后为 epoch=019，NAS 副本事件也已记录。尚无 run_end_record.json 或 lineage 结束记录。[C02]
- 正在 **epoch 20，3537/11029 微批，32.07%**。此处是当前 epoch 的训练微批比例，不能计作已经完成第 20 个 epoch。[C02]
- 最近 600 微批：batch_s 中位 **0.859 秒**、均值 **0.883 秒**；额外供数间隔均值约 **0.130 秒/微批**。batch_s 不代表完整 epoch 墙钟耗时。[C02]
- 最近三个完整 epoch 首微批到下一 epoch 首微批的实际周期为 **2.581、2.541、3.611 小时**，均值 **2.911 小时/epoch**，含已有供数、保存和副本发布间隔。[C02]
- 以该均值和当前微批比例外推，约剩 **60.2 小时**，预计 **台北时间 2026-12-08 00:36 左右**达到 40 epoch 的运行尾段。未来负载、供数和最终保存耗时会改变日期；此为墙钟外推，不是完成证明，也不是对最终退出时刻的保证。[C02][N01]

## 证据、检查边界与复现

唯一目标机调用是 SSH #1992，142，12:24:16 至 12:24:33，远端 rc=0。保存的请求脚本摘要在执行前已读取。服务器端请求包含 nvidia-smi 和两个互相独立的元数据 reader；均未读取 checkpoint 张量或标签，也未改进程、文件或资源策略。[C03][C04][N01]

原始输出：records/READ_S06_MTR_STATUS_ETA_20261205_01_RAW.txt，SHA-256 4284e16ca891ded649a9150a876bb1b1b00d08312169ec135c51af34b7047988。[C03]

| 检查性质与失败条件 | 实际依据 | 结果 |
|---|---|---|
| 同一续跑、同一科学预测身份；不同摘要或启动身份须拒绝 | v5 continuation、当前 launch、原 release、固定基线及实际数据头 | 匹配 [C01][C04] |
| 已完成份额须有正确窗口集合与落地文件；缺索引/窗口或错误大小不成立 | 20 个 INDEX 与配对文件的现有元数据 | 20/20，但总退出及最终清单未出现 [C01] |
| 训练完成 epoch 须有发布记录；正在执行的 timing epoch 不能冒充完成 | 绑定 MTR RUN_LINEAGE、run events、timing inode 及运行记录 | 19 完成，第 20 个在跑 [C02] |
| ETA 须来自已有墙钟周期；计时失鲜、进程不匹配或终止时不给活动 ETA | 最近三个 epoch 的 first_end_s 差与当前微批位置 | 此次满足活动外推条件 [C02][C04] |

前提闭合：本轮用户的单次读取授权；当前 v5 运行身份、原预测 release 和 NAS 索引；MTR 当前 run/config/计时与 checkpoint 发布元数据。工具闭合：保存并预先读摘要的组合 reader、SSH #1992 原始输出及 meta。上下文闭合：前次 REPORT_S06_MEMORY_RESUME_V5_DELIVERY_20261204.md 用于定位，当前状态以本次实际输出为准。未读范围：标签、checkpoint 载荷、评分或科学结果；未重做全量预测哈希；未取得尚不存在的最终 manifest/总退出。没有孤立地据历史失败推断本次失败。[C01][C02][C03][C04][N01]

```claims
C01 | output | cl807_wayformer_noise_production/records/READ_S06_MTR_STATUS_ETA_20261205_01_RAW.txt | regex CL807_S06_SNAPSHOT | exactly 1
C02 | output | cl807_wayformer_noise_production/records/READ_S06_MTR_STATUS_ETA_20261205_01_RAW.txt | regex MTR_TRAINING_SNAPSHOT | exactly 1
C03 | sha | cl807_wayformer_noise_production/records/READ_S06_MTR_STATUS_ETA_20261205_01_RAW.txt | 4284e16ca891ded649a9150a876bb1b1b00d08312169ec135c51af34b7047988
C04 | exec | cl807_wayformer_noise_production/records/read_s06_mtr_status_eta_20261205_01_142.sh | 259f38e6e8f5be3dde6fba48bd917be625980dc461afbbf7bc88277235b7bf8f
C05 | sha | cl807_wayformer_noise_production/records/research_core_status_20261205_SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
N01 | nocode | 本轮仅依单次只读授权记录现场、结束聊天等待；ETA 是基于已有计时的近似外推，不增加任务或宣布正式全量成功。
```
