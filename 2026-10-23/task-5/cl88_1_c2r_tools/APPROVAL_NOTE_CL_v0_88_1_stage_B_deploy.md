# 批准附言：CL v0.88.1 阶段 B（deploy；一次调用、一次 SSH）

批准时间：2026-10-30 17:00（UTC+08:00）。批准人：用户（研究负责人）。

本附言是部署批准，另存为新文件；不覆盖、不改动待部署的本地实施批准附言 `APPROVAL_NOTE_CL_v0_88_1.md`（96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a，已被新记录与新配置绑定）。

绑定对象：
- 交付报告 `cl88_1_c2r_tools\REPORT.md`，SHA-256 `03ade3eba122c874ba2e3f57b2a1cf10d0f57f09ea211853012ec7d3e170e1af`（§4 的工具版本；§4 中 deploy 模式 stdin SHA 为 `e3de8e32fe37fcdb8777d2cab2cf307daf9957e3f593702255205d886424215a`）；
- 本地实施批准附言 96b4d6fa…、裁定记录 `RULING_2026-10-30_1519_dev_exception_rebind.md` e32b7f16…、提示 `PROMPT_CL_v0_88_1_c2_recovery_local.md` e2c1d50c…。

冲突时以本附言为准。

## 用户原文（逐字）

批准 CL v0.88.1 阶段 B：deploy
本次批准仅调用一次 deploy、进行一次 SSH，绑定报告 §4 的工具版本。SSH 前重新生成并核对 deploy 的 stdin SHA，必须为：
e3de8e32fe37fcdb8777d2cab2cf307daf9957e3f593702255205d886424215a
写域仅为 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/ 下这三个新文件，依次排他创建：

1. APPROVAL_NOTE_CL_v0_88_1.md，4,675 B
SHA256：96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a
2. RESUME_EXCEPTION_RULING_dev-v1_c2r.json，6,035 B
SHA256：8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224
3. serial_config_c2r_v4_1.json，109,118 B
SHA256：0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2

执行约束：

* SSH 前完成本地绑定和历史核验，并由你在执行会话确认其他会话／闲置终端已处理、VPN 已连接。我不代替你声明这些已完成。
* 远端按报告的七项写前判据执行，全部成立才写入；三个目标任一个已存在即停止。代码目录只核对、不写入。
* 每个文件写后核全 SHA、大小及 0444 权限。部分写入失败、255、超时或结果不明，保留现场、报告后停，不重试、不删除、不补齐。
* 不跑 start_problems，不预检、不启动驱动、不轮询。成功也只说明三文件部署完成，不说明 50 项预检通过。
* 交部署报告及原始证据后停止，列清写前结果、实际写入文件、SHA、权限、退出码与终态。

这次部署批准另存新附言，不能覆盖待部署的 96b4d6fa… 那份本地实施批准附言。 它已经被新记录和配置绑定。
三项实现选择我接受：0002 无基线文件只记录；阶段计费量精确匹配快照作为保守停止条件；deploy 与启动核对分开。另须保留两点准确措辞：顶层目录名检查并不验证 0002 run 内那些文件；“只记录、恒通过”的条目也不算独立验证证据。
WSL 中未走到的真实绑定／四闸通过分支，以及 reserve 后的真实外壳路径，继续列为未验证项，不妨碍这次三文件部署，但不能据此预批 launch。

## 审查方附注（非用户原文；与上文冲突以上文为准）

- 审查方已在设备上核对（17:0x）：REPORT.md §4 的 deploy stdin SHA 即 e3de8e32…；三个本地待部署文件大小与 SHA 同上文（附言 4,675 B；记录 `record\RESUME_EXCEPTION_RULING_dev-v1_c2r.json` 6,035 B；配置 `config\SERIAL_CONFIG_C2R_v4_1_B.json` 109,118 B，部署名为 serial_config_c2r_v4_1.json）。
- 报告 §5 所列七项写前判据：三目标不存在、代码目录 14 个文件不变、控制目录状态、顶层 24 名、载荷等于登记值、进程扫描、nvidia-smi。
- 本附言存于 `cl88_1_c2r_tools\` 顶层；运行器只按固定路径与 SHA 读取其登记文件，不对该目录做未登记条目检查，新增本文件不影响其历史核验（审查方读源码所得，执行方仍须在 SSH 前的本地核验中确认）。
- 部署证据目录按工具默认为 `cl88_1_c2r_tools\evidence\deploy\`。
