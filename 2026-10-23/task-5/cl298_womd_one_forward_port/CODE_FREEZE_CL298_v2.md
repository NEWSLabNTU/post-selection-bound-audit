# CL298 代码冻结记录 v2（读真值前）

执行方 Claude Code，2026-11-19 03:25（UTC+08:00）。未使用 workflow、子代理或多代理编排。

依据：用户 2026-11-19 对停止报告 01 的裁定（"Approved: fix the line, re-freeze as v2, run B once, then C"，条件 1–6）。v1 冻结记录 `CODE_FREEZE_CL298.md`（`87d5b9e1…6b`）的 §1 开工核实、§4 环境与运行方式、§7 计数沿用；本记录只写 v2 的改动、重做的核对、桩替代的真实模式预演和运行计划。

## 1　v2 改动（条件 1）

### 1.1 代码：只改一处

| 文件 | 行 | 改前（v1） | 改后（v2） |
|---|---|---|---|
| `cl298_b.py` | 119–121 → 119–122 | `path, want = cfg['access_entry_copy']`<br>`if not os.path.isfile(path) or R244.sha256_file(path) != want:`<br>`    raise RuntimeError('pre-access log entry copy missing or SHA differs')` | `path = cfg['access_entry_copy']`<br>`if not os.path.isfile(path):`<br>`    raise RuntimeError('pre-access log entry copy missing: %s' % path)`<br>`audit['entry_copy'] = {'path': path, 'sha256': R244.sha256_file(path)}` |

作用：配置只给路径，代码只取路径、核对文件存在，并把副本的实际 SHA-256 记进逐种子审计（`DEV_TRUTH_AUDIT_s<seed>.json` 的 `entry_copy`）。其余行未动；第 122 行以后的行号整体后移 1。

### 1.2 随之改变的配置（只有嵌入的 `cl298_b.py` 摘要与条目副本路径）

| 文件 | 键 | v1 | v2 |
|---|---|---|---|
| `config_b_dry.json`、`config_b_real.json`、`config_c.json` | `bound_code_sha256["cl298_b.py"]` | `ccdf44dc…e7e1` | `65bcd016…5d8e` |
| `config_b_real.json` | `access_entry_copy` | `/home/thsxw/cl131/cl298_womd_port/access/ACCESS_ENTRY_CL298_UNNUMBERED.md` | `/home/thsxw/cl131/cl298_womd_port/access/ACCESS_ENTRY_CL298_V2_UNNUMBERED.md` |

新路径对应 v2 运行的新访问条目（条件 4）；第 44 条及其服务器副本不动。

### 1.3 新增的测试文件（只在 `tests/`，B、C 不导入）

`tests/stub_real_b.py`：桩替代的真实模式预演（§4）。生成器 `exec/build_deploy.py` 相应改两处：第 9 行 `TESTS` 加入 `'tests/stub_real_b.py'`；第 44 行 `access_entry_copy` 改为 `..._V2_UNNUMBERED.md`。

### 1.4 SHA-256

| 文件 | v1 | v2 |
|---|---|---|
| `cl298_b.py` | `ccdf44dceede263db3089c074893c24845a31ae48781d86a0eed9d4ea789e7e1` | `65bcd016bec94730dc5dfd9736ff367c36dd6b54d13bab3827efde8924075d8e` |
| `config_b_dry.json` | `531d52b5cdaffe9e75837b51b4e92c6f56b75b3034df81a6e3fc3cf572c63d81` | `23ebea21783a4a82b91ed39c3daad5f1c8ad260122bb88e0077d8e0bedec9123` |
| `config_b_real.json` | `aa750271fa4a3e4f8dc8616cefbe212d49bbbb469de3982ab0b6cecb8c2d9f4b` | `1d864b2c8d2f516c530d213298b68fafeac21c68471cde86ad06b3ba55bcedd3` |
| `config_c.json` | `3b062abbdaffbdcd1c89e1c05f4eb5c303f0f52844034649f9c96c9d4e7f9212` | `d2ce0ec6c87b62c3c79aa7aad30fca46b8e618a7b1c55c02b3802f80089281a7` |
| `tests/stub_real_b.py` | （无） | `1819eda0b71245ebdc5e1dfdf427fd66eccb9c7b8fed15c979e2047c0045471e` |
| **部署包** | `deploy_v1.tar` `33d7068fa25d098543771c9886c73425c08639e02e94f93693e3ff29fbcacd7a` | `deploy_v2.tar` `17ef27daae17fff751e4c05664a04adeae85ecac239c454a4ef768b9ae767a35` |

未变：`cl298_core.py` `a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6`，`cl298_c.py` `c8140c8cc1f51406d6c1b8da80c0322ce2768ce3da4861c6e67b5b74ba9dd1af`，`tests/test_cl298.py` `22dbaab6353ac1bb3e4d15579ceb111f29eb63f8a0e57973655fa5e4050c2822`，`tests/test_cl259.py` 与 19 件绑定模块（逐件与 v1 包相同，见 `exec/deploy_v2.tar.sha256`）。两包逐件比较：只有上表 4 件不同、1 件新增。

241 上 v2 解包于 `/home/thsxw/cl131/cl298_womd_port/v2/`（ssh_log #510，逐件摘要与本机清单相同）。

## 2　闭集核对（v2，241，#510）

11 项全部通过，0 跳过（`v2/tests.out` `30215760b365af80bd349a708837b19dad5229c9cf84c09c39e96f75d4cc380f`）：`test_M1_M2_original_block`、`test_N6_1se_D_lt_2_stops`、`test_N6_1se_conditional_identity`、`test_N6_1se_hand`、`test_cl259_examples`、`test_day_units`、`test_donor_self_equals_S`、`test_label_free_signatures`、`test_pool_and_rerun_identical`、`test_strict_double_empty`、`test_ten_scenarios`。

## 3　B 合成预演（v2，三颗种子，无真值）

`cl298_b.py dry`，经 `stub_real_b.py phase1` 带行追踪运行，三颗种子并行，241 `v2stub/phase1_s<seed>/`。

| 种子 | 判定 | 自比较 | 4 个植入差异（N6 总收益 1 ulp、M2 开关翻转、N5 折 3 τ、CL290 N6 折 2 U） | 身份 | 墙钟 | 主进程峰值 RSS |
|---|---|---|---|---|---|---|
| 20261006 | 通过 | 通过 | 全部检出于植入处 | 通过 | 42:03 | 1.41 GB |
| 20261007 | 通过 | 通过 | 全部检出于植入处 | 通过 | 42:19 | 1.42 GB |
| 20261008 | 通过 | 通过 | 全部检出于植入处 | 通过 | 41:42 | 1.43 GB |

每颗种子 2,915 窗，保留动作行 1,684,821，特征与特征表最大差 0.0，N1–N6 外折强制不动 0。三进程同时运行、241 负载 45–60，读盘 1,357–1,390 s、特征 206–239 s、核心 807–844 s。

## 4　桩替代的真实模式预演（条件 2、3）

### 4.1 桩怎样替代真值与评分门

`tests/stub_real_b.py` 在导入 `cl298_b` 之前：

- 把 `h5py` 换成 `File()` 即抛错的模块；把 `cl244_run.load_env` 与 `cl162.labels.open_label_table` 换成即抛错的函数（任何真值或标签读取都会失败）；
- 把 `cl131.common.check_split` 换成桩：只接受 `('dev', 'scoring', {'stub': True, ...})`，记录调用，返回带 `stub: True` 的门记录；不读任何登记文件；
- 把 `cl131.scoring.H5Truth` 换成桩：只在桩门之后、参数为 `('dev', h5, cache, 'scoring', 桩解锁)` 时构造；`get(w)` 返回该窗的 CL259 合成替身真值（float64 (31, 4)，前 30 行前 2 列有效）与全真 float32 (31,) 掩码，并按窗计数；`f.close()` 记录关闭。
- 参照表与两份 SUMMARY 是本预演第一步的合成输出按 CL259 / CL290 格式写出（`refs` 步），不打开任何 CL259 / CL290 真实数据行；条目副本、三份解锁都是桩文件（`v2stub/refs/`），h5 路径设为不存在的 `/nonexistent/cl298_stub_h5_not_opened.h5`。配置的其余键（文件摘要、绑定代码摘要、工具摘要、特征、缓存、账本、workers、chunk）原样取自 v2 `config_b_real.json`。
- 共享核心 `cl298_core.score_ext` 不追踪（不是驱动代码）；`cl298_b.py` 的每个执行行按步骤记录。

桩不调用真实 `check_split`，不构造真实 `H5Truth`，不打开任何标签或参照数据行。

### 4.2 各步与结果（241 `cl298_womd_port/v2stub/`，#510 启动，#517 读结果；补充步 `v2stub_guard/`，#520–#522）

| 步 | 内容 | 结果 |
|---|---|---|
| `real_pass` | `cl298_b.main(['real', ...])`，三颗种子全程 | rc 0，`B_VERDICT` 通过；每颗种子：桩门 1 次、桩读取器 1 个、`get` 2,915 次且每窗恰 1 次、读取器已关闭；审计 `stage=done`、构造尝试 1 成功 1 失败 0、get 尝试 = 完成 = 2,915、`entry_copy.sha256` 已记；启动标记、`B_REF_IDENTITY`、`PER_WINDOW_B`、`PARAMS_B`、`B_CHECK` 齐全；九对总收益、开关、逐折 chosen 与 M1/M2 继承的 N6 chosen 全等；逐窗文件与同种子合成预演逐字节相同。墙钟 1:09:10，主进程峰值 RSS 1.49 GB |
| `real_cmpfail` | 种子 20261006 的 CL259 参照在首个 N6 动作窗把 `total\|N6\|F0` 加 1 ulp | rc 4；判定不通过；N6 总收益 `n_diff`=1、首差窗即植入窗，差 1.4e-14 mm；其他八对全等；停在种子 20261006（读取器 1 个，未写种子 20261007 的核对） |
| `real_identfail` | 种子 20261006 的 CL290 参照重复一行 | rc 4；身份不通过（CL290 2,916 行、ID 不唯一）；门 0 次、读取器 0 个、审计 0 份、账本未读 |
| `unit` | `read_truth_audited` 在 3 个小窗上的 10 种情形 | 全部符合：条目副本缺失（停在 entry_copy，门未调用，未建标记）；标记已存在（停在 gate，`FileExistsError`）；构造失败（construct 失败计 1）；`get` 抛错（get 尝试 2 完成 1，窗 wB）；掩码不足 30、掩码有假、xy 含 NaN、xy 只有 1 列、gt 只有 20 行（各在 validate 停于 wB，get 完成 2）；成功（`E = Y0 − 真值` 逐位相等，副本摘要已记）；每种情形审计都写出、已建读取器都关闭 |
| `guards`（补充） | 未被上述步骤走到的防护分支，9 种情形 | 全部符合：种子顺序颠倒→`seed order`（317）；CL259 SUMMARY 摘要错→327；CL290 20261008 逐窗表摘要错→331；文件摘要错→56；绑定代码摘要错→59；工具摘要错→295；输出目录已存在→`SystemExit`（288，目录未写）；`ResourceStop`→`main` 返回 5（461–463）；逐折 chosen 缺折或重复→不通过（229–230）。全程门 0 次、读取器 0 个 |

补充步的驱动 `exec/supp/stub_guards_b.py`（`5341ac55d7cad7cefa453b9a9ad32722db4178d8ce6158de651783592b28c90f`）不在部署包内，只导入包内的 `tests/stub_real_b.py`（同样的桩与防护）；不改 B 代码，不改部署包。

### 4.3 只在真实模式走到的行：全部已执行

`cl298_b.py` v2 可执行行 399 行。合成预演（dry）走到 290 行；其余 100 行全部由上表各步走到（`COVERAGE_ALL.json` `fc594bc9be62942dc3a9805017148023f2678012361bc22c7f2ea12df13b52e9`）。其中 91 行只在真实路径上：

| 部分 | 行 | 由哪步走到 |
|---|---|---|
| 访问条目副本核对 | 119–122（含缺失抛错 121） | real_pass、real_cmpfail、unit |
| 评分门、启动标记独占创建 | 123–128 | real_pass、real_cmpfail、unit（标记已存在） |
| 构造与计数 | 129–136（含失败分支 133–135） | real_pass、real_cmpfail、unit |
| 逐窗 get、计数、掩码与形状核对、e 计算 | 137–147（含 validate 失败 145–146） | real_pass、real_cmpfail、unit |
| 完成、失败记录、关闭读取器、写审计 | 148–159 | real_pass、real_cmpfail、unit |
| 参照身份失败返回 | 180 | real_identfail |
| 种子顺序 | 317 | guards |
| 参照摘要核对与 SUMMARY 解析 | 323–335（含 327、331） | real_*、guards |
| 逐种子参照读取、身份、fold/replaceable、身份停止 | 344–359 | real_*（354–358 为 identfail） |
| 真值读取调用 | 368–370 | real_pass、real_cmpfail |
| 真实比较 | 388–391 | real_pass、real_cmpfail |
| 比较失败停止 | 399–402 | real_cmpfail |

最后一次 `get` 之后的语句（核心 374–379、写逐窗与参数 384–386、写核对 394–397、逐种子循环 338–403、写判定 404–408、补记依据的审计与计数）在 real_pass 中对三颗种子都执行过，三颗种子的循环完整走完。另 9 行是 dry / timing 也会走到的出错分支（56、59、229、230、288、295、461–463），由 guards 步执行。

### 4.4 未执行的 9 行（都不是只属于真实模式）

- 69、83、90、92：`ledger_pass` 的账本完整性抛错（dry 与 real 共用）。条件在合成预演和 real_pass 中对三颗种子、各 2,915 窗都为假；真实运行读同样的三份账本（摘要钉住）。
- 311：按日 keep 与 fold 掩码不一致的抛错（各模式共用）；条件为假，`RUN_B_META.keep_equals_fold_mask = true`。
- 381–383：timing 模式专用（v1 计时 #502–#503 走过，未追踪），不在真实路径上。
- 467：`if __name__ == '__main__': sys.exit(main())`。桩直接调用 `main()`；真实启动经过这一行（v1 真实运行即经此进入，停在第 119 行）。

### 4.5 不读真值（或参照数据行）就无法执行的部分

1. 真实 `check_split('dev', 'scoring', unlock)`，用三份真实解锁。另注意：真实 `H5Truth.__init__` 自己也调用一次 `check_split`（`cl131/scoring.py:59`），所以真实运行每颗种子过门两次（B 显式一次、构造器内一次）。`check_split`（`cl131/common.py:56–77`）只核对解锁字典并读登记文件比对摘要，无副作用，两次调用不改变任何状态；审计记录的是 B 显式那一次。三份解锁（摘要钉住）在 CL240–CL290 的真实运行里都过了这道门。
2. 真实 `H5Truth` 构造（打开 dev H5、按缓存索引建组表）和 `get` 的真实返回类型与形状。代码证据：`get` 返回 `np.asarray(center_gt_trajs)`、`np.asarray(center_gt_trajs_mask)`（`scoring.py:69–71`）；用同一 H5 给三颗种子正式评分的 cl131 自车评分器要求 `mask[:30]` 恰为一维 30 帧二值（`ego_scorer._mask`，`exact=True`）、`gt` 为 (≥30, ≥2) 且前 30 行有限（`ego_scorer.multimodal_metrics`），这些已在该文件上通过，蕴含 B 第 144 行的核对会通过；CL259 对同一文件用同样的切片（`cl259_run.py:194–197`）。
3. 真实 h5py 文件对象的 `f.close()`（桩有同名方法）。
4. 九对在真实数值上的逐位相等（这正是 B 要核对的）。
5. 种子 20261007、20261008 真实参照数据行的解析，三颗种子收益与开关列的解析，以及按种子、按臂索引真实 SUMMARY 的 `per_fold`（389–391 行）。种子 20261006 两份逐窗表与两份 SUMMARY 已在 v1 真实运行中整件解析（只用于身份核对）。结构证据来自绑定写出代码：CL259 SUMMARY 为 `results.per_fold[种子][臂]`，值为 `{outer_fold, chosen}` 列表，含 N1–N6|F0 与 Sdonor|F0（`cl259_run.py:429–444、526、555、642`）；CL290 的 N6|F0 同此（`cl290_run.py:463、473、840、910`）；CL290 真实运行按同一路径读过 CL259 SUMMARY（`cl290_run.py:111–126`）；列名已在 v1 冻结前对照表头核过。

### 4.6 预演发现的缺陷

无。v1 停止的那一行之外没有发现新的缺陷，v2 不再改码；部署包仍为 `17ef27da…a767a35`。

## 5　时钟

241 减本机 ∈ [−0.049 s, +1.028 s]（ssh_log #523，一次往返 1.08 s；241 `2026-11-19T03:22:49.721020+08:00`，本机调用前 `03:22:48.693007+08:00`、调用后 `03:22:49.770128+08:00`）。v1 测得 [−0.018 s, +0.898 s]（#500）。两侧时区均为 +08:00。

## 6　预算

- B：real_pass 三颗种子顺序全程 1:09:10（含合成真值，不含真实 H5 读取），加每颗种子构造读取器与 2,915 次 `get`（参考 CL259 / CL290，按每颗 10 分钟计）≈ 1.7 小时。
- C：沿用 v1 估计 ≈ 1.1 小时（C 代码与配置除嵌入的 `cl298_b.py` 摘要外未变）。
- 顺序执行合计 ≈ 2.8 小时；按负载留 1.5 倍余量约 4.2 小时，低于 8 小时线。内存：B 主进程峰值 RSS 1.49 GB，v1 测得 PSS 合计 1.75 GB；C 估计 ≤ 4 GB；低于 12 GB 线。

## 7　真实运行计划（条件 4、5）

1. 访问日志：在任何评分门调用之前，在 `DEV_TRUTH_ACCESS_LOG.md` 末尾追加新条目，编号按追加时末条顺延（当前末条为第 44 条，第 44 条原样保留）。正文与 `ACCESS_ENTRY_CL298_V2_UNNUMBERED.md` 相同，服务器副本放 `/home/thsxw/cl131/cl298_womd_port/access/ACCESS_ENTRY_CL298_V2_UNNUMBERED.md`。
2. 241：首条命令 `nvidia-smi`；核对 v2 包与 `cl298_b.py`、`cl298_core.py`、`cl298_c.py`、`config_b_real.json`、`config_c.json` 摘要；输出目录 `real_b_v2/`（新建，已存在即停）；`cl298_b.py real` 一次。
3. 三颗种子各一个 `H5Truth`，每窗一次 `get`。任何真值读取之后，无论结果如何，不改码、不重跑。
4. B 退出码 0（九对、三颗种子全部相等）才启动 C：`cl298_c.py run --config config_c.json --out c_run`。B 不通过即停，不启动 C。
