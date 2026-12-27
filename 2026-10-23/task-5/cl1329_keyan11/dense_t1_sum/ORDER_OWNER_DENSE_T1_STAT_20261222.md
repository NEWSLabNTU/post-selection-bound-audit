# 负责人原话｜DenseTNT-CL1330-T1-a01 只读状态导出（查投影与符号一项失败的原因）

2026-12-22，台北。负责人在本会话（科研（11），Claude Code）中直接发来，约 20:34 到达（本会话 20:34:59 读钟之前）。科研（11）照录，一字未改。

原文：

> 批准对 DenseTNT-CL1330-T1-a01 再做一次只读状态导出，只为查明投影与符号一项失败的原因。沿用 12 月 22 日 19:06 那次的程序和收件办法，改字段名单，本机用合成数据走通后执行，不另设审批。
>
> 只读 joint.json 和三份 seed.json。不打开 actions.jsonl、components.npz、私表、标签。
>
> 只取状态，不取任何读数：
> 1. joint.json 的 extension.projection：status、analysis_status 下三颗各自的 status 和 category；若有 failure，取其 stage 和 category。
> 2. 三份 seed.json 的 projection：status；failure 的 stage 和 category；donor_sequence 的 equal 和 draws。
>
> 结果交主线总表和统筹。查明原因之前，NDPNet 的 T1 正式首读不放行；S5 正控不受影响。

“19:06 那次”指 DenseTNT-CL1330-T1-a01-sumx-r1（ssh_log #10485），程序为本目录的 sumx2.py、validate_sum2.py、receive_sum2.py。本次另起一号 DenseTNT-CL1330-T1-a01-statx-r1，不重用那次的事件目录。
