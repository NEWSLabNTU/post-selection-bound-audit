# Raw 发散定点重放诊断工具 v1 · Claude 交付复审

合同 `SF-OBS-BOUNDARY-20261026-v1`。本地实现和测试已完成，三项服务器动作仍为草案。请记录实际审查者身份、模型家族、是否 fresh，并分别列出 blocking 和 non-blocking 意见。

## 依据与绑定

- [Claude 派发](CODEX_DISPATCH_RAW_REPLAY_DIAG_V1.md) 已验 SHA-256 `15d2b4a655fe1435e5bba2c021bf0e96de6a5b10c2067ef85ec569ef6540885d`。
- [上一交付复审](../POST_20261106_DETACHED_LAUNCH_V1/RAW_DIVERGENCE_REPLAY_V1/CLAUDE_RAW_DIVERGENCE_REPLAY_PREP_REVIEW_V1.md) 已验 SHA-256 `1ab7dad79ea4420772c43e1b3aa471a61925fa241829e0024aa4d5fd0745cb83`，PASS。其三项 non-blocking 已纳入本次派发。
- [文件与测试 manifest](RAW_REPLAY_DIAG_MANIFEST_V1.json) 的 SHA-256 为 `4b661189ab7d4a7eb2c915022f5a5e6b22c716f84a4067bf32ede116c81822d9`。

## 重放与解释边界

- `formal_training_run_v7.py` 固定已认证原始 raw 快照的路径和大小上限。加载前验 SHA，使用 `weights_only=True`，校验保存步数与三个字段。快照没有 CUDA RNG 或 scheduler 状态。实际快照 SHA 缺乏本地证据，发布草案保留 null，门禁拒绝 READY。任何取得真实 SHA 的动作须单独授权。
- `formal_s6_replay_diag_v1.py` 从 14,400 步状态重放 276 个 batch，恢复 AdamW，重建 `OneCycleLR(total_steps=19200)` 并逐步核对调度器位置与 LR。原日志在区间内只记录了 14,500、14,600 和 14,676 三个点，三点都与重建 LR 相差严格小于 `1e-12`。其余步只有重建调度器可对照。
- 同一尝试按 a → c → b → d。a 和 b 在每个有限步执行原有裁剪、AdamW 和 scheduler 更新。c 选择 a 中裁剪前范数最高的至多五步，分别从同一初始快照用 eval FP32 和 FP64 计算。d 使用 1001、1002、1003，记录 loss 和总范数。梯度非有限时结束当前轨迹。时间或输出不足时记录截断位置。
- a 在 14,500 和 14,600 比对 loss 与裁剪前范数。loss 容差取绝对 `1e-6` 和参考值的 10% 中较大者，范数接受参考值的 0.5–2 倍。两项同时满足才计该步命中。两点、单点、零点命中分别对应 `REPRODUCED`、`PARTIAL`、`NOT_REPRODUCED`。这些阈值为本工具的诊断判定。CUDA dropout 掩码和 kernel 差异可能使轨迹不同，三种结论均只作观测且不重跑。
- LayerNorm 从实际输入计算最小方差及低方差 token 数。注意力使用的原生路径没有向 hook 暴露 logits 或 softmax，按模块记录不可观测。逐样本梯度取自同一批前向图，沿用该批的 dropout 掩码和 SmoothL1 mean。只有总范数大于 100 才记录逐样本梯度和 record_id。GPU 峰值及同一预算内完成各模式仍待获批后实测。
- `formal_data_replay_load_v1.py` 沿用 R03 v5 的认证 manifest、逐父日志存储、输入和时间校验。仅解包并向模型提供命中的 D0 数值行。索引和完整性校验还读取 D0 record-ID 元数据、相关父日志的时序和排除元数据，并散列触及的完整 `.npy` 文件。launch 草案要求单独明确确认此读取范围。若要求按字节只读所选行，现有整文件 SHA 清单无法证明这种范围，需另行决策。
- v12 独立动作链只在 `diag_replay` 的目标上允许回传两份诊断文件。两份合计最多 8 MiB，封套最多 16 MiB。保持两次 GPU 观测、E2 stderr 白名单和独立进程扫描。诊断完成只登记为 replay，永远不能写入 U、解锁 output_only 或输出模型状态。

## 本地复核

| 项目 | 结果 | 证据 |
|---|---|---|
| WSL 服务器同款 conda Python 3.9.25 / PyTorch 2.7.1+cu128，CPU 单线程 | PASS。调用原训练循环和合成模型，20 步 loss、最终参数及优化器状态逐位一致。观测阈值上方 32 样本的额外 backward 保持原梯度逐位一致。样本梯度均值最大绝对误差 `2.2351741790771484e-08`。三个原日志点的 LR 差均为 0。合成 native 模型的 FP32/FP64 路径、四种模式、输出上限、时间截断和空 steps 的终态均通过。 | [WSL 证据](test-evidence/WSL_CONDA_CPU_V2.json) `64746c719859fc16db7b16ed9f47c1f28abf9e80724fba5e193ad99f2edd8e5e` |
| v8 stage preflight 与合成 `.npy) | PASS。真实 v8 preflight 校验本地控制和 codec-1 元数据，未打开真实数组。合成分片只解包所选行，非所选父日志缺失数值文件仍能通过，被篡改的所选 target SHA 被拒绝。 | 同一份 WSL 证据 |
| 真实 v12 gate 和 runner，policy 副本，SSH 只注入 Popen | PASS。42 项静态包逐 SHA 验证；launch、readback 和两个回传故障用例共到达 5 次 Popen。测试了快照 SHA 为 null 的拒绝、回传原字节及 SHA、模型状态白名单拒绝、合计超限拒绝、合成 watchdog 终态后释放副本占用。 | [门禁测试证据](test-evidence/RR_1794020267265929100/SUMMARY.json) `19e12066484be6cae450e950269a7de9ba0baa99f4747cc495bdd2c0673de372` |

实际执行 policy SHA-256 仍为 `96ee8ad34cd5cfbc345ee41e21c8fe6d1c3549639ac0743a7a2e6e28c83ffca8`，预注册 SHA-256 仍为 `d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809`。测试副本与中间证据均在 `test-evidence`。本次服务器动作次数为 0，`read2-final-20261105-hold` 保持有效。

## 审查入口

| 动作 | Plan 草案及 SHA-256 | 批准文本草案及 SHA-256 |
|---|---|---|
| 静态包 upload | [Plan](DRAFTS_V1/REPLAY_BUNDLE_UPLOAD_DRAFT_V1.json) `ace21af76c027e39aded87b998b8d8b044db42c6709101b26b45e2ccb4b169a8` | [批准草案](DRAFTS_V1/REPLAY_BUNDLE_UPLOAD_APPROVAL_REQUEST_DRAFT_V1.md) `c8561e4b0dcb465301cfea0595ef908bcdaabd5414e8ecf939dbca0991e9293d` |
| Launch | [Plan](DRAFTS_V1/REPLAY_LAUNCH_DRAFT_V1.json) `f7ac93964b30546f2309fc2a415244449e298bcb542c08c239b4b8b8534010f1` | [批准草案](DRAFTS_V1/REPLAY_LAUNCH_APPROVAL_REQUEST_DRAFT_V1.md) `a473f8983e2ae44c4600df06222fb3462ca8a02ffc79b350c7f29a035fd44bcd` |
| Readback | [Plan](DRAFTS_V1/REPLAY_READBACK_DRAFT_V1.json) `9b1fb2770d3aede945cdc1aedab64dd323453a0ba78bb462dfa8b2eed3ef80d9` | [批准草案](DRAFTS_V1/REPLAY_READBACK_APPROVAL_REQUEST_DRAFT_V1.md) `334d8bdb3bf41d2faf15d4c59b519e7caf606ad0f64526b171a162782000af3c` |

请核对原训练更新的数值等价、D0 认证与实际文件范围、LR 与复现判定、模式优先级、回传白名单及占用释放条件。复跑限定本地，使用 WSL conda CPU 及 policy 副本。
