VERDICT: PASS

# Raw readback 执行绑定第十次跨家族复审

复审者为 Codex（OpenAI / GPT 家族），实现者为 Claude Opus 5.5（Anthropic）。这是已知跨家族复审，沿用原会话，非 fresh。

## BLOCKING

无。第九轮 B1 已关闭。重跑确认同一条目的第二次调用在 init 之前停止，第一份回读的终态及占用登记得到保留。init 未提交时，条目认领仍有效。

## NON-BLOCKING

**N1　预检留痕的措辞。** 修复说明及驱动文档称认领前的拒绝 “leave nothing behind”。实际会保留本次运行的日志。在 probe 和 VPN 已经被认领之后才遇到 policy、批准或最后一次新鲜度拒绝时，也会保留两个输入的 `USED_BY.json`。这不占用条目级 `INIT_CLAIM.json`，后续用新输入的合格调用可以继续。用批准预检拒绝补测确认了这一行为。建议把说明改为「不创建条目级认领，保留本地运行记录和已有输入认领」，维持既有输入复用门禁。此项只涉及本地留痕的说明。

## 四项专门判断

1. **上一轮 B1 已关闭。** 正式路径为 `A4_ACTIONS/<entry>/INIT_CLAIM.json`，从 v20 的 `ATTEMPT1` 父目录计算，与执行器版本和运行日志根目录无关。早查在 probe 和 VPN 认领前拒绝已有条目认领。即使两个调用都通过早查，最后一次新鲜度检查后的 `new_file(...)` 以 `xb` 独占创建，只有成功者能继续到 init。文件在 init 的拒绝、超时、中断及提交后报错路径均保留。父目录的创建没有占用 `ATTEMPT1`，真实 gate 和 runner 可正常创建各自记录。R5 的第二次调用没有 gate 步骤，两个新输入也没有被认领，第一次保留 `READBACK_PASS` 和 `RELEASED/COMPLETE`。R6 的第一次 init 未提交，第二次仍在认领处停止，目标保留 `LAUNCHED`。见 `execute_delegated_action_v10.py:491–504,578–595,648–661`、`a4_action_common_v20.py:497–503`、`POST_20261106_SHARED_GPU_V1/a4_action_wire_v3.py:79–81`。
2. **预检与一次性执行的边界正确。** 探针、VPN、policy、批准和最后一次新鲜度检查都先于条目级认领。R4 的探针拒绝没有触发 gate，随后用新输入完成回读。额外在 policy 副本上注入批准预检拒绝，第一次没有 gate 调用、policy 字节未变、没有条目认领。第二次用新 probe 和 VPN 走完唯一一条 gate/runner 调用链。每次运行的本地留痕及已使用的输入记录按 N1 保留。见 `execute_delegated_action_v10.py:583–659`、`test-evidence/Vt5j2whyf/x/`。
3. **路径长度合适，修复说明的更正与实测一致。** 对本次重跑的两棵树逐文件测量绝对路径，最长分别为 243 和 244 字符。按真实根目录及实际文件名计算，生产 readback 的 record-result 审计路径为 228 字符，条目认领为 181 字符，回传 prefix curve 为 217 字符。均低于这台机器使用的 260 字符上限。生产路径仅计算长度。
4. **修复说明列出的测试均有对应结果。** `EXECUTOR_V10_TEST_RESULT.json.txt` 中核对了两条交错调用、强制通过早查后的独占创建冲突、四条 init 故障、已完成条目的重复调用拒绝、两条 busy→clear、10 条 reconcile 故障、4 种 readback 结果、3 条占用预检、8 条时钟检查和 32 条 gate 矩阵。既有的中断、VPN、标签、复审绑定、探针、记录写入和最终检查也在结果内。`DRY_WALK_EXECUTOR_V10_RESULT.json.txt` 中有 A–H 和 R1–R6，其中 R5 与 R6 分别对应上一轮的交错 init 和未提交后再次 init。独占创建负例明确由 `FileExistsError` 拒绝。

## ARIS Phase 2.5 与实际重跑

- 请求、清单及清单内 44 个文件的 SHA-256 均匹配。三份计划和字段差异文件在 V7、V8、V9 间逐字节一致。固定批准段与模板一致，三条 readback 范围原文仍在，目标 pin 与本地已登记的 raw 启动一致。readback 保留 300 s 动作上限和 64 MiB 回传上限。
- v9 到 v10 的增量集中在本地条目认领与日志。v20 的授权、数据边界和 reconcile 条件沿用已审版本，训练种子、超参数、损失及 V0 对真实目标的评估沿用原绑定。R3 仍在 reconcile 提交后收到注入的 exit 2，并记录 `COMMITTED_RELEASED`。R2 仍在曲线验收失败时保留占用。
- Windows Python 3.9 `-B test_execute_delegated_action_v10.py` 退出 0，174 项通过，证据目录 `test-evidence/J7cb`。
- Windows Python 3.9 `-B dry_walk_executor_v10.py` 退出 0，A–H、R1–R6 通过，证据目录 `test-evidence/Hea1`。gate 和 runner 走真实入口，SSH `Popen` 与 VPN 转录使用注入。
- 本地批准预检拒绝补测退出 0，第一次调用无 gate 步骤且保留两个 `USED_BY.json`，第二次用新输入完成回读，证据目录 `test-evidence/Vt5j2whyf`。

本轮没有服务器连接、网络命令、真实 rasdial 或提权。真实 policy、预注册和合同的 SHA 前后相同。该复审结论仅适用于本次绑定。
