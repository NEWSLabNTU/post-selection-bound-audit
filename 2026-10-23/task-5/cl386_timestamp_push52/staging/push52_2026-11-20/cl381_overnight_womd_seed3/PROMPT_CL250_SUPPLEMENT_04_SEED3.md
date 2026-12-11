# CL250 补充 04：第三颗种子（20261008）的评估账本前向，无人值守

审查方派发，2026-11-20 00:3x（UTC+08:00）。给 CL250 执行方会话；该会话已不在时，新开一个 Claude Code 会话，先读下面各文件。不要使用 workflow skill、子代理或多代理编排。

**现在发出。** 训练结束前由第零节的后台等待接管，结束后自动开始；中途不需要询问用户。

## 读什么

先核对 SHA-256，不符就停下报告。路径都在 `D:\Codex\2026-10-23\task-5\cl250_womd_eval_ledger_forward\` 下。

- 主派发 `PROMPT_CL250_womd_eval_ledger_forward.md` — `9a334a1ac8be0ac766997f0891e0039857aa104d464538530574515e85be5b81`
- 补充 03 `PROMPT_CL250_SUPPLEMENT_03.md` — `bea5fee8863dd286f503bc86a9102505eafe2d39db61fe34ee8aff697bcc38fa`
- 阶段 B 报告 `REPORT_CL250_PHASE_B.md` — `2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958`
- 两颗种子用过的代码：
  - `forward_cl250_r3.py` — `c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21`
  - `run_b_cl250_r3.py` — `c7fc06d84df95f54f41a1e421b42f17221a2373da39f04d5ff74ba108ed410c9`
  - `deploy_phase_b_r3_241.sh` — `4e1c9971532ce28ab530bd0f6cbb599aecf9358658c7ec745d83d376b8e25816`

主派发、补充 01–03 的全部规则继续有效：未来真值、格式、磁盘线、停止条件、只读与不碰进程。本补充只规定第三颗怎么做。

## 为什么

主派发第 13 行写明"不做第三颗种子"。第三颗的正式 `xy30` 账本还没有人做。CL308 的第三颗（规格第 10 行）与 WOMD 的真值读取都要等它。

## 零、无人值守的等待

照 `cl375_rulings_cl308_time_line\PROMPT_CL308_WAVE1_RESUME2.md`（`0a09d25a65081f5a1bd5bc5b39735c813708a6e88bd587024827373397aeb003`）第零节的做法：
- 本机后台等待，上限 24 小时，241 上不留进程；
- 最新检查点低于 `epoch=095` 时每 15 分钟、之后每 5 分钟，用一次短 SSH 只读；
- 连续 3 次连不上试一次 `rasdial NEWSLAB442`，每小时至多一次。

结束条件改为主派发 B0 对 20261008 的全部核对项：
- `job/terminal.json` 为 `completed_finished`；
- lineage 中 `checkpoint_complete` 恰好 100 条、最后一条 epoch = 100；
- console.log 中 out of memory / Traceback / nan / killed 均为 0；
- 最后一个 checkpoint（`epoch=100-*.ckpt`）的路径与 SHA 与 lineage 一致；
- PID 588710 已不在。

全部成立就立即接着做，不等任何人。PID 已不在而任一项不成立，就停下报告。24 小时到了就报告。

**等待期间先做不依赖最终 checkpoint 的两件事：**
- 第一节的代码派生与本机测试（不部署到 241）；
- 第二节"不重做阶段 A"的只读核对。

前向本身要用 `epoch=100` 的 checkpoint，必须等训练结束、B0 全部通过之后才开始。

## 一、代码

1. 由 r3 的三个文件派生出 `forward_cl250_s3.py`、`run_b_cl250_s3.py`、`deploy_phase_b_s3_241.sh`。只准有这些差别：
   - 种子只有 20261008；
   - 运行标识与输出目录为 `phase_b_s3`（`/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/`）；
   - B0 改为上面对 20261008 的核对（不再检查"第三颗已启动"）；
   - 动作身份表的逐位比较对象改为 `phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl`。
2. 其余逐字节相同。三个文件对 r3 的 diff 与新 SHA 写进记录。
3. 部署前在本机用 r3 已有的测试或合成输入跑一遍，确认只有上面的差别生效。

## 二、执行

- **不重做阶段 A。** 照补充 03 第 1 条核对阶段 A 交付物与 241 上的输入缓存、超集清单。
- **格式仍为 `xy30`**，另存每个窗口 S0 的完整原生输出。
- **B1 四项核对与 B3 自检照主派发。** B3 另加一条：20261008 的动作身份表与 20261006 的逐位相同。
- 数值配置、批次与 r3 相同，不改。OOM 即停。
- **选卡：** 训练已结束，先用空闲卡，否则用剩余显存 ≥ 8 GiB 且较多的一张；记录同卡进程。本任务优先于 CL308 的显卡阶段（14:49 裁定第 5 条）；CL268 第二阶段等本任务写出 `DONE_ledger_20261008` 再用显卡（审查方的安排）。
- `/mnt/evo` 实际剩余低于 70 GB 即停。
- 完成后写 `DONE_ledger_20261008`。到此结束，不启动任何后续步骤。

## 回报

写 `REPORT_CL250_SEED3.md` 与 `SHA256SUMS_CL250_SEED3.txt`，放在任务目录：
- 等待日志摘要与 B0 的逐项核对；
- 三个派生文件的 diff 与 SHA；
- B1 与 B3 的结果；
- 前向用时、所用卡与同卡进程、账本大小；
- INDEX 的 SHA 与 `/mnt/evo` 剩余；
- 停在哪里、为什么（若停）。
