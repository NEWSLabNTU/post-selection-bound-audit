# A4 脱离式进程扫描修订 · Claude 交付复审请求 V1

上一轮真实 legacy 回读为 `UNRESOLVED`，扫描命中 0、不可读 8、身份未知 0。原记录 `LEGACY_READBACK_EXECUTION_V1/READBACK_ACCEPTANCE_V1.json` 的 SHA-256 为 `59a1548877594968d364250835c861cf8284cf3889f855d309888e3b0580600f`。用户提供的服务器侧 ps 观察用于确定本次修订范围。本次开发与验证均在本地完成。

## 实现审查重点

1. `a4_detached_process_v2.py` 读取同账号进程的 stat 与 environ，并在归类前复核 PID 和 starttime。可读 environ 继续按完整 marker 或精确 HOME/TMPDIR 匹配。脱离式在已认证 watchdog session 的前提下，仅排除 session 不同且 environ 不可读的进程。同 session 的不可读仍计数。没有已认证的 task session 时保留不可读，stat 无法复核时保留 unknown。
2. legacy 对已复核 stat 的非 python comm 排除；不可读的 python 和 stat 不可用均阻止终态认证。被排除的条目只记录 `pid`、`comm`、`ppid`、`starttime`。`a4_detached_accept_v3.py` 对顶层和内嵌扫描证据核对这些字段，不保存 environ 或 cmdline 原字节。
3. 所有实际清场信号共用 PIDFD 路径。复核 UID、starttime 和精确 environ 命中后，最后读取候选 cmdline 并显式拒绝含 `unitraj_av2_v1` 的候选，cmdline 不可读或为空也不发信号。被保护的匹配行仍计为匹配，不能据此宣告清场。legacy readback 全程只读。
4. `a4_detached_supervisor_v2.py` 和 `a4_detached_remote_v3.py` 使用同一套 scanner。请核对 watchdog 自我例外、绝对预算、独立终态复扫和未认证时保留占用。动作链 v10 绑定新实现。R1 两个诊断文件、GPU 门禁及科学参数沿用原规则。

## 三份未授权草案

文件在 `SCAN_DRAFTS_V1` 下，完整 pin 见 `DETACHED_PROCESS_SCAN_MANIFEST_V1.json`。

| 动作 | 计划 SHA-256 | 批准文本 SHA-256 |
|---|---|---|
| `LEGACY_READBACK_PLAN_DRAFT_V2.json`，新条目 `a4_raw_legacy_readback_20261106_v2` | `b9387d7eecf72f4db2f062e0d68d84b1e73957a0ec86fa09b428da2bdbd5113a` | `e63c27e80d9b06811ff411ee05da84744eae0514403301612d950573031ba592` |
| `DIAGNOSTIC_BUNDLE_UPLOAD_PLAN_DRAFT_V2.json` | `540c52994b73820538e3f92115e9fdd269033fa4191b08f7d700c989f2f99830` | `b887c3cf0aee455557e7ef927d96706f8806e73cd5cd9c8251b613b1d617876d` |
| `DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V2.json` | `7be6c9825ac0deb9341bfdfa19bee923b7921fe2681349b0376d5010203d3a61` | `212b6f5c6d19da4f8fc97576ab22853167ed8b47a34a9216be09243c668ded18` |

上传与 launch 使用同一份新静态包清单，共 38 项，其中仅替换 process 和 supervisor 两个模块。训练 request、spec 和锁定的任务投影沿用 V1 pin。旧 raw 占用解除及新上传 PASS 仍是 launch 前置条件。诊断结果不参与 U 或解锁 output_only。

## 本地证据

- `test-evidence/WSL_SCAN_NON_DUMPABLE_1793981444170775852.json`，SHA-256 `304a873f143eca53b8f3d7caa9771f2bdada255b8c1d3f430e197f6439e13deb`。本机 WSL 以真实 `PR_SET_DUMPABLE=0` 构造 Python 与原生 C 进程，用真实 proc 文件测同 session、跨 session、legacy 和 stat 不可用。包含四字段排除样例。带保护字样的真实进程在两种 selector 下均进入候选，未调用 pidfd 发信号，进程存活。
- `test-evidence/WSL_SCAN_1793981361764812934.json`，SHA-256 `d42dc00b380905fa77c8305e05e1d15ab9ceea9775f95665323ef8227f11f3f0`。新版进程链的 spawn、marker、pidfd、GNU timeout、watchdog 三种结论、迟到子进程和孤儿清场回归通过。新版 R1 远端 handler 与原版 WSL 回归也通过。
- `test-evidence/SCAN_R1_1793981427890338200/SUMMARY.json`，SHA-256 `d33c9146f1c8779b9259277a2254c5b2072c5e2d29e327ef19e84c86f83abbe1`。两份 readback/launch 新草案在 policy 副本用真实 gate/runner 到 SSH Popen，覆盖旧占用、缺包、R1 和四字段验收。注入额外 environ 字段的回执被拒绝。
- `test-evidence/SCAN_DU_1793981333012970800/SUMMARY.json`，SHA-256 `2bcbe33ff2009522f8cdff069075793a81dbedb87d13ef1446ca5dbc3fde6d9e`。新版上传实际 payload 在 Popen 边界解包校验 38 项，正常回执和单项 SHA 篡改均按预期登记。
- 旧版 Windows 链、R1、静态包测试均通过。旧 R1 测试需要未登记 v1 回读条目的初始状态，复跑只从本地夹具副本移除了该条目。真实 policy 未改动。

真实 policy 仍为 `f37f1c51c1d3ce10acd631851189b05f885952efbb7cb282d6c9ac4bd419aa3b`。旧任务 `FAILED_NO_RETRY`、首次回读 `UNRESOLVED`、任务占用和 `read2-final-20261105-hold` 保留。本次没有连接服务器、读取服务器文件、上传或启动任务。请按上述证据给出 PASS 或 BLOCK，分别登记 blocking 与 non-blocking、审查者身份、模型家族及会话是否 fresh。
