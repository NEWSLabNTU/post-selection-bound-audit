# CL213 CHANGES（相对 CL129）

rev11 的 13 个入口文件逐字节保持原样，SHA 与正式配置中的 entry_code_sha256 全部一致；不改模型、损失、优化器、scheduler、严格确定性、checkpoint 发布、受控停止、预算检查及恢复检查。

1. 数据与绑定：20 个 nuPlan 根替换为按序的 100 个 WOMD cache_v2 根；max_data_num 写各根实际样本数，starting_frame 均 0；样本 486484，步数 ceil(N/128)=3801。绑定 CL211 接受报告和身份清单，移除旧 nuPlan H5 清单及 243→241 路径重映射（h5_path_map=null）。不连接 243。
2. 移除 nuPlan 种子 1 主链快照及跨机器步记录比对。rev11 原样保留的 check_seed 要求后续种子的 first_seed_lineage_sha256 非空，因此后续种子仅绑定本次 WOMD 正式种子 20261006 已写出的 run_start 主链快照，记录完整路径与 SHA；不引用 nuPlan 快照，不比较结果，也不等待种子 1 训练结束。该字段只用于运行来源，不改变训练参数。
3. 运行身份、代码/输出/control 路径改为 /home/thsxw/womd_training/cl213 各运行目录；输出盘仍为 /home，保留 CL129 的 4 GiB 单次预算与 150 GB 输出盘余量。TMPDIR、MPLCONFIGDIR、XDG_CACHE_HOME、TORCH_HOME 均在运行目录内。
4. GPU 门按 CL213 改为可用至少 12288 MiB，允许同账号其他任务共卡；原 job 的 own_process 启动前拒绝只在本次运行结束后有其残留进程时保留。保留 MPS、归属未知、卡绑定不符等拒绝。绑定 logical device [0]，物理卡通过 CUDA_VISIBLE_DEVICES 选择；单卡、batch 128 不变。
5. 两卡均满足时 seed 20261006 与 20261007 各用一张卡；20261008 只在前一颗成功完成 100 epoch 后接上空出的同卡。异常种子不重启。调度器不写受控停止请求、不自动暂停或续训。GPU 同卡进程由启动快照及原 CL129 Sampler 留证。
6. data_order_seed=20261008 保持正式参考配置原值，保证 CL211 身份顺序一致；模型 seed 依次为 20261006/7/8，PYTHONHASHSEED 随模型 seed 按原 launcher 规则绑定。float32_matmul_precision=medium、32-true、learning_rate=0.00075 等不变。
7. 短段使用 rev11 已有 segment 模式：同一完整数据集构造，固定前 8192 个索引、batch 128、一个短 epoch，恰好 64 优化步；两独立进程。不改正式 max_epochs=100，短段只在 server_test 的 segment.max_epochs=1；F 专用申请字段按原生规则 pending，local budget 的 test_application=null。短段独立输出，不进入正式运行。比较每步 loss_dtype/loss_hex 和第 64 步 checkpoint 的全部 state_dict 张量原始字节。
8. 第 16 次推送门：34e9cc727c847c69d510b8d4e08fa3e78e180e4f，2026-11-15T17:10:30+08:00，重新克隆 11/11 哈希通过。隔离目录中已撤回的 16:59 优先裁定不作为启动、暂停依据。

实现采用新 prepare_runs.py、short_pipeline.py、formal_scheduler.py，复用原 CL129 job 的训练与终态验收。完整配置逐键差异在每个运行的 config_diff.json；运行身份/数据/种子派生的绑定字段一起列明，不隐藏这些元数据差异。
