# CL182（v5）：种子 1 的 dev 打分、登记的描述量、逐动作存储、事后分析的重复与 B6

v5（2026-11-15 21:30）：按 Codex 复审（REPORT_CL219.md（318ae025973079c2d568eb99122b2f716af6c6f62b875be7c8004ba708bde18a））乙-3 写明 B6 两次 `run` 各读一次真值、各记一条。v4 为 a97bc4d51403500472a317d5a7ffa22f668fbd6080d0594da6ec240210e0e3be。

v4（2026-11-15 21:10）按 CL217 复查（REPORT_CL217.md（84d64d74bee5a607a8115bdcf078a3ea83f3cae1448018a58de60b1fb7ed08dc））改了五处：B6 的 `run` 必须等窗口表（甲-2）；SHA 清单须列出留在 241 的产物（甲-3）；对账目标取全精度文件（乙-1）；共卡规则写明含等待条款（乙-2）；B6 真值访问的记录写法（乙-3）。v3 为 1c8481e666cdace49e6f523bf92835ab295e0623e099191e1e71a87a33511c29。

v2（2026-11-14 17:0x）按 CL185 复查（REPORT_CL185.md，35ba171f27bcc0d260d7462eb82436c038d3b98899388aff09224d673ddfe156）改了三处：B6 的依赖、真值访问的记录方式、包装脚本回放测试与"不读种子 2、3 结果"的关系。v3（同日 17:0x）按用户 16:59 的裁定加入第 2b 节（补充说明 7）。

执行方：做过 CL165–CL167、CL169、CL178 的 Claude Code 会话。审查方预写，2026-11-14；**CL181 交付且门通过、审查方核对之后**才派发。

本机只写 `T5\cl182_seed1_scoring_store_b6\`；241 上只写 `/home/thsxw/cl131/formal_s20261006/` 下的新子目录。

## 1. 打分与登记的描述量（照 CL167）

照 `T5\cl167_seed3_scoring_and_descriptives\PROMPT_CL167_seed3_scoring_and_descriptives.md`、`PROMPT_CL167_SUPPLEMENT_01.md` 与 `REPORT_CL167.md`（206ef91b…8e35），替换：
- 账本与 checkpoint 换成种子 1 的（SHA 以 CL181 的报告为准）；
- 一致性核对的目标换成 CL181 交付的 `GATE_RESULT.json`、`GATE_PER_WINDOW_S0.csv` 中种子 1 的 S0 全精度值（逐窗与日等权均值，容差同 `cl167_consistency.py`）；
- 描述量用 `cl152_desc.py`（072fa085…）经 `T5\cl167_seed3_scoring_and_descriptives\cl167_wrap.py`（cb7b0d38…）运行，包装脚本只替换种子 1 的 SHA、路径与对账目标，取值从种子 1 的输出读入，不手填。
- 每一次真值读取都在访问记录里单独记一条（种子 1，用途 `scoring`），与种子 2、3 的做法相同；不合并成一条。

## 2. 逐动作的三个指标存储（照 CL169 的存储部分）

照 `T5\cl169_seed3_posthoc_replication\PROMPT_CL169_seed3_posthoc_replication.md` 的"真值"一节与 `cl169_store.py`：用途 `scoring`，登记 SHA `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`，只读 `center_gt_trajs` 与 `center_gt_trajs_mask`，生成 `store_s1.npz`，留在 241。
- 能与第 1 节共用同一次真值读取就共用；不能共用就照 CL169 另读一次，并单独记录。
- 核对：store 里的 Top-1 ADE 与 minADE@6 与第 1 节 `actions.csv` 的对应值逐值相等；动作身份与顺序与账本一致。

## 2b. CL155、CL158 事后分析在种子 1 上的重复（补充说明 7）

照登记修订稿补充说明 7（`T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_07.md`，8f00ad6a0e77a5be47fd512528b25ee9255aae13ee75ae1ccde355e8763c233f，先核对）与 CL169 的派发和报告（`PROMPT_CL169_seed3_posthoc_replication.md`、`REPORT_CL169.md` 6237b372d9bb1bb8b53d2c2cd3eb5179470082d918208ed40437fa72515556b8）：
- 在第 2 节的 `store_s1.npz` 完成并核对之后运行；不另读真值。
- 两种读法（甲、乙）都算；包装脚本先过补充说明 7 第 4 项的两项测试。
- 报告：种子 1 的表与 CL169 同结构，另附三颗种子并列的汇总表（只放数值）。

## 3. B6（照 CL178）

用 `T5\cl178_b6_ego_vs_nonego\cl178_b6.py`（ad152d17…，以 `SHA256SUMS_CL178.txt` 为准）原样跑种子 1；ego 对账目标换成种子 1 的窗口表；B6 的 preflight 不读真值；第 4 节预先规定的两次 `run` 各读取 ego 与非 ego 共 33,678 条记录（代码解锁用途 `scoring`）。两次读取各单独记录一条，写明种子 1、记录用途 B6 及 run1/run2，不合并，也不表述为只读一次。报告另给三颗种子的算术平均（点值）。

## 4. 并行与选卡

- 第 3 节（B6）的 `cl178_b6.py preflight`（不读真值）只依赖 checkpoint、账本、缓存与 dev H5，可以与第 1 节（只用 CPU）并行。`cl178_b6.py run` 在同一进程内依次做前向、真值读取与对账，不能拆开，所以**`run` 必须等第 1 节描述量的 `window_quantities.csv` 写出并核对 SHA 之后才启动**。第 2 节在第 1 节之后。
- B6 按 CL178 的做法同一颗种子跑两次核对逐字节相同，这是确定性核验，不算"重跑"。
- 共卡规则同 CL181 第 3 节（含：两张卡都不满足剩余 ≥ 8 GiB 时每 30 分钟复查、最多 12 小时，仍不满足就停下报告；不终止或挤占任何训练；OOM 即停）。

## 5. 不许做的

- 不做跨种子比较。种子 2、3 的打分或分析输出只在三种情况下读取：第 2b 节的三颗种子并列汇总表（只读 CL155、CL158、CL169 已交付的表，原样并列，不计算差异）；包装脚本的回放测试（用种子 2 或 3 的输入重跑，要求与原交付逐字节相同；只比较字节，不比较或报告数值），以及第 3 节报告三颗种子平均时读 CL178 已交付的汇总表。
- 不拟合、不评估任何策略；不连接策略流程代码；不生成标签切片（那在 CL183）。
- 不读 confirmation 与 sealed。结果出来后不改定义、不重跑。

## 6. 交付

`REPORT_CL182.md`（第 1、2、2b、3 节各自的验收数字与表；只给定义、数字与核对结果）、`SHA256SUMS_CL182.txt`。清单里另外各列一行留在 241 的 `actions.csv`、`windows.csv`、`window_quantities.csv`、`store_s1.npz` 与 B6 的 `records.csv`，条目名写 241 绝对路径，SHA 在 241 上计算（CL183 以 `list::` 从这份清单读取，每个条目名必须恰好出现一次）。回复里给出报告的完整 SHA-256、打分验收、store 的 SHA 与核对、第 2b 节的包装测试与对账、B6 的对账。
