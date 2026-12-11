# CL807 06：MTR 越线记录模式正式提交记录

Tier 2 - 提交后占用 GPU 并产生正式预测；按已转达授权提交 06，同一运行存在时接回，禁止重复父进程。[C01]
Action: launch [cl807_wayformer_noise_production/records/start_s06_record_r4_142.sh]

CL635 / reviewer-tools v5。执行本轮协调聊天转达的负责人授权，已落地 AUTHORITY_CL807_S06_RECORD_ONLY_r2.md 并通过 v5。首次草稿因 Tier 风险行缺证据标签被本地提交检查拒绝，原件与拒绝回执保留；r2 只补标签，候选、阈值、比较口径和授权范围未改。[C01][C12][N01]

正式 release 是 PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json，批准件摘要绑定上述授权记录，目标为 /tmp3/thsxw_wf/cl807/production_s20261006_r1，种子 20261006、20 份。实际入口与 MTR 控制模块另具 r4 身份，未改变 NAS 读取适配器、缓存内容或数值工作者。[C02][C03][C05][C08]

差异核对通过 3 项：原计时比较得到越线时保留原始 ratio/guard_exceeded；准入不按该越线拒绝，原运行循环及末次观测不按该越线中止；身份改变的错误继续传播，原比较/身份/基线函数保持原 AST。未重复 #1964 入场探测，原拒绝及原始计时保留。[C05][C09]

最终目标入口、模块、MTR 绑定、批准件和正式 release 摘要已核对；既有非前向 plan 在该版本列出 2,915 窗、20 份及同一 NAS 源，未创建正式输出。放行依据是本轮新授权与既有科学证据，不把计划检查当作此前准入拒绝自行变成通过。[C07][C01][C08]

执行沿用原 nohup 父/子流程、环境和失败退出记录。提交脚本核字节、登记 MIG、MTR 运行身份、写后余量与重复运行；以独立 production_exec_01 目录作为本次提交标识。已有匹配且仍活跃的启动回执则接回，已有不同身份或失败现场不重起；新父进程再核所有源门和绑定，子进程依次生产并调用原独立清单工作者。[C04][C03][N01]

本轮的准入及运行中 MTR 10% 越线均按 record_only 记录；其它科学约束、源身份、原 MIG/证书互斥和磁盘约束保留。新控制身份、正式 release 和 NAS 绑定写入输出头，预测与运行回执落在 142 本地。NAS 不可用时不回退本地缓存。[C01][C02][C03][C08]

验收/后续：提交后核目标 launch.json、进程自报的入口/release 摘要、首个实际提交窗口及其配对/摘要；随后依据同一正式运行的退出记录、20 份实际索引和原独立预测清单验收 06。原 WALK/EVIDENCE、NAS 复制和数值门复用，不增加速度对照，不启动 07/08、不封存、不读取标签。[C04][C08][C10][C11][N01]

前提为授权、确切 release、差异源和目标验证；工具为保存的差异检查与提交脚本；背景为旧 WALK/EVIDENCE/NAS 回执。未读 MTR checkpoint 载荷与标签，实际 Wayformer checkpoint 由既有批准适配器加载。[C01][C08][N01]

SUPERSEDED-OK AUTHORITY_CL807_S06_RECORD_ONLY.md 保留本次初稿的拒绝审计；当前执行绑定 r2，不使用该初稿作为批准件。[C12][C01]

```access
READ | pc | T5\cl807_wayformer_noise_production
READ | pc | T5\cl471_wayformer_training
WRITE | pc | T5\cl807_wayformer_noise_production
WRITE | pc | T5\cl471_wayformer_training\remote\ssh142_log
READ | 142 | /tmp3/thsxw_wf/cl807
READ | 142 | /home/thsxw/cl464/venv310/bin/python
NOWRITE | 142 | /home/thsxw/cl464/venv310/bin/python
READ | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6
READ | 142 | /tmp3/thsxw_wf/formal_v3_2/daemon_state.json
READ | 142 | /tmp3/thsxw_wf/train/formal-s20261006-v1/checkpoints/epoch=150-bddd2883f92674868.ckpt
READ | 142 | /home/thsxw/labdrive_home/wayformer_cl807
READ | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002
READ | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/MTR_NUPLAN_S20261006_NAS_A0002.json
READ | 142 | /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry/train_entry.py
WRITE | 142 | /tmp3/thsxw_wf/cl807/s06_production_r4
WRITE | 142 | /tmp3/thsxw_wf/cl807/production_s20261006_r1
RUN | 142 | T5\cl807_wayformer_noise_production\records\start_s06_record_r4_142.sh
```

```claims
C01 | sha | cl807_wayformer_noise_production/AUTHORITY_CL807_S06_RECORD_ONLY_r2.md | c49c30aa304f999e9ec3654338dce94a30934890e1e61433eb86b261fdc23073
C02 | sha | cl807_wayformer_noise_production/PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json | cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23
C03 | exec | cl807_wayformer_noise_production/code/run_cl807_production_nas_r4.py | a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c
C04 | exec | cl807_wayformer_noise_production/records/start_s06_record_r4_142.sh | e96b230483809841592c9f604eec0d37f4eea557d1fb2a339a43335092b36768
C05 | output | cl807_wayformer_noise_production/records/CL807_S06_RECORD_ONLY_DELTA_RAW.txt | regex CL807_S06_RECORD_ONLY_DELTA_PASS checks=3 GPU_forward_calls=0 | exactly 1
C07 | output | cl807_wayformer_noise_production/records/CL807_S06_FINAL_ENTRY_RELEASE_RAW.txt | regex CL807_S06_FINAL_ENTRY_RELEASE_VERIFIED production_submitted=false | exactly 1
C08 | sha | cl807_wayformer_noise_production/final_delivery_20261203/NAS_INPUT_S06_DELIVERY_AND_WALK_DELTA.md | a9ca899efc9d6da6119239b3b09e566f5065295c29d4fd50b411e4412e7cba22
C09 | sha | cl807_wayformer_noise_production/final_delivery_20261203/TARGET_ADMISSION_MTR_R2_STOP_AND_WALK_DELTA.md | 2296867e9e15bd29e76379ae65f02e9b79d4538a8f6abf8ad1b7c99431eaac2c
C10 | sha | cl807_wayformer_noise_production/final_delivery_20261203/PRELAUNCH_WALK_AND_EVIDENCE_CL807.md | cfba4486593f8b07538068a4af0c13a58d724247e7147cc3c039b74b040d5215
C11 | sha | cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json | 1895ae799d500c75665d586f5293ec09aa5ae27a381d367c9f13f95977e210c1
C12 | sha | cl807_wayformer_noise_production/AUTHORITY_CL807_S06_RECORD_ONLY.md | cc2a5c7adf60579d13b0baddeb8472bab28bd8fd15bddc839a11c5da4cfc3ec5
N01 | nocode | 本文记录已经收到的负责人授权、差异适用性和提交后验收安排，不另作科学裁定；尚未执行的启动动作以实际回执为准。
```
