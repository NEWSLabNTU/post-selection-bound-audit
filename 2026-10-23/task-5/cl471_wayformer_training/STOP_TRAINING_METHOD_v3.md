# CL471 停训方法 v3（v3.2 布局；取代报告 06 第 6 节，只在 v3.2 起来之后适用）

研究问题：要停一颗种子时，不能误停别人的或别的种子的进程，也不能把停下的种子当成跑完。

**只是方法草案：未实施、未实测，不得据此执行。** 真要停训时另行派发，停训脚本先审 SHA。

相对报告 06 第 6 节只改三处：守护的名字与位置、配置的路径、状态的位置。

1. **先有派发。** 不用受控停止文件（补充 04 的裁定不变）。
2. **先只读列全，再发任何信号。**
   - 守护：`pgrep -u thsxw -f '[f]ormal_daemon[^ ]*[.]py'` 必须恰 1 个；命令行 `/home/thsxw/cl464/venv310/bin/python -B tools/formal_daemon_v3_2.py`，cwd `/tmp3/thsxw_wf/formal_v3_2`，fd 1 `/tmp3/thsxw_wf/formal_logs/formal_daemon_v3_2.log`。0 个不能读作"已停"，停下报告。
   - **状态只读 `/tmp3/thsxw_wf/formal_v3_2/daemon_state.json`。** `/home/thsxw/wf_train/daemon_state.json` 在切换后是过期的，它永远写着没有训练。
   - `make_frozen`、`make_config`、`launch_preconditions_v1`、`entry_launcher` 在跑时，等它结束，不在启动中途停守护。
   - 训练进程：取状态中 running 的 pid 与 `pgrep -u thsxw -f '[t]rain_entry[.]py|[e]ntry_launcher[.]py'` 的并集。
     - 主进程：属主 thsxw，命令行含 `/tmp3/thsxw_wf/formal_v3_2/configs/formal-s<种子>-v<n>.json`，cwd 为 `/home/thsxw/wf_train/entry`，sid 等于 pid（v3.2 第 212 行）。进程在而状态里没有的，同样列入并单独报告。
     - worker：父进程与 sid 都是已核的主进程（142 为 fork 启动，worker 命令行也含 `train_entry.py`；此句为推断，开训后用只读 ps 确认）。
     - 状态记为 running、但进程已不存在：算已结束，去读它的结果。
     - 其他：停下报告。
3. **TERM 守护一次**，确认正式守护为 0。然后把第 2 步列出的各类进程再列一次：短进程等它结束，新出现的主进程纳入，并核 `launch_records` 与 `runs`。
4. **对每个主进程只发一次 TERM**，不发给进程组或 worker。一般在本批结束时退出（`training_epoch_loop.py:421-422`）；一轮的最后一批则到 `fit_loop.py:502-503`（推断在轮末存盘之后）；信号处理注册之前则立即终止（推断）。
5. **核实退出，按序分四种报告，不看退出码：**
   1. `/tmp3/thsxw_wf/formal_logs/<run>.out` 的结果行是 finished 且 exit_code 0：完成；
   2. 谱系已有 150 轮而没有该行：单列，交裁定；
   3. `.out` 缺失或不可读：无法核实；
   4. 其余：已停。

   同时核主进程、该 sid、GPU 上均无残留。
6. 未退出时不升级；SIGKILL 另行批准。
7. **不自行重启守护：** v3.2 会把被停的种子当成中断、从第 0 步重来。运行根原样保留，作废或重开由审查方裁定。
8. 正式停训期间，观察脚本 v5 会报 `daemon_gone` 与 `interruption`：属预期，照实报告。
