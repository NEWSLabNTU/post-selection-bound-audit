# CL286 preflight status — 等待许可，未运行正式预检

Recorded 2026-11-19T20:27:12.216927+08:00.
19:16 裁定规定在收到许可依据及 rho_D/st/ts 区间前停下。cross_permitted = null；旧 [5,2915] 作废。本文件不是正式预检通过报告，也不是开始真值的许可。

| M2 | 本机 / 241 正式状态 | 已完成的合成验证 |
|---|---|---|
| a. 认证、导入、prepare、封存、八闸 | 未执行：等待许可依据 | Fixture 通过; see ACCEPTANCE.json / native Windows M5 evidence |
| b. U32/T1/配对/许可/SHA 结构 | 未执行：等待许可依据 | Fixture 通过; see ACCEPTANCE.json / native Windows M5 evidence |
| c. 全部分片解码 | 未执行：等待许可依据 | Fixture 通过; see ACCEPTANCE.json / native Windows M5 evidence |
| d. 另一种子 S0 的合成 J0 一致性 | 未执行：等待许可依据 | Fixture 通过; see ACCEPTANCE.json / native Windows M5 evidence |
| e. h5py toy 句柄与 pread | 未执行：等待许可依据 | Fixture 通过; see ACCEPTANCE.json / native Windows M5 evidence |
| f. CL167/CL168 模块同一性 | 未执行：等待许可依据 | Fixture 通过; see ACCEPTANCE.json / native Windows M5 evidence |
| g. 容量、inode、可写性 | 未执行：等待许可依据 | Fixture 通过; see ACCEPTANCE.json / native Windows M5 evidence |
| h. 完整规模合成彩排 | 未执行：等待许可依据 | Fixture 通过; see ACCEPTANCE.json / native Windows M5 evidence |
| i. 真实 SSH 与日志握手 | 未执行：等待许可依据 | Fixture 通过; see ACCEPTANCE.json / native Windows M5 evidence |
| j. 电源与睡眠 | 未执行：等待许可依据 | Fixture 通过; see ACCEPTANCE.json / native Windows M5 evidence |

合成夹具不是正式 2,915/2,455 窗输入：只有 7/6 窗，测试空间门为 0；生产门保留 1,000,000,000,000 字节。真实 SSH 只用于命名元数据核验与部署，未用于启动正式预检。正式日志没有追加；合成日志使用独立临时文件。

## Fixture-only resource observations

| Role | Status | Seconds | Peak RSS bytes | Written bytes |
|---|---|---:|---:|---:|
| A1 | completed | 6.927380 | 59043840 | 7614 |
| B1 | completed | 4.935736 | 59043840 | 21367 |
| C1 | stopped | 5.258344 | 59043840 | 5005 |
| CL168 | stopped | 3.309927 | 59043840 | 0 |
| baseline | completed | 4.276154 | 58847232 | 15298 |

这些仅是小型夹具时长，不能外推正式运行。完整规模彩排时长、峰值资源、写盘量及 15 次访问全程时长估计均为 **待实测 / 不可用**。若将来合成 CL152/CL168 触发允许的写前停止，记录停止并将完整估计标为不可用，不绕过。

未来彩排保留文件清单位于 241 preflight_runs/<id>/rehearsal/FILES_FOR_LATER_DELETION.json；输出不取回本机。训练计时每 5 秒检查一次，epoch 超过 30 分钟则停本任务的彩排，不触碰训练进程。

电源条件：桌面及服务器保持供电和稳定网络；运行期间不睡眠、休眠、重启或关闭控制端；不要依赖断网后自动恢复。电源查询只读，不改设置。预检应保留 desktop.json 和握手中的摘要。

Fixture evidence: `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment02_checks\ACCEPTANCE.json` — `20785bbbd32808e14c585f696db69e246de7e2e004db0cd607e5d8abeaa198f1`.
Code freeze: `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_02.md` — `5711e3736cbe2147aa46e6e670109d6908621b516ea49e532d3331efe104b0e3`.
