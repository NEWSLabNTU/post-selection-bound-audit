# Raw 失败后续本地准备 · Claude 复审请求 V1

合同 `SF-OBS-BOUNDARY-20261026-v1`。请分别核对日志分析器、三份 AMENDMENT 备选和 WSL CPU 基准。真实 readback ATTEMPT2 已通过独立复审，仍待 watchdog 退出、台北时间 11 月 8 日 02:00 之后及用户另行批准。此次没有连接服务器，也没有操作 watchdog 或执行回读。

| 文件 | SHA-256 |
| --- | --- |
| [日志分析器](analyze_raw_zeroed_gradients_v1.py) | `9e6833c4f8c7fbb15dbf6974c96eb845efa35860060f93be3384db876d577963` |
| [分析器测试入口](test_analyze_raw_zeroed_gradients_v1.py) | `18b18a03acb04b5ac36e6faecd2ca788faab6947f95a4bdb8034acf64f9899fa` |
| [合成日志结果](ANALYZER_SYNTHETIC_TEST_V1.json) | `bcc6f31ecf2fff73707dadd260699085b196235a96cb5d34b69edcb5bb3fb448` |
| [WSL LR oracle 与合成日志结果](ANALYZER_WSL_TEST_V1.json) | `c95fab5206f04a7708b6d3dc750910b742d73b7f6f3f4c611e8b62bcef4f82b3` |
| [备选 A · 截断 V0](AMENDMENT_OPTION_A_TRUNCATED_V0_V1.md) | `e7df3115cba427b7195f231d6365e25431d441c41798a6a35bc132e41c24b010` |
| [备选 B · epoch OneCycle](AMENDMENT_OPTION_B_EPOCH_ONECYCLE_V1.md) | `2567716112e4920139c15414b2a51d5b4745a46e60d8a2e403337b1c14f91a25` |
| [备选 C · 稳定范数](AMENDMENT_OPTION_C_STABLE_NORM_V1.md) | `b77e7437c14f300ef49afadda5b2ef3979e9c28f8fef1a45b82ae89560dccea4` |
| [WSL CPU 基准入口](bench_raw_v4_cpu_v1.py) | `6a28152b8fe2d34baa90f143e189156ded251a43ad1bf2b3c2df4122975ae565` |
| [WSL CPU 原始计时](CPU_BENCHMARK_V1.json) | `357c779d93112d07f61cbe63890c6f2eac9ada1b5387637f6f2e05b350e6b7c1` |
| [AMENDMENT 登记](../../../../../AMENDMENT_REQUEST.md) | `a2eb9d3328d9e21ef2d6166f73b6b249941614b96ee508b9293e78abfd0124b9` |
| [ATTEMPT2 既有复审](../RAW_RERUN_READBACK_ATTEMPT2_BINDING_V1/CLAUDE_RAW_READBACK_ATTEMPT2_REVIEW_V1.md) | `7ed7baba9b2f901af59cfe13a310492d50c6be7e4eed5dbecca6330f68068e99` |
| [交付 manifest](MANIFEST_V1.json) | `039bf3c3834db9029460d07e206a729b01c3d9cf63f5305e48c7b106b2cf75e9` |

## 清零日志分析器

在实际回读认证且收到文件后，用验收中记录的 SHA 运行以下本地命令：

```powershell
python.exe -I -B analyze_raw_zeroed_gradients_v1.py <returned-gradient_norm_zeroed.jsonl> --expected-sha256 <recorded-log-sha> --output <new-analysis.json>
```

工具按 1 起算的闭区间统计每 100/960 步，末区间截至失败前第 9,559 步。第一次、逐步 LR、参数 top-10 出现次数、模块内参数次数与受影响的独立步数均保留。Fourier 三条路径、encoder 块号、roadgraph、状态编码与 decoder 分开，未识别参数单独汇总。读取上限 44 MiB。非换行结尾只作为未完成的尾部记录并报告字节数，任何完整但不合规的行拒绝。对照 stderr 记录的 1,087 次仅做完整性标记；存在差额时，空 bin 只代表回传的完整行里未观察到清零。

LR 使用 `update−1` 的 scheduler 索引，按实际 H=19,200、max=3e-4、PyTorch 默认 OneCycle 参数计算，等于 v4 在更新前读取的 LR。合成 CLI 用例覆盖跨 bin 边界、同模块多参数、未完成尾部、空文件、重复步、越界步和 SHA 不匹配。WSL 与 PyTorch 2.7.1 的 19,200 个逐步 LR 差值全为 0。工具另核对诊断 CSV 的采样 LR，保留同一步采样的多个事件。

目前只使用合成清零日志和本地既有对照证据。诊断 CSV 有 162 行、159 个独立采样步、15 个 V0 点；首次**采样**范数超过 10 / 100 / 1e4 分别在 1,700 / 12,300 / 13,300 步，14,676 步记为 `inf`。正式 raw 失败点为 9,560，但首次清零等真实统计待回传。重放对照保留 `NOT_REPRODUCED`、`PRECISION_PATH_INVALID`，及 Fourier interaction、encoder 前两块的观察。roadgraph 大 logits 单独列为背景。两个运行的相同步号只是对照索引。分析产物不用于 U 或 output_only 解锁。

## AMENDMENT 备选与 watchdog 提案

三份一页备选分别提出可审查的预注册字段修改，保留捕获原版的路径和行号。A 改共同截断前缀的 U 资格，B 改 OneCycle 时间尺度和峰值，C 改有限元素后的范数归约。三份独立评审，均未实施。现有 failed raw 无 V0 前缀产物，现行规则仍无合格 U。

[AMENDMENT 的 watchdog 补充](../../../../../AMENDMENT_REQUEST.md#L695) 记录用户确认的 cancel 单次扫描及两个瞬时 unknown。提案规定 cancel 遇 unknown 按 supervisor scan v1 的有界方式重扫至原 term 截止。保留终态、身份、全零扫描和 `NOT_NEEDED` 持久化要求，保留原 term/kill 后备路径。它与 readback 的独立扫描分开，当前 watchdog 不受影响。

## WSL CPU 合成基准

WSL 本机 Python 3.9.25 / PyTorch 2.7.1+cu128，CUDA 设备隐藏，单 CPU 线程。原始 bundle 固定的 native raw 模型，合成输入 batch 2，固定 padding，213 个有梯度的张量，共 7,263,196 个梯度元素。v2 采用其原梯度裁剪表达式，v4 调用原 `clip_s6_gradients`，两侧共用相同的合成更新路径、初始状态和随机种子。3 组交替顺序，每臂 15 个计时更新。配对有限路径的 loss 序列和最终权重校验和一致。

| 项目 | CPU 中位数 |
| --- | ---: |
| v2 合成完整更新 | 1,009.45 ms |
| v4 合成完整更新 | 1,012.57 ms |
| v2 有限梯度裁剪 | 4.76 ms |
| v4 有限梯度检查和裁剪 | 23.93 ms |
| v4 逐元素有限性扫描 | 16.35 ms |
| v4 裁剪前额外总范数探测 | 2.04 ms |
| v4 人工溢出检查和裁剪 | 29.69 ms |
| 人工溢出分支 FP64 top-10 | 5.31 ms |

有限梯度的 v4 裁剪块比 v2 多约 19.17 ms，其中有限性扫描是最大可分离项。人工溢出使 v4 梯度块进一步增加约 5.76 ms，v2 在此输入上按规则失败，不能直接比较该分支的完整更新。整步 pooled median 只差 3.13 ms，三个配对中位数的差值从 −8.12 到 +21.45 ms，低于这组整步波动。首次 batch 32 基准未产出计时记录，实际报告使用 batch 2。

全步计时排除了输入 packing、数据 I/O、V0 验证、FLOPs 和日志落盘。服务器两次运行的约 1.14 / 0.50 s/步取自不同的运行，不能由这组 CPU 数字解释。源码还显示有限性归约、范数和逐参数 `.item()` 在 CUDA 可涉及主机等待，清零记录逐事件 `fsync`，以及共卡负载和验证耗时均未在本基准量化。[v4 梯度路径](../formal_s6_train_v4.py#L17) · [清零日志落盘](../formal_training_run_v9.py#L173)

请在复审回执注明 verdict、审查者身份、模型家族及是否 fresh。本次真实 policy、预注册、合同和训练源码 SHA 均保持一致，hold 继续有效。

