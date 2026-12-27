# 乙步（启动 MTR nuPlan 08 续训）操作说明

依据：CL1110（34e9330b…）、CL1112（cf84bdb1…）。本页不放行任何运行。

## 启动之前，四样都要有

1. 甲步和停机核对的结果，科研（8）已接受（交付 04）。
2. 科研（8）的续训放行件和 PASS 回执，里面点名续训程序和事实文件的摘要。
3. 负责人“卡已还回”的原话，存成记录；重启依据那句已有（443de990…）。
4. 卡还回之后先读一次 `nvidia-smi -L`。编号仍是 `MIG-1f985427-c4d5-5325-8248-9d6294931ce8`，才照这套办法续。不同就停，按交付 03 第 3 节处理。

## 启动

1. 放行件定稿之后，才用 `tools/build_stage_b_r3.py`（4f5e1190…）生成乙步脚本。
2. 先记下脚本摘要，再在 142 上跑一次。看守程序在 tmux 会话 `mtr08_resume` 里。
3. 看到 `WATCHER_IN_TMUX_OK` 和 `STAGE_B_DONE`，再用 `remote/read_resume08.sh` 看第 2 轮第 0 批、总步数 2758。

## 脚本中途非零退出

脚本先起看守程序，等 10 秒再读回。读回那几步失败时，**看守程序可能已经在 tmux 里活着，甚至已经启动了训练**。

- 不要再启动一次，不要杀进程，不要删文件。
- 只读这四样，带输出报科研（8）：
  - `tmux ls` 和 `tmux list-panes -t mtr08_resume -F '#{pane_pid}'`
  - `/tmp3/thsxw_mtr_formal/mtr0708_resume/state_08_r2/watch.log`
  - `/tmp3/thsxw_mtr_formal/mtr0708_resume/watch_08_r2_stdout.txt`
  - `nvidia-smi` 的进程表
