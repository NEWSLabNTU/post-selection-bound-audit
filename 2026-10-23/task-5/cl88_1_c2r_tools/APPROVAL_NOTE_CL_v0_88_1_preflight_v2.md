# 批准附言：CL v0.88.1 只读预检（preflight）v2

批准时间：2026-10-30 17:15（UTC+08:00）。批准人：用户（研究负责人）。

本附言取代同目录 `APPROVAL_NOTE_CL_v0_88_1_preflight.md`（887e3725218c029c4256e432e8bfe469cda65ecb8830a31d5f3562ebe52162cf，17:11 只含批准行，未派发、未使用，原样保留）。以本 v2 为准。不覆盖、不改动 `APPROVAL_NOTE_CL_v0_88_1.md`（96b4d6fa…）与 `APPROVAL_NOTE_CL_v0_88_1_stage_B_deploy.md`（c583fb6d…）。

绑定对象：
- 交付报告 `cl88_1_c2r_tools\REPORT.md` 03ade3eba122c874ba2e3f57b2a1cf10d0f57f09ea211853012ec7d3e170e1af（§4 工具版本）；
- 部署报告 `cl88_1_c2r_tools\STAGE_B_DEPLOY_REPORT.md` cb402d0039bce975109a1994b14e8af20281c73811c6f8e6ce0b65fffd0c92d3。

冲突时以本附言为准。

## 用户原文（逐字）

批准 CL v0.88.1 只读预检：preflight
本次仅批准一次 preflight、一次只读 SSH，使用已交付的工具版本。SSH 前重新生成 stdin，全 SHA 必须为：
19fb7173f0a07e44d62fa74621acb3397a35d5c30c3e630a7d9543ccbd2e78c1
执行边界：

* 先完成本地绑定和历史核验，再由你在执行会话确认其他会话／闲置终端已处理、VPN 已连接。
* 可实跑只读 start_problems，逐项报告 50 项结果，区分成立、不成立、只记录项；不得把恒通过的记录项算成独立验证证据。
* 重点列出 171 个服务器绑定文件的核对结果、启动核对返回值，以及四闸的当次输入、计算值和界限，不只报总通过数。
* 内存读数注明服务器时间，累计量与快照分开；缺失如实记，不据此自动放行启动。
* 不写服务器文件、不启动驱动、不轮询。失败、255、超时或结果不明，保存证据、报告后停，不重试。成功也交报告后停，launch 另批。

## 审查方附注（非用户原文；与上文冲突以上文为准）

- 「171 个服务器绑定文件」与 `REPORT.md` 第 169 行（`bound_files_present_and_equal`：171 个服务器绑定，两条 provenance 移除）及部署报告第 20 行一致；WSL 演练中不成立的 138 项是其中夹具不存在的子集。
- 审查方已核：驱动中唯一的 mkdir 在 run_entry（第 1294 行），`start_problems` 不写文件。
- 17:15 时 `evidence\` 下尚无 preflight 目录，即 887e3725… 版未被使用。
