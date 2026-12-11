# 共卡启动规则 V2 本地交付复审请求

合同 `SF-OBS-BOUNDARY-20261026-v1`。本地交付待 Claude 复审。服务器查询、上传和训练分别适用逐项批准，`read2-final-20261105-hold` 继续有效。

## 审查依据

- 原派发 SHA-256 `b8671f44d96e1f5c5e77b31f996ad50c1681bb595b63caa85fc8afad9200af75`。[原派发](CODEX_DISPATCH_SHARED_GPU_V1.md)
- Claude Opus 5.5（Anthropic，非 fresh）设计 V2 SHA-256 `af139cac97ec8b42391ed8aa74e22b5895e718d527e3cf14b11c3cec81d058e5`。[设计](SHARED_GPU_START_RULE_DESIGN_V2.md)
- fresh Codex `/root/shared_gpu_design_v2_fresh_review`，请求 `gpt-6-astra/high`，OpenAI，相对设计作者跨家族。设计审查 PASS，B1/B2 在设计层关闭。SHA-256 `6c28e25e6aed1c0072803ce3a8101c8c25cb9e0cee15464dee7c9dfdde4d09cc`。[设计审查原文](FRESH_CODEX_SHARED_GPU_DESIGN_REVIEW_V2.md)
- 交付清单 SHA-256 `4077b8ac2eb3ae902a0d1a4766202416ad45d3d831ec5d70dacb267601270a68`。清单绑定 10 个新版文件及各自的上一版、逐行 diff、32 项静态包、草案和测试证据。[交付清单](MANIFEST_SHARED_GPU_V2_DELIVERY_V1.json)

## 登记与范围

AMENDMENT 和 tracker 已登记。真实 policy 快照 SHA-256 `6e76924061d728232ff036e06ebd4cccee6a15d6ffab9b6e10bbe67a6899d9e1`，登记后 SHA-256 `4443ae0b8c10beb38431c47f5521219a6a8e4fcfa9e4f8f7f4cfcaa2a5cebbce`。机械校验确认仅 `lab_resources.startup_idle_gate` 改动，项外字节完全相同。测试期间 policy 前后 SHA 一致。合同和预注册 SHA 仍为 `7889bf9a…4354` 和 `d9d617a7…9809`。旧 codec-1 ATTEMPT1 的 `GPU_BUSY_DO_NOT_START` 保留，新上传和新 task 条目均未初始化。[原文和 policy 登记](SHARED_GPU_POLICY_REGISTRATION_V1.json)

四个角色清单、K、H=19,200、每臂 pilot 上限、正式 U 规则、seed、batch、epochs 和模型源码保持原值。训练预算仍为 28,800 s、16,777,216 B 产物、25,165,824 B 回传，上传预算为 120 s 和 2,097,152 B。codec-1 加入 4096 MiB cap 和 2048 MiB 余量，native cap 待第二阶段确认。为保留旧 BUSY 现场，草案为新静态包 `a4_codec1_bundle_20261106_v4` 和新任务 `a4_codec1_task_20261106_v2`。静态包、spec 和两份 plan 全文检查共 36 项，无旧 bundle 引用。草案的任务授权为 false，任务专用 policy 投影待独立批准。[字段差异](CODEC1_SHARED_GPU_DRAFTS_V1/CODEC1_SHARED_GPU_FIELD_DIFF_V1.json)

## 请复审

1. **B1 与 R1。** 从实际 remote v3 命令追到 stage v5、calibration v4、boundary v5 与 spawn 的 training run v5。核对 plan、request、投影授权、startup 和 worker 共用 cap，且 R1 只接受 JSON 布尔 false。核对原 quiet、时钟、单次动作、超时和前驱校验。[逐文件 diff](DIFFS_V1/SOURCE_VERSION_PINS_V1.json)
2. **B2 与失败语义。** 对照 startup 和 post_load 的独占文件、查询失败的 null 和原因、回传观测 SHA、成功 provenance 与两项峰值。检查容量拒绝 exit 3 的证据能重新验收，OOM exit 2 保留观测并记为 `FAILED_NO_RETRY`。PID 只在查询输出中用于计数，记录和回传都只有数量。4096 MiB 是 PyTorch 进程分配器上限，2048 MiB 余量继续覆盖 context 等开销；测试峰值为合成值。
3. **真实入口复跑。** Windows Python 3.9.13 和本机 WSL Python 3.10.12 都使用 `-I -B`。请记录审查者身份、模型家族、相对实现者是否跨家族及会话是否 fresh，并分别给出 blocking 与 non-blocking。

## 本地测试证据

- Windows 运行 `test_shared_gpu_gate_runner_v1.py`。真实 v5 preflight 接受由草案渲染的最终形状副本，报告 `arrays_read=false`、`gpu_used=false`，DRAFT 本身被拒绝。cap 缺失、浮点和两类不一致从真实 v5 CLI 拒绝。真实 gate/runner 在 policy 副本上依次走上传和 task，各触达一次注入的 SSH Popen。R1 的 true、缺失、null、字符串 false 和数字 0 均被拒绝。[Windows 结果](test-evidence/BOUNDARY_1793949400042645500/RESULTS.json)
- WSL 运行 `test_shared_gpu_spawn_and_envelope_v1.py`。真实 remote v3 以本地合成路径启动 stage v5，并走真实 spawn、合成 D0/V0 存储、假 torch 和假 nvidia-smi。6144 MiB 边界通过，含两个合成计算进程。trace 确认 v5 worker 在第一次模拟 CUDA 分配前设置 `4096/32768`，并在载入后复查。覆盖 6143 MiB、异常输出、查询非零、查询超时、多卡、复查不足和模拟 OOM。真实 runner 验收并重新核对生成的回传证据，篡改观测 SHA 被拒绝。[WSL 结果](test-evidence/POSIX_FULL_CHAIN_1793949361922865783/RESULTS.json)
- 旧 A4 相关套件共 8 个通过。预注册 K 写入和旧 codec-1 launch 测试沿用各自固定 SHA 的历史副本。首次回归的 unittest 参数错误和沙箱硬链接拒绝均保留。旧汇总测试最终在 Windows 宿主运行，旧进程组超时测试在本机 WSL 运行。两次初始 WSL 共卡测试因合成夹具缺少 torch 类型和合成 logvar 溢出未通过，修正夹具后的最终运行通过，生产代码未因这些夹具错误改动。[旧套件结果](test-evidence/REGRESSION_SUMMARY_V1.json)

本次无真实 GPU、真实训练或服务器连接。共享争用对实际吞吐、完成率及峰值的影响留待获批实测。若任务超时或未完成，保留现场与证据，并停止相应参数选择。
