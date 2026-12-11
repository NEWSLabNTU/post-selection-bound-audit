VERDICT: PASS（扫描修订与三份草案，0 blocking）

## 核对

1. **manifest。** 72 项全部一致。真实 policy 为 `f37f1c51…`（首次 legacy 回读登记后的状态），本轮测试前后不变。
2. **diff：process v1 → v2，逐行读过。**
   - `proc_stat` 新增两项：解析 comm；校验 stat 里的 pid 与目录名一致。
   - `matches` 改为每个 key 只能出现一次，且必须完全相等，比原来更严格。
   - environ 读不到时，先复核同一实例：
     - 脱离式任务：只有 session 已认证、并且与任务 session **不同**，才排除；
     - legacy 任务：comm 不以 python 开头才排除；
     - 其余情况一律记为 unreadable。被排除的进程只保留 pid、comm、ppid、starttime。
   - 其他异常一律记为 unknown，比原来更保守。
   - 发信号前，再核对一次同一实例。cmdline 为空或含 `unitraj_av2_v1` 时一律拒绝，结果记为 UNVERIFIED。受保护的进程仍算作命中，因此不能据此宣告已经清场。
3. **复跑，全部 exit 0，证据 SHA 与交付一致。**
   - Windows：`test_a4_detached_r1_v2.py`（`d33c9146…`）、`test_a4_diag_bundle_upload_draft_v2.py`（`2bcbe33f…`）。
   - WSL：`test_a4_detached_scan_wsl_v1.py`。真实 `PR_SET_DUMPABLE=0` 下，结果如下：任务 session 内的 unreadable 计为 1；session 外的被排除；legacy 下非 python 的进程得到 FAILED_CONFIRMED，python 进程为 UNRESOLVED；受保护的进程没有收到任何信号。`test_detached_process_wsl_v2.py` 的回归结果与 v1 一致。
4. **草案。** SHA 与请求中列出的一致。legacy v2 的读取范围原文为：`read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes`。上传包和 launch 使用同一份 38 项清单，只替换了 process 和 supervisor 两个模块。

## 预期

服务器上那 8 个不可读进程，从用户贴出的 ps 看，是 sshd、(sd-pam)、systemd --user 一类的非 python 进程。按新规则，legacy 回读应当把它们排除。但只要还有任何**读不到 environ 的 python 进程**，结果仍会是 UNRESOLVED，这是有意保持的保守行为。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family；会话不是 fresh；本次只读本地文件并复跑测试。
