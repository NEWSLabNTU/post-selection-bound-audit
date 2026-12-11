# CL163：种子 3（241，GPU0）第 5 次状态读取

用户 2026-11-13 19:19（+08:00）批准读取种子 3 的状态（第 5 次），用来估算它何时结束。此前已有 status_02 与 status_04 两份报告（第 3、4 次的编号以实际存在的文件为准）。

## 范围

- 只读，只读一次。工具与此前各次完全相同：`T5\cl129_seed3_launch_241\formal_241_seed3\run_formal_status_241.py 5`。不改任何代码，不进入定时跟踪。
- 先核 `status_241.sh` 的 SHA 与 runner 里写死的值一致（此前报告记为 `13aa68ef…e8d`），不一致就停。
- 远端第一条命令是 `nvidia-smi`。不写入 241 上的任何文件，不向任何进程发信号，不碰 GPU1，不碰 243。
- 证据写到 `T5\cl129_seed3_launch_241\evidence\status_05\`，报告写到 `T5\cl129_seed3_launch_241\REPORT_CL129_status_05.md`。除此之外本机不写文件。
- SSH 非 0 退出、超时或输出不完整：不重试，保存已有输出，停下报告。

## 报告（格式沿用此前各次，只报种子 3）

1. job 与 entry 进程是否在运行；有没有 `terminal.json`（有的话原文列出）。
2. 当前 epoch、batch_idx、global_step。
3. 与上一次读取（`REPORT_CL129_status_04.md`，2026-11-13 14:38 前后，global_step 414,360；以该报告里的精确时刻与步数为准）相比：间隔秒数、完成的步数、平均每步时间、steps/s。
4. 剩余步数（总步数 551,500 减去当前 global_step）和按第 3 项的平均速度推算的结束时刻。写明这是推算及其算法。训练已经结束的话，写明结束的证据，不做推算。
5. checkpoint 个数、最新一个的 epoch 与大小；RUN_LINEAGE.jsonl 的行数、字节数、SHA。
6. stderr 行数；有 error 或 Traceback 就原文列出。
7. 读取时刻 GPU0、GPU1 的显存与利用率；其他账号的进程只计数和显存。

只报读到的数，不解释原因。最后给出报告与证据文件的 SHA-256。
