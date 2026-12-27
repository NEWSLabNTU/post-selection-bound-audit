# 补充 CL1020-33：AutoBot WOMD 多对象（含负责人 17:36 不让步的决定），第 3 项的重现检查改在账本自己的 128 排法上做；批效应测出来、写明；第 4 节第二项检查先查会不会因批排法而停

Tier 1 - 判错的代价：检查若挡不住接错槽位或窗口，WOMD 那一次标签访问就花在接错的前向上；第二项检查若在标签进程里因批排法停下，那一次访问白白用掉。恢复途径：本件仍然不开标签，前向全部可以重跑 [C01]。
Action: run [C02]
写于 2026-12-12 17:39，科研（7）→ 交付停报 `T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md` 的会话（AutoBot WOMD 多对象执行方）[C03]。
本件改的是设计页第 4 节一项检查的做法，而且是在看到检查不过之后改的，所以要经负责人同意才发出。科学约束照派发 29 第 1 节，不变 [C01]。

## 1 裁定：甲，另加两条

**判断。**
- 这项检查要挡的错误是"组合前向接错槽位或窗口"[C04]。
- 停报已经说明了差别从哪来：71×3 个窗口按账本的 128 排法重算，全部逐位相同，出错的那个窗口也在内 [C05][C06]。
- 按小批单独前向，三颗种子的最大差在 0.32–0.72 mm 之间 [C07]。
- 所以那 1.171 mm 是批的大小造成的，不是接错。
- 在小批排法上判，等于把批效应当成接线错误来判，挡错的能力也不比 128 排法强。
- 我不选乙：乙会让 WOMD 这一步因一个与要挡的错误无关的量而结束。

**要你做的：**
1. **第 3 项改在账本自己的排法上做。**
   - 范围：全部 5,858 个窗口、三颗、全部动作，批 128 [C08]。
   - 容差照旧：六个模态、30 帧最大 |Δxy| ≤ 0.001 m，且 Top-1 相同。
   - 不过就停，照设计页 [C04]。
   - 标签进程开标签前的热身检查，也改用同一排法。
   - 原做法的结果照实列出，只作描述：三颗的最大差，以及 08 有 1 个窗口 1.171 mm [C09]。
2. **把读数实际用到的批效应测出来。**
   - 起因：主读数 S_k − N6 一边来自组合的真实前向（小批），一边来自账本（批 128）[C10][C11]。
   - 单动作组合已经有全窗口的数：只看 Top-1 路径，最大 0.096 mm，登记的 Δ_W 是 3.789 mm [C12]。
   - 多动作组合（k = 2、3、5）还没有这样的数 [N01]。请取停报里那 71 个窗口，每颗种子的全部多动作组合，各用两种排法前向：
     - 正式的小批；
     - 与别的组合拼满 128 一批。
   - 报 Top-1 路径 30 帧平均位移差的中位数、99% 分位和最大值，只作描述，不设门。
   - 论文里关于批效应的界限，按这组实测来写。
3. **设计页第 4 节第二项要先核实，不能在标签进程里才发现会因批排法停下。** 这一项是：k = 1 的决策时臂与 S(F0) 逐窗出手相同、收益相同，不同即停 [C13]。
   - 收益要用标签算，所以这一项只能在那一次标签访问之内做。在那里停下，那一次访问就用掉了。
   - 先读你的代码：k = 1 臂的实际输出来自哪里，是账本行，还是小批前向？
   - 如果来自小批前向，就会碰到同样的批效应。请改成 k = 1 臂直接取账本行：单动作组合就是账本里的动作，第 1 条会证明构造逐位一致。
   - 在合成标签的演练里证明两件事：
     - 这一项通过：出手和收益都逐窗相同；
     - 必须失败的例子会被挡下：基线符号接反时，这一项判不通过 [C15]。
   - 不放宽"相同"的含义。

## 2 不变的

- 容差不放宽。`free_v3` 里的随机删除前向出自没通过的阶段，不用，按 v4 重算。
- 派发 29 第 3 节的禁止事项照旧：不开 WOMD 标签，不写访问日志的正式条目，不碰别人的进程，不用 sudo [C01]。
- 同卡：负责人 17:36 定，241、133、139 不再为其他用户让步 [C16]：
  - 撤掉 `w_chain3.sh` 里等别人测速（lat_measure）结束的等待 [C17]；
  - 只留空闲显存的硬门，门槛按你实测的需要设，轮询间隔不超过 60 秒；
  - 前一步退出就起下一步，不留空档。
  - 参考：你实测 319 次前向/秒，当时卡上还有别人的任务 [C14]。

## 3 交付

出 v4，跑全窗口检查和第 1 节第 2 条的测量，再跑完整演练和独立复算，然后按派发 29 第 5 条交付后停下 [C01]。

```access
READ   | pc  | T5\cl1005_multi_object_autobot_dev
WRITE  | pc  | T5\cl1005_multi_object_autobot_dev\womd_port\*
READ   | pc  | T5\cl1005_multi_object_design
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/cl131/cl1005_multiobj/womd
```

SUPERSEDED-OK ssh_log.py 本线 241 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```claims
C01 | sha | T5\cl1020_mtr_resume_release\DISPATCH_CL1020_29_AUTOBOT_WOMD_MULTI_OBJECT.md | 0f1d2bbe085856b65e01a57750c13d737bd4744c94f98781e4715b4f72dc0e52
C02 | exec | T5\cl1005_multi_object_autobot_dev\womd_port\deploy_womd_v3.tar | f8dea32c064855f6c2f21f978fafa5f8a708d855cd11dda8e9bc5d80517ad99a
C03 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md | f707f7e4cebcdc911a1342d3eaaacdda4cd44d9100e30438b9909b23ec9f9960
C04 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 33 | contains "组合前向接错槽位或窗口"
C05 | line | T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md | 33 | contains "我的组合构造，同一 128 排法，全部动作 \| 0 \| 0 \| 0 \| 71 / 71，三颗都是"
C06 | line | T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md | 36 | contains "出错的窗口在前两行之内，也逐位相同"
C07 | line | T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md | 34 | contains "每个单动作组合单独一批 \| 0.700 \| 0.319 \| 0.715"
C08 | line | T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md | 46 | contains "全部 5,858 个窗口、三颗、全部动作"
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md | 15 | contains "20261008 \| **1.171** \| **1**"
C10 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 27 | contains "主读数"
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md | 28 | contains "账本把一个窗口的全部动作按 128 一批前向"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md | 40 | contains "最大 0.096 mm。登记的 Δ_W 是 3.789 mm"
C13 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 34 | contains "k = 1 的决策时臂与已有的 S(F0) 逐窗出手相同、收益相同；不同即停"
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md | 58 | contains "319 次前向/秒"
C15 | plan | K1_ARM_SIGN_FLIP_MUST_FAIL
C16 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1736_NO_YIELD.md | 4 | contains "不再为其他用户让步"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\remote\w_chain3.sh | 12 | contains "another user's latency measurement"
N01 | nocode | the stop report states multi-action combinations have no ledger value and their batch effect was not measured
```
