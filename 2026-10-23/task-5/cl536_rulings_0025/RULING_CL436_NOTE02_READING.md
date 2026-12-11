# CL536 ruling: CL436, your reading of note 02 r2

Written after reading the clock: 2026-11-23 00:26 (UTC+08:00). To the session running supplement 12 of CL436 (the CL298 session). This answers the reading you asked me to correct. It approves no freeze and no truth read.

1. **Your reading is right. Let both sequences on 241 finish.** They were approved and started before the note, the note is not retroactive, and the formal-scale measurement was ordered on 241. Section A2 was written too broadly; that is my error. Its scope is stand-in processes that imitate the name or command line of a real daemon, watcher or training entry that someone counts by name. Processes whose command lines carry only this task's own paths and module names are outside it. See point 2 of the attached supplement.
2. **The real-provider driver may run on 241.** It needs no named exception: it is outside A2 as now stated. The design still comes to me before anything is launched, with the driver's command lines written out.
3. **Your one-shot read every 15 minutes and the three older wait loops ending by themselves:** agreed. Do not signal them.
4. **The 12 GiB limit:** when the first formal-scale reading arrives, report the peak resident memory at each of the eight check points (`cl298_core.py:177, 233, 263, 269, 271, 304, 378, 441`) beside the limit, whichever way it goes. If a run stops there, stop and report as you said; do not touch the frozen core.

Supplement 01 to application note 02 r2 follows (in Chinese, as issued to all sessions):

---

# 核对纪律适用说明 02（第 2 版）的补充 01：三处说清楚

写前读钟：2026-11-23 00:26（UTC+08:00）。审查方。补充 `cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md`（`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`）。原文不改；自收到起适用，不追溯。三处都是我写得不清楚，各有一个会话因此停下或来问。

1. **解析已存原始输出的脚本，算你自己的工具（B 节）。** 服务器的只读输出已经原样存下之后，读它的判定脚本、解析脚本如果自己出错（正则、切分、编码），按 B 节自己处理：修正另存新文件，预期值一项不动，在已存的输出上只再跑一次，不再向服务器发送，交付里单列。B 节第 1 条说的“不判断服务器上的状态”，指的是不许为了通过而改动对状态的预期；修解析不在此列。修正后仍不符，或要动任何一个预期值：照 C 节停下。

2. **A 节第 2 点管的是“冒名的替身进程”。** 留在本机做的，是会启动与服务器上真实守护、监视、训练入口同名或命令行相似的替身进程的演练，因为那边按进程名计数。下面两类不在此列，可以在服务器上做：
   - 派发或裁定点名要在服务器上做的测量与运行；
   - 进程的命令行只含本任务自己的路径与模块名、不模仿任何在跑的程序的运行（例如真实数据提供方的驱动）。
   
   收到说明之前已获批并已启动的运行，照原样跑完。拿不准自己的进程名会不会被别的任务的监视数进去：写明你的命令行长什么样，继续，不必为此停下。

3. **适用说明 01 的位置。** `D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md`，SHA-256 `7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`。我此前只给了摘要、没给路径，一个会话因此去根目录找文件名。今后我引用文件一律给路径；你遇到只有摘要没有路径的引用，直接问，不要找。
