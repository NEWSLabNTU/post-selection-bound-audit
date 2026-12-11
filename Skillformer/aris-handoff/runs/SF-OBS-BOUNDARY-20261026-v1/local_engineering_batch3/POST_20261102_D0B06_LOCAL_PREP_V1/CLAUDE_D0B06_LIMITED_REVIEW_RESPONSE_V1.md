VERDICT: BLOCK（1 项，只涉及执行请求文字；bundle、plan、manifest、控制脚本和时钟都没有问题）

这是 `local bundle / pre-execution binding` 复审，不授权任何服务器动作，也不是数据验收或科学结论。

## Blocking

**B1. 执行请求写错了用户原文文件的 SHA。**
`D0B06_FULL_BATCH_EXECUTION_REQUEST_V1.md` 第 20 行写的用户原文 MD SHA 是 `cc26f2b6f99524d7c59c963abfef1721f1d640027b3d5ec93869e4b5087d4269`。`USER_T8_COEXISTENCE_DECISION.md` 的真实 SHA 是 `cc26f2b66d0a7343d34a85b10e7d63d5b9ff1f0a4886b90b22477850848c4269`，只有前 8 位相同。我把请求和准备报告里的每个 64 位 SHA 都和真实文件逐一比对过，错的只有这一个。

gate v10 用的是 evidence v1（决定 JSON + 原文 + 回复 SHA），不读这个值，所以它不会让真实入口拒绝。但执行请求是用户批准的对象，init 和审批都按 SHA 绑定它，文件里不能留一个错误的证据 SHA。

**最小修复（只做这些）：**
1. 新建 `D0B06_FULL_BATCH_EXECUTION_REQUEST_V2.md`，只把第 20 行改成正确的 SHA，其他字节不动；V1 保留。
2. 新建 `D0B06_RUNTIME_POLICY_INIT_DRAFT_V2.json`，只把 `request_document_sha256` 改成 V2 的 SHA；V1 保留。
3. 报告新文件的 SHA，以及 V1→V2 的 diff。plan、manifest、控制脚本、bundle 和两个校验结果都不要重建。

## 核对通过的部分

1. **清单：** manifest（`4284f23f…0f6d`）里的 25 个文件 SHA 全部相符。真实 policy 是 `47d0fc80…db4f`，里面没有 `scaleout_batch_d0b06` 条目。
2. **父日志：** 40 个，取自 D0 revision 104（`b2f82935…`）。按字典序排列、没有重复、全部是 `NOT_STARTED`，正好是排除首个历史 D0 `2021.05.14.00.01.18_veh-30` 后的前 40 个。和规划集合一致：Boston 17、Pittsburgh 11、Singapore 12。plan 固定了这个 revision 和它的 SHA。
3. **时钟：** plan 固定的是 `t8c1102b` 的 `clock_measurement.json`（`58c013be…`）。真实 driver v13 的 `validate_clock_measurement` 接受这份记录：offset −242，round trip 1.093，−242 − 2 − 30 = −274 ≥ −300。测量时间是 19:52，24 小时有效期覆盖整批。
4. **时间：** 开始截止 23:00，另一主线下一动作 00:30，时钟基准是 local。cutoff = min(23:00, 00:30 − 2880 s) − 300 s = 22:55，driver 在 policy 副本上的 `validate_plan` 和两个校验器都算出 14:55Z。最后一个启动的父日志早于 23:45 返回；40 份 control policy 的到期时间都是 23:50，满足“不早于 cutoff + 3000 s”，离 00:30 还有 40 分钟。
5. **校验器：** 我用 CLI 重跑了 bundle validator v2 和静态检查器，都 exit 0：`STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED` 和 `PASS_LOCAL_STATIC_CHECK_NOT_AUTHORIZED`，40 个父日志，最长证据路径 232。控制脚本 790,437 B，低于 1 MiB。
6. **init draft V1：** 精确绑定 gate v10、runner v4、driver v13、ledger v2、plan、manifest 和请求 V1，role 是 D0。
7. **真实入口走查（等长路径，policy 副本，只替换 `Popen`）：**
   - gate v10 用真实 init draft 做 init，再用真实 T8 决定 JSON 的五项 evidence v1 字段 open control-upload。runner v4 走到 `ssh.exe`、`shell=False` 的 `Popen`，留下 4 个控制记录，然后 close。
   - 换一份新的副本，plan 只改 ledger 指向副本，重新 init，登记合成的 control PASS，再 open batch-extract。真实 driver 的 `validate_plan` 给出 cutoff 22:55。runner 走到 worker 的 `ssh.exe` `Popen`，`worker_argv.json` 和捕获到的 argv 一致；close 之后条目重新上锁。
   - 真实 policy、plan 和 ledger 头都没有变，临时目录已删除。
8. **表述：** 请求把规划量（约 6,707 s）、无门禁上界（45,600 s）和完整上界（117,600 s）分开写了，也写明 cutoff 之后可能留下 `NOT_STARTED`、部分完成时 fail-closed、要由用户决定。三个 canonical 格式失败在准备报告里如实披露，文件都保留了。

## Non-blocking（只记清单）

1. 请求第 95 行写着“running=false 时五个共存字段全为 null”，和 gate v10 一致。正式批准时如果 T8 还在跑，就按 running=true 填五项。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。会话不是 fresh，延续之前的 Claude 会话。

**实际运行：** Windows Python 3.9 `-I -B`，在我的 scratchpad 里运行。内容包括：manifest 和 SHA 比对、ledger 和规划比对、driver v13 时钟校验、两个校验器的 CLI、gate v10 + runner v4 + driver v13 的等长路径走查（临时目录在 `aris-handoff/test-evidence/` 下，已删除）。

**写入：** 只有这份回复。

**没有做：** 没有连接服务器，没有改真实 policy 或 ledger，没有读 DB、地图、mini、数组或排除文件，没有用 GPU。
