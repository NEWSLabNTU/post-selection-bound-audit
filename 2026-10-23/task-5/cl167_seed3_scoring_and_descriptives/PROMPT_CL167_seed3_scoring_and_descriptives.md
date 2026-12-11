# CL167：种子 3 的 dev 全量打分与登记的 oracle 层描述量

执行方：做过 CL151、CL152 或 CL166 的 Claude Code 会话。审查方派发，2026-11-14。

前提：种子 3 的最低可用性门已通过（`T5\cl166_seed3_usability_gate\REPORT_CL166.md`，509871dea324d926bbdc0ed2a06dc5a32dbde05e077f6f9d26ced1e2bd3a03e9）。

本任务把种子 2 的两步（CL151 打分、CL152 描述量）对种子 3 原样重做，中间不停。先读：
- `T5\cl151_seed2_dev_scoring\PROMPT_CL151_seed2_dev_scoring.md`（c6404a1b…）与 `REPORT_CL151.md`（94d77ab9…1f36）；
- `T5\cl152_seed2_oracle_descriptives\PROMPT_CL152_seed2_oracle_descriptives.md`（c2de109e…）与 `REPORT_CL152.md`（dafd75a5…）；
- 登记修订稿的补充说明 1（`T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_01.md`，7f8aeb9b…）：CL152 当时停下问的五处已在这里写定，这次直接照它做，不再问。

定义、解锁方式、允许输出的内容、约束，全部照这三份文件，下面只写不同的地方。

本机只写 `T5\cl167_seed3_scoring_and_descriptives\`；241 上只写 `/home/thsxw/cl131/formal_s20261008/` 下的新子目录。

## 1. 输入

- 账本：`/home/thsxw/cl131/formal_s20261008/ledger/`，`HEADER.json` SHA `9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42`，checkpoint `2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381`。先核对。
- 缓存 `cache_v2`、新 dev H5、切分文件、工具包：与种子 2 相同，先核 SHA。
- 打分：`cl131.scoring`，参数与 CL151 相同，`purpose = scoring`，登记 SHA `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`。
- 描述量：沿用 `T5\cl152_seed2_oracle_descriptives\cl152_desc.py`（072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59），不改。只有路径参数不同就原样用；必须改代码才能跑时停下报告。它的测试在本次部署上重跑一遍，须全过。

## 2. 顺序

1. 打分，验收与 CL151 相同：2,915 个窗口全部可打分；动作数 1,688,922；T6 三项恒等式的最大残差在容差内；逐窗结果与 `actions.csv` 留在 241，取回 `windows.csv` 与汇总。
2. 核对一致性（只用种子 3 自己的输出）：打分得到的共同子集上的 S0 Top-1 ADE 与 minADE@6，与 CL166 报告的 297.25、121.74 mm 一致（同一批 795 个窗口、同样的聚合）。不一致就停。
3. 描述量：CL152 的五张表与名义重抽带，按补充说明 1 的规则。
4. 真值访问追加到 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`（写明种子 3、用途 `scoring`）。

## 3. 不许做的

- 不做任何事后探索分析（CL155、CL158、CL160 的内容），不做跨种子比较，不读种子 2 的打分或分析结果。那些另有派发。
- 不拟合、不评估任何策略；不连接策略流程代码。
- 不读 confirmation 与 sealed；不碰种子 1（243）。
- 结果出来后不改定义、不重跑。
- 选卡按共卡规则（用户 2026-11-14 00:35）：先 `nvidia-smi`；优先空卡，否则用空闲显存不少于 8 GiB 的卡；不为挤进去改参数；显存不足即停。CL151 不需要 GPU 的步骤照旧只用 CPU，`nice -n 19`。不动任何其他用户的进程；不用 `sudo`；不删除非本任务创建的文件；SSH 用密钥加 `-o BatchMode=yes`；不向已存在的终端发送输入。

## 4. 交付

`REPORT_CL167.md`：先是打分的验收数字，再是 CL152 同样格式的五张表；只给定义、数字与核对结果，不写解释，不与种子 2 比较。结果 CSV 放在 `results\out\`（文件名与 CL152 相同），`SHA256SUMS_CL167.txt`。回报报告的 SHA、S0 Top-1 ADE 与 H̄ 的日等权均值、任何停止或偏离。

## 5. 停下报告的条件

任何输入的 SHA 不符；打分验收不过；第 2 步的一致性核对不过；需要改动已有工具或 `cl152_desc.py`；需要 `scoring` 以外的解锁；遇到不确定的数据路径、依赖版本或实验逻辑。
