# CL298 代码冻结记录（读真值前）

执行方 Claude Code，2026-11-19 00:58（UTC+08:00，本机时钟）。依据：派发 `PROMPT_CL298_DISPATCH.md`（`9085cfd8…3883`）、简报 `PROMPT_CL298_v0_2.md`（`eeb11bbb…70fb`）、规格 `SPEC_CL298_v0_2.md`（`ee74e296…c487`）、绑定清单 `BOUND_FILES_CL298_v0_2.txt`（`0c8c0ef8…1a04`）、`NOTES_FOR_REVIEWER_CL298_v0_2.md`（`fcf33dfb…b345`，内容为 none）。四件 SHA 开工时核对相符。本任务按派发未使用 workflow、子代理或多代理编排。

## 1　开工核实

- 第 47 次推送：`cl141_timestamp_repo/repo` 的 HEAD 为 `21deda6`（push 47，2026-11-18 23:52:01 +0800），与 `origin/main` 同步；推送内的 `SPEC_CL298_v0_2.md` 摘要与本地相同。
- 本机绑定清单第一段 62 个文件逐件相符；三项限定视图（CL259、CL290 两份逐窗表首行，CL290 报告第 126–165 行）相符。
- 241 预检（ssh_log #499–#502）：首条命令 `nvidia-smi`（#499）。服务器 24 核、125 GB 内存（可用 95 GB），平均负载约 47；`/mnt/evo` 剩余 154 GB，`/home` 剩余 5.4 TB。Python 3.10.22，NumPy 2.2.6，scipy-openblas 0.3.29（DYNAMIC_ARCH，Haswell，MAX_THREADS=64）。`cl131` 工具聚合摘要 `914a27ae…6c26`，与 CL259/CL290 绑定相同。
- 241 上的独立参照整件摘要（只算摘要，未读表体）：CL259 `PER_WINDOW_s20261006/07/08.csv` = `c8f7b5d6…` / `a6c09657…` / `9f40002e…`，`SUMMARY.json` = `937d3004…`；CL290 三份逐窗表 = `0fe2a20c…` / `a646a76e…` / `4bdc91a9…`，`SUMMARY.json` = `bd0b169b…`。本机 `SHA256SUMS_CL290_PART1.txt`（`563032a3…ec3dd`）第 43–45、47 行与之逐项相同。
- nuPlan 无标签输入：`cl162/core.py` `933547df…`、`features_v1.py` `aed1535f…`、`cache_v2/HEADER.json` `b3beef9b…`、三份账本 HEADER（`7feb17bc…`、`26583fe3…`、`9657d50f…`）、三份评分解锁（`a9b85f65…`、`b41769c9…`、`861dbfbb…`）。dev H5 只看元数据：23,043,800,111 字节，mtime 2026-11-11 17:35:19 +0800。未打开标签表，未调用 `R244.load_env`。
- WOMD 输入：`cache/WINDOWS.jsonl` `cde6c99c…`，两份账本 `INDEX.json` `a540ac6f…` / `e312c05e…`，CL279 特征目录四个文件 `400fcf47…` / `2decaf62…` / `7dfd7efe…` / `9e355d5c…`。未列出、未读取任何 WOMD 评估真值。

## 2　时钟

| 读取 | 241 `date -Ins` | 本机（调用前 / 调用后） | 241 − 本机 |
|---|---|---|---|
| #499（首次连接，`nvidia-smi` 之后） | 2026-11-18T23:59:33.579399+08:00 | 23:59:32.509074 / 23:59:33.602958 +08:00 | ∈ [−0.024, +1.070] s |
| #500（单独取时） | 2026-11-18T23:59:40.060996+08:00 | 23:59:39.163119 / 23:59:40.079187 +08:00 | ∈ [−0.018, +0.898] s |

两侧时区均为 +08:00。采样精度受一次 SSH 往返（0.91 s）限制，只能给出区间：241 减本机在 −0.018 s 到 +0.898 s 之间（#500）。本记录只陈述本次两钟的关系。

## 3　执行包（冻结版 = v1，读真值前未改动）

部署包 `exec/deploy_v1.tar`，SHA-256 `33d7068fa25d098543771c9886c73425c08639e02e94f93693e3ff29fbcacd7a`，逐件摘要见 `exec/deploy_v1.tar.sha256`。241 目录 `/home/thsxw/cl131/cl298_womd_port/`（开工时不存在，#502 新建），代码在 `v1/`，解包后逐件摘要与本机相同。

| 新文件 | SHA-256 | 内容 |
|---|---|---|
| `cl298_core.py` | `a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6` | 扩展核心 `score_ext`：单入口，注入窗口表、F0、账本动作、误差、聚合器、keep 与 P6 网格 |
| `cl298_b.py` | `ccdf44dceede263db3089c074893c24845a31ae48781d86a0eed9d4ea789e7e1` | B：nuPlan 回测（real / dry / timing），审计读真值，独立参照比对 |
| `cl298_c.py` | `c8140c8cc1f51406d6c1b8da80c0322ce2768ce3da4861c6e67b5b74ba9dd1af` | C：WOMD STAND-IN（RUN_1、RUN_2、RELABEL），终点与描述带 |
| `tests/test_cl298.py` | `22dbaab6353ac1bb3e4d15579ceb111f29eb63f8a0e57973655fa5e4050c2822` | 第 7 节闭集核对 |
| `config_b_dry.json` | `531d52b5cdaffe9e75837b51b4e92c6f56b75b3034df81a6e3fc3cf572c63d81` | B 合成预演与计时 |
| `config_b_real.json` | `aa750271fa4a3e4f8dc8616cefbe212d49bbbb469de3982ab0b6cecb8c2d9f4b` | B 真值运行（参照整件摘要；访问条目副本只按路径传入，运行时记录其摘要） |
| `config_c.json` | `3b062abbdaffbdcd1c89e1c05f4eb5c303f0f52844034649f9c96c9d4e7f9212` | C |

原样导入的已绑定模块（与绑定清单逐件相同）：CL259/CL290 的 `cl240_core/run`、`cl243_core`、`cl244_core/run`、`cl245_core/run`、`cl247_core`、`cl248_core`、`cl253_core/run`、`cl259_core`、`cl290_core`、`cl290_run`；CL279 的 `adapters`、`analysis_core`、`features`、`prepare_womd`、`stand_in`；测试 `test_cl259.py`（`01e4e1f2…`）。

### 复用的语句与函数

| 段落 | 来源 |
|---|---|
| C-med 表（P10，P3 回退，严格路径） | `analysis_core.correction_tables`（analysis_core.py:50–66）原样调用；N6 用的 P10 层取自同一 `cl243_core.build_prior(E, v0, day, rec, elig[K], 'P10')['strata']` |
| R_of、Rout、G_c | cl259_run.py:231–236 |
| 岭回归 fit/pred、BASEB(F0) | cl290_run.py:384–414（= cl259_run.py:254–291 的批次） |
| C、CG（F0） | cl259_run.py:277–313，`cl244_core.select_lam_alpha`、`cl253_core.select_joint3/c_outer/cg_outer` |
| S、S_donor 打分 | 打分调用 `score_menu` = `cl259_core.pick_dhat(Y, s0, sw, prior_stack(base, LAM8))`，只收来源窗原账本完整动作轴与受体的 λr̂；兑现调用 `realize_menu` = `cl259_core.window_realized(Y, s0, sw, res5_受体)` 取已固定的 j |
| S、S_donor 选参 | cl290_run.py:555–590 的 `s_arm/lam_keys`（`select_joint3`、`select_s`），`total_with_action` |
| 供体 | `cl259_core.first_donor(stratum_p3(v0), day, v0, window_id, repl)`；WOMD 的 day 为场景序号 |
| N1–N6 | cl259_run.py:460–529 的 F0 分支（`fields/corr`、网格、`select_step/select_n5`、建网格前置 NaN） |
| M1、M2 | cl290_run.py:777–803 原样 |
| N6-1se〔补充说明 04 未冻结〕 | 规格 §4：U*、τ* 取 N6 入选行；`ci,sci = corr(…,ptr)`，`gii = gated(corr_gain(Rtr,ci),sci,τ*)`，z[tr]=gii；单位 WOMD 为 keep 内每个场景，SE = std(ddof=1)/√D，D<2 停；同一 (α*,κ*) 原 12 行中 `U ≥ U*−SE`，按 (rate, grid) 取最小；外折对同一 c、sc 用新 τ |
| nuPlan 特征 | `cl245_run.features`（CL259 原取值，ctx 来自 `x_o.npy` 原行列，v0 = `dev.v0`） |
| WOMD 动作 | `adapters.WomdLedger.load` 逐分块核 SHA；完整 Top-1 轴由 `cl240_core.top1_xy` 求出，并逐位核对 CL279 `Trajectories.from_shard` 的 S0 与替换行 |
| 替身真值、外表、聚合、带 | `stand_in.stand_in_truth / synthetic_table / scenario_agg / estimate / check_aggregation` |

## 4　环境与运行方式

- 仅用 CPU；`CUDA_VISIBLE_DEVICES=` ，`OMP/MKL/OPENBLAS_NUM_THREADS=4`（与 CL259、CL290 真实运行相同），`PYTHONDONTWRITEBYTECODE=1`、`-B`，`TMPDIR=$N/tmp`；`nice -n 19 ionice -c3`，`nohup setsid` 脱离 SSH。`PYTHONPATH` = `formal_s20261007/code`（cl131）: `policy_pipeline_v1_2_cl224/supp01/code`（cl162）。
- 第二遍（每个可替换窗的打分与兑现）用 fork 进程池：B 4 个工作进程，C 8 个；`pick_dhat` 分块 64。单进程与进程池结果逐位相同已由闭集测试核对。

## 5　闭集核对（241，#502，11 项全部通过，0 跳过）

| 规格条目 | 测试 | 结果 |
|---|---|---|
| §7.1 CL259 步长、限幅、基投影、零场、分层主轴例 | `test_cl259.py` 的 N134、N2、N3、N4、N5、N6 六例 | 通过 |
| §7.1 S_donor 供体为自己 | 合成 160 窗经完整扩展核心：S_donor 与 S(F0) 的总收益、增量、开关、首个赢家、逐折选择逐位相同；打分调用与 CL253 单先验路径相同 | 通过 |
| §7.1 M1/M2 对照原外折块 | 合成输入上与 cl290_run.py:778–803 逐字转写的块逐位相同 | 通过 |
| §7.2 N6-1se 手算〔补充说明 04 未冻结〕 | sc = 1,2,3,4，增量 0,0,0,4：N6 取 grid 2、τ* = 3.97、U* = 1、rate = 1/4；SE = 1，界 0，选 +∞ 行（U 0、rate 0）；SE 置 0 时选回 N6 行（同一对象）；场景单位与日单位两种算法都相同 | 通过 |
| §7.2 有条件恒等式 | 300 组随机候选：N6 选中行在 SE = 0 时被原样选回 | 通过 |
| §4.2 D < 2 | 单位数 1 时抛 `N6SEStop` | 通过 |
| §7.4 十场景手算 | `stand_in.check_aggregation` | 通过 |
| §7.5 C-eval 双空层 | `analysis_core.correction_tables(strict=True)`，K = {0}，训练窗 v0 = 1 落 P10 层 9、P3 中速，目标窗 v0 = 0 落 P10 层 0、P3 低速；抛 `ValueError('C-eval NaN for exclusion [0], affected windows 1')`；非严格路径目标窗为非有限值（不填零、不跳过） | 通过 |
| 其他 | 进程池 = 单进程、两次运行逐位相同；门控臂未出手增量为零、不出手于不可替换窗、不可替换窗总收益 = G_c；打分调用签名不含残差 | 通过 |

## 6　B 的合成预演（无真值，#502 启动，#506 读结果）

`cl298_b.py dry`，种子 20261006，五个外折全跑，真值用 CL259 的合成公式，未读参照表。把本次逐窗总收益、开关与逐折选择按 CL259/CL290 的格式写出再读回比对：九对全部相等。四个植入差异都在指定位置被检出：N6 总收益改 1 ulp、M2 开关翻转、N5 第 3 折 τ、CL290 SUMMARY 第 2 折 N6 的 U。墙钟 19:44，主进程峰值 RSS 1.41 GB。

## 7　计数、计时与预算

| 计数（无标签） | nuPlan（每种子） | WOMD（每种子） |
|---|---|---|
| 窗口 / 场景 | 2,915 | 5,858（CV 无效 0） |
| 可替换 | 2,455 | 4,972 |
| 本窗菜单行 Σ14L_w | 1,647,996 | 2,344,300 |
| 首供体菜单行 Σ14L_d | 1,652,336 | 2,344,286 |
| 空供体池 | 0 | 0 |
| 内存中保留的动作行 | 1,684,821 | 2,418,880（20261006） |

每个受体每个外折、α、λ 共 200 个先验，各打本窗与首供体两份菜单。

| 计时（241 负载约 45–52） | 读盘（固定） | 特征 | 核心（1 外折） | 核心（5 外折） | 墙钟 | 主进程峰值 RSS |
|---|---|---|---|---|---|---|
| B timing（20261006，折 0） | 586 s | 200 s | 83 s | — | 15:14 | 1.25 GB |
| B dry（20261006，全部） | 505 s | 218 s | — | 385 s | 19:44 | 1.41 GB |
| C timing（20261006，折 0） | 替身真值 64 s，账本 77 s | — | 116 s | — | 4:23 | 1.64 GB |

外推：
- B：每种子 ≈ 505–586 s 读盘 + 218 s 特征 + 385 s 核心 + 真值读取（每窗一次 `get`，参考 CL290 每颗约 5–8 分钟，按 10 分钟计）≈ 30 分钟；三颗约 1.5 小时。
- C：核心随外折增长，1 折 116 s，按 B 的 5 折/1 折比 4.6 外推为 ≈ 540 s；每种子 ≈ 77 + 540 s，每次尝试 ≈ 64 s 替身真值 + 两颗种子 + 汇总 ≈ 22 分钟；RUN_1、RUN_2、RELABEL 共约 1.1 小时。
- 顺序执行：B 后接 C（B 通过才启动 C），合计约 2.6 小时；按负载留 1.5 倍余量也不超过 4 小时，低于 8 小时线。
- 内存：fork 工作进程与主进程共享只读页，RSS 逐进程相加会把共享页重复计数，故以 PSS 合计计。B 合成预演第二遍的 PSS 峰值合计 1.75 GB（6 个进程，RSS 简单相加 5.71 GB，单进程最大 1.25 GB）。C 主进程 1.64 GB，8 个工作进程各自私有的临时数组按 B 推算每个约 0.15–0.3 GB，合计估计不超过 4 GB；重抽索引矩阵 2000×5858 int64 约 94 MB。低于 12 GB 线。运行中主进程 RSS 超过 12 GB 即抛 `ResourceStop` 停止。

决定：预算在线内，进入 B。B 失败即停，不改码重读，不启动 C。
