# CL298 代码冻结记录 v3（只涉及 C）

执行方 Claude Code，2026-11-19（UTC+08:00）。未使用 workflow、子代理或多代理编排。

依据：用户 2026-11-19 对 `REPORT_CL298.md`（`46840b96…b6`）§6 的裁定（"Approved: fix line 154 as v3 (C only), rehearse, run C once"，条件 1–5）。v2 冻结记录 `CODE_FREEZE_CL298_v2.md`（`39240ade…395d`）的环境与运行方式沿用；本记录只写 v3 的改动、C 驱动的桩替代预演和运行计划。B 的代码、配置、输出与判定不动。

## 1　v3 改动（条件 1）

### 1.1 代码：只改一行

| 文件 | 行 | 改前（v2） | 改后（v3） |
|---|---|---|---|
| `cl298_c.py` | 154 | `    params = {ARM_LABEL[arm]: res.per_fold[arm] for arm in ARM_LABEL}` | `    params = {ARM_LABEL[arm]: res.per_fold[arm] for arm in ARM_LABEL if arm in res.per_fold}` |

作用：共享核心只为有自己选参的臂写逐折选择；M1、M2 继承同折 N6（规格 §4），没有 `per_fold` 项，C 的参数文件因此只列 11 个臂（C、CG、S、N1–N6、S_donor、N6-1se〔补充说明 04 未冻结〕），M1/M2 的选择就是 `N6(F0)` 那一组。写法与 B 的 `cl298_b.py:386` 相同。行数不变，其余行未动。

### 1.2 随之改变的配置（只有嵌入的 `cl298_c.py` 摘要）

| 文件 | 行 | 键 | v2 | v3 |
|---|---|---|---|---|
| `config_c.json` | 20 | `bound_code_sha256["cl298_c.py"]` | `c8140c8cc1f51406d6c1b8da80c0322ce2768ce3da4861c6e67b5b74ba9dd1af` | `634a4b117ead7dae13670ef64b3b135c1a8560922e9363937f63285d99156f9b` |

`config_b_dry.json`、`config_b_real.json` 也嵌有 `cl298_c.py` 摘要（仍为 v2 的 `c8140c8c…1af`），按条件 1 不动。因此 v3 包里的 B 配置与 v3 的 `cl298_c.py` 不一致：若有人用 v3 目录运行 B，`cl298_b.py` 启动时的绑定代码核对会抛错拒绝运行。B 不再运行；B 的 v2 目录与输出保持原样。

### 1.3 部署包

`exec/build_deploy_v3.py`（`85529b564a5043d46d4928f8be98d9bd1605860b47fdd1313a1043c9909dfc62`）从 `deploy_v2.tar`（核对 `17ef27da…a767a35`）逐件复制，只替换上面两件的内容，其余 26 件的字节、顺序与 tar 头字段不变；`exec/build_deploy.py` 不再使用（它会重写三份配置，从而改动 B 配置里的 `cl298_c.py` 摘要）。

| 文件 | v2 | v3 |
|---|---|---|
| `cl298_c.py` | `c8140c8cc1f51406d6c1b8da80c0322ce2768ce3da4861c6e67b5b74ba9dd1af` | `634a4b117ead7dae13670ef64b3b135c1a8560922e9363937f63285d99156f9b` |
| `config_c.json` | `d2ce0ec6c87b62c3c79aa7aad30fca46b8e618a7b1c55c02b3802f80089281a7` | `c3a4d6291a2842bd0468e0d14088164e51bcd2ad40116bd3a1de1f5e10541bae` |
| **部署包** | `deploy_v2.tar` `17ef27daae17fff751e4c05664a04adeae85ecac239c454a4ef768b9ae767a35` | `deploy_v3.tar` `388f8cce1ef750e24e38b3133acae1953a7cfc63aec909a66498d64e6e60d1df` |

两包逐件比较：28 件同名同序，只有上表 2 件不同。未变的包括 `cl298_core.py` `a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6`、`cl298_b.py` `65bcd016bec94730dc5dfd9736ff367c36dd6b54d13bab3827efde8924075d8e`、`config_b_dry.json` `23ebea21…9123`、`config_b_real.json` `1d864b2c…edd3`、三份测试文件与 19 件绑定模块（逐件见 `exec/deploy_v3.tar.sha256`）。v2 的原件留在 `exec/v3_prev/`（`cl298_c.v2.py`、`config_c.v2.json`）。

241 上 v3 解包于 `/home/thsxw/cl131/cl298_womd_port/v3/`（ssh_log #536，首条命令 `nvidia-smi`；包摘要与 28 件逐件摘要与本机清单相同）。v2 目录、`real_b_v2/`、`c_run/`（v2 C 停止留下的空目录）都不动；v3 的 C 输出写到新目录 `c_run_v3/`。

## 2　闭集核对（v3，241，#536）

11 项全部通过，0 跳过（22.0 s），与 v2 是同样的 11 项。这些测试不导入 `cl298_c.py`，所以对第 154 行不提供任何证据；C 驱动的证据来自 §3。

## 3　C 驱动的桩替代预演（条件 2、3）

### 3.1 做法

预演工具 `exec/supp/stub_c_v3.py`（`30ad940f5e8b15af8961405f192b773b98a9e8de06d09443e150fd6c52b92e1a`，不在冻结包内，部署到 241 `v3stub/tools/`）导入 v3 目录里的 `cl298_c.py`，把共享核心 `cl298_core.score_ext` 换成一个确定的桩：签名与返回字段（baseline、external、totals、increments、acted、per_fold、s_choice、donor_choice、checks）与真实核心相同，数值是合成的。桩的逐窗数组只依赖场景、不依赖折号，逐折 chosen 只依赖该折的场景集合，所以驱动的重跑与折号重命名核对应当通过。`per_fold` 只给有自己选参的臂，与真实核心一样，M1/M2 没有项。chosen 的值类型仿照真实输出（`None`、整数、numpy 浮点、`-inf`、字符串 `'dir'`、N6-1se 的 `flag`）。**核心的任何一条语句都没有执行。**

核心以外照真实 C 运行：WOMD 历史缓存、CL279 替身真值（常速度加固定噪声；这条路径上不存在 WOMD 评估真值）、特征与折选择、`first_donor`、`load_seed` 的账本读入与逐分块核对。所以 dev、折、可替换标记、供体与行偏移都是真实的，只有核心的数是合成的。用 `sys.settrace` 记录 `cl298_c.py` 的每一执行行。没有读 nuPlan 或 WOMD 评估真值、留出集或封存集。

本机先用 Python 3.9 与合成的小输入做了冒烟（`exec/supp/smoke_stub_c_local.py`，`fb4248bca91311dc439ac24c9bf497291db2e482902d5341093a942b066fc946`；只用于调试预演工具，不算预演结果）。v3 驱动三步全过；同一工具对 v2 驱动复现 `KeyError: 'M1'`（full 与 4 个守卫情形失败，timing 通过），说明这套预演能抓到 v2 的缺陷。

### 3.2 241 上的三步

ssh_log #536 启动，241 时钟 10:37:07 – 10:50:56，三步并行，241 负载 49–58。

| 步 | 内容 | 结果 | 墙钟 / 峰值 RSS |
|---|---|---|---|
| `full` | `cl298_c.main(['run', …])`，两颗种子，RUN_1、RUN_2、RELABEL（折号 [2,4,1,0,3]），直到写完 `STAND-IN_RUNINFO.json` | rc 0，97 项核对全过。<br>文件：顶层与三个子目录齐全（各 7 件）；RUN_1 与 RUN_2 的 7 件逐字节相同。<br>CHECKS：`complete`、逐字节相同、重命名相同、标记完整、两颗种子逐种子核对通过、汇总有限。<br>参数：11 个臂、各 5 折、无 M1/M2；N6-1se 每折 chosen 带 flag；RELABEL 在 `PERM[f]` 折的参数等于 RUN_1 的 f 折。<br>逐窗 CSV：列头全带 `STAND-IN\|`，N6-1se 列带 flag；5,858 行；RELABEL 只有 fold 列按 PERM 改变；替换行号与 S 出手一致。<br>SUMMARY：W1–W4 状态、4 个描述配对、16 个描述增量齐全且有限；RELABEL 的 SUMMARY 与 RUN_1 相同。<br>标记：全部 JSON 外层键为 `STAND-IN`；凡提到 N6-1se 的键或字符串都带“补充说明 04 未冻结”。<br>桩：调用 6 次，参数全对（folds_run=None、workers 8、chunk 64、strict_tables、external 可调用、n6_1se_units 为 `scenario_units`、动作键等于可替换窗）；三次尝试中同一种子的 E 摘要相同，两颗种子不同。 | 13:49 / 1.38 GB |
| `timing` | `cl298_c.main(['timing', …, '--seed', '20261006', '--outer-fold', '0'])` | rc 0；只写 `TIMING_C.json`；桩 1 次，folds_run=[0]；计数：5,858 场景、4,972 可替换、CV 排除 0、自有动作 2,344,300、供体动作 2,344,286、供体空池 0 | 3:40 / 1.20 GB |
| `guards` | 失败分支与读法函数（真实输入只算一次，各情形复用，dev 每次深拷贝） | 下表 10 组全部符合 | 8:22 / 2.50 GB |

`guards` 的 10 组：

| 情形 | 触发 | 结果 |
|---|---|---|
| 输出根已存在 | 第 338 行 | SystemExit；未写任何文件 |
| WOMD 输入摘要不符 | 第 346 行（在 try 之外） | RuntimeError；输出根为空 |
| 绑定代码摘要不符，按脚本方式运行 | 第 413、420 行 | RuntimeError；输出根未建 |
| 逐种子核对失败 | 第 271 行 | rc 4；停在第一颗种子，写 STOP 与 RUNINFO |
| RUN_1 / RUN_2 字节不同 | 第 353 行 | rc 4；未开始 RELABEL |
| 重命名后逐窗值不同 | 第 300–304 行 | rc 4；指出 `N6(F0)-C-eval` |
| 重命名后 chosen 不同 | 第 309 行 | rc 4；指出 `S(F0)` |
| 核心抛 `ResourceStop` | 第 367–370 行 | rc 5 |
| 核心抛 `N6SEStop` | 第 367–370 行 | rc 4 |
| 单元调用 | 第 296 行与读法函数 | `compare_relabel` 的对齐防护（窗口顺序错位、折号未置换两种都抛错）；`reading_endpoint` / `reading_pair` 的每个分支 |

**覆盖。** `v3stub/COVERAGE.json`（`1e9b7c77bee66b21da5a5087cddc4dd464d69935d4cf05e5329b89c4120eae90`）对 v3 `cl298_c.py`（`634a4b11…6f9b`）计算：可执行行 361 行，**第 131 行之后 258 行全部执行**。

| 走到的步 | 行数 | 内容 |
|---|---|---|
| 只有 `full` | 23 | `tags_ok` 的 CSV/JSON 分支；CHECKS 的组装与写出 |
| `full` 与 `guards` | 169 | `run_seed` 第 132–155 行、`seed_checks`、`summarize`、`attempt` 写盘、`compare_relabel` 正常路径、`main_run` 主体 |
| 只有 `guards` | 18 | 各抛错与停止分支；第 413、420 行 |
| 只有 `timing` | 23 | `main_timing` |
| 三步共有 | 25 | 定义行；`main` 的参数解析与绑定代码核对 |

第 131 行及以前，未执行的只有 `load_seed` 里 4 条完整性抛错（第 80、97、100、106 行），两颗种子的条件都为假。`load_seed` 对种子 20261007 是第一次真实执行；账本逐分块摘要，以及 Top-1 与 CL279 紧凑数组的逐位核对，全部通过。

**取回。** 241 `v3stub/` 共 118 个文件。除 22 份 CSV 外，96 个经 ssh_log #547 取回本机 `exec/v3stub_fetch/`，逐个与服务器摘要相同（`exec/v3stub_fetch.sha256` `55381e32aedb97823da3210382c3973b260ccb533453e3dec38a72c2cefca5e2`）。CSV 留在服务器，没有取回。

### 3.3 不用核心就无法执行的部分

- 真实核心的数值，以及 chosen 的确切值类型：桩只能仿照；B 已对同一核心的九个臂逐位核对过。
- 真实数值下 W1–W4 落在哪个状态。
- `compare_relabel` 在真实 chosen 上的比较：字典比较遇 NaN 会误报；桩没有 NaN，B 的真实参数里也没有 NaN。
- 8 个工作进程的第二遍：桩不分进程。

这些只能在真实 C 运行中见到。

### 3.4 预演发现的缺陷

**C 驱动：无。共享核心：未涉及。** v3 不再改码，部署包保持 `388f8cce…60d1df`。

## 4　运行计划

- **启动脚本** `exec/remote/s_53_launch_c_v3.sh`：
  - 首条命令 `nvidia-smi`。
  - 确认 `c_run_v3` 及其标记不存在、预演已结束、没有 cl298 进程在跑。
  - 核对 `deploy_v3.tar`、`cl298_core.py`、`cl298_c.py`、`config_c.json`、`stand_in.py`、`adapters.py` 的摘要，并记下 v3 `tests.out` 的摘要与逐项结果。
  - 写出 `c_run_v3.sh`，以 `nohup setsid nice -n 19 ionice -c3` 脱离 SSH 运行一次 `cl298_c.py run --config v3/config_c.json --out c_run_v3`。
  - 环境与 v2 的 C 相同（`OMP/MKL/OPENBLAS_NUM_THREADS=4`，第二遍 8 个工作进程，分块 64）。
- **只跑一次。** 无论结果如何，不改码、不重跑，结果如实报告。C 不读 nuPlan 真值，访问日志不追加条目。
- **预算。** 预计墙钟约 1 小时（v2 一颗种子约 9 分钟，共 6 次，另加输入与汇总），峰值常驻约 1.7 GB，都在 8 小时 / 12 GB 以内。
- **取回。** 只取 `c_run_v3/` 里的 JSON（参数、逐种子核对、汇总、CHECKS、RUNINFO 或 STOP）与运行标记；`STAND-IN_PER_WINDOW_*.csv` 留在服务器，只取摘要。
