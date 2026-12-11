# CL829 GPU v4 r2 目标配置修订交付

Tier 1 - 逻辑写域错误会在入口拒绝一次目标执行。保留旧包与原拒绝证据，重新绑定配置并复核实际入口 [C01][C02][C03][N01]。
Action: none

## 配置与实际入口

配置的唯一变更是 fields.write_domain.value，由 smoke_v1 改为 /home/thsxw/mtr_formal_118/scope_recovery_v2。该路径与隔离布局的可写任务根完全一致。输出仍在该根的 runs/native_a，挂载故障报告仍在该根的 control。NAS 副本保持在独立的可写副本根，原样本缓存路径留在只读 NAS 输入范围。配置完整对象比较确认其余字段逐项相等，包括科学值、样本、种子、精度、算子和预算 [C01][C04][C05][C06][N01]。

实际验收核对包内、嵌入请求和内层参数指向的同一配置摘要，并从原入口目录核到 16 个绑定模块摘要。调用 entry_launcher.build 和 train_entry.main，修订配置经过配置解析、segment 流程、MTR 选项、启动记录与预算后端构造，抵达 run_inner 前的本机截止点。旧配置和仅改变 write_domain 的反例均由原入口返回退出码 2。真实故障报告函数在本机映射目录写出报告并拒绝域外路径。副本路径与挂载绑定按实际布局核对；副本发布与独立设备读回留待目标验证 [C02][C03][C05][C06][N01]。

## 生成与发送

新包目录为 prepared_gpu_boundary_v4_r2_config，发送入口为 run_gpu_v4_r2_config_118.py。生成器复验原包并重建原封装后，仅重绑配置及其衍生摘要、封装、请求和发送标识。外层 argv、布局、探针、注册文件与已接受的审计器按字节相同。完整变更见 gpu_v4_r2_target_config_revision.diff。首次生成因嵌入 JSON 的字段顺序与单独存盘 JSON 不同而停止，原失败输出保留；修正后逐字节复现原发送请求，再生成新请求 [C04][C05][C06][C07][C08][C09][C10][N01]。

验收计划通过后运行。修订包通过 15 个既有集成替身用例，替身收到的程序摘要与清单一致，旧 v4 r2 包在发送前拒绝。新入口仍等待单独授权；其识别行使用 CL829_GPU_V4_R2_CONFIG_118_AUTHORIZATION，后接当前清单摘要和发送器摘要 [C01][C02][C03][C06][C07][C11][N01]。

## 证据范围

已闭合本轮要求的实际配置早期消费链、逻辑写域、故障报告路径、副本目的地和重绑发送证据。解释器文件存在、.pth、注册文件位置、挂载和启动进程事实使用本机夹具，其中注册文件字节仍按当前绑定核验。实际预算盘可用空间、运行时依赖和 CUDA 行为、真实挂载与设备副作用留在后续 Tier 2 审查。本轮无远端连接，沿用已接受的并发审计和 CPU 成果 [C01][C02][C03][C06][N01]。

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_integration\RULING_CL829_TARGET_CONFIG_REVISE.md | 106d506cca7684d9bbb6062033cf3d54fd74875484fe47a8c5b8d1ca93ab3f35
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\GPU_V4_R2_TARGET_CONFIG_ACCEPTANCE_CL829.md | 4dcfdaf472f7b2aae6c74ae9f64558e3786af4b30442ed3374381587e5f70fd9
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_config_local.txt | 44db0f893e61c27eaaaf509b0ab0c5a61d48c604f8e00549102fa583402acf8c
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\prepare_gpu_v4_r2_target_config.py | 7cd549549e56ab81995dc009e994aa66bbe0f3d0efbd0c5840218a7f5d41a0ef
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2_config\config.json | 7173b2746eb45e5de4ab055eb95db086819eb5a6dc67ec2f9c43fa14cd0d4767
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2_config\manifest.json | 97a18a5ec63ae1a281c747b3d92ba4b54af059d24658bfc38b1ea7d91ebc4bc3
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\run_gpu_v4_r2_config_118.py | e8db4658a311779ce9c53e52bda64f647ba9e4b54cf5918b0a73390b24d92f0b
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu_v4_r2_target_config_revision.diff | 2eb742a48f8f0bb578e2db0eaff4ac3d74c0cac205564e090eed767fc6052d9a
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_config_prepare.txt | e76cecd3cf01240ddb108dbc801b3dfe5e8fcb92181793342082d1234abdda67
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_config_prepare_first_failure.txt | 859e0c41aee84a92b475b397210bc6eecf588d6d893c5ae1625743d7e6d4156b
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_config_acceptance_gate.txt | 09bbae8ee262928adc9e42d83d026fce6fc2fa4178207b5ec60273944173b7cc
N01 | nocode | 本机配置和路径验收，授权及目标证据待定
```
