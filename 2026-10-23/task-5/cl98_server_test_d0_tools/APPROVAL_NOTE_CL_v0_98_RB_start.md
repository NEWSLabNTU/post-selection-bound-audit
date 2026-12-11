# 审批记录：CL v0.98 A（T8 checkpoint CPU 读回）启动

- 时间：2026-11-03 13:23（UTC+08:00）。记录人：审查方。用户原文逐字照录如下。
- 审查方已核：FINAL_SHA_WK.txt＝6fb506e326afcc2498566013a979032391036a566d78ee4ee29e685f9e75c5c2；RB_EXECUTION_REQUEST_DRAFT.md＝2fd10ca2e6381e35ffd902b24810e3f9b870a2b767fcbb7994e741c0e14082d5；runner_common_cl98.py＝651a01377a6fa9b584f564a1fcefbcf8d6ce5c83481d07f80c04d11949bf8303。
- 本记录不批准：A 的状态读取（另批）、B 的启动或状态读取。

## 原文

批准 A 启动；B 暂不启动。
72 个交付文件的 SHA 已逐项核对，A 的 epoch 修复正确。它使用 CPU 加载 checkpoint，先核输入，结果写入独立目录，不修改 T8 原产物。
发给执行方的审批原文：
批准 CL v0.98：T8 读回作业启动。按 tpack_wk\RB_EXECUTION_REQUEST_DRAFT.md（SHA-256：2fd10ca2e6381e35ffd902b24810e3f9b870a2b767fcbb7994e741c0e14082d5），启动 stdin：e9a83ca0425c18752541c7d4e0e919320531cd9adb56ce4abb591eaee5488ca7。交付清单 SHA-256：6fb506e326afcc2498566013a979032391036a566d78ee4ee29e685f9e75c5c2；公共 runner SHA-256：651a01377a6fa9b584f564a1fcefbcf8d6ce5c83481d07f80c04d11949bf8303。先核绑定、本机列示，干净后由我确认现场再发一次；仅一次启动 SSH，不重试、不重连、不发信号、不清理，状态不明就停。B 暂不启动。
工具的准确确认原文只有这一句：
批准 CL v0.98：T8 读回作业启动
验收时补充说明一处： A 的代码已屏蔽 CUDA，但 GPU 查询失败或采样为零时，程序仍可能显示 completed。到时如实报告采样情况，不把“未观测到 GPU 进程”写成已充分观测；这不否定 CPU 读回本身，也不值得为此重打包。
A 的状态读取仍另批。等 A 终态和读回结果核验后再审 B；等待超时不代表 A 的子进程已退出，不能据此启动 B。你提的 B 内存分支和三项口径我会在 B 的执行申请里一起裁定，不拖住 A。
