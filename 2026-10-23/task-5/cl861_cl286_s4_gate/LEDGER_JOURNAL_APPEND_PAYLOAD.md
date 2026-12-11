# CL861 bookkeeping payload
Ledger: https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit
Journal: https://docs.google.com/document/d/13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk/edit

Journal prefix: 144. after the verified prior backfill.

2026-12-01 17:38:35（UTC+08）CL861：CL849 S4 本地验证审查；GATE_CL861_CL849_S4.md，SHA-256 da542d2a3e0312f78d76e827e1b1a793edb32a1de7c4b043493edaad0a0b4eba。
- 接受 S4 的完整本地新增单元验证：独立核对 66 项匹配、退出码 0、四类状态、六次真实硬链接、加载身份和运行前 pin。保存的 623 项保全比较零差异；67 项产物清单摘要与大小一致。候选整体尚未验收，原 Windows 拒绝来源仍未确定。
- 发现权限证据整理错误：PERMISSION.json 的 request 误指向扫描器生成调用。已依据原始会话片段按实际执行语法与 call_id 重建，确认真实 require_escalated 请求及成功返回配对；PERMISSION_RECONSTRUCTED.json SHA c6354bedc38e399576f28276c3255dbf783e33f6e4f6d01e3a5fa70e27704791。原件保留，无需重跑候选。
- S5 补充已备妥、未派发：SUPPLEMENT_CL849_S5_LOCAL_REGRESSION.md，SHA-256 ee47049124a2525c75ebc6fb9082c14980f50b6bf154eede0dcc9657f294603f。恢复剩余本机历史矩阵、跨代比较、故障与回执检查及候选根比对；候选与判据不变，首个非预期不匹配即停。远端 F4 与主模块见证仍未恢复。
- 文件位于 D:\Codex\2026-10-23\task-5\cl861_cl286_s4_gate；审查记录 16 项、S5 20 项最终 PASS，访问与版本检查零拒绝。审查方未运行候选或连接服务器；正式数据、日志与封存判断未读。
- 本轮审查工具问题：初稿引用标签及技能摘要绑定格式被门禁拦下，已修正；工作区外的 research-core 路径不能由该门禁绑定，改为如实记录直接读取和摘要核对，其他技能仍绑定。原拒绝稿与回执保留。CL860 前轮台账和日志已按负责人明确批准补写并回读确认。


