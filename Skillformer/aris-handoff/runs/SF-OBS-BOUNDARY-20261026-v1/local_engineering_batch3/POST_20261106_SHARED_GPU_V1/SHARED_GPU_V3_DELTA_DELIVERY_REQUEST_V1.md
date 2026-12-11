# 共卡 V3.2 增量交付复审请求

合同 `SF-OBS-BOUNDARY-20261026-v1`。本次交付为本地实现与合成测试，等 Claude 交付复审。静态包 v6 上传和 codec-1 task v4 执行均须逐项批准。

## 依据与登记

- 用户原文 “Lower cap, cheap retry”。[原派发](CODEX_DISPATCH_SHARED_GPU_V3_DELTA.md)
- Claude Opus 5.5（Anthropic，非 fresh）V3.2 SHA-256 `ea545030307327aa51149183a08099df5f6d803ad6e17d46cbf617abb650aaf6`。[V3.2 设计](SHARED_GPU_DESIGN_V3_2_DELTA.md)
- fresh Codex `/root/shared_gpu_v3_2_delta_fresh_review`，请求 `gpt-6-astra/high`，OpenAI，相对设计作者跨家族。设计 PASS、B1 关闭。SHA-256 `56f4fa9aa1569d60b88f3c837a26690290417bcacc5e1b35c0d0615e49daeddb`。[审查原文](FRESH_CODEX_SHARED_GPU_V3_2_DELTA_REVIEW_V1.md)
- AMENDMENT 和 tracker 已登记。真实 policy 前后 SHA-256 `a0a66a948e4144391882cc722b42b078e2ebc1f6065bda140c97f7bca89cb26a`，仍记载旧 cap 4096 MiB。预注册、合同及 `read2-final-20261105-hold` 已核对。登记和测试均未授权真实服务器动作。[登记记录](SHARED_GPU_V3_2_DELTA_REGISTRATION_V1.json)
- 交付 manifest SHA-256 `d027b6e4a6857f707d1b5ac830a182bffc35d6799d3c1e60c2a45bbd2a911f00`，绑定六个新版及其上一版、逐文件 diff、31 项包文件、task 元数据、合成证据和草案。[交付 manifest](MANIFEST_SHARED_GPU_V3_2_DELTA_DELIVERY_V1.json)

## 变更与机械核验

- G1 phase plan 的唯一字段变化是 codec-1 cap 从 4096 改为 2048 MiB。余量为 2048 MiB，故启动门槛为 4096 MiB 空闲显存。plan gate v4 与 common v4 保留整数、范围与一致性检查，calibration v4、boundary v5 和 run v5 保持原字节。四个 D0/V0 SHA、K、H=19,200、U 规则、模型与训练参数保持原值。训练限额仍为 28,800 s、16,777,216 B 产物和 25,165,824 B 回传。[字段级差异](CODEC1_SHARED_GPU_V3_2_DRAFTS_V1/FIELD_DIFF_FROM_V2_V1.json)
- 静态包草案为 `a4_codec1_bundle_20261106_v6`，含 31 项。task 草案为 `a4_codec1_task_20261106_v4`。训练请求移至 task 根，与 spec 和 policy 投影一起传输。spec pin 与投影授权都绑定该请求的 SHA。common v4 的 native producer request 路径改指 producer task 根，保留已验收 producer 的 SHA 与输出证据校验。[六份逐行 diff](DIFFS_V3_2_DELTA_V1/SOURCE_VERSION_PINS_V1.json)
- 按测试 3 扫描静态包全部 31 个文件及 upload plan，均无具体 task 条目或根路径。当前 task 身份字段绑定 v4 task 与 v6 包，D0/V0 角色根、本地文件 pin 和其他不涉及身份的绑定保留。旧条目名扫描无历史出处例外。两个 plan 和 spec 均为 DRAFT，随附投影为未授权状态。新条目均未 init。[路径核验](CODEC1_SHARED_GPU_V3_2_DRAFTS_V1/DRAFT_PATH_VALIDATION_V1.json)

## 本地证据

- Windows Python 3.9.13 `-I -B` 运行 `test_shared_gpu_v3_2_reuse_v1.py`。真实 v6 preflight 返回 PASS，未读取数组。真实 gate 和 runner 在 policy 副本上依次执行一次上传边界、A 的合成 exit 3 和 B 的独立批准，每次仅触达一次注入 SSH Popen。A 的拒绝记录原字节保留，重新 open 被拒绝。B 复用同一个静态上传 PASS，缺少 PASS 或 SHA 集合不匹配时 gate 拒绝。额外用合成 native 计划验证 producer task 请求路径可通过 common，旧 producer bundle 请求路径被拒绝。[Windows 结果](test-evidence/V3_2_REUSE_1793952968842947900/RESULTS.json)
- 本机 WSL Python 3.10.12 `-I -B` 运行 `test_shared_gpu_v3_2_spawn_v1.py`。真实 remote v4、stage v6 和 spawn worker 使用合成 D0/V0 存储、假 torch 和假 nvidia-smi。空闲 4096 MiB 正例完成合成循环，分配前设置 `2048/32768`。空闲 4095 MiB、未知、多卡、查询失败和复查不足返回 exit 3，OOM 返回 exit 2。真实 runner 核对和重新登记合成回传，拒绝被篡改的观测 SHA 及重算 SHA 后的错误 cap。覆盖 12 个 plan/request/auth 负例和查询超时，并在隔离的 stage 子进程注入 2049 MiB startup cap，真实 worker 在 CUDA 初始化前拒绝。[WSL 结果](test-evidence/V3_2_POSIX_FULL_CHAIN_1793953371013706627/RESULTS.json)
- 旧 A4 相关 10 个套件复跑通过，含 V2 的 Windows gate/runner 与 WSL spawn/envelope。旧 launch、旧共卡测试和预注册写入测试使用各自固定的历史副本。新增测试早期两处夹具问题已修正，分别是空 stderr 的哈希处理和 worker 故障注入进程的模块查找。最后一次证据如上，生产文件未因夹具故障改动。[旧套件回归](test-evidence/V3_2_REGRESSION_SUMMARY_V1.json)

请核对 cap 一致性、三条路径规则、4a/4b 以及生产版本绑定，沿上述真实入口复跑，并记录审查者身份、模型家族、是否跨家族及是否 fresh。请分别列出 blocking 和 non-blocking。2048 MiB 是工程设定，本地合成显存结果不用于宣称真实训练可完成。
