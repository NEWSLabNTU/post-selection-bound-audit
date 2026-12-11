# A4 native E2 B1 第二轮交付复审请求

请 Claude 复审 B1 的最小修复，记录审查者、模型家族、会话是否 fresh、结论及 blocking / non-blocking 项。若仍为 BLOCK，交由用户决定。

派发 SHA-256 为 `765d279db65dc4f3f49ccfd150fe20acc968e1c21ff53a4723b71e27b2c397d4`。上次复审 SHA-256 为 `a71b86b6d1eb807363bcac1c3103c5508e7c68f198596a2aaf595d5a9663d204`，审查者为 Claude Opus 5.5（Anthropic，cross-family，非 fresh）。用户委托 Claude 决定是否再修一轮，Claude 只批准 B1。

## 变更范围

| 新工具 | SHA-256 | 与 v5 的差异 |
|---|---|---|
| `a4_action_remote_v6.py` | `ce5beea1f89ce53a344e5543904e8a68c3185392c672f68733ece1b42595dab8` | `NESTED_WARNING` 增加指定的可选尾缀，限定 `/aten/src/ATen/NestedTensorImpl.cpp:<数字>.` 路径结尾。 |
| `a4_action_runner_v6.py` | `668d6c8a856130da32cbb6eee0f72a21c3e16e5e06fd9f54f847f6ff29e5c614` | 更新 common、remote 导入及传输脚本中的 remote 文件名。 |
| `a4_action_common_v6.py` | `5fc0f2a87ca5dba9b5245fcc0cae32e61a549044848f624d05aa24cefd644028` | 只更新 `CHAIN` 的四个文件名。 |
| `a4_action_gate_v6.py` | `87a61c4ffccfcc1d43b4fb371911ae1e902437cc307037f9d136949c7bbb5dfd` | 只更新 common、runner 导入。 |

工具位于 `POST_20261106_SHARED_GPU_V1`，逐文件 unified diff 位于 `E2_FIX2_DIFFS_V1/`。旧版本、E1 限额、E2 的退出码及行数检查、stderr 原字节保存与 SHA 校验均保持原样。SSH 传输层自己的 stderr 仍须为空。

`DRAFTS_V3/` 只另存了 upload、raw、output_only 三份动作 plan。逐字段比较，唯一变化是 `chain_sha256`；其余本地 pin 继续引用 `DRAFTS_V2/`。包条目仍是 `a4_native_bundle_20261106_v2`，31 项 SHA 全部相同。两臂仍用 7,168 MiB、36,000 s、44 MiB output、60 MiB return。三份 plan 和任务 spec 仍为 DRAFT。

## 新测试

- 用前次本机控制台警告的两行字节构造合成 stderr，实际 remote v6 检查在 exit 0 放行，原文件保留。替换为其他 `.cpp` 或追加尾缀外文字均拒绝。
- 原有四个 E2 用例结果一致。无尾缀正例通过，混入一行其他文字、告警加 exit 2、改动措辞均拒绝。两对告警通过，三对拒绝。
- 在实际 remote v6 `run` 的本地合成 child 边界验证带尾缀正例的成功封套，以及额外行、exit 2、改措辞三项失败封套。正例封套的原字节、长度、SHA 与子进程 stderr 一致。
- 在 policy 副本上用真实 gate v6、runner v6 依次完成 upload → raw → output_only。每个动作各一次注入的 SSH `Popen`，测试检查内嵌 remote v6 源字节和包绑定。raw 回传 46,137,344 B 的合成封套，登记 PASS，`stderr_allowlisted=true`。保存的 `RETURNED/task_stderr.bin` 与输入逐字节相同，SHA-256 为 `f17dc44e10a6954dbf263eafe6a523a821d1e25a835bae0ac79a53f24657d3af`。两臂真实 stage v6 preflight 通过。

新测试索引 `test-evidence/FIX2_1793962920379333900/SUMMARY.json` 的 SHA-256 为 `15e371d745c0c3a616a9eb13fc3499443c600005c19960a4d0af7c59ab2d2ec1`。

14 个既有套件回归均通过，含上一轮 E1/E2。Windows 的十个套件使用各自原测试入口，依赖旧条目状态的套件使用固定历史 policy 副本。宿主机另跑合成角色汇总以验证 NTFS 硬链接；WSL 重跑两套合成共卡与进程组超时。索引为 `test-evidence/E2_FIX2_REGRESSION_SUMMARY_V1.json`。

## 边界

本次只有本地合成测试和 preflight。真实 policy 前后 SHA-256 均为 `49a6a18a2f0a9b33d4836c625605e1935ee4b84d1ffa6221d7f3434220088081`。预注册、合同、训练代码和科学参数保持原字节，`read2-final-20261105-hold` 仍有效，U 仍未冻结。服务器端警告只用前次本机记录复现，尚无本次远端运行证据。
