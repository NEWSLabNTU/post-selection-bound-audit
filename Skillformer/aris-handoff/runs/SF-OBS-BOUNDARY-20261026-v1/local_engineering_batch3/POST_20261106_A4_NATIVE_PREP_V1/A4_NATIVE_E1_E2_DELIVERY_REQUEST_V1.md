# A4 native E1/E2 交付复审请求

请 Claude 复审本地执行链 v5、按用户限额重绑的 native 草案和测试证据，并记录审查者、模型家族、会话是否 fresh、结论和 blocking / non-blocking 项。若本轮仍有 BLOCK，请交由用户决定。

- 派发 `CODEX_DISPATCH_A4_NATIVE_E1_E2_V1.md` 的 SHA-256 为 `0a4ca6ac0c769cd268e9b4c530c76f739320bc565ade79907367bbd00b2080e1`。
- 依据 Claude Opus 5.5（Anthropic，cross-family，非 fresh）的 E1、E2 两节。复审原件 `CLAUDE_A4_NATIVE_PREP_REVIEW_RESPONSE_V1.md` 的 SHA-256 为 `bf3daf8df9bcdf1c673369d7ff7ef815a0663349d6a255cf02286c265d990c9b`。

## 执行链变更

| 文件 | SHA-256 | 改动 |
|---|---|---|
| `a4_action_common_v5.py` | `bf629f23db88519220ce80b244b3bc1cea12f9d35d895bfdcda64c9cef8eafad` | 编译 output 上限改为 48 MiB，回传编译上限保持 64 MiB。每项实际限额仍须经 plan 和审批绑定。更新 v5 链 pin、封套和 summary 版本。 |
| `a4_action_remote_v5.py` | `5d6e5aae033fab41f171ceb1e2eb9e96f83c05ab9b0d2ec122dba6a3c2e287fd` | task child exit 0 时仅放行一或两对指定的 nested-tensor 警告行。每对含严格匹配的首行及缩进且包含 `nested` 的源码回显。原 stderr 文件保留；仅成功封套额外携带原始字节的 base64、长度和 SHA。 |
| `a4_action_runner_v5.py` | `41e546be9a087a382243f760b9b64b21c1c93a1f61479ef26bfa48749a0d9f50` | 绑定 remote v5。核对远端 task stderr 的退出状态、大小、SHA 和白名单，原样存为 `RETURNED/task_stderr.bin`。summary 登记 `stderr_allowlisted` 和 `task_stderr_sha256`，close 后在 record-result 中复核。SSH 传输层自己的 stderr 仍须为空。 |
| `a4_action_gate_v5.py` | `0df672f4a0de18e2449a9e41e2316efa4e16bb8612932eb1c07b209aa98db8e5` | 只切换 common 和 runner 导入。 |

四个工具位于 `POST_20261106_SHARED_GPU_V1`，各自的逐行 diff 在 `E1_E2_DIFFS_V1/`。v4 文件及 stage v6、calibration v4、training boundary v5、training run v5 保持原字节。checkpoint、provenance、completion 继续一起回传和验收。task stderr 证据单独保留，既有三件训练产物的 policy 登记形状保持一致。

## 重绑草案

用户选定两臂各为 7,168 MiB cap、36,000 s、46,137,344 B output、62,914,560 B return。共卡两次观察的空闲门槛均为 9,216 MiB。对照本机较大的 6,070 MiB reserved 峰值，cap 余量为 1,098 MiB。实验室 RTX 5090 的 allocator 和 workspace 实际占用尚未测量。

- `DRAFTS_V2/phase_plan.json` 填入已定阶段限额。两臂 request 继承同一限额，task plan 各自绑定 60 MiB 回传。raw 和 output_only 的 task 条目保持原草案标识，output_only 仍要求同一 native plan 的 raw PASS。
- 新静态包为 `a4_native_bundle_20261106_v2`。`bundle_diff.json` 列出 31 项旧新 SHA，相较 native v1 只有 `phase_plan.json` 字节变化。v5 链代码和 SHA 分别走 runner 传输和动作 plan 绑定，静态包仍是原有 31 项布局。
- 按 V3.2 的 (i) 核对 31 项文件和 upload plan 中无 task 标识或 task 根，按 (ii) 核对本次 bundle 和 task 各自的标识、路径及 request pin，按 (iii) 逐项核对 D0/V0 角色根及四个清单、沿用的本地文件 pin、已验收 codec producer 路径和 SHA。阶段 plan 其余字段从已复审 native v1 继承，科学参数、K、H 与 U 规则一致。
- 所有 upload/task plan 和 spec 仍是 DRAFT，任务专用 policy 投影未授权。本次限额决定与测试副本的授权字段各自独立。

## 测试结果

- 在实际 remote v5 的 `run` 上用本地合成 child 测四例：精确告警加 exit 0 得到成功封套，封套内的 stderr 长度、SHA 和字节与原文件一致；多一行、告警加 exit 2、改告警措辞均得失败封套。另用真实 stderr 检查函数验证两对放行、三对拒绝、实际见过的尾缀拒绝。
- 在真实 gate v5 / runner v5 的 policy 副本上依次 init → open → runner → close → record-result，覆盖 upload → raw → output_only，各只替换并调用一次 SSH `Popen`。raw 封套正好为 46,137,344 B，checkpoint、provenance 和 completion 解码共 34,599,377 B，超过旧 32 MiB 上限。checkpoint 完整回传，三件产物均通过真实验收。raw 的 `stderr_allowlisted=true`，本地保存的 task stderr SHA 为 `bf6b72519327ae11d2da1882eeaa732bde725a51f289cb4e644ced357bfb794d`。upload 与 output_only 的该标记均为 false。
- 两臂使用真实 codec-1 验收前驱运行真实 v6 preflight，均 exit 0，`arrays_read=false`、`gpu_used=false`。各自篡改 checkpoint、completion 和 producer request 均以 exit 2 拒绝。
- 13 个既有 A4 套件均通过，含 Windows 的 gate/runner、preflight 和历史预注册夹具，以及本机 WSL 的两个模拟共卡套件和进程组超时套件。旧共卡入口的历史条目已存在，回归使用固定历史 policy 副本。旧角色汇总套件在沙箱内遇到合成 NTFS 硬链接权限错误，在宿主机用注入 SSH 的同一测试通过。早期新测试中的合成 GPU 观测顺序已在夹具里修正，记录保留。

测试总索引 `test-evidence/E12_1793962160066796600/SUMMARY.json` 的 SHA-256 为 `a0262a0f0da4dcdbc4ff5a35baa878e4dbfd73a816438845721e2c06e822065b`。回归索引 `test-evidence/E1_E2_REGRESSION_SUMMARY_V1.json` 的 SHA-256 为 `c97ef0cdec685e16b36c9206effccdccef1d09abcd0989ba6242606fdf20a5ee`。

## 需要 Claude 明确判定的 E2 风险

前次本机 torch 2.7.1+cu128 的控制台输出，在 `will change in the near future.` 后还带 `(Triggered internally at /pytorch/aten/src/ATen/NestedTensorImpl.cpp:178.)`。这与本次 E2 指定的行尾不符。新版按派发精确拒绝该尾缀，测试也验证了拒绝。若服务器发出同样的首行，仍会触发失败，即使 child 返回 0。请在执行前明确给出此差异的结论。

本轮只做本地准备和合成测试。真实 policy 前后 SHA-256 均为 `49a6a18a2f0a9b33d4836c625605e1935ee4b84d1ffa6221d7f3434220088081`。预注册与合同 SHA 一致，`read2-final-20261105-hold` 仍有效，U 仍未冻结。
