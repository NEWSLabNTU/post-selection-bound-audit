# CL807 06 正式启动：负责人授权转达及确切执行版本记录

Tier 2 - 正式预测可能占用约两天 GPU 并写入百 GB；仅提交 06 的独立正式父进程，原缓存、科学包和旧拒绝均保留。[C01][C09]
Action: approve [cl807_wayformer_noise_production/code/run_cl807_production_nas_r4.py]

CL635 / reviewer-tools v5。依据协调聊天 01a23498-a52b-7580-b0c2-19292390764d 本轮转达的负责人授权，原文落在 INCOMING_S06_PRODUCTION_AUTHORIZATION.txt。此文件是该授权及落实版本的执行记录，不是执行方另作科学裁定。[C01][N01]

## 授权和本次差异

本轮限 142 GPU0 已登记 MIG 上 Wayformer 20261006 的 20 份噪声对照。MTR 批耗时相对基线超过 10%，在准入、运行及末次观测均记录原比值与越线标记，单独的越线不得拒绝或中止 06。旧 #1964 拒绝、原始计时、原中位数/偏移/1.10 比较及两秒监测保留。GPU1 MTR 仍由原会话负责；其输入和归档不变。[C01][C04][C07][N01]

以已审 NAS r3 为起点，正式入口改为 code/run_cl807_production_nas_r4.py，加载 code/cl807_mtr_record_r4.py 及 MTR_WATCH_BINDING_S06_RECORD_r4.json。适配器、NAS 输入绑定、原 source WAVE、数值包、份额和输出目的地沿用原交付。新入口对 seed=06、record_only 身份及正式 release 作核对。[C02][C03][C04][C05]

差异限：去掉模型加载前因 MTR 越线而抛错；监测保留原 observed 的原始记录，向原运行/终止控制返回“不由越线中止”；其它异常仍传播。原身份核对、基线采集、计时 reader 和比较函数 AST 相同，生产 share_worker AST 相同。原未放行文件没有原地修改。[C04][C06][C07]

## 复用证据和验收计划

原 WALK、EVIDENCE、NAS 全量复制及实际读取证据复用。阶段次序例外仍照原 WALK 披露：第七闸依赖分析部分及跨种子检查留在原规定的后续时点，不将此次 06 前向写成冻结、封存或标签访问。[C02][C08][C09]

| 性质/保护约束 | 差异核对和通过例 | 单字段反例/保留的拒绝 |
|---|---|---|
| 越线仅记录，不改变原比较 | 已保存的 check_s06_record_only_delta.py，用原 reader 算出 ratio=1.2 且 exceeded=True，准入不按越线拒绝；原监测循环和末次观察保留越线样本并正常返回 [C06][C07] | 相同调用只把身份核对改成抛错，错误继续传播 [C07] |
| 原科学计算和 NAS 来源 | 原 worker AST 相同，NAS 模块和输入绑定摘要不变，首窗起同源 [C03][C06] | 旧的不同来源/不同头拒绝证据复用；不新增模型测试 [C02] |
| 现场允许同一运行提交或接回 | #1974：登记 MIG 空闲，未见生产进程/目的地，无证书占用；第三颗 finished 且 150；现 MTR PID/计时身份与绑定相同 [C10] | 启动前再核目标摘要及 release；不同现存运行拒绝，匹配运行接回，不能另起重复父层 [N01] |

差异脚本在首次运行前记录摘要；3 项本机检查通过，未调用模型。正式提交前再核部署字节与批准版 release 摘要，并以目标启动回执和首个已提交生产窗口确认。[C06][C07][N01]

## 输入、写入与成本

输入：既有 source WAVE/代码、06 末轮 checkpoint 与正式账本、已绑定 NAS 历史缓存、MTR 既有计时流。预测、分片索引和运行回执写 /tmp3/thsxw_wf/cl807/production_s20261006_r1；控制、授权、启动回执写 /tmp3/thsxw_wf/cl807/s06_production_r4。运行结束由原独立清单工作者生成完整生产清单。本轮不提交 07/08，不干预 MTR，不修改 NAS 或原源包。[C02][C03][C04][N01]

旧演练外推单颗约 46.35 GPU 小时、141.62 GB，非 NAS 实测速率承诺。#1974 任务卷可用 2,876,548,612,096 字节，按旧输出估计写后仍超过原 1 TB 余量。未来吞吐以真实进度为准，不追加本地/NAS 对照。[C09][C10][N01]

前提闭合：授权原文、NAS 交付、WALK/EVIDENCE、差异源码/脚本及现场读数；工具闭合为本次生成与三项差异核对；背景复用原门和演练。未读 MTR checkpoint 载荷及标签；Wayformer checkpoint 将由已绑定生产适配器按批准路径加载。[C01][C02][C07][N01]

```access
READ | pc | T5\cl807_wayformer_noise_production
READ | pc | T5\cl471_wayformer_training
READ | pc | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py
WRITE | pc | T5\cl807_wayformer_noise_production
WRITE | pc | T5\cl471_wayformer_training\remote\ssh142_log
READ | 142 | /tmp3/thsxw_wf/cl807
READ | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6
READ | 142 | /tmp3/thsxw_wf/formal_v3_2/daemon_state.json
READ | 142 | /tmp3/thsxw_wf/train/formal-s20261006-v1/checkpoints/epoch=150-bddd2883f92674868.ckpt
READ | 142 | /home/thsxw/labdrive_home/wayformer_cl807
READ | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002
READ | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/MTR_NUPLAN_S20261006_NAS_A0002.json
READ | 142 | /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry/train_entry.py
WRITE | 142 | /tmp3/thsxw_wf/cl807/s06_production_r4
WRITE | 142 | /tmp3/thsxw_wf/cl807/production_s20261006_r1
RUN | 142 | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py
NOWRITE | 142 | /tmp3/thsxw_wf/cl807/r4_scopefix_a03
```

```claims
C01 | sha | cl807_wayformer_noise_production/records/INCOMING_S06_PRODUCTION_AUTHORIZATION.txt | f897c318cca24216fb9f357d9a8716425ce3fdfbfb3062ab24a9433e2a2117d0
C02 | sha | cl807_wayformer_noise_production/final_delivery_20261203/NAS_INPUT_S06_DELIVERY_AND_WALK_DELTA.md | a9ca899efc9d6da6119239b3b09e566f5065295c29d4fd50b411e4412e7cba22
C03 | exec | cl807_wayformer_noise_production/code/run_cl807_production_nas_r4.py | a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c
C04 | exec | cl807_wayformer_noise_production/code/cl807_mtr_record_r4.py | 4ad6e0452aacd8f3a5121f2e8c836d312cf8c8f6269d02c12160e9a71d498ce1
C05 | sha | cl807_wayformer_noise_production/MTR_WATCH_BINDING_S06_RECORD_r4.json | 830217cda859eca08658a62ab200aaa15c2701d384f15600ccb39e86e62b3c78
C06 | exec | cl807_wayformer_noise_production/records/check_s06_record_only_delta.py | 2c4ee65334f7335c39fabe8d2be8f4c5955b910f60271e9933f5e3a97e2efec2
C07 | output | cl807_wayformer_noise_production/records/CL807_S06_RECORD_ONLY_DELTA_RAW.txt | regex CL807_S06_RECORD_ONLY_DELTA_PASS checks=3 GPU_forward_calls=0 | exactly 1
C08 | sha | cl807_wayformer_noise_production/final_delivery_20261203/PRELAUNCH_WALK_AND_EVIDENCE_CL807.md | cfba4486593f8b07538068a4af0c13a58d724247e7147cc3c039b74b040d5215
C09 | sha | cl807_wayformer_noise_production/final_delivery_20261203/COST_ESTIMATE.json | 039978282fb01d5bc7ddeb96d2b00ddb0b8b12989a116259c844bed91d4c3879
C10 | sha | cl807_wayformer_noise_production/records/CL807_S06_RECORD_ONLY_PREFLIGHT_RAW.txt | 979fa241b1fdc402b0c1e1dc31b29a604eb9849d330a09a0ff776b255c16b12b
N01 | nocode | 本文记录已由协调聊天转达的负责人授权、执行边界和接下来的确切版本放行步骤，不另加科学裁定或标签授权。
```
