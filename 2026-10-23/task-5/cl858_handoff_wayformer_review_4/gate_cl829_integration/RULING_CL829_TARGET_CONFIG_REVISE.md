# CL829 集成独立复核：实际配置被绑定入口拒绝

Tier 2 - 错误放行会浪费一次目标启动并产生无法完成的验证；保留候选，在本机闭合实际入口与配置后重新审准入。
Action: none
适用 research-core 现行版本、cl635 核对纪律 v4、提交检查 v5。本轮裁定由本审查方负责，不转交跨模型审查。输入为集成交付、实际包和原训练入口；本机输出为复现与裁定，无远端支出。[C01][C02][N01]

## 独立演练复核

独立运行实际集成检查器，另存审查方目录，仅替换记录目的地；15 项均符合原期望，没有发出远端命令。正常替身接收当前程序字节，错误包／参数／挂载／退出／证据等分支停止。接受这些集成性质的本机证据。[C03][C04][C05][N01]

## Tier 2 准入结论

**当前候选不放行 118：实际配置不能通过它所绑定的训练入口。** 配置的 output_dir 为 /home/thsxw/mtr_formal_118/scope_recovery_v2/runs/native_a，而 write_domain 仍为 /home/thsxw/mtr_formal_118/smoke_v1。实际 entry_config.resolve 在 segment 模式拒绝：[C04][C06][C07]

```text
output_dir /home/thsxw/mtr_formal_118/scope_recovery_v2/runs/native_a is outside write_domain /home/thsxw/mtr_formal_118/smoke_v1
```

复现先核解析器源码摘要等于当前配置 entry_code_sha256 绑定，再按 train_entry 的处理移出顶层 mtr，调用实际 resolve。没有改动配置，也没有启动训练。完整诊断仅有上述目录冲突；这不是 Windows 外部环境导致的 GPU 失败。[C03][C04][C08][N01]

集成替身在 synthetic_evidence 中自行生成 PREINIT、退出回执和合成 trace，没有调用训练配置解析器。因此 15 项通过不能证明当前科学入口能够接收当前配置。审查方此前比较“配置与 v2 相同”只证明版本稳定，漏了新输出根与原写域的相容性；此遗漏由审查方承担。[C05][C09][N01]

## 本机恢复范围

继续本机修订：使实际配置的写入目的地、逻辑写域与隔离器准许的新任务根相容，不能为通过而扩大到旧任务或其他目录。方法由执行方选择。科学配置、样本、种子、精度、算子和运行预算保持原约束；重新生成涉及变更的包、摘要与发送绑定，保留旧版本。[C02][C06][N01]

验收补一个实际入口性质：被发送的最终配置能被其绑定版本解析并通过相关路径／流程检查；只改变写域使输出落到域外时必须拒绝。用实际入口函数，不再以自行编写的成功回执替代这项检查。同步核对其他写出路径，包括挂载故障报告和副本目的地。先绑定计划和检查器再运行；原并发审计器和 CPU 成果不重做。[C02][C07][C08][N01]

交付完整差异、生成记录、实际配置／清单／发送器摘要和本机正反证据，停在远端前。下一轮延续 Tier 2 审查，不把本文件当作启动授权。[C02][N01]

## 阅读关闭与开放项

已读：集成交付、计划、完整发送／边界脚本、完整演练检查器和原始输出；入口 launcher、MTR 运行钩子、顺序数据接口、环境核对模块，以及配置解析与 train_entry 消费链的相关实现。独立复跑与上述实际解析拒绝已落盘。[C01][C03][C04][N01]

Tier 2 审查已找到决定性的准入失败，未将未读部分冒称关闭：训练入口其余完整依赖、模型／库链及目标运行事实仍开放。此次停点是已复现的配置拒绝，不是要求负责人代替审查方阅读。修订前不消耗目标运行验证一个已知必败入口。[C04][N01]

第 0 步核相邻 PASS 与收到字节摘要，并报告有原件支持的矛盾。本轮许可为本机准备；不连接 118，不改原 .nv/ComputeCache，不改设备或清理共享 IPC。[C02][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
FORBID | 118 | /home/thsxw/.nv
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_GPU_V4_R2_TARGET_INTEGRATION.md | 5e7d10ca2973d6447972f5d4a1695be7072a0a440ac8edfa0a0194698efd2a10
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v4\RULING_CL829_GPU_V4_LOCAL_ACCEPT.md | 43f20572bf38f43422ba84ac2018f7a225c40c4abd1ff77b5e4a114c5c091350
C03 | exec | T5\cl858_handoff_wayformer_review_4\gate_cl829_integration\review.py | 566af1513f2230467bd6678b8d1bc435552e6afc034366b2724802fc2b45d426
C04 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_integration\review.stdout.txt | 98fbc97de315289d209652b6826ba6a1bf0be00ea21c420d9f62e066068a3386
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\check_gpu_v4_r2_integration_local.py | 94e63d795ce0da5216dfc1f07e8274f4137e312fc7fb3b706044f8df2ac84436
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\config.json | 481006d3e177117816fc879fb97c49ddf81220c40e0cbeaf533d1b640c4f667c
C07 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r2\entry_config.py | 536 | contains "is outside write_domain"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r2\train_entry.py | 837 | contains "entry_config.resolve(doc, args.mode)"
C09 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\research-core_read_snapshot.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
N01 | nocode | 审查范围、失效解释及本机修订性质，不授权远端执行
```
