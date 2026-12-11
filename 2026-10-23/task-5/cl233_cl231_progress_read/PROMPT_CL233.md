# CL233 CL231 进度只读（241）

背景：CL231 的 R-own 于 13:36:29 在 241 GPU1 启动，到 19:00 仍无 run.rc（见 REPORT_CL232）。本次只确认它是在推进还是停住，不做任何处理。

规则（照 CL213/CL232 只读规则）：先 `nvidia-smi`；SSH 加 `-o BatchMode=yes`，每次读取登记 ssh_log；只读文件和进程状态，不写远端、不发信号、不改文件；不碰 `nvidia-cuda-mps-server` 及任何其他进程；不连 243；不读任何标签、结果或输出 CSV 的内容；不使用多代理编排。

只做以下三项读取，不加别的：
1. `cat /home/thsxw/cl131/policy_real_cl231/logs/own.timing.json`，全文原样贴出。
2. `tail -n 30 /home/thsxw/cl131/policy_real_cl231/logs/own.stderr`，原样贴出（stdout 不读）。
3. `ps -o pid,stat,etime,time,%cpu,args -p 699474`，间隔约 5 分钟读两次，报告两次 TIME（累计 CPU 时间）的差值。若 699474 已不存在，改读 `driver.status` 和 `run.rc` 并原样贴出。

报告内容：
- 三项原文；
- timing.json 最后一个阶段的名称、elapsed_s 和文件修改时间；
- 一句事实判断：是否仍在推进（最后阶段之后 CPU 时间是否在增加）。

不判断原因，不估计结束时间，不处理异常，不重启。报告用中文，写到本地 `cl233_cl231_progress_read/REPORT_CL233.md`，附 SHA256 清单。
