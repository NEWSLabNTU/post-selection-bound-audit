# CL286：适用说明 02 第 2 版接收时的检索越界停止报告

补充文件 NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md 的 SHA-256 与派发值相符：60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185。其引用的核对纪律 v3 文件也已读取，摘要相符：e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9。

发生了本会话自身的检索范围错误。本应先在已点名范围内阅读 v3，我却把读取 v3 与寻找“适用说明 01”的文件名查询并行安排，其中 rg --files 从整个 task-5 根目录递归枚举，只有文件名 glob 和一个排除目录，没有限定到派发点名的目录。该命令执行于接收本补充之后；不以“不追溯”说明免责。尚未定位或读取适用说明 01，也没有继续寻找。

核对纪律 v3 第 13 条要求：“不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做递归检索或遍历。”并要求发现越界后“立即停下，列出每一次越界的命令、范围、输出里出现了什么，写进报告，由审查方裁定是否需要登记。”据此停下，不把本次越界归类为可自行修正重试的工具自检失败。

本次越界命令共一条：下列复合命令中的 rg --files 段。前半段 Get-ChildItem 只列出已点名补充所在目录的直接文件名，其范围本身没有越界。

工作目录：D:\Codex\2026-10-23\task-5

    Get-ChildItem -LiteralPath '.\cl534_server_first_and_three_rulings' -File | Select-Object Name; rg --files -g '*NOTE*01*' -g '*NONRETRO*' -g '*NON_RETRO*' -g '*note*01*' -g '!cl286_noise_controls_execution/amendment04_work/**'

rg --files 返回的 13 条文件路径原样列出如下：

    cl190_backup_increment\verify\task-5\cl96_g2_preflight_tool\APPROVAL_NOTE_0001_own_session_sshd_supplement.md
    cl190_backup_increment\verify\task-5\cl96_g2_preflight_tool\APPROVAL_NOTE_0001_external_unknown_exception.md
    cl190_backup_increment\verify\task-5\cl98_server_test_d0_tools\APPROVAL_NOTE_CL_v0_98_T4T6_status_read01.md
    cl186_code_backup_repo\verify\task-5\cl98_server_test_d0_tools\APPROVAL_NOTE_CL_v0_98_T4T6_status_read01.md
    cl186_code_backup_repo\verify\task-5\cl96_g2_preflight_tool\APPROVAL_NOTE_0001_own_session_sshd_supplement.md
    cl186_code_backup_repo\verify\task-5\cl96_g2_preflight_tool\APPROVAL_NOTE_0001_external_unknown_exception.md
    cl186_code_backup_repo\repo\task-5\cl98_server_test_d0_tools\APPROVAL_NOTE_CL_v0_98_T4T6_status_read01.md
    cl186_code_backup_repo\repo\task-5\cl96_g2_preflight_tool\APPROVAL_NOTE_0001_own_session_sshd_supplement.md
    cl186_code_backup_repo\repo\task-5\cl96_g2_preflight_tool\APPROVAL_NOTE_0001_external_unknown_exception.md
    cl417_exposure_retraining\checks\20261122_cl526\records\finish_note\frozen_note_facts_01.txt
    cl96_g2_preflight_tool\APPROVAL_NOTE_0001_own_session_sshd_supplement.md
    cl96_g2_preflight_tool\APPROVAL_NOTE_0001_external_unknown_exception.md
    cl98_server_test_d0_tools\APPROVAL_NOTE_CL_v0_98_T4T6_status_read01.md

同一工具输出的 Get-ChildItem 部分列出四个直接文件名：NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md、RULING_CL417_HARNESS_V2.md、RULING_CL447_WATCH_V8.md、RULING_CL471_SERVER_FIRST.md。除点名的 NOTE 文件外，未打开这三份裁定。

命令返回码为 0。显示的是路径和文件名，没有显示这些命中文件的正文、真值或数值；这是对工具输出的限定描述。rg --files 是文件名枚举，但本轮没有操作系统级打开审计，不能凭输出宣称对整个递归遍历期间打开过的所有文件完成了审计。明确的不当范围是 task-5 的递归遍历，而不是只把返回的 13 个命中文件当成全部遍历范围。

本轮未连接服务器、未启动任何演练、未改变既有进程、候选、报告或正式访问日志。修订 08 报告保持原交付字节；本补充不授权重跑此前演练。

补充的前瞻性安排已读到：只读诊断到目标服务器、首条 nvidia-smi；会启动替身进程或改变状态的演练留在本机隔离环境；依赖外部命令的本机结论配目标服务器同命令只读确认。只有 B 节四项同时满足的工具自身问题才可另存修正并仅重跑一次；涉及交付物、远端状态、身份、真值、数值等仍停下。本报告不是恢复执行许可。

请审查方裁定此次范围越界是否需要登记，以及是否可继续应用本补充。为报告与强制命令扫描，只读取本会话已经确定的单个日志文件，未对其他任务目录追加检索或读取命中文件。
