# 补充 01（对派发 CL977）：W1 显存采样同时记同卡的其他计算进程

Tier 2 - 只在 W1 的采样里多记几列，不改任何步骤与约束；写错的代价是 W5 余量缺少推导依据，要再跑一次替身演练；恢复途径：重跑 W1 的采样。本件不放行真实运行、任何真值读取、封存或访问日志追加。[N01]
Action: run
写于 2026-12-06 01:38，会话「留出线7b」。收件方：正在做派发 CL977 [C01] 的执行会话，即交付了 `T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2_CAP_CHECK.md` 的会话 [C02]。派发 CL977 其余各节不变。[N01]

## 0 为什么补

负责人 01:17 同意把 W5 从“等 GPU 空闲”改成显存门槛 [C03][C04]：绑定卡剩余显存不少于 W1 实测峰值加余量，没有 MPS，记下同卡的其他进程 [C05]。余量由「留出线7b」按 W1 读数推导，交统筹核定 [C06]。推导要用两样东西：worker 自己的峰值，以及运行期间同卡其他进程的显存涨幅。派发 CL977 只要了前者和整卡已用量，后者缺。[N01]

## 1 要补的

1. W1 的采样脚本每采一次，另记同卡（GPU 0）上每个计算进程的进程号、用户名、显存占用（`nvidia-smi --query-compute-apps=pid,used_memory` 配 `ps -o user=`）。只读进程表，不碰任何进程。[C07][N02]
2. 报告里加三项：实际采样间隔的最大值与中位数；worker 峰值出现在拟合阶段还是睡到发布槽阶段（以 worker 显存从首次大于 0 起到回执发布止，按你看到的平台分段，说明分段依据）；同卡其他进程的总显存在 W1 期间的最小值、最大值，以及在任意 3 小时窗口内的最大上涨量。[C08][N02]
3. 若补充到达时 W1 已经启动：只要采样脚本还在跑，就从补充到达起加这几列，报告写明从哪一刻开始；采样已停则不重跑，报告写明缺。[N02]

## 2 验收性质（加入验收计划）

- P4b 同卡进程记录只记计算进程本身：worker 自己不能被算进“其他进程”。应失败的情形：把 worker 的进程号放进“其他进程”的输入，汇总必须报出重复 [C09]。[N03]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL965 派发
```access
READ   | pc  | T5\cl977_heldout7b_blindfit_w0_w2\*
READ   | pc  | T5\cl974_keyan3_rulings_blindfit_w5_w12\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl977_heldout7b_blindfit_w0_w2\exec\*
READ   | 241 | /home/thsxw
WRITE  | 241 | /home/thsxw/cl131/cl977_w1
```

```claims
C01 | sha | T5\cl977_heldout7b_blindfit_w0_w2\DISPATCH_CL977_BLINDFIT_W0_W2.md | 6e6f8f1584fc4caa7e880a58abf0f1e8d7b1ed31b6e71cb7bfc1cb620a54c85f
C02 | sha | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2_CAP_CHECK.md | 28cf153db5b5b92887ec62e9c2761bcd82453e520ae7f08320d5f2418c7bcac2
C03 | sha | T5\cl974_keyan3_rulings_blindfit_w5_w12\RULINGS_2026-12-06_0117_blindfit_w5_w12.md | b242783ae59bcade4a590e39a94a0f0231048130fca3698673f0e665ff9496b5
C04 | ruling | T5\cl974_keyan3_rulings_blindfit_w5_w12\OWNER_MESSAGE_2026-12-06_0117.txt | 3 | contains "同意，等GPU完全空闲几乎不可能。"
C05 | line | T5\cl974_keyan3_rulings_blindfit_w5_w12\OWNER_MESSAGE_2026-12-06_0117.txt | 2 | contains "绑定卡的剩余显存不少于 W1 替身演练实测峰值加余量，无 MPS，记下同卡的其他进程"
C06 | line | T5\cl974_keyan3_rulings_blindfit_w5_w12\RULINGS_2026-12-06_0117_blindfit_w5_w12.md | 23 | contains "余量的数值本件不写"
C07 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C08 | plan | CL977.P4b
C09 | plan | CL977.P4b-fail
N01 | nocode | 补充的范围与依据
N02 | nocode | 要补的采样内容与报告项
N03 | nocode | 验收性质，由执行方写进验收计划
```
