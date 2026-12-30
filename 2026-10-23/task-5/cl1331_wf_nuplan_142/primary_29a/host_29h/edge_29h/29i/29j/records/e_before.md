# 29J 仅修辅助变量冲突

首次命令和输出保留在 first_stop_29j.json 的 steps[2]。PowerShell 不区分变量名大小写，诊断原值见 diagnosis_29j.txt。原命令在赋值阶段因 Host 为 Constant, AllScope 而退出，未进入摘要读取。统筹在本轮仅解除该点。保留原始命令，source_lookup_v2.ps1 只改定义处与文件数组中对同一辅助变量的引用。名单、命令正文、判据和范围均照旧。末尾 Test-Path 只观察本次记录目录，保留首错后该目录已在。只执行新版一次，保存返回及退出状态。未涉及安装、研究对象或权限。
