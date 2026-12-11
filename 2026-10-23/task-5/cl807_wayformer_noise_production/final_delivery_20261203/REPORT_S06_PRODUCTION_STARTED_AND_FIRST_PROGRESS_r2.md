# CL807 06 正式启动与首个生产进度回执

Tier 2 - 正式预测已经提交，长跑仍需完成和验收；保留同一运行身份、原科学约束与原始回执，不重复提交。[C01][C02]
Action: none

CL635 / reviewer-tools v5。本轮依据协调聊天转达的负责人授权，将 MTR 10% 越线的动作改为记录，完成确切版本放行后提交 20261006 一次。本回执确认正式启动和实际首个生产进度，不宣布 06 全量完成。[C03][C01][C02]

## 1 实际提交与首个提交窗口

- **台北时间 2026-12-03 23:48:33.567 提交**，包装器 #1977 返回 0。启动 shell PID 1178319、start ticks 286679291；目标启动回执位于 /tmp3/thsxw_wf/cl807/s06_production_r4/production_exec_01/launch.json。该回执记录实际命令、入口/release/控制/NAS 摘要、登记 MIG 与 seed=06、20 份范围。[C01]
- #1978 在 **23:50:21.365** 核到 launcher 活跃，父入口自报 PID 1178322，GPU 子入口 PID 1187681；两者自报的实际入口和 release 摘要均与批准版本一致。GPU0 子进程显存读数 27,098 MiB；GPU1 原 MTR PID 632320 同时在列。[C02]
- 首份 **N1_a0_R 已提交 17 个窗口**，该份尚未收尾，当前 0/20 份完成。首个实际分片的提交时间为 23:49:43.725，含 **3,410 行、5,246,380 字节**；读取了其实际 JSON/NPZ 配对，分片摘要及头摘要均相符。确切窗口 ID、分片路径与摘要保存在原始进度回执，不拿演练文件充当生产。[C02]
- 正式输出根目录为 /tmp3/thsxw_wf/cl807/production_s20261006_r1。实际父层 PRODUCTION_RELEASE 字节与批准版相同，首份头绑定同一 NAS 路径、本次入口、release 和 MTR 控制绑定。[C02]

## 2 确切运行版本

| 材料 | 本机位置（均在 cl807_wayformer_noise_production 下） | SHA-256 |
|---|---|---|
| 正式入口 | code/run_cl807_production_nas_r4.py | a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c [C04] |
| 正式 release | PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json | cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23 [C05] |
| MTR 运行控制 | code/cl807_mtr_record_r4.py | 4ad6e0452aacd8f3a5121f2e8c836d312cf8c8f6269d02c12160e9a71d498ce1 [C06] |
| 授权执行记录 | AUTHORITY_CL807_S06_RECORD_ONLY_r2.md | c49c30aa304f999e9ec3654338dce94a30934890e1e61433eb86b261fdc23073 [C03] |
| 本次提交门 | LAUNCH_GATE_CL807_S06_RECORD_ONLY.md | af0512c56f9ce6aa333c1de7272bed65a7fdcc9653904c42b57512a6b58e8b34 [C07] |

目标入口、模块、MTR 绑定、授权记录和 release 在 #1976 逐项校验相同，正式提交前 #1977 又核对一次。目标副本位于 /tmp3/thsxw_wf/cl807/s06_production_r4。旧 r3、旧控制和原 #1964 拒绝没有原地修改。[C08][C01][C09]

## 3 裁定落实及已有证据复用

新控制不改原计时流、60 步基线采集、中位数、字节偏移、两秒轮询和 1.10 比较。准入把 ratio/guard_exceeded 写入回执而不据此抛错；运行 observed 仍调用原观测保留真实越线标记，但向原监测/终止路径返回“不因越线中止”。身份变化、计时失鲜、磁盘、MIG/证书互斥及科学错误仍按原路径传播。[C06][C10][C11]

首次实际 MTR 准入记录为 60 行固定基线、中位 batch_s=0.7914093302097172；后续 40 行中位为 0.796704700216651，ratio=1.006691063403979、guard_exceeded=false、excess_action=record_only。这次真实比较未越线；不能把本机 ratio=1.2 的差异夹具冒称真实运行已经越线。[C02][C10]

差异核对实跑 3 项，覆盖准入、原监测循环、末次观察以及身份错误传播；原身份/采集/计时比较函数与生产 share_worker 的 AST 保持不变。两份差异文件随本回执绑定。NAS 适配器和输入绑定沿用已审回执，从首窗起读取同一 NAS 历史缓存，预测留在本地；没有速度对照、MTR 配置改动或训练干预。[C10][C11][C12][C13]

原 WALK/EVIDENCE、真实门和 NAS 复制/实际读取证据复用。原第七闸待分析子项和跨种子检查的次序例外仍沿原 WALK 披露，本轮没有批准或进行封存、标签读取或 07/08 提交。[C07][C13][N01]

## 4 后续和未完成范围

同一父流程正按正式 release 串行推进 20 份，末尾调用原独立预测清单工作者；非零错误传播停止后续份额，原退出记录落在 production_exec_01/exit.txt。目前退出文件和完整生产清单尚未生成，06 尚未完成。后续完成验收以该退出记录、实际 20 份索引与完整预测清单为依据，不重复启动。[C04][C02][N01]

原始启动和首进度证据已交回，计算继续在上述同一正式运行中。该回执不提供 NAS 全量吞吐或完成时间承诺，不把五窗演练外推当实测进度。[C01][C02][N01]

## 5 审计与角色闭合

会话审计覆盖首次收到本轮负责人授权转达至 #1978 返回：父层 37 次调用、5 次目标包装器调用、0 个子代理，无进程信号或删除移动 shell 关键词命中。目标写入限新 r4 控制目录及正式 06 输出，唯一正式提交为 #1977；SFTP 批次和精确 SSH 请求/元数据在审计中可追溯。[C14]

本地材料检查曾拒绝初稿缺标签（授权记录的 Tier 行、提交门标题）及提交门访问声明未明确列出只读 Python 解释器。修正是证据标签与访问/字面路径说明，保留拒绝回执；实际生产入口、release 和本轮科学约束未因此变更，正式提交发生在最终 PASS 之后。[C03][C07][C14]

首份启动报告草稿的两条摘要抄录长度有误，被本地 v5 拒绝；r2 按原始工具返回值更正，原始服务器回执和实际运行未改。[C01][C02][C14]

前提：本轮授权、已审 NAS 交付、确切正式版本、#1974 现场条件、#1976 目标验证、#1977 启动及 #1978 实际分片；工具：生成、3 项差异核对、已有流程的提交脚本、进度 reader 和会话扫描；背景：原 WALK/EVIDENCE 和旧拒绝。未读 MTR checkpoint 载荷与标签，未触碰其它成员作业；Wayformer 批准 checkpoint 已由原适配器用于此次实际前向。[C01][C02][C03][C07][C09][C13][C14]

```claims
C01 | sha | cl807_wayformer_noise_production/records/CL807_S06_PRODUCTION_LAUNCH_RAW.txt | 7954c3e4166a83705be54eab08a2ecfb7801d60173f5964fa184a02dddefacbf
C02 | sha | cl807_wayformer_noise_production/records/CL807_S06_FIRST_PRODUCTION_PROGRESS_RAW.txt | 208db64b334145c091f0ae69f91a97d93f100c3568849b780b9cebfd333854c5
C03 | sha | cl807_wayformer_noise_production/AUTHORITY_CL807_S06_RECORD_ONLY_r2.md | c49c30aa304f999e9ec3654338dce94a30934890e1e61433eb86b261fdc23073
C04 | exec | cl807_wayformer_noise_production/code/run_cl807_production_nas_r4.py | a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c
C05 | sha | cl807_wayformer_noise_production/PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json | cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23
C06 | exec | cl807_wayformer_noise_production/code/cl807_mtr_record_r4.py | 4ad6e0452aacd8f3a5121f2e8c836d312cf8c8f6269d02c12160e9a71d498ce1
C07 | sha | cl807_wayformer_noise_production/LAUNCH_GATE_CL807_S06_RECORD_ONLY.md | af0512c56f9ce6aa333c1de7272bed65a7fdcc9653904c42b57512a6b58e8b34
C08 | sha | cl807_wayformer_noise_production/records/CL807_S06_FINAL_ENTRY_RELEASE_RAW.txt | a6b8fd710e50abaf997d5320f950a4b077c7dbbd56e7e8ffaeb57e7e5cef3c33
C09 | sha | cl807_wayformer_noise_production/final_delivery_20261203/TARGET_ADMISSION_MTR_R2_STOP_AND_WALK_DELTA.md | 2296867e9e15bd29e76379ae65f02e9b79d4538a8f6abf8ad1b7c99431eaac2c
C10 | output | cl807_wayformer_noise_production/records/CL807_S06_RECORD_ONLY_DELTA_RAW.txt | regex CL807_S06_RECORD_ONLY_DELTA_PASS checks=3 GPU_forward_calls=0 | exactly 1
C11 | sha | cl807_wayformer_noise_production/records/MTR_CONTROL_R1_TO_RECORD_R4.diff | a1d3cd891cfe91cd01c00b7de8ce6cfae1ec50e53deb0ee9ddc742859373e079
C12 | sha | cl807_wayformer_noise_production/records/NAS_ENTRY_R3_TO_RECORD_R4.diff | d74760c201b7088fede52e1a4d42e78c787f1525e1ee4c4fd60818d4458fb7fb
C13 | sha | cl807_wayformer_noise_production/final_delivery_20261203/NAS_INPUT_S06_DELIVERY_AND_WALK_DELTA.md | a9ca899efc9d6da6119239b3b09e566f5065295c29d4fd50b411e4412e7cba22
C14 | sha | cl807_wayformer_noise_production/records/S06_LAUNCH_SESSION_AUDIT.json | 3c26ef008414075227a39d0b9ad1fb6ebe69b52169bfc0cee2227520e4e38888
N01 | nocode | 本段描述本轮授权范围、原已批准工作流的后续步骤和当前尚未完成的工作，不是新的科学裁定、封存或标签授权。
```
