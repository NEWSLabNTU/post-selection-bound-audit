# REPORT CL217：种子 1 后续派发（CL182 v3、CL183 v3）在当前状态下的复核（只读）

- 派发 `PROMPT_CL217_seed1_dispatch_recheck.md`，本机实测 SHA `9b9ac13ae9899fa778429acc284e8bbdfff7bde5ef1ec6833cd7913c95491922`，与用户消息一致。2026-11-15，+08:00。
- 七份输入的 SHA 全部与派发表一致（§6）。
- 本机只写了本目录。CL182、CL183 派发文以及其他已有文件都没有改。
- 241 只连了一次（本机 20:26:44–20:28:59；241 时钟 20:27:07–20:28:51），rc 0，stderr 0 B：
  - 密钥加 `BatchMode=yes`、`StrictHostKeyChecking=yes`，第一条命令是 `nvidia-smi`；
  - 只读 SHA、`stat`、`du`、`df`、`ls` 与进程状态；
  - 没有写入，没有启动、终止或改动任何进程，没有用 sudo；
  - 没有读真值、confirmation 或 sealed，也没有列它们的目录。
- VPN：NEWSLAB442 当时已经连着，没有拨号。没有连 243，没有启动多代理工作流。
- 行号是本次读取版本的文本行号。"CL182:n"指 CL182 v3，"CL183:n"指 CL183 v3，"CL181:n"指 CL181 v2。

## 1. 一页结论

| 派发 | 结论 | 必须改的地方 |
|---|---|---|
| **CL182 v3** | **需改后派发** | 甲-2：第 4 节说 B6"前向可以与第 1 节并行，只有对账要等"，但 `cl178_b6.py run` 的前向、真值读取与对账在同一个进程里，拆不开。<br>甲-3 中属于 CL182 的部分：第 6 节没有要求把留在 241 的 `actions.csv`、`store_s1.npz` 的 SHA 写进 `SHA256SUMS_CL182.txt`，而 CL183 要从这份清单读取。 |
| **CL183 v3** | **需改后派发** | 甲-3：第 0 节规定种子 1 的期望 SHA 全部从 `SHA256SUMS_CL182.txt` 读取。<br>但包装脚本还需要种子 1 的 B7 逐窗表，以及 (1,2)、(1,3) 的 CL168 表 3、表 4 的期望 SHA。这些都在 CL183 自己的第 1、3 节里才产生，不可能出现在 CL182 的清单里。按字面执行，包装脚本会以 WrapStop 停下，第 1、4 节的结果缺失。 |

- **派发前提**（甲-1，属于 CL181 v2）：CL181:16 把 243 上可以读的文件限定在部署目录 `code/task_CL107_formal_v3/` 之内。
  - 实际上 `RUN_LINEAGE.jsonl`、`run_events`、`step_log` 与 epoch 100 checkpoint 都在运行写域 `runtime/task_CL107_formal_v3/` 下。
  - CL181 执行方若严格照文字，会按 CL181:42 停下，种子 1 的 checkpoint 就到不了 241，CL182、CL183 也无从派发。
- **241 现状**：
  - CL182、CL183 运行要读的 68 个服务器文件全部存在，SHA 全部与派发或其引用一致。
  - 没有任何一步依赖 CL207 删除的 `h5_trainorder/`。
  - 只有 B6 用 GPU。按种子 2、3 同模型、批大小 128 的实测（4,404 MiB），≥ 8 GiB 的共卡规则下能运行。读取时 GPU1 空闲 15,314 MiB，满足规则；GPU0 空闲 7,802 MiB，不满足。用时无法确认（丙）。
  - `/home` 剩余 5.93 TB，远大于种子 2、3 同类产物约 19.9 GB 的规模。
- **SHA**：派发与其引用的 50 处本机 SHA、68 个服务器文件的 SHA 都对得上，没有发现不符。

## 2. 问题 1：CL185 各项现在的落点（只列证据）

| CL185 项 | 现在由哪份文件的哪一处处理 | 状态 |
|---|---|---|
| 甲 T-A1（跨宿主数值差异） | CL181 v2、CL182 v3、CL183 v3 都没有提到宿主差异或披露要求（CL181:14–15 只写种子 1 在 243 训练）。已有裁定见 CL185:55（CL125 RULINGS…seed2_launch_values:9–14） | 三份派发里**未出现**。这是训练层的事实，派发改动解决不了 |
| 丙 T-C1（种子 1 终态与 epoch 100） | CL181:16–21 列出要读的终态文件；CL181:22 要求每一跳的 SHA 等于 lineage 最后一行；CL181:27 写明没结束就停 | 流程上已处理，事实要等 CL181 执行。读取范围与实际目录不符，见**甲-1** |
| 甲 E-A1（CL168 写死种子 2、3） | CL183:7 用 CL189 冻结的 `wrap_cl168.py`（WRAPPER_BINDING §2.1、§5，回放与角色互换都通过）；CL183:9 写定 m = 3.2495481599264366，与 PROMPT_CL168:31 一致 | 已处理；期望 SHA 的来源还有缺口，见**甲-3** |
| 甲 E-A2（CL176 替换不完整） | CL183:7、10 用 `wrap_cl176.py`（WRAPPER_BINDING §2.2、§4，read_t3 只改方向字典一行）；CL183:30 列出替换项 | 已处理；期望 SHA 的来源见**甲-3**，L30 的文字见**乙-4** |
| 甲 E-A3（B6 依赖窗口表） | CL182:36 写明对账要等第 1 节的描述量 | **部分处理**：仍然写着"前向可以并行"，但脚本拆不开，见**甲-2** |
| 甲 E-A4（种子 1 缺 CL155、CL158 事后分析） | CL182:23–28 新增第 2b 节；登记补充说明 7（`8f00ad6a…`）第 1–5 项 | 已处理 |
| 丙 E-C1（种子 1 产物与输出目录未定） | CL182:7 写定 241 上的父目录 `formal_s20261006/`；CL183:14 只写"新建子目录"，没有父目录 | 部分处理（见乙-6）。实际结果仍然要等执行 |
| 乙 B11（CL181 合并、中转、选卡） | CL181:3 写明已并入 B11、B12；CL181:22、38 | 已处理 |
| 乙 B12（243 读取范围） | CL181:16–21 | 已列出名单，但目录限定错了，见**甲-1** |
| 乙 B13（种子 2 回放与禁读冲突） | CL182:42 允许回放测试（只比较字节） | 已处理 |
| 乙 B14（真值访问记录） | 打分与描述量：CL182:15，每次读取单独记一条。store：CL182:20 | 打分与 store 已处理；**B6 部分没有处理**（CL182:32 仍写"非 ego 真值访问"），见乙-3 |
| 乙 B15（store 与打分逐值相等） | CL182:21 | 已处理 |
| 乙 B16（B6 两次验重与"不重跑"） | CL182:37 | 已处理 |
| 乙 B17、B18（三种子共同输出；参数支持） | CL183:16–37 | 不变，依旧成立 |
| 乙 B19（v1.1 读表器版本） | CL183:37 止于写表头，不读表 | 不变；冻结记录 FREEZE_RECORD_v1_1 已改用 8aaa2dfd…（CL185:204） |
| 乙 B20（显式 SHA 都相符） | 本次重算（§6） | 依旧相符 |
| 乙 B01–B10（训练层） | 派发不涉及 | 不变 |

## 3. 问题 2：与 CL181 v2 的衔接

| CL182、CL183 要读的东西 | CL181 v2 产出的名字与位置 | 判断 |
|---|---|---|
| checkpoint 与它的 SHA（CL182:12"以 CL181 的报告为准"） | CL181:22 241 `/home/thsxw/cl131/formal_s20261006/ckpt/`，SHA 等于 lineage 最后一行；CL181:46 回复里给 checkpoint SHA | 一致。文件名要等 lineage 才能定；CL185:214 推得 `epoch=100-b067089d59cd14d7d.ckpt`，没有确认 |
| 账本（CL182:12） | CL181:28 照 CL165 §5，布局是 `formal_s20261006/ledger/`（REPORT_CL165:79） | 一致 |
| 门报告与 S0 对账目标（CL182:13） | CL181:46 门的结论；照 CL166 交付 `GATE_RESULT.json`、`GATE_PER_WINDOW_S0.csv`（REPORT_CL166:96–98） | 一致。报告正文是四舍五入值，见乙-1 |
| B6 需要的 `code/bound_seed2.json` 与冻结稿副本 | 照 CL165 §2 复制 `code/`（REPORT_CL165:43）；照 CL166 复制冻结稿到 `gate/`（REPORT_CL166:91） | 一致（继承布局） |
| 输出目录 | CL181:5 241 `formal_s20261006/`（新建）；CL182:7 在它下面新建子目录 | 一致。241 上 `formal_s20261006` 目前不存在（stdout:190），可以新建 |
| "共卡规则同 CL181"（CL182:38） | CL181:38：两张卡空闲时分开跑；两张卡都不满足 ≥ 8 GiB 时，每 30 分钟复查一次，最多等 12 小时 | **不够清楚**：等待条款写在"可以无人值守"一节里，没说 CL182 是否同样适用；CL178 原脚本不满足时立即退出。见乙-2 |
| 前提：CL181 能读到终态并搬出 checkpoint | CL181:16 的目录限定 | **不成立**，见甲-1 |

## 4. 问题 3：241 现状下能否执行

### 4.1 文件存在与 SHA

一次 SSH 的原始输出在 `ssh_241_stdout.txt`，比较脚本 `cl217_compare_241.py`，结果 `compare_241.json`。

- **68 / 68 个文件 SHA 与登记值一致**。逐项列表与每个期望值的出处见 `compare_241.json`，摘要如下：
  - dev H5 `dev_cl133/h5_b1/0.h5`（23,043,800,111 B）`ab698b23…`；provenance `06a8e24c…`；场景映射 `31a32838…`；
  - cache_v2 头 `b3beef9b…`、`WINDOWS.jsonl` `0cf18363…`；种子 2、3 账本头 `26583fe3…`、`9657d50f…`；
  - 冻结稿的两份 241 副本 `9bc95cf8…`；城市表 `8998cbaa…`；783 名单 `b40aafc4…`；`stat_inference.py` `f102a34b…`；评分器两文件；`cl152_desc.py`、`cl167_wrap.py`；
  - 种子 2、3 的 `actions.csv`、`windows.csv`、`SUMMARY.json`、`window_quantities.csv`、`T1_B1.csv` 等；
  - CL155、CL158 原脚本；`store_s2/s3.npz` 与旁注文件；`cl169_store.py`、两个 CL169 包装脚本；
  - CL172 抽样器、`cl172_run.py`、`cl172_analysis.py`、B7 两张表；CL168 原脚本、表 3 与表 4；`cl178_b6.py`、B6 两颗种子的结果；
  - CL173 转换器三个文件、两份切片头、特征表 `MANIFEST.json` `9b52932d…`。
- 种子 2 的 `code/` 共 21 个文件，与 CL165 复制清单 `s2_code_dst_sha.txt`（`4c22df8c…`）逐项相同。
- `bound_seed2.json` 列出的 16 个 UniTraj 文件在隔离目录下 16 / 16 一致。
- CL176 `run/r1` 的 6 个文件与本机 `results/r1.sha256` 相同。
- 环境 python（符号链接）与 UniTraj 隔离目录都存在。

**CL207 删除的副本**：
- 基目录 `/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/` 为空（stdout:191–194）。
- 上面 68 个路径没有一个在其下。
- 模型从 `unitraj/configs/*.yaml` 构造，不碰训练数据（`model_adapter.py:100–105`）。
- 本机所有相关脚本中只有 CL165 `s4_cmp403.sh:26–27` 引用 `…/dev_cl133/data/h5/dev-v1-autobot-full/0.h5`（旧 dev H5，属于 CL181 范围）。它不在删除清单里，`stat` 显示存在（22,508,087,979 B），本次没有算 SHA。
- 结论：**没有任何一步依赖 CL207 删除的训练 H5 副本**。

### 4.2 GPU（只做判断，没有启动任何 GPU 任务）

241 在 20:27 的状态（`ssh_241_stdout.txt:9–56`）：

| 卡 | 空闲 | 其上进程 |
|---|---|---|
| GPU0 | **7,802 MiB**（< 8,192） | WOMD 种子 20261006 entry 835080，10,258 MiB；sf_server 1616584，7,384 MiB；Carla（aeon）约 6.5 GB；利用率 100% |
| GPU1 | **15,314 MiB**（≥ 8,192） | WOMD 种子 20261007 entry 1108797，10,258 MiB；Carla 约 6.4 GB；利用率 55% |

- **只有 CL182 第 3 节（B6）用 GPU**：
  - CL182 第 1、2、2b 节照 CL167、CL169，只用 CPU（REPORT_CL167:7、REPORT_CL169:7、`s_score.sh:24`、`s_desc.sh:23`）；
  - CL183 全部只用 CPU（CL183:14）。
- **B6 显存**：CL178 没有记 B6 的显存。用同一模型、批大小 128、`highest` 的实测作替代：
  - CL165 账本进程 4,404 MiB（REPORT_CL165:80）；
  - CL135 测速时批大小 128 的峰值 2.10 GB（REPORT_CL135:219）。
- **判断**：B6 在 ≥ 8 GiB 的规则下能放下。读取时只有 GPU1 满足规则，CL178 的选卡逻辑（`s1_launch.template.sh:47–51`）会选中 GPU1。
- **B6 用时**：种子 2、3 在空卡上 preflight 0:15，run1 7:18，run2 10:59（`results/s2/*.time`、`s3/run1.time`）。现在要与 WOMD 共卡，用时会更长，数值无法确认（丙-2）。
- **WOMD 占卡时长**（外推，不是实测）：
  - REPORT_CL213_RESTART:45、59–60：3,801 步/epoch，首次检查约 10 分钟 1,023 步，折合约 37 分钟/epoch，100 epoch 约 62 小时；
  - 两张卡预计到 11-18 前后仍被 WOMD 占用，之后第三颗接续在其中一张卡上；
  - 所以 CL182 届时将是共卡运行。
- **CPU**：24 核，load average 62.58 / 68.90 / 61.43；可用内存 89,789,497,344 B。
  - 种子 3 在空闲机器上的 CPU 用时：打分 4:55；描述量 3:05；store 2:43；CL172 每次 7:54；CL173 转换 7–12 s，核对约 3:10。
  - 现在负载下会更慢，数值无法确认（丙-2）。
  - 内存峰值都在 4.8 GB 以内（B6 run 4,769,232 kB），够用。

### 4.3 输出盘空间

- 种子 2、3 的产物都写在 `/home`，读取时剩余 **5,934,222,131,200 B**（`df`，stdout:64）。
- 种子 3 同类产物（`du -sb`，stdout:196–212）：

| 范围 | 内容 | 字节 |
|---|---|---|
| CL181 一侧 | ledger、gate、code、ckpt、t3、out | 12,472,784,188 |
| CL182 一侧 | cl167、cl169_posthoc_s3（两份 store）、cl178_b6（两颗种子） | 812,411,292 |
| CL183 一侧 | cl168、cl172、cl176、cl173_converter、cl189 | 6,578,544,992 |
| 合计 | | **19,863,740,472（约 19.9 GB）** |

- 合计约为 `/home` 剩余空间的 0.33%，**够用**。
- `/mnt/evo` 剩余 131,579,109,376 B（94%）。CL207 删除后是 612.5 GB，现在回落，只记录不调查。CL182、CL183 按先例不在 `/mnt/evo` 写入。

## 5. 发现（附建议的修改文字）

### 甲（会导致失败或缺结果）

**甲-1（CL181 v2，CL182、CL183 的派发前提）：243 读取范围限定在部署目录，但 lineage、日志与 checkpoint 在运行写域**

- 证据：
  - CL181:14 把"训练目录"定义为 `…/code/task_CL107_formal_v3/`；
  - CL181:16 规定"允许读取的文件只限训练目录 …/code/task_CL107_formal_v3/ 之内"；
  - CL181:19–20 列出 `RUN_LINEAGE.jsonl`、`run_events`、`step_log_rank0.jsonl` 与 epoch 100 checkpoint；
  - CL181:22 要求每一跳的 SHA 等于 `RUN_LINEAGE.jsonl` 最后一行。
- 实际布局：
  - 第 8 次状态读取 `PAYLOAD.json:26–27` 显示 `deploy_dir` 为 `…/code/task_CL107_formal_v3`，`write_domain` 为 `…/runtime/task_CL107_formal_v3`；
  - `FORMAL_JUDGEMENT.json:7`、`:613` 显示运行记录与 checkpoint 的路径都在 `…/runtime/task_CL107_formal_v3/formal-s20261006-v3/` 下；
  - CL185:212–214 同样列在 runtime 下；`job/terminal.json` 与 stderr 在 code 下（`PAYLOAD.json:33–39`、CL185:212）。
- 后果：严格执行时，CL181:42 的"需要在 243 上做超出第 0 节的任何操作"就会触发停止，种子 1 的 checkpoint 不会到 241。
- code 目录里是否有指向 runtime 的链接，不连 243 无法确认（丙-4）。
- 建议：CL181:16 原文

  > 243 上只读：只允许 `ls`、`stat`、`tail`、`sha256sum` 与读取文件内容；`ionice -c2 -n7`、`nice -n 19`。**允许读取的文件只限训练目录 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/` 之内的以下几类**（CL185 B12 的更正）：

  替换为

  > 243 上只读：只允许 `ls`、`stat`、`tail`、`sha256sum` 与读取文件内容；`ionice -c2 -n7`、`nice -n 19`。**允许读取的文件只限以下两个目录之内的以下几类**（CL185 B12 的更正）：部署目录 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/`（运行配置、`job/` 下的 job payload、`terminal.json`、stderr）与运行写域 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/`（`RUN_LINEAGE.jsonl`；lineage 指明的 `runs/<run_id>/` 下的 `run_end_record.json`、`run_events.jsonl`、`step_log_rank0.jsonl`；lineage 最后一行 `checkpoint_path` 指向的 epoch 100 checkpoint）：

  另把 CL181:19 的"运行目录里的"改为"上述两个目录里的"。

**甲-2（CL182 v3 §4，第 36 行）：B6 的前向与对账在同一个进程里，不能"前向并行、对账后做"**

- 证据：`cl178_b6.py` 的 `run`（259–335）在同一个进程里依次做：
  - 前向（269–276）；
  - 解锁并读真值（277–306）；
  - 写 `records.csv`（309–314）；
  - `reconcile(egorows, a.window_table)`（317），在 210 行立即打开窗口表；
  - 写 `SUMMARY.json`（332）。
- 脚本里没有等待窗口表的逻辑。不读真值、可以提前跑的只有 `preflight`（232–256）。
- 后果：若照 CL182:36 先启动 B6 `run`，窗口表还没写出时，进程会在已经读过一次真值之后失败。结果是没有 `SUMMARY.json`，B6 缺失；要补就得再读一次真值，与 CL182:44 的"不重跑"冲突。
- 另外，CL182:36 的依赖列表漏了账本（`--ledger` 是必填参数，见 341–343 行；preflight 用到账本，见 239–244 行）。
- "放在另一张卡上"也与第 1 节只用 CPU 的事实不符（REPORT_CL167:7）。这一处并入本条一起改。
- 建议：CL182:36 原文

  > - 第 3 节（B6）的前向只依赖 checkpoint、缓存与 dev H5，可以与第 1 节并行，放在另一张卡上；但它的 ego 对账要读第 1 节描述量产生的窗口表（`S0_top1`、`S0_min`），所以**对账与汇总必须等第 1 节的描述量完成后再做**。第 2 节在第 1 节之后。

  替换为

  > - 第 3 节（B6）的 `cl178_b6.py preflight`（不读真值）只依赖 checkpoint、账本、缓存与 dev H5，可以与第 1 节（只用 CPU）并行。`cl178_b6.py run` 在同一进程内依次做前向、真值读取与对账，不能拆开，所以**`run` 必须等第 1 节描述量的 `window_quantities.csv` 写出并核对 SHA 之后才启动**。第 2 节在第 1 节之后。

**甲-3（CL183 v3 §0 第 8 行，连带 CL182 v3 §6 第 48 行）：种子 1 的期望 SHA 不能全部从 `SHA256SUMS_CL182.txt` 读到**

- 包装脚本需要的期望 SHA：
  - `wrap_cl168.py` 需要 `--expect-actions-a/b`、`--expect-windows-a/b`（111–129 行）；
  - `wrap_cl176.py` 需要 store、窗口量表、B7 逐窗表、CL168 表 3 共 7 项的 `--expect-*`（160–187 行）；
  - 每项必须以 `list::`/`json::` 恰好命中一次，否则 WrapStop（91–109 行；WRAPPER_BINDING:69–71）。
- 种子 2、3 的先例：
  - `actions.csv` 的 SHA 取自 CL169 的包装记录 JSON，store 取自旁注 `.sha256`（`cl189_real_tests.py:43–50`）；
  - 本次核对，`SHA256SUMS_CL167.txt` 里没有 `actions.csv` 一行，`SHA256SUMS_CL169.txt` 里没有 `store_s3.npz` 一行。
- 而 CL182:48 没有要求清单列出这些留在 241 的文件。
- 更根本的是，种子 1 的 B7 逐窗表（CL183 第 3 节产出）与 (1,2)、(1,3) 的 CL168 表 3、表 4（CL183 第 1 节产出）都在 CL183 内部产生，不可能出现在 `SHA256SUMS_CL182.txt` 里。
- 后果：按 CL183:8 字面执行，第 1 节可能停、第 4 节必停，结果缺失。
- 建议 1：CL182:48 原文

  > `REPORT_CL182.md`（第 1、2、2b、3 节各自的验收数字与表；只给定义、数字与核对结果）、`SHA256SUMS_CL182.txt`。

  替换为

  > `REPORT_CL182.md`（第 1、2、2b、3 节各自的验收数字与表；只给定义、数字与核对结果）、`SHA256SUMS_CL182.txt`。清单里另外各列一行留在 241 的 `actions.csv`、`store_s1.npz` 与 B6 的 `records.csv`，条目名写 241 绝对路径，SHA 在 241 上计算。

- 建议 2：CL183:8 原文

  > - 种子 1 输入的期望 SHA 从 `SHA256SUMS_CL182.txt` 读取；种子 2、3 的来源照 CL189。

  替换为

  > - 种子 1 的 `actions.csv`、`windows.csv`、`store_s1.npz`、`window_quantities.csv` 的期望 SHA 从 `SHA256SUMS_CL182.txt` 以 `list::` 读取（条目名照该清单）。种子 1 的 B7 逐窗表，以及 (1,2)、(1,3) 的 CL168 表 3、表 4，由本任务第 1、3 节产出：各节完成后先把产物的 SHA 写入本任务的中间清单 `SHA256SUMS_CL183_STAGE.txt`（只追加，不改），第 4 节以 `list::` 从它读取。种子 2、3 的来源照 CL189。

### 乙（文字不清，但不改变结果）

**乙-1（CL182:13）：对账目标应写明取全精度文件**
- CL167 的核对读的是 `GATE_RESULT.json` 与 `GATE_PER_WINDOW_S0.csv` 的全精度值（`cl167_consistency.py:1–4, 23, 36`），报告正文只有 297.25、121.74（REPORT_CL166:41–43）。
- 原文："一致性核对的目标换成 CL181 门报告里种子 1 的 S0 数值；"
- 替换为："一致性核对的目标换成 CL181 交付的 `GATE_RESULT.json`、`GATE_PER_WINDOW_S0.csv` 中种子 1 的 S0 全精度值（逐窗与日等权均值，容差同 `cl167_consistency.py`）；"

**乙-2（CL182:38）："共卡规则同 CL181"没说等待条款是否适用**
- CL181:38 的 30 分钟复查、最多 12 小时写在"可以无人值守"一节里；CL178 的脚本不满足时立即退出（`s1_launch.template.sh:47–51`）。
- 原文："- 共卡规则同 CL181。"
- 替换为："- 共卡规则同 CL181 第 3 节（含：两张卡都不满足剩余 ≥ 8 GiB 时每 30 分钟复查、最多 12 小时，仍不满足就停下报告；不终止或挤占任何训练；OOM 即停）。"

**乙-3（CL182:32）：B6 的真值访问不只是非 ego**
- 代码读 33,678 条全部记录的真值，含 2,915 条 ego（`cl178_b6.py:277–306`；REPORT_CL178:76）。这是 CL185 §4.3"B6 访问"一项，没有处理。
- 原文："非 ego 真值访问记一条（种子 1，用途 B6）。"
- 替换为："B6 的真值访问（ego 与非 ego 共 33,678 条记录，代码解锁用途 `scoring`）记一条（种子 1，记录用途 B6）。"

**乙-4（CL183:30）：自迁移目标的来源写成了"窗口表"**
- 包装脚本取的是两颗种子 `T1_B1.csv` 中 H̄ 那一行（WRAPPER_BINDING:50；`wrap_cl176.py:137–141`）。
- 原文："两个自迁移目标（各自种子的 H̄，取 CL152 / CL167 / CL182 的窗口表）"
- 替换为："两个自迁移目标（各自种子的 H̄，取 CL152 / CL167 / CL182 的 `T1_B1.csv`）"

**乙-5（CL183:26）：CL172 运行的输入与验重没写全**
- `cl172_run.py` 还需要种子 1 的 `window_quantities.csv`（`--windows`，CL172 模板:35）。
- CL172 要求两次完整运行逐字节相同（PROMPT_CL172:30；模板:34–41）。
- 原文："跑种子 1（`store_s1.npz`；直接运行，见第 0 节）。"
- 替换为："跑种子 1（`store_s1.npz` 与 CL182 的 `window_quantities.csv`，`--seed s1`；直接运行，见第 0 节；照 CL172 跑两次，要求逐字节相同）。"

**乙-6（CL183:14）：241 写域没有父目录**
- CL183 的转换步骤若照 CL173 的布局写到已有的 `cl173_converter/slices/`，就违反了"只写新建子目录"。
- 原文："241 上只写新建子目录。"
- 替换为："241 上只写新建目录 `/home/thsxw/cl131/cl183_seed1/`（开工前不存在）及其子目录，不写入任何已有目录（包括 `cl173_converter/slices/`）。"
- 目录名是建议，由审查方定。

### 丙（本次无法确认）

- **丙-1**：241 上 CL189 包装脚本的副本没有核到。
  - 本次脚本的路径写成了 `/home/thsxw/cl131/cl189_wrappers/wrap_cl168.py` 等，输出四行 MISSING（stdout:133–136）。
  - 按 CL189 的部署模板（`s_launch.template.sh:9, 23`），实际位置是 `…/cl189_wrappers/src/cl189_cross_seed_wrappers/`。这是本次脚本的错误，不是服务器的状态。
  - 为避免再次连接，没有补读。CL183 第 0 节用的是本机冻结的包装脚本，本机 SHA 都与 WRAPPER_BINDING:11–15 一致，不影响执行。
- **丙-2**：B6 与各个 CPU 步骤在共卡、高负载（load average 约 62）下的实际用时。
- **丙-3**：派发时（11-16 以后）两张卡的空余显存。GPU0 上 sf_server、Carla 的占用会变化；20:27 时只有 GPU1 满足规则。
- **丙-4**：243 的 `code/task_CL107_formal_v3/` 里是否有指向 runtime 的链接（与甲-1 有关）。按派发不连 243。
- **丙-5**：第 2b 节回放测试要比较的 CL155、CL158、CL169 原交付输出文件，241 上只核了两个原脚本与 `T4_A4_cross_metric.csv`，其余没有逐个算 SHA。本机的交付副本可以作为比较基准。

## 6. 问题 4：SHA 是否对得上

- **本机 50 处，全部一致**（`cl217_sha_check.py` → `sha_check_local.json`），包括：
  - CL181 v2 引用的 v1 `436ebd72…`、CL185、第 8 次读取报告、REPORT_CL165、REPORT_CL166；
  - CL182 v3 引用的 REPORT_CL167 `206ef91b…8e35`、`cl152_desc.py`、`cl167_wrap.py`、冻结稿、补充说明 7、REPORT_CL169、`cl178_b6.py`；
  - 补充说明 7 内的 8 个 SHA；
  - CL183 v3 引用的抽样器、分析脚本、补充说明 6、`cl176_cross.py`、CONVERTER_BINDING；
  - WRAPPER_BINDING 内的 11 个 SHA；CONVERTER_BINDING 内转换器的 3 个；本派发的 7 个输入。
- **241 上 68 个，全部一致**（§4.1）。
- 只记事实：CL182 v3 第 3 行提到 v2，但本机目录里只有 v1（`70f5a2b4…`）和 v3，这不是 SHA 问题。CL182 第 2 节没有写 `cl169_store.py` 的 SHA，补充说明 7 写了 `cfdd44d3…`，本机与 241 都一致。

## 7. 读过的文件（本机，SHA-256）

`T5` 相对路径。

| 文件 | SHA-256 |
|---|---|
| cl217_seed1_dispatch_recheck/PROMPT_CL217_seed1_dispatch_recheck.md | 9b9ac13ae9899fa778429acc284e8bbdfff7bde5ef1ec6833cd7913c95491922 |
| cl182_seed1_scoring_store_b6/PROMPT_CL182_seed1_scoring_store_b6_v3.md | 1c8481e666cdace49e6f523bf92835ab295e0623e099191e1e71a87a33511c29 |
| cl183_seed1_cross_seed_and_slices/PROMPT_CL183_seed1_cross_seed_and_slices_v3.md | fff262ef661d2021ca3d72c69cf900ecd745fa48936cc48e0ab2b419b84e012f |
| cl181_seed1_labelfree_and_gate/PROMPT_CL181_seed1_labelfree_and_gate_v2.md | e948c352dbc5b86317aac7c3103512558f150ca82a20a53b835f863a923a0f5c |
| cl185_seed1_consistency_review/REPORT_CL185.md | 35ba171f27bcc0d260d7462eb82436c038d3b98899388aff09224d673ddfe156 |
| cl189_cross_seed_wrappers/WRAPPER_BINDING.md | 79d25e9b86debdc840684fbdb815c5e7330567ae12042e14742fa97357545b1d |
| cl189_cross_seed_wrappers/REPORT_CL189.md | a4818de571b713cb38b5b8d99f671dc66ff07b6549deee9c664154aff50164f2 |
| cl207_delete_nuplan_copy_241/REPORT_CL207.md | 65cf116c2d3f29929b44ca2513fe87d22b56c1baa2e355b40abeb6aa4be73e24 |
| cl167_seed3_scoring_and_descriptives/PROMPT_CL167_seed3_scoring_and_descriptives.md | 3c4a33195ccb7d9ac6d1c07c1a5503ff74665a97994a3a541eb1fbf80c879d3f |
| cl167_seed3_scoring_and_descriptives/PROMPT_CL167_SUPPLEMENT_01.md | 464f639b305f7738a3b6e9b520cf7e8bfb69ec7321c1ededf815de791b38827d |
| cl167_seed3_scoring_and_descriptives/REPORT_CL167.md | 206ef91b27ddb77fc5112517101221cedcf5990b01cf0a4b4fde56496b928e35 |
| cl167_seed3_scoring_and_descriptives/cl167_wrap.py | cb7b0d3826419ab6ecf28a53c1ec11a700c3cd76510d43f2b08fc5fa3b5668c4 |
| cl167_seed3_scoring_and_descriptives/cl167_consistency.py | 1c0b31f3877d2a61c114168f560028f7849dd0c0ec17110b981bf2a6bfb88e48 |
| cl167_seed3_scoring_and_descriptives/s_score.sh | 73bfe11a67e1cbdfdbfea9e6e68b3496541b03f9ebaabceaa7223804a63d7a9b |
| cl167_seed3_scoring_and_descriptives/s_desc.sh | b8c4ed909bc4a629e8fd56f8832b68dc3f460fb6cd83b5c442fb63061a3d316f |
| cl167_seed3_scoring_and_descriptives/s_tests.template.sh | 2aa04e04a63221cffa1b38a2b327617c0a10752b9ee37224327246c1efb61388 |
| cl167_seed3_scoring_and_descriptives/SHA256SUMS_CL167.txt | 9da5163f1b5bb00e2d6722d63805a8778081d413d912a641fffbbe4e3f5c4435 |
| cl169_seed3_posthoc_replication/PROMPT_CL169_seed3_posthoc_replication.md | 9fcfe0e026edfe702016a4baa672c01923fa5612be9036700116e34dc499d500 |
| cl169_seed3_posthoc_replication/s_launch.template.sh | 025c0537580e9491db5fc38a02aa48dbe077a595fa42872fd5776ea8c4d8bc0b |
| cl169_seed3_posthoc_replication/cl169_store.py | cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959 |
| cl169_seed3_posthoc_replication/cl169_wrap155.py | 6fcc94cfc2de1d2b665d931ca730577cb71c425d1d5dd8829d174ec36a6e4a14 |
| cl169_seed3_posthoc_replication/cl169_wrap158.py | ec35068a9a60d5847aa1f7a554edc63e69ba6790a1c004d70cb96eaca994fd15 |
| cl169_seed3_posthoc_replication/SHA256SUMS_CL169.txt | f428b8565e4f2884707a4b0354cb4b34a7b9895e81b51e0b66248bb62ede38be |
| cl169_seed3_posthoc_replication/results/store/store_s3.time | 921bfc7a2e7d8a89e0508739bde4cda51b285a1a353be9c83ba53b6f74fa9db1 |
| cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_07.md | 8f00ad6a0e77a5be47fd512528b25ee9255aae13ee75ae1ccde355e8763c233f |
| cl178_b6_ego_vs_nonego/cl178_b6.py | ad152d17a84eff6983999817a932c8e1cc4f05a0f99ed749408f31a296bba495 |
| cl178_b6_ego_vs_nonego/REPORT_CL178.md | 4d5ed9573bf6c1bce29da967a948c027e1f1261a7111aca80237b5824125945f |
| cl178_b6_ego_vs_nonego/PROMPT_CL178_b6_ego_vs_nonego.md | 7e863dd85ab3512aba099bfda9e388aab4bf1a450c6fdda91a093a759b62973d |
| cl178_b6_ego_vs_nonego/s1_launch.template.sh | 6b25b960a617f6f36ed643708da79b63a9710643b2835dca8bebe0c4defa83ea |
| cl178_b6_ego_vs_nonego/SHA256SUMS_CL178.txt | 2eca1ef6b2e33edc45190a4c3243cae71ebcf51ad5be5c5b0ed762be16d37f49 |
| cl178_b6_ego_vs_nonego/results/s2/preflight.time | 0b6d2ed9eaae9275c4edac5a18b904104fd5ee6b6114266bd144c19ce7f27876 |
| cl178_b6_ego_vs_nonego/results/s2/run1.time | a9b8a07226b502a3ba7096cad122363402356ee63af05aa6ff2755b553ae440e |
| cl178_b6_ego_vs_nonego/results/s2/run2.time | 37058a536c3166407d75458753cc7b07b3a17880f6fc294c1dca1275407bb05c |
| cl178_b6_ego_vs_nonego/results/s3/run1.time | 9dab64f3977dd22517f4707e4abbc355e47d1d6d7ef4dcc082772aea1ae728bd |
| cl178_b6_ego_vs_nonego/results/s2/run1.stderr | cc66ea7ee3a1a967c00132fed81643cb236d2dfa4733c2356835b35d69ff3db5 |
| cl165_seed3_formal_labelfree/REPORT_CL165.md | 0969b912ecdc1455b16a81024e07fbffac5948eba27c252abe45c5c52c6440cc |
| cl165_seed3_formal_labelfree/s4_cmp403.sh | 1bd3b43f041c645c60dc024b63468e2d6beb07e12b12152510e1f81474f3d179 |
| cl165_seed3_formal_labelfree/results/out/s2_code_dst_sha.txt | 4c22df8cb8e62eba1ccd6bc19a9fb687ec1fd26dc8828a737e83e74166197383 |
| cl166_seed3_usability_gate/REPORT_CL166.md | 509871dea324d926bbdc0ed2a06dc5a32dbde05e077f6f9d26ced1e2bd3a03e9 |
| cl135_seed2_formal_labelfree/REPORT_CL135.md（只检索显存行） | 0f5ac15aa2dfee736d65f3f20d948a76fdbc5445ab0cfb9ba13969dd08a5d974 |
| cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md（检索 m） | 907b23e93088889c96a03685f1d9dcd715305338eb4858409bb652d9095993d2 |
| cl168_cross_seed_s2_s3/SHA256SUMS_CL168.txt | 0f883c4dc7e04f802284999d2444e11648a8cd7615c7cf6613b72b400391209f |
| cl168_cross_seed_s2_s3/s_launch.template.sh | 0d53d7173040131394489db5cebfff8b2c7c31cc643f19551b81c14f72d45aa6 |
| cl172_additivity_and_cheap_estimators/PROMPT_CL172_additivity_and_cheap_estimators.md（检索） | 740a6698bc06998cf83b5bdc6231adccff3775f78ccebb8e91500f1aadbbff08 |
| cl172_additivity_and_cheap_estimators/s_launch.template.sh | 8883d7725dacb47788b40f202631e6f2e6a605f70ae09958469fd21acd0f7613 |
| cl172_additivity_and_cheap_estimators/SHA256SUMS_CL172.txt | 853342a5fe3c208069753a18e65018f14efa5acc274f642dfa21ec304ebb8c7a |
| cl172_additivity_and_cheap_estimators/results/s3_r1.time | c9a85f8024ab55b2d5ae6b34176b5520fc220367f53e4d99dac8892c22c2e03b |
| cl176_cross_seed_additivity/s_run.sh | 17485e571a0925b9f7812fa01b91f84d8e0484adb38d49560b1130ab37e6658f |
| cl176_cross_seed_additivity/results/r1.sha256 | cba46412b36fbac3155dce2e94aff62aadb3e0fad9a430fbc65986977d0b2d9e |
| cl152_seed2_oracle_descriptives/SHA256SUMS_CL152.txt | be84506c1b63b561d4cc96e18843ca77c9a1bf5cf417bec73902ea6ef4918130 |
| cl173_label_converter/CONVERTER_BINDING.md | 69ba3bd8fe64cb1b0ff0ade56685effc6d8e1f50daaa7e88fb54d065432c2acb |
| cl173_label_converter/REPORT_CL173.md | b14fbb8e5fa46828bf47d9d2d28159cb8bcfff3f7d7ee48980e7297289354f9a |
| cl189_cross_seed_wrappers/wrap_cl168.py | 2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301 |
| cl189_cross_seed_wrappers/wrap_cl176.py | 73866feb3d791da302740d5d19af0adf165c57a78e8d34d688c072a647ce1dbf |
| cl189_cross_seed_wrappers/cl189_real_tests.py | 787c33e06f2a4822aa840fdbb6271abe3793d70f295b36b446fcee6466ddb1d5 |
| cl189_cross_seed_wrappers/deploy_manifest.sha256 | d12c453211a2e28875731537d37292feff5e9cacc0f13283d5fcc4147300b8d9 |
| cl189_cross_seed_wrappers/s_launch.template.sh | 562bc5c3ae8d7aee7018254c96f2ab7c64b965891b63d033298960df1efdf40c |
| cl213_womd_training/REPORT_CL213_RESTART.md | a3300598bc34c6acad5ca82d560ac61b868029163019cdc69b64e8a518605503 |
| cl213_womd_training/REPORT_CL213_START.md（检索） | e7915530e1b937d67590bf644c72b30fdbeb4602edb821d4a60bb86e63d701c0 |
| cl213_womd_training/PROMPT_CL213_womd_training.md（检索） | b63432971bcebe38f252dc7815d5a687ec78bb3f064fa1dfbbd903e0a8d9d0a9 |
| cl107_formal_v3/evidence/formal/status_read_08/STATUS_READ_08_REPORT_FORMAL.md | 5db97860ab31de2ee91c2236c975d1c85a4b96ab49de8c9910e45d46f31ac79a |
| cl107_formal_v3/evidence/formal/status_read_08/attempt_01/PAYLOAD.json | fcbf27a4ddc31adbc27844aba02642f1ac6df950a98a0dbb0b2c12680022f631 |
| cl107_formal_v3/evidence/formal/status_read_08/attempt_01/FORMAL_JUDGEMENT.json（检索路径） | 64bc023ba1d293199efb508c00abe078c7381a5a2d768d9ff9759e1e909e0d8e |
| cl131_post_seed2_tools/tools/cl131/model_adapter.py（检索） | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb |
| cl131_post_seed2_tools/phase_b/bound_seed2.json | f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6 |
| cl131_post_seed2_tools/phase_b/ssh_log.py（只读，没有使用） | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2 |

**另外，只用于 SHA 重算、没有通读的文件**：
- `sha_check_local.json` 中的 50 项；
- 本机 CL155、CL158 的派发与原脚本；补充说明 6；冻结稿；
- `cl172_sampler.py`、`cl172_analysis.py`、`cl172_run.py`；`cl176_cross.py`；`cl168_cross.py`；
- CL173 转换器 3 个文件；`cl189_compare.py`；`tests/test_wrappers.py`；`results/REAL_TESTS.json`；
- CL181 v1。

## 8. 本次产物

| 文件 | 作用 |
|---|---|
| `cl217_sha_check.py` | 本机 SHA 重算（只读） |
| `sha_check_local.json` | 本机 50 项结果（PowerShell 重定向，带 UTF-8 BOM） |
| `remote_read_241.sh` | 241 只读脚本，SHA `b952c542bc5ba1d5b48cdcac91190d985244d2438319ec503d80893bb3e45df0` |
| `ssh_241_stdout.txt`、`ssh_241_stderr.txt`（0 B）、`ssh_241_rc.txt`、`ssh_241_local_start.txt` | 那一次 SSH 的原始记录 |
| `cl217_compare_241.py`、`compare_241.json` | 241 输出与登记值的比较 |
| `SHA256SUMS_CL217.txt` | 本目录全部文件的 SHA（含本报告） |
