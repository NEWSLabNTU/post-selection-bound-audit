VERDICT: PASS

# 训练器 v6 / native 模型 v4 第三次跨家族代码复审

复审者为 Codex（OpenAI / GPT 家族），实现者为 Claude Opus 5.5（Anthropic）。本次为已知跨家族复审，沿用前两轮会话，非 fresh。按 ARIS Phase 2.5 审查当前训练器、记录器、native 模型及测试存证。请求、清单及清单内 42 个文件均与指定 SHA-256 一致。native 模型与第二次复审的字节相同。

## BLOCKING

本轮范围内无阻断。第二次复审的 B2 和 B5 已关闭。

## NON-BLOCKING

1. **RTX 5090 短测只能给出显存实测点。** `server_gpu_selftest_v1.py:48–77` 在同一进程依次运行 B/L/Q，重置峰值计数，并使用会持有快照的内存记录器。Q 的已分配峰值为 6,439 MiB，已保留峰值为 7,186 MiB，后者比旧的 7,168 MiB 高 18 MiB。固定 padding 约束基础张量形状，但 `formal_s6_train_v6.py:287–312` 中布尔索引的中间张量随有效 token 数变化。`REVIEW2_FIXES_V1.md` 中“显存峰值与数据内容无关”的表述应收窄。此次数据适用于规划短测，原限额和整批资源可行性仍须由另审的部署链确认。
2. **历史自测驱动的工作目录边界有一处可复现的遗漏。** `run_server_selftest_v1.py:112–120` 的回报读取在前置 `cd`、校验和运行的 `&&` 链之后。若第一处 `cd` 失败，两个相对路径读取会从登录目录执行。用同一 shell 段和本地合成目录复现了这一点。当前存档的内部退出码为 0，因而没有走这条失败路径。另有 `test_raw_stab_diag_wsl_v1.py:697–698` 使用系统临时目录，驱动没有指定 TMPDIR，存证只能确认持久报告位于专用目录。上述问题不改变已完成试验的结论或本轮训练器判定。若另行复用该驱动，应先将回报读取限定在任务目录，把临时目录也指定到任务目录。

## 专项判断

0. **B2、B5 与服务器证据。** `formal_s6_train_v6.py:182–199,602–607` 按每个张量的实际设备归组，组内堆叠，再合并各组布尔结果。坏值报告仍遍历完整的可训练参数和 AdamW 浮点状态。其余 stack/cat 分别处理单模型设备上的梯度、moment 或注意力数据，未见同类跨设备路径。CPU 的 meta/CPU 替身用例证明旧版本拒绝、当前版本各组各归约一次。RTX 5090 真实 CUDA 用例记录了 `step=cpu`、`moment=cuda`，覆盖健康更新、CUDA moment 为 NaN、CPU step 为 inf 和 20 步 ego_only 训练。服务器还完成了 full q、raw 的 B/L/Q 各 20 步。`formal_s6_diag_record_v1.py:167–200` 统一验证 horizon、完整有序有限的曲线及 step-0，非法输入同时关闭两门和总判定。原来两个失败场景均被本地回归覆盖。RTX 4050 通过有 tracker 第 2131–2132 行和修复记录的转述，送审材料没有单独的原始输出，本轮以 RTX 5090 归档作为可独立核对的 CUDA 证据。
   
   历史方法记录与实际输出相符。两次 SSH 分别做专用目录内独占创建和上传，以及逐文件校验后用专用环境执行合成测试。固定目标、严格主机密钥检查、禁转发、远端超时、低优先级和线程限制均见 `METHOD_RECORD.json` 和 `run_server_selftest_v1.py:91–126`。本轮离线重建 16 项清单的 tar，SHA-256 与历史上传一致，四份 stdout/stderr 的哈希也与方法记录一致。`2_run_stdout.txt` 的内部退出码、JSON、用例列表及 unittest 尾部都支持 RTX 5090 上 13 项通过、0 跳过。用例使用构造的输入和目标，命令未打开 D0/V0/A/B 数据，也未向 CL107 发送信号。该结果可作为修复和短程可运行性的证据。
1. **训练定义与随机流。** 相对第二次复审，实际训练代码只改了更新后有限性归约和熵统计。默认路径仍沿用 v5 的初始化、seed、FP32、batch 32、SmoothL1、AdamW、OneCycle、norm-5 与 FP64 范数回退。诊断 B 和 Q 的峰值 LR 为 3e-4，L 为 1e-4，只有 Q 选择 qk_rms（同文件 :63–67,92–102）。关闭 recorder 时，首次 V0 仍在 U/20。step-0 只在诊断分支走 fork，且不进入验证曲线或 checkpoint 选择（`formal_s6_train_v6.py:440–448,488–509,625–642`）。复制 RNG/sampler 不抽样。诊断注意力前向处于 eval/no_grad，并用 fork 恢复 Torch 随机流，`finally` 移除 hook 并恢复原 MHA fastpath 和模型模式（同文件 :365–383,400–402,570–572）。本轮用真实 native 模型验证了正常返回、注入异常及开关初始为开或关的四种组合。有限性检查有意在坏状态时停止，并增加同步开销。归档证明 CPU 被测轨迹逐位一致，GPU 归档证明短训练可完成，未覆盖有无观测的 GPU 逐位对比。
2. **QK-RMS。** `formal_native_model_v4.py:44–53,56–102,108–119` 与上一轮相同。对照捕获的 `model_utils.py:137–146,424–439` 和同款 PyTorch 的 `torch/nn/modules/transformer.py:881,907–941`、`torch/nn/functional.py:6369–6410`，逐头非 affine RMS 使用 eps 1e-6，QK 点积乘 1/√d_head 后加 [B×heads,L,L] mask。softmax 后施加同概率注意力权重 dropout，再做 out projection 和 dropout1，FFN 仍为 pre-norm 残差。六个主层直接执行覆写的 forward，融合 eval 路径无法绕过。类替换保留参数、buffer 和 `state_dict` 键，按同一变体重建后加载。Q 的 GPU 显式 dropout 与标准融合实现可能采用不同随机流，交付已有披露。捕获的 `model_state.py:8–41` 也证实 state encoder 的 0.5 用于随机遮后五个状态 key 和注意力权重 dropout，eval 关闭这两处随机操作。
3. **首个故障与重放。** `formal_s6_train_v6.py:121–144,400–437,513–556,563–611` 保留故障步已有的 D0 下标、稳定 ID、loss、LR 和 β1。坏值按参数或 AdamW 状态名称及 NaN/+Inf/−Inf 计数。抽样前 RNG/sampler 同时捕获，快照区分更新前、优化器更新中、optimizer 后 scheduler 前以及更新后。恢复入口只接受滚动边界或更新前故障，并检查变体，默认也校验后端设置。故障行、快照及 flush 独立尝试。归档验证了 CPU 的逐位滚动重放和真实文件记录器的故障组合。GPU 短测验证了恢复入口与后续抽样能执行，未对照重放后的 CUDA 全轨迹。
4. **诊断口径与真实目标。** `formal_s6_train_v6.py:202–314,587–624` 按 Q/K/V 拆分投影，裁剪前采梯度，相对更新用更新前权重范数作分母，√v̂ 用参数的 AdamW 步数做二阶矩偏差修正。ε 主导比例、max 和 n 用全量，分位数的确定性子采样不消耗 RNG。注意力按真实有效 query/key 排除保底行，在有效 key 上归一化后计算正熵（nats，p1、p5、p50、max），另报实际 additive mask 下流向无效 key 的概率质量。等权二键的回归得到 ln 2。统计来自更新后同批另一次 eval 前向。训练仍按 D0 记录身份取样，V0 ADE 与真实目标比较，最低 ADE 同分保留最早步。未发现新数据角色泄漏、目标替代或最佳 checkpoint 规则漂移（`aris-handoff/tools/formal_data_load_v5.py:116–144,160–188`、`aris-handoff/tools/formal_s6_train_v2.py:37–47`、trainer v6 :625–637）。
5. **记录器和门槛。** `formal_s6_diag_record_v1.py:62–143` 预留截断标记空间，快照替换将旧文件和 pending 同时计入峰值。配额不足跳过并留标记，真实 I/O 故障仍报错。§3.4 的逐运行门槛在有效输入上保留零清零、零回退、完成 horizon 与有限性，以及末五点中位数严格优于 step-0。`diagnostic_gates` 的警报比较两个相邻定期点，两者均须严格晚于 3,840，且均严格大于配对首点之前的历史最佳的 3 倍。恰在 3,840 或恰为三倍均不触发（同文件 :187–200）。H=19,200、跨种子及双臂汇总和后续校准用途属于批次部署与验收，本次检查的是逐运行实现。
6. **测试声明。** `TEST_RESULT_V3.txt` 有 19 项、18 项通过、CUDA 用例跳过 1 项，耗时 2,141.328 s。meta 分组、8 个新增门槛用例和正熵键在该存档与服务器报告均有记录，真实 CUDA 用例及 full q 三变体结果见服务器报告。`REVIEW2_FIXES_V1.md` 的本地镜像预演 11 项和 RTX 4050 记录属于作者叙述，在这两份测试输出中没有独立的对应运行。当前覆盖足以验收两个修复。全长运行、output_only 的 CUDA 路径、生产记录器下的显存峰值以及 GPU 观测开关的逐位对比均超出这份短测的覆盖。

## 本轮实际复跑

用本机 WSL 的指定 conda Python 3.9.25 与 torch 2.7.1+cu128，以 `-I -B` 并屏蔽 GPU 运行合成 CPU 测试。定向复跑 7 项全部通过（3.564 s），包括跨设备分组替身、有限性故障、正熵、门槛、记录器峰值和 I/O、有效行和 Q 的显式路径。另做四组 fastpath/RNG 恢复补测、离线 tar 和日志核验，以及本地合成的工作目录失败探针。未重跑整套长测试或 GPU 自测。证据为 `CODEX_REVIEW_ATTEMPT3/test-evidence/0ea55fa35b974ad996a085e7dee38edb/` 下的 `focused_review.txt` 和 `supplemental_probes.txt`。

本次未连接服务器、执行网络命令或使用 GPU。policy、预注册、合同与清单内交付文件的哈希复验一致。本回执只覆盖本地实现及存证审查。
