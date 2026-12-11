# CL231：策略阶段真实标签运行（主流程一次 + 两个标签变体诊断）

执行方：Claude Code（新会话）。审查方派发，2026-11-16。不使用多代理工作流。**这是第一次把真实 dev 标签接入策略流程；结果出来后不重跑、不改任何参数。**

`T5` = `D:\Codex\2026-10-23\task-5\`。本机只写 `T5\cl231_policy_stage_real_run\`（另照先例只追加 `DEV_TRUTH_ACCESS_LOG.md` 与 ssh_log）；241 上只写新建目录 `/home/thsxw/cl131/policy_real_cl231/`（开工前不存在，先 `test -e`）。

## 0. 依据与输入（先逐个核 SHA，不符就停）

| 文件 | SHA-256 |
|---|---|
| 策略阶段登记 v1.0 `T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` | `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de` |
| 补充说明 01 / 02 / 03 | `1deccd58c35c40fbef5b0b2b7773e4364b2e58c0907cc89255fd68250c220712` / `6ca9028664c158db26b8ac9b533d0cdada21ba72021222a6c04b1b7d2e6324ef` / `91b49f3fae24d45244e84081b9c1c92606e8081bc49ca2ad10c1601dd22bb31f` |
| 补充说明 04 冻结版 `..._ADDENDUM_04.md` | `68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc` |
| 代码冻结记录 `T5\cl224_policy_label_variants\FREEZE_RECORD_v1_2.md`（**"真实运行的前提与必须遵守的事项"一节逐条照做**） | `3d809ffc4090c783d286313cb9997bf626821af1ddd820c1936dc73ce95c0577` |
| v1.2 部署 tar `T5\cl224_policy_label_variants\remote\deploy_v1_2_cl224.tar`（241：`/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/`） | `5075597417c46b1e90dd969008ca155c8fdfc4eb6d925afd9012b734ad9f77bc` |
| 解锁文件 本目录 `REAL_LABEL_UNLOCK_v1.json`（审查方签发；原样复制到 241，复制后核 SHA） | `ca2992dbcd681d4cf53576b54c542bdf33e08bfea0835597b97250a9d8f29342` |
| 真实标签表 241 `/home/thsxw/cl131/cl183_seed1/table_real/HEADER.json` | `851b774a4dac14dede299e3cfe7ac3c372fc7bb7c2175010e36ee805eb5e0149` |
| 表内数组 `D.npy` / `Gdel.npy` / `JS0.npy` / `switch.npy`（REPORT_CL183 第 5.3 节） | `120beefd82cc4b16350336daa1104ca1615163be34ec469f54168d1f4bd6304d` / `a05035721280f56e9755370d5f7be4adfa2523a78fb42162a37b8a9208d714d9` / `b1c858d77d7a3de01c7a85138b47755d0d0709dd4704a1a6f36f8891cef3a3f8` / `19273799937ec2f51508071bfc523bdc41b7893c8bded839203d790fc887be2b` |
| 特征表 241 `/home/thsxw/cl131/policy_pipeline_v1_0/features/` | 各文件 SHA 与标签表头 `binding` 一致 |
| `stat_inference.py`；`development_v2_matched_recordings.csv` | `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df`；以 FREEZE_RECORD_v1_1 / REPORT_CL162 所记全长 SHA 为准 |
| Δ（第 20 次推送固定，REPORT_CL183 `12a41cc6ce14e4068220ab16ac2a7b6e7970533ff3b9ef05178c2e6b42c0f085`） | **3.1852250056378315 mm** |
| 第 21 次推送 | 提交 `76b537d891835dddb4607640016ec0214e2046df`（2026-11-16T13:25:47+08:00） |

先读 REPORT_CL162（T8 的真实规模运行方式，`remote/s_t8.template.sh`）、REPORT_CL175、REPORT_CL224（含补充 01）。

## 1. 运行（照 FREEZE_RECORD_v1_2 "真实运行"一节）

三次运行，命令照 CL162 的 T8（`--device cuda`、`--threads 4`、相同的线程环境变量、`CUBLAS_WORKSPACE_CONFIG=:4096:8`、`nice -n 19`、nohup/setsid 脱离 SSH），只换以下各项；三次都用环境变量 `CL162_REAL_LABEL_UNLOCK=<241 上的解锁文件>`、`--labels /home/thsxw/cl131/cl183_seed1/table_real`、`--delta 3.1852250056378315`、v1.2 的代码与其中的 `inputs/`，不传 `--clip`、`--band-scope`、`--band-strata`（默认即冻结值 none / listed / dev；运行后在 `CONFIG.json` 里核对），不传 `--no-final`、`--budgets`、`--batch` 等任何其他参数：

1. **R-own**：`--label-variant own`（或不传），不限策略，`--out .../runs/own`。**主结果只取这一次。**
2. **R-add**：`--label-variant additive --policies G_direct --out .../runs/add_main --diag-out .../runs/diag_additive`。
3. **R-loso**：`--label-variant loso_mean --policies G_direct --out .../runs/loso_main --diag-out .../runs/diag_loso_mean`。

- 顺序与选卡：先 R-own，完成且 rc = 0 后再依次 R-add、R-loso；**三次用同一张卡**。选卡照共卡规则（先 `nvidia-smi`；空闲 ≥ 8 GiB，取空闲较多者；241 两张卡都在跑本账号的 WOMD 训练，属正常共卡；不终止、不挤占任何进程，不动 MPS；有 MPS 守护进程即停）。两张卡都不满足时每 30 分钟复查，最多 12 小时。后两次运行时原来那张卡不满足，就等，不换卡。OOM 即停。
- 每次运行只执行一次。任何一次 rc ≠ 0、抛 `LabelRefused` / `VariantRefused`、或中途中断：停下报告，不重跑、不续跑。

## 2. 运行后的核对（全部通过才写结果）

1. 三次运行的 `CONFIG.json`：`delta_source` 不是 `synthetic`，Δ 数值为 3.1852250056378315；clip none、band-scope listed、band-strata dev；标签表头 SHA 为 `851b774a…`。
2. R-add、R-loso 各自 `--out` 中 `actions/G_direct_s{20261006,20261007,20261008}.csv` 与 `selection/G_direct_s{…}.json` 共 6 个文件，与 R-own 的对应文件**逐字节相同**。不同就停下报告，不在几份结果之间选择。
3. 拟合失败记录（`fits.jsonl` / failures）如实列出；主流程阳性对照的 `status` 照实报告（含 incomplete）。
4. 诊断目录各 11 个文件，无 `final/`、权重、θ / 阳性对照 / B* 键。

## 3. 访问记录

真实标签表由 dev 真值算出。照先例在 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 追加：三次运行各一条（时间、表头 SHA、解锁文件 SHA、用途"策略阶段真实标签运行"），以及"第一次查看策略收益"的时间一条。不读真值 H5，不调用 `check_split`。

## 4. 报告（只给定义、数字与核对结果，不解读）

写 `REPORT_CL231.md`：
- **主结果（只取 R-own）**：照登记 P7、P8 的清单原样列出 `report_P7.json`、`report_P8.json` 的全部内容（三个系统与三系统平均）：各策略的 U、分量、出手率、regret；θ1–θ4 的点值、名义带、与 0 和 Δ 的关系（只写超过 / 未超过）；阳性对照；B*；强制出手诊断；E-sel；迁移表；选择记录（各外折与最终的 T*、τ*）。
- **诊断（只取两个 `--diag-out`）**：照补充说明 04 第 4 节的穷尽清单；逐日配对差附 CSV。
- 第 2 节各项核对结果；三次运行的用时、所用卡与同卡进程、峰值内存。
- 取回本机的只有报告类文件（JSON、CSV、选择记录、动作表、日志）；权重与标签数组留在 241。交付 `SHA256SUMS_CL231.txt`。

## 5. 做完就停

不读 confirmation 或 sealed，不生成确认集动作，不封存或解封任何东西；不启动非自车实验；不做登记与补充说明以外的任何分析、作图或解读；不因结果改动任何文件。回复里给出报告的完整 SHA-256、第 2 节核对结果，以及三系统平均的 θ1–θ4 与两个诊断的配对差（点值与带）。

## 约束

- 241：密钥 SSH，`-o BatchMode=yes`；VPN 断线照 CL221 的规则重连（`rasdial NEWSLAB442`，Windows 已保存凭据，一次断线最多 3 次）；不用 sudo；不 kill 或修改任何其他进程；不向已存在的终端发送输入；不删除已有文件。
- 不改 v1.2 代码、标签表、特征表、解锁文件。遇到不确定的路径、参数或逻辑，停下报告，不要猜。
