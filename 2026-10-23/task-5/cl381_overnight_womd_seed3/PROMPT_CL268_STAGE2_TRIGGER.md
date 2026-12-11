# CL268 第二阶段的触发（无人值守）

审查方派发，2026-11-20 00:3x（UTC+08:00）。给 CL268 执行方会话；该会话已不在时，新开一个 Claude Code 会话，先读下面各文件。不要使用 workflow skill、子代理或多代理编排。

**现在发出。** 第一阶段回报第 187 行写明第二阶段"由用户触发"。本派发就是用户的触发：条件满足后自动开始，中途不需要询问用户。

## 读什么

先核对 SHA-256，不符就停下报告。路径都在 `D:\Codex\2026-10-23\task-5\cl268_womd_training_ego_bias\` 下。

- `PROMPT_CL268_v1_1.md` — `c89b6f5e9213d2a59e71eb683e1adc084fb572319322ef7a54e53564ede8b66a`
- `SPEC_CL268_v1_1.md` — `c887c1f8ce6ae3a358327af82cf5fadf2a7a887e1ac3a6bc3948ad8d28c7f3cc`
- `AMENDMENT_01_CL268.md` — `8d1670b25bd6bdc0c9dedf365d08ed8eb18122a10470039ffa2daf9036572979`
- `REPORT_CL268_STAGE1.md` — `c8e24e6fcbea1279f5afa76e4af030813b17f7f2f9ff4826615b780632815db7`

规格、派发与补充 01 的全部规则继续有效，尤其是**封存**：逐记录的 e、e_mix、u、ADE 及由它们算出的任何数，不进报告、日志、标准输出、对话或本机，你自己也不看。

## 零、无人值守的等待

照 `cl375_rulings_cl308_time_line\PROMPT_CL308_WAVE1_RESUME2.md`（`0a09d25a65081f5a1bd5bc5b39735c813708a6e88bd587024827373397aeb003`）第零节的做法：本机后台等待，上限 24 小时，241 上不留进程；短 SSH 只读；连续 3 次连不上试一次 `rasdial NEWSLAB442`，每小时至多一次。

开始的条件，两项同时成立：
1. **第三颗种子正常结束**：`terminal.json` 为 `completed_finished`，`checkpoint_complete` 达到 100 条（第一阶段回报第 187 行），PID 588710 已不在。
2. **CL250 第三颗的账本前向已完成**：241 上 `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/DONE_ledger_20261008` 存在。CL250 补充 04 优先使用显卡，本任务等它完成（审查方的安排）。

第三颗不是正常结束，或 CL250 补充 04 写了停止标记，就停下报告，不开始。24 小时到了就报告。

## 一、执行

条件满足后，照规格第二阶段与第一阶段回报"第二阶段需要什么"一节，从 `nvidia-smi` 与选卡开始：
- 选卡：空闲卡优先，否则剩余显存 ≥ 8 GiB；不改批大小；OOM 即停；
- 三颗种子的 checkpoint 核对；
- 全量前向；
- 封存与 SHA。

第一阶段回报第 5 条记下：加载真实模型的分支还没在真实 checkpoint 上执行过。这一分支第一次出错，就照规格停下报告，不改代码重跑。

## 回报

照规格第 6 节写 `REPORT_CL268.md` 与 `SHA256SUMS`。另报等待日志摘要、停在哪里与原因（若停）。只报规格允许的计数、是/否判定、v0 分布与文件 SHA。
