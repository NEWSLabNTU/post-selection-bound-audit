VERDICT: PASS（D0 汇总结果验收；V0 汇总可以提交用户批准，0 blocking）

本 PASS 不授权 V0 动作，V0 仍需用户单独批准。

## D0 结果（逐项核对原件）

- `SUMMARY.json`：status 为 PASS，ssh_exit 为 0，retry 和 cleanup 均为 false，hold 未释放。stderr.bin 为 0 B，stdout.bin 为 470,318 B。
- 回传的 inputs 和 targets manifest SHA 分别为 `0dfa31ca…` 和 `7599810f…`，与预计文件逐字节相同。inputs 覆盖 174 个父日志、60,830 条记录。summary 中 `A_future_read` 和 `B_access` 均为 false。finalization receipt 写明 `same_filesystem_hardlink_without_array_read`，output 位于本线根目录下的 `a4_roles_d0_20261106_v1/D0`。
- 真实 policy（`3de6b9b8…`）中，该条目为 PASS，`attempts_started` 为 1，`execution_forbidden` 为 true，active 字段为 null，`role_store` 记录的是上述根目录和两个 SHA。预注册为 `d9d617a7…`，没有变化。
- 过程中出现两处偏离原方案的情况，都已留档并合规：
  1. 第一次检查 VPN 时显示 No connections，按批准执行了一次不带账号密码的 `rasdial NEWSLAB442`，随后确认已连接。
  2. 时钟测量第一次没有成功，用户另行批准第二次测量（原文已存档）后，第二次合格。
- 吞吐参考：本地往返 6.3 s，其中远端约 3.8 s，上行 716 KB、下行 470 KB。这与 R 所假设的 256 KiB/s 不冲突，但样本只有一次。

## V0 汇总：我自己走了真实入口

脚本为 `claude_walk_v0_aggregate_v2.py`（`8da0e0644668f8b0d43fbd85afe55261a58b3127c0804c4a068445b5158252d4`）。做法是把真实的 V0 plan 草案（`5ae0308d…`）复制一份，在副本里把状态改为 READY、填入 1,800 s 和 2 MiB，再依次走真实 gate v2 的 init 和 open、真实 runner v2，最后用注入的 SSH Popen 代替真实连接。结果如下：

- Popen 被调用 1 次，`shell=False`；远端根目录为 `a4_roles_v0_20261106_v1`，role 为 V0。
- payload 为 561,752 B，共 415 个文件，SHA 与 plan 逐一相符。
- 超时设置与 D0 相同：1,800 / 1,825 / 1,868 / 1,911 s。
- close 后条目重新上锁，真实 policy 前后字节不变。
- 预计 manifest SHA 为 inputs `611ac7f0…`、targets `c2ffb3d8…`，记录数应为 133 个父日志、78,437 条。

限额与 D0 相同：`action_seconds=1800`，`return_bytes=2097152`，`output_bytes=null`。V0 的两份 manifest 共 234 KB，比 D0 小。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。只读了本地文件，走查只在副本和临时目录中进行，临时目录已删除。没有连接服务器。
