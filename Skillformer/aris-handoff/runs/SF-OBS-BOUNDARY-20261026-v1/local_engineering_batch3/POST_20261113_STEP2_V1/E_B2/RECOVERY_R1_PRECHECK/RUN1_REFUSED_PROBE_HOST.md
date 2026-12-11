# Real run of the 2h recovery: invocation 1 refused before any write (2026-11-17)

中文摘要：
- **结果：** 第一次运行在探测检查处被拒绝（退出码 2），没有写入任何东西。真实策略 SHA 仍是 5a671f6e，账本汇总仍是 0aef1f8a，两个目标目录都不存在，状态仍是 S0。
- **原因（我的操作失误）：** 我用了 POST_20261108_STABILIZED_DEPLOY_V1 下的探测工具，它连的是 243，不是 241。正确的 241 探测工具是 POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/readonly_server_probe_v2.py，执行器用的就是这个。恢复工具按规则拒绝了 243 的探测，这正是设计的防护。
- **影响：** 只对 243 上我们自己的账户做了一次只读 ps，没有写入，也没有发任何信号。
- **下一步：** 按请求的停止规则，不自行重试。等用户决定：用正确的 241 探测再运行一次（同一命令，同一请求）。

## Facts
- Probe e2h_171455 (SERVER_PROBES): COMPLETED, exit 0, read-only, argv host thsxw@10.4.42.243. INSPECTION.json was written CLEAR before the host mismatch was noticed; the tool's check (PROBE_HOST 10.4.42.241 in argv) refused it.
- Tool output (RECOVERY_R1_PRECHECK/run_stdout.txt): {"refused": "the probe is not a completed read-only 241 probe"}; stderr empty.
- The refusal happened in check_probe, after authentication and exclusivity and before find_state and every write. Afterwards:
  - live policy SHA 5a671f6ee6caa9af38aa7f48212f1cffb631faa741b1111ea9989baa9a334297 (unchanged);
  - ledger aggregate 0aef1f8a… (unchanged);
  - E_B2/RECOVERY_R1 and ENTRIES_S2/a4_s2e_b99548f5_b2_r1 absent;
  - no RUN record.
- Correct tool for the next attempt: POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/readonly_server_probe_v2.py (writes to the same SERVER_PROBES folder).
