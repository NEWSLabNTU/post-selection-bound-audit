# CL1012 放行前交付：31 槽 Wayformer nuPlan 第一轮
Tier 1 - 到此只备审查；隔离演练可复做，不启动正式阶段。
Action: none

## 0 前提与范围
派发摘要、PASS 回执与批准范围已核。16:07 台北主机读数：241 /home 可用 1,943,110,352,896 B、MemAvailable 96,527,332 kB；PC 日志只核元数据，388,831 B，原件未复制。CL1010 冻结文件未改。无真实打分、真值、正式日志写入或生产启动。未占用 GPU。 [C01][C02]

## 1 验收结果
- F1/F2：从 S05 原行生成切点 19、44。P7.10 与 P8 使用同一组切点；P7.10 单列 L=0，P8 保留原仅报告正档口径。241 对实际特征 eval_windows.csv 的 L_w 只做无标签计数：零档 1,000，正档 655/636/624，与登记一致；只把第一切点改为相邻整数时变成 680/611/624，核对拒绝。P8 的旧分档也被拒。[C03][C04][C05][C06][C07]
- F3：正常拟合先查完三条预留再建 fits。只把 additive 的预留偏移加一字节时，退出 1，未建 fits、未打开拟合表。[C08][C09]
- F4/F6：两份正式同入口包装用 20 窗、五折五层在 241 CPU 跑通。own、additive、loso_mean 产出报告，12 次公共文件比较全部逐字节相同。原 own 摘要错时补跑被拒。另让 additive 在隔离演练退出 17，包装保留 17；再用新目录单独补跑 additive，原 own 摘要不变，六文件逐字节相同。[C08][C10][C11][C12][C13]
- F5：包装校验运行清单及日志副本；故意给错日志 SHA 时不创建转换输出。正常转换和拟合记录首次打开成功的带时间戳行；EXIT 记录起止时间与原返回码。当前 Python 异常类负例的 EXIT 首行是 Traceback 标头，完整具体错误仍在同一次 stdout.ts.log，不能只用 EXIT 摘要判断原因。正式 detach 与 GPU1 卡规则按 CL231 固定 GPU1 实现，本轮未挂起正式包装、未在 GPU 上实跑。当正式独立批准后才按流程把 PC 记录的确切副本传输到服务器。[C08][C14][C15][C16]
- F7：同一个隔离 CPU 探针走非演练分支，不加故障参数时拒于 GPU1 配置；只加 fake_fail_mode=additive 时提前明确拒于注入规则。两个调用都不创建输出目录。[C08][C17]

## 2 交付与复核
- 新运行清单 CL1012_RUNTIME_SHA256.txt、运行包 CL1012_RUNTIME.tar.gz、入口 wrap_convert_241_r2.sh 与 wrap_fit_241_r2.sh、逐文件差异 DIFF_CL1012_ACTIVE_FROM_ORIGINAL.patch。仅这两个 r2 包装属于本次演练调用口径；保存在包内的旧草稿不要作为入口。[C14][C16][C18][C19][C20]
- ACCEPTANCE_CL1012_r5.md 在第一次运行前核验，运行包逐项 47/47；原始 241 记录 6806（stdout、stderr、meta、request）。DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1012_r2.md 只更新首次打开及退出取证口径，不追加正式访问记录。[C08][C21][C22][C23]
- 验收计划历史保留 r2/r4 的 REFUSE；修订只补范围、表头、快照反例及 F7 对照句的证据标签，未变更原判据。工作范围人工核对：本机新增候选文件；241 一次状态读取和一次隔离演练、F2 仅无标签特征读。未对原文件做删除、覆盖或服务器进程处置。不将本件当作正式 WALK/EVIDENCE 或启动许可。[C01][C02][C08][C21]

```claims
C01 | sha | cl1012_wf31_round1_prelaunch/DISPATCH_CL1012_WF31_PRERELEASE_FIXES.md | 4a501d94ea03cdfe2097aa4dad06d657701cfb3df7aea15e9a5ca3008e79727e
C02 | line | cl131_post_seed2_tools/phase_b/ssh_log/6801_10.4.42.241/stdout.txt | 6 | contains "MemAvailable"
C03 | line | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/stdout.txt | 52 | contains "WF31_F1_REGISTERED_CUTS"
C04 | line | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/stdout.txt | 53 | contains "(1000, 655, 636, 624)"
C05 | line | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/stdout.txt | 54 | contains "(1000, 680, 611, 624)"
C06 | line | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/stdout.txt | 88 | contains "WF31_REPORT_BINS report_P7.json"
C07 | line | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/stdout.txt | 90 | contains "WF31_F1_STALE_P8_REFUSED"
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/stdout.txt | 6559d155e3aff3abdd48f04966bdc5587dcd0907abe35919abde767f8677cb9c
C09 | line | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/stdout.txt | 77 | contains "WF31_EXIT_RECORD F3_bad_additive_reservation"
C10 | line | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/stdout.txt | 87 | contains "WF31_SHARED_FILES_PASS 12"
C11 | line | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/stdout.txt | 95 | contains "WF31_EXIT_RECORD F4_wrong_own"
C12 | line | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/stdout.txt | 100 | contains "WF31_TEST_ADDITIVE_ERROR"
C13 | line | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/stdout.txt | 109 | contains "WF31_SHARED_FILES_PASS 6"
C14 | sha | wayformer_posttraining_ports/policy31/cl1012_r1/stage_wrapper_r2.py | 0fcf0067102e911b9d6f97ed9413cf2106ac9ccb87198616f459345d4af7f020
C15 | line | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/stdout.txt | 62 | contains "WF31_EXIT_RECORD F5_wrong_snapshot"
C16 | sha | wayformer_posttraining_ports/policy31/cl1012_r1/wrap_fit_241_r2.sh | 5da520baad8d32fc4d3b20b3136717c6dfdd4472c28a615802740e0bc0aba5a1
C17 | line | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/stdout.txt | 73 | contains "fake_fail_mode forbidden outside rehearsal output root"
C18 | sha | wayformer_posttraining_ports/policy31/cl1012_r1/CL1012_RUNTIME_SHA256.txt | cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49
C19 | sha | wayformer_posttraining_ports/policy31/cl1012_r1/DIFF_CL1012_ACTIVE_FROM_ORIGINAL.patch | 088b49c18aba5af6589cf90055c55e7ebe720241e733326642af2e9f905600d9
C20 | sha | wayformer_posttraining_ports/policy31/cl1012_r1/wrap_convert_241_r2.sh | cdfc2013ceed5eb3828603926de3958cd6b13aa0c0a24c2af9964cbac8ba2d60
C21 | sha | wayformer_posttraining_ports/policy31/cl1012_r1/ACCEPTANCE_CL1012_r5.md | 950d34d8b3896901acd16733962c9abf516aaa7791df6f5c373fc92aba8dc96a
C22 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6806_10.4.42.241/meta.json | de0b7fe9f41ae5ad3be6c345e588ea865bd41508f754c41d9720a7c78245b0dd
C23 | sha | wayformer_posttraining_ports/policy31/cl1012_r1/DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1012_r2.md | 5b96470fb17339ffffaf9553b9e82516199d298447c8b706a0215bc7e35a8cb4
```
