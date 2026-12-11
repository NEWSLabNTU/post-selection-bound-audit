# CL298 执行报告：一次前向各臂移植到 WOMD 数据布局——B（nuPlan dev 精确回测）通过；C（WOMD STAND-IN 干跑）因执行方代码缺陷停止

执行方 Claude Code，2026-11-19 04:45（UTC+08:00，本机时钟）。依据：派发 `PROMPT_CL298_DISPATCH.md`（`9085cfd8321d3a2bd92bc9d149219b69b360a4566874c795b8991ecef3d73883`）、简报 `PROMPT_CL298_v0_2.md`（`eeb11bbb…70fb`）、规格 `SPEC_CL298_v0_2.md`（`ee74e296…c487`）、绑定清单 `BOUND_FILES_CL298_v0_2.txt`（`0c8c0ef8…1a04`）、`NOTES_FOR_REVIEWER_CL298_v0_2.md`（`fcf33dfb…b345`，内容为 none），四件开工时核对相符；用户 2026-11-19 对停止报告 01 的裁定（"Approved: fix the line, re-freeze as v2, run B once, then C"，条件 1–6）。补充说明 04 按规格绑定的草稿 v0.5 执行，未读 v0.7。按派发未使用 workflow、子代理或多代理编排。

按用户条件 6，下面分四节写：v1 的停止（§1）、v2 的改动（§2）、桩替代的真实模式预演（§3）、真实运行（§4）。

## 结论

- **B 通过。** v2 的唯一一次真实运行（ssh_log #524，241 时钟 2026-11-19 03:26:30 – 04:28:01，退出码 0）对三颗种子 20261006 / 20261007 / 20261008 逐列、逐折全部相等：九对（N1–N6、S_donor 对 CL259；M1、M2 对 CL290）的逐窗总收益（float64 `array_equal`，等值而位型不同 0 个）与逐窗开关（整数 0/1）全部相等；N1–N6、S_donor 的逐折 chosen 五折全部相等；M1/M2 共同继承的 N6 chosen 与 CL290 `SUMMARY.json` 五折全部相等。窗口身份、fold、replaceable 三方一致。本机另用独立脚本对取回的输出和本机已交付的 CL259/CL290 文件复核，结论相同。
- **C 不完整（停止）。** C 于 04:28:01 启动，04:38:55 以退出码 1 停止，没有产出任何 STAND-IN 结果文件：没有 Δ_W、W1–W4、描述配对或 C 核对。原因是执行方代码缺陷，与数据和定义无关（§4.2）。C 不读 nuPlan 真值。按条件 5（任何真值读取之后不改码、不重跑）**没有改码，没有重跑 C**，交由用户决定（§6）。
- **通过或停止的位置**：B 在 `cl298_b.py real`（v2）走完三颗种子并写出 `B_VERDICT.json`（`passed=true`，241 时钟 04:28:00）后正常退出；链式脚本 `real_v2.sh` 据退出码 0 于 04:28:01 启动 C。**C 停在 `STAND-IN_RUN_1`、种子 20261006、`cl298_c.py` 第 154 行**（`run_seed` 中 `params = {ARM_LABEL[arm]: res.per_fold[arm] for arm in ARM_LABEL}`），抛 `KeyError: 'M1'`。此时该种子的核心计算已完成并返回，逐窗数组与逐种子核对已在内存中算出，但尚未写盘。
- **真值**：只在 B v2 运行中读取 nuPlan dev 自车真值：一次运行，三颗种子各一个 `H5Truth`，各 2,915 次 `get`（共 8,745 次），访问日志第 45 条（预记 + 补记）。v1 的运行（第 44 条）在读真值前停止，未读任何真值。真值读取之后没有改码、没有重跑。没有读、列出或编写读取任何 WOMD 评估真值的代码；没有读留出集、封存集或 dev 标签表。
- **时钟**：241 减本机 ∈ [−0.049 s, +1.028 s]（v2 运行前，ssh_log #523）；运行后 ∈ [−0.027 s, +0.816 s]（#534）。两侧时区均为 +08:00（§5）。

## 1　v1 的停止（详见 `REPORT_CL298_STOP_01.md`，`b3c91ce5b4c4bfee73e83d5a1baac6b8186d17d6b6b27fc35b395b863e0ddc49`）

- 冻结件：`CODE_FREEZE_CL298.md`（`87d5b9e14594d50ecb3a60836a9a3420a487d9839d960cfb83dad64847139d6b`），部署包 `deploy_v1.tar`（`33d7068fa25d098543771c9886c73425c08639e02e94f93693e3ff29fbcacd7a`）。读真值前的核对（四件 SHA、第 47 次推送、62 件绑定、241 预检、闭集核对 11 项、B/C 计时、B 合成预演、预算）全部通过。
- 运行：ssh_log #507 启动 `real.sh`，241 时钟 2026-11-19 00:57:21 – 01:11:48，`cl298_b.py real` 退出码 1。
- **停止位置**：种子 20261006，`cl298_b.py` 第 119 行，`read_truth_audited` 的第一步（核对服务器上的未编号访问条目副本）。冻结前 `config_b_real.json` 的 `access_entry_copy` 改为只传路径，而代码仍按 (路径, 摘要) 解包，抛 `ValueError: too many values to unpack (expected 2)`。合成预演和计时模式不经过这一行，所以冻结前没有覆盖到。
- 真值：未读。评分门未调用，`H5Truth` 构造 0 次，`get` 0 次，启动标记未创建；种子 20261007、20261008 未开始；C 未启动。读到的参照只有两份 `SUMMARY.json` 与种子 20261006 的两份逐窗表，只用于窗口身份、fold、replaceable 核对，没有比较或查看收益值。
- 访问日志第 44 条：预记 + 补记（未读真值），此后保持原样。

## 2　v2 的改动（条件 1；冻结记录 `CODE_FREEZE_CL298_v2.md`，`39240ade80b3a78df72e8ca180946cbbd3049e093f1917639d85edd16d0c395d`）

只改了那一行（三行改为四行）：

| 文件 | 行 | 改前（v1） | 改后（v2） |
|---|---|---|---|
| `cl298_b.py` | 119–121 → 119–122 | `path, want = cfg['access_entry_copy']`<br>`if not os.path.isfile(path) or R244.sha256_file(path) != want:`<br>`    raise RuntimeError('pre-access log entry copy missing or SHA differs')` | `path = cfg['access_entry_copy']`<br>`if not os.path.isfile(path):`<br>`    raise RuntimeError('pre-access log entry copy missing: %s' % path)`<br>`audit['entry_copy'] = {'path': path, 'sha256': R244.sha256_file(path)}` |

随之改变的只有配置里嵌入的 `cl298_b.py` 摘要（三份配置），以及 `config_b_real.json` 的条目副本路径（指向新条目 `ACCESS_ENTRY_CL298_V2_UNNUMBERED.md`）；另新增测试文件 `tests/stub_real_b.py`（B、C 不导入）。

| 文件 | v1 | v2 |
|---|---|---|
| `cl298_b.py` | `ccdf44dceede263db3089c074893c24845a31ae48781d86a0eed9d4ea789e7e1` | `65bcd016bec94730dc5dfd9736ff367c36dd6b54d13bab3827efde8924075d8e` |
| `config_b_dry.json` | `531d52b5cdaffe9e75837b51b4e92c6f56b75b3034df81a6e3fc3cf572c63d81` | `23ebea21783a4a82b91ed39c3daad5f1c8ad260122bb88e0077d8e0bedec9123` |
| `config_b_real.json` | `aa750271fa4a3e4f8dc8616cefbe212d49bbbb469de3982ab0b6cecb8c2d9f4b` | `1d864b2c8d2f516c530d213298b68fafeac21c68471cde86ad06b3ba55bcedd3` |
| `config_c.json` | `3b062abbdaffbdcd1c89e1c05f4eb5c303f0f52844034649f9c96c9d4e7f9212` | `d2ce0ec6c87b62c3c79aa7aad30fca46b8e618a7b1c55c02b3802f80089281a7` |
| `tests/stub_real_b.py` | （无） | `1819eda0b71245ebdc5e1dfdf427fd66eccb9c7b8fed15c979e2047c0045471e` |
| 部署包 | `deploy_v1.tar` `33d7068f…cd7a` | `deploy_v2.tar` `17ef27daae17fff751e4c05664a04adeae85ecac239c454a4ef768b9ae767a35` |

未变：`cl298_core.py` `a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6`、`cl298_c.py` `c8140c8cc1f51406d6c1b8da80c0322ce2768ce3da4861c6e67b5b74ba9dd1af`、`tests/test_cl298.py` `22dbaab6…2c822`、`tests/test_cl259.py` 与 19 件绑定模块。两包逐件比较：只有 4 件不同、1 件新增。

v2 上重做：闭集核对 11 项全部通过、0 跳过（241 `v2/tests.out` `30215760…380f`，ssh_log #510）；B 合成预演三颗种子全部通过，四个植入差异（N6 总收益 1 ulp、M2 开关翻转、N5 折 3 τ、CL290 N6 折 2 U）都在植入处检出（墙钟 42:03 / 42:19 / 41:42，主进程峰值 RSS 1.41–1.43 GB）。

## 3　桩替代的真实模式预演（条件 2、3；冻结记录 v2 §4）

**做法。** `tests/stub_real_b.py` 在导入 `cl298_b` 之前把 `h5py` 换成一打开就抛错的模块，把 `cl244_run.load_env` 与 `cl162.labels.open_label_table` 换成即抛错的函数；把 `cl131.common.check_split` 与 `cl131.scoring.H5Truth` 换成桩（桩门只接受桩解锁并计数；桩读取器的 `get` 返回该窗的 CL259 合成替身真值并逐窗计数，`close` 记录关闭）。参照表与两份 SUMMARY 是第一步合成输出按 CL259/CL290 格式写出的合成表；条目副本、三份解锁都是桩文件；h5 路径设为不存在的路径。其余配置键原样取自 v2 `config_b_real.json`。用 `sys.settrace` 记录 `cl298_b.py` 每一执行行。**桩没有调用真实 `check_split`、没有构造真实 `H5Truth`、没有打开任何标签或参照数据行。**

| 步 | 内容 | 结果 |
|---|---|---|
| `real_pass` | `main(['real', …])`，三颗种子全程 | rc 0；每颗：桩门 1 次、读取器 1 个、`get` 2,915 次且每窗恰 1 次、读取器已关闭；审计 `stage=done`、构造 1/1/0、get 2,915/2,915、条目副本摘要已记；启动标记、身份、逐窗、参数、核对文件齐全；九对与 M1/M2 继承的 N6 chosen 全等；逐窗文件与合成预演逐字节相同。墙钟 1:09:10，峰值 RSS 1.49 GB |
| `real_cmpfail` | 种子 20261006 的 CL259 参照在首个 N6 出手窗把 `total\|N6\|F0` 加 1 ulp | rc 4；N6 总收益 `n_diff`=1，首差窗即植入窗（差 1.4e-14 mm），其余八对全等；停在种子 20261006 |
| `real_identfail` | 种子 20261006 的 CL290 参照重复一行 | rc 4；身份不通过（2,916 行、ID 不唯一）；门 0 次、读取器 0 个 |
| `unit` | `read_truth_audited` 的 10 种情形 | 全部符合（条目副本缺失、标记已存在、构造失败、`get` 抛错、掩码不足 30 / 有假、xy 含 NaN / 只有 1 列、gt 只有 20 行、成功）；每种情形审计都写出、已建读取器都关闭 |
| `guards`（`exec/supp/stub_guards_b.py`，`5341ac55…f`，不在部署包内） | 前几步未走到的防护分支，9 种 | 全部符合（种子顺序、两类参照摘要、文件摘要、绑定代码摘要、工具摘要、输出目录已存在、`ResourceStop`→返回 5、chosen 缺折/重复）；门 0 次、读取器 0 个 |

**覆盖。** `cl298_b.py` v2 可执行行 399 行：合成预演走到 290 行，其余 100 行全部由上表各步走到（`COVERAGE_ALL.json` `fc594bc9…e52e9`）。其中 **91 行只在真实模式走到，全部已执行**：访问条目副本核对（119–122）、评分门与启动标记独占创建（123–128）、构造与计数（129–136）、逐窗 `get`、计数、掩码与形状核对、e 计算（137–147）、完成/失败记录、关闭读取器、写审计（148–159）、参照身份失败返回（180）、种子顺序（317）、参照摘要核对与 SUMMARY 解析（323–335）、逐种子参照读取与身份（344–359）、真值读取调用（368–370）、真实比较（388–391）、比较失败停止（399–402）。最后一次 `get` 之后的语句（核心、写逐窗与参数、写核对、三颗种子的完整循环、写判定）在 `real_pass` 中对三颗种子都执行过。未执行的 9 行都不是只属于真实模式：账本完整性抛错 4 行（69、83、90、92，条件为假）、keep 与 fold 掩码不一致抛错（311，条件为假）、timing 专用 3 行（381–383）、`__main__` 入口（467，真实启动经过它）。

**不读真值就无法执行的部分**（如实列出）：真实 `check_split`（真实 `H5Truth.__init__` 内部也调用一次，所以每颗种子过门两次；该函数只核对解锁与登记文件摘要，无副作用）；真实 `H5Truth` 构造与 `get` 返回的真实类型和形状（有代码证据支持）；真实 h5py 的 `f.close()`；真实数值上的逐位相等；种子 20261007/08 真实参照数据行与三颗种子收益/开关列的解析、真实 SUMMARY `per_fold` 的按种子按臂索引（结构由绑定写出代码确认）。

**预演发现的缺陷：无。** v2 不再改码，部署包保持 `17ef27da…a767a35`。

## 4　真实运行

### 4.0 访问记录与启动

- 访问日志 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`：追加时末条为第 44 条，新条目编号为 **第 45 条**；追加前文件 SHA `f5a4feea…fb5c`，预记后 `3cec2955…4eab`，第 44 条未改动。预记先于本次运行的任何评分门调用、参照数据行或 H5。服务器副本 `/home/thsxw/cl131/cl298_womd_port/access/ACCESS_ENTRY_CL298_V2_UNNUMBERED.md`（`c8bb8b97da9ec86d200963208ea3496da8028dddcbe3175898c6fc2a38cb5275`，与本机 `ACCESS_ENTRY_CL298_V2_UNNUMBERED.md` 相同）。补记于 2026-11-19 04:32（本机时钟）追加，之后文件 SHA `b3b292f9b1316735f5fd721ae233e1bd5a27bcdd09a1fbac89f0392f0d6ad4a5`。
- 启动（ssh_log #524）：首条命令 `nvidia-smi`；核对 `deploy_v2.tar`、`cl298_core.py`、`cl298_b.py`、`cl298_c.py`、`config_b_real.json`、`config_c.json` 摘要（全部与冻结记录相同）、`access_entry_copy` 指向 v2 副本、v1 副本未变（`0e0e98e3…3b7d`）；输出目录、标记与脚本均不存在；写出 `real_v2.sh` 并以 `nohup setsid nice -n 19 ionice -c3` 脱离 SSH 运行。脚本先跑 `cl298_b.py real --out real_b_v2`，只有退出码为 0 才跑 `cl298_c.py run --out c_run`。

### 4.1 B：nuPlan dev 精确回测（通过）

时间（241 时钟，+08:00）：03:26:30 – 04:28:01；`/usr/bin/time` 墙钟 1:01:30，退出码 0，最大常驻 1.42 GB（1,491,796 kB），CPU 72%（用户 1,333.7 s，系统 1,324.4 s）。B 自记 `wall_seconds` 3,689.7。环境：NumPy 2.2.6，`OMP/MKL/OPENBLAS_NUM_THREADS=4`，第二遍 4 个工作进程，分块 64；`keep_equals_fold_mask=true`。

**窗口身份**（每颗种子）：dev、CL259、CL290 各 2,915 行，各自 ID 唯一，三方集合相同；按 dev 行序对齐后 fold 与 replaceable 三方相同（replaceable 2,455）。ego 特征与特征表最大差 0.0。

**九对与逐折 chosen**（列名见规格 §5 表；收益 float64 `array_equal`，开关整数 `array_equal`，chosen 按 `outer_fold` 对齐后用 `cl290_core.same_choice` 比完整键集与逐值）：

| 对 | 参照 | 收益列 / 开关列 | chosen | 20261006 | 20261007 | 20261008 |
|---|---|---|---|---|---|---|
| N1 | CL259 | `total\|N1\|F0` / `act\|N1\|F0` | `N1\|F0` | 收益相等 · 开关相等 · 5/5 折相等 | 同左 | 同左 |
| N2 | CL259 | `total\|N2\|F0` / `act\|N2\|F0` | `N2\|F0` | 收益相等 · 开关相等 · 5/5 折相等 | 同左 | 同左 |
| N3 | CL259 | `total\|N3\|F0` / `act\|N3\|F0` | `N3\|F0` | 收益相等 · 开关相等 · 5/5 折相等 | 同左 | 同左 |
| N4 | CL259 | `total\|N4\|F0` / `act\|N4\|F0` | `N4\|F0` | 收益相等 · 开关相等 · 5/5 折相等 | 同左 | 同左 |
| N5 | CL259 | `total\|N5\|F0` / `act\|N5\|F0` | `N5\|F0` | 收益相等 · 开关相等 · 5/5 折相等 | 同左 | 同左 |
| N6 | CL259 | `total\|N6\|F0` / `act\|N6\|F0` | `N6\|F0` | 收益相等 · 开关相等 · 5/5 折相等 | 同左 | 同左 |
| S_donor | CL259 | `total\|Sdonor\|F0` / `act\|Sdonor\|F0` | `Sdonor\|F0` | 收益相等 · 开关相等 · 5/5 折相等 | 同左 | 同左 |
| M1 | CL290 | `total\|M1` / `act\|M1` | 继承同折 N6 | 收益相等 · 开关相等 | 同左 | 同左 |
| M2 | CL290 | `total\|M2` / `act\|M2` | 继承同折 N6 | 收益相等 · 开关相等 | 同左 | 同左 |
| M1/M2 继承的 N6 chosen | CL290 `SUMMARY.json` `results.per_fold[seed]["N6\|F0"]` | — | `N6\|F0` | 5/5 折相等 | 5/5 折相等 | 5/5 折相等 |

每颗种子每列：两侧形状相同、全部有限、开关只含 0/1；`n_diff` 为 0；等值而位型不同的元素 0 个。诊断列（不作判据）`total|baseline`、`C|F0`、`CG|F0`、`S|F0` 的总收益与开关对 CL259 也全部相等。核心自检：N1–N6 外折强制不出手 0、N6 每个排除集 10 层、M1 在 g(r̂)=0 处保留 c₆ 的出手 0、M2 无供体窗 0。

**真值读取审计**（`DEV_TRUTH_AUDIT_s<seed>.json`，241 时钟）：

| 种子 | 评分门与启动标记 | 读取器开放 | 构造 尝试/成功/失败 | `get` 尝试/完成/预期 | 阶段 | 失败 |
|---|---|---|---|---|---|---|
| 20261006 | 03:39:43 | 03:39:43 – 03:40:08 | 1 / 1 / 0 | 2,915 / 2,915 / 2,915 | done | 无 |
| 20261007 | 04:00:16 | 04:00:16 – 04:00:35 | 1 / 1 / 0 | 2,915 / 2,915 / 2,915 | done | 无 |
| 20261008 | 04:18:19 | 04:18:19 – 04:18:33 | 1 / 1 / 0 | 2,915 / 2,915 / 2,915 | done | 无 |

三颗的评分门记录相同：`{'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'registration_sha256': '9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd'}`；条目副本路径为 v2 副本，实测摘要 `c8bb8b97…5275`。掩码 (30,) 全真、xy (30, 2) 有限的核对没有触发失败。各阶段用时（秒，读盘 / 特征 / 真值 / 核心）：20261006 508.2 / 240.3 / 24.4 / 576.9；20261007 452.6 / 178.7 / 19.0 / 375.7；20261008 521.3 / 166.9 / 13.6 / 567.6。

**独立参照。** 比较对象是已交付的 CL259 真实输出（`PER_WINDOW_s20261006/07/08.csv` `c8f7b5d6…` / `a6c09657…` / `9f40002e…`，`SUMMARY.json` `937d3004…`）与 CL290 第 1 部分真实输出（三份逐窗表 `0fe2a20c…` / `a646a76e…` / `4bdc91a9…`，`SUMMARY.json` `bd0b169b…`）。B 在同一进程内先核整件摘要再读；没有用参照值初始化任何预测或选择。

**本机复核**（读真值之后写的复核脚本，不在冻结包内，不在 241 运行）：`exec/supp/recheck_b_v2_local.py`（`b751c2cbe04593f8b0bcead6e0fb6e5295716ad019b3e4663c8571f855d7327a`）读取回的 `PER_WINDOW_B_s*.csv`、`PARAMS_B_s*.json` 和本机已交付的 CL259/CL290 文件（摘要与冻结配置的参照摘要逐件相同）。收益按 CSV 文本解析后的 IEEE-754 位型比较，开关按整数比较，chosen 用两种方法（去掉 `_` 前缀键后的规范 JSON 严格相等，以及绑定的 `same_choice`）。结果（`exec/b_v2_recheck_local.json`，`813ef2715ce37faba0bc90a743ab3357e8667da7a8eb82c0eec3b86671034979`）：三颗种子九对收益位差 0、开关差 0、chosen 五折两种方法都相等；M1/M2 继承的 N6 chosen 相等；诊断列 C、CG、S 的逐折 chosen 也相等；CL259 与 CL290 两份参照的七个共有列彼此相等。

**落盘**（241 `real_b_v2/`，20 个文件；另有 `real_b_v2.{started,done,rc,time,stdout,stderr}`）：`RUN_B_META.json`、`B_REF_IDENTITY_s*`、`DEV_TRUTH_STARTED_s*`、`DEV_TRUTH_AUDIT_s*`、`PARAMS_B_s*`（逐折选择）、`PER_WINDOW_B_s*.csv`（只含各臂逐窗总收益与开关）、`B_CHECK_s*`、`B_VERDICT.json`（`9f5c17f2b39ddf87b1a4013a821cea801f8c91619d0b8a5c70997a651a89c049`）。没有写 e、r、残差、真值坐标或窗口数 ≤ 4 的组分位数。26 个文件的摘要经 ssh_log #531 取回并逐个核对相同（`exec/b_v2_fetch.sha256`）。

### 4.2 C：WOMD STAND-IN 干跑（停止，不完整）——STAND-IN，仅验证流程，无科学含义

- 时间（241 时钟）：`c_run.started` 04:28:01，`c_run.done` 04:38:55；`/usr/bin/time` 墙钟 10:53，退出码 1，最大常驻 1.68 GB（1,762,028 kB），CPU 217%（8 个工作进程）。ssh_log #532 只读发现退出码，#533 只读取回 `c_run.*` 与目录清单（6 个摘要逐个核对相同，`exec/c_stop_fetch.sha256`），#534 取时钟。
- 停止前走过的部分（按 `c_run.stderr` 与代码顺序）：`stand_in.check_aggregation` 十场景手算、WOMD 输入文件摘要核对（`main_run` 第 341–346 行，不通过会先抛错）；替身真值与最终集（5,858 个场景，与冻结计数相同）；种子 20261006 的账本读入（逐分块摘要、Top-1 与 CL279 紧凑数组逐位核对）；核心 `score_ext` 全部五个外折（第二遍记到 4,500/4,972 窗后返回）；`run_seed` 第 132–153 行（组装逐窗数组、`seed_checks`）。逐种子核对已在内存中算出，但还没写盘，所以是否通过未知。
- **停止位置**：`STAND-IN_RUN_1`，种子 20261006，`cl298_c.py:154`：`params = {ARM_LABEL[arm]: res.per_fold[arm] for arm in ARM_LABEL}`，抛 `KeyError: 'M1'`。
- **原因（执行方代码缺陷）**：共享核心只为有自己选参的臂写逐折选择（C、CG、S、S_donor、N1–N6、N6-1se；`cl298_core.py` 第 206–406 行）。M1、M2 按规格 §4 继承同折 N6，没有独立 chosen，也就没有 `per_fold` 项。B 的驱动对此有处理（`cl298_b.py:386`，`if nm in res.per_fold`），C 的驱动在第 154 行直接按全部 13 个臂取值。
- **为什么冻结前没发现**：闭集测试不导入 `cl298_c.py`；C 计时模式（`main_timing`，只跑外折 0）在 `run_seed` 第 130–131 行就返回，到不了第 132 行。所以 `run_seed` 第 132 行以后，以及 `attempt` 的写盘与 `summarize`、`main_run` 的 RUN_2、逐字节比较、RELABEL、`compare_relabel`、`tags_ok`、CHECKS、RUNINFO，在这次运行之前都没有执行过。第 132–153 行这次首次执行并正常返回，第 154 行失败。用户条件 2 要求的桩替代预演只针对 B 的驱动；我没有对 C 的驱动做同样的整条路径预演。这和 v1 的 B 是同一类漏洞。
- **停止后的状态**：`KeyError` 不在 `main_run` 捕获的异常之列（`N6SEStop`、`ResourceStop`、`ValueError`、`RuntimeError`），所以没有写 `STAND-IN_STOP.json` 和 `STAND-IN_RUNINFO.json`；241 `c_run/` 里只有空目录 `STAND-IN_RUN_1/`，0 个文件。没有逐窗、参数、汇总或核对文件，也就没有 Δ_W、W1–W4 的点值、带与状态，没有描述配对，没有可重复性或折号重命名核对。**C 不完整**，派发要求的 STAND-IN 终点表本次无法给出。
- 只读复查尚未执行的其余路径（未改码、未运行）：没有找到第二处确定的缺陷。`save_json` 经 `cl244_run.strip` 处理 numpy 类型与非有限值；`cl253_core.state` 返回的键与 `STATES` 一致；`stand_in.estimate` 返回 Python 浮点数；`tags_ok` 的要求与 `save_json` 外层键、CSV 列名前缀一致。但这些行没有实际执行过，不能据此保证后续不再出错。例如 `compare_relabel` 用字典 `!=` 比较 chosen，若其中有 NaN 会误报；逐种子核对是否通过也未知。

### 4.3 B 与 C 各自验证了什么、没有验证什么

- B 把 nuPlan 分支与独立交付文件逐位比较，验证了九个有独立参照的臂（三颗种子、每列每折）。N6-1se 在 B 中按规格不计算，没有 nuPlan 参照。
- C 本应在 WOMD 上验证规定的恒等式（第 14 项各臂只在可替换窗出手、门控臂未出手增量为零、不可替换窗总收益等于 G_c、C-train 低速为零、直接场景均值与适配器差 ≤ 1e−9 mm）、全部量有限、两次运行逐字节相同、折号 [2,4,1,0,3] 重命名后逐窗量与选参相同、标记完整。本次一项也没有完成，因为 C 在写出第一份文件之前就停了。读真值前完成的 C 相关核对只有闭集测试（十场景手算、C-eval 双空层严格抛错、N6-1se 手算与恒等式、D < 2 停止、供体为自己、M1/M2 原外折块）与 C 计时。
- 规格 §7 列出的四组 WOMD 路径（最终集/特征/行身份；N4 与供体；表、聚合与 N6-1se；终点与报告）本来就缺独立的端到端预期值，即使 C 完成也不能据此验证；审查方拟另派独立核对。

## 5　时钟

| 读取 | 241 `date -Ins` | 本机（调用前 / 调用后） | 241 − 本机 |
|---|---|---|---|
| v1 #500（开工） | 2026-11-18T23:59:40.060996+08:00 | 23:59:39.163119 / 23:59:40.079187 +08:00 | ∈ [−0.018, +0.898] s |
| v2 #523（v2 运行前） | 2026-11-19T03:22:49.721020+08:00 | 03:22:48.693007 / 03:22:49.770128 +08:00 | ∈ [−0.049, +1.028] s |
| #534（C 停止后） | 2026-11-19T04:39:58.952970+08:00 | 04:39:58.136984 / 04:39:58.980172 +08:00 | ∈ [−0.027, +0.816] s |

采样精度受一次 SSH 往返限制，只能给出区间。两侧时区均为 +08:00。本报告的 241 时间都按 241 时钟记，本机时间注明本机时钟。

## 6　需要决定的事（C）

C 不读 nuPlan 真值，但条件 5 写明任何真值读取之后不改码、不重跑，所以执行方停在这里，由用户决定：

1. **（执行方建议）只修第 154 行，冻结为 v3（只涉及 C），先做 C 驱动的整条路径预演，再跑一次 C。**
   - 修正：照 B 第 386 行的写法，`params = {ARM_LABEL[arm]: res.per_fold[arm] for arm in ARM_LABEL if arm in res.per_fold}`。M1/M2 继承的选择就是 `PARAMS` 里 `N6(F0)` 那一组。
   - 随之只改 `config_c.json` 里嵌入的 `cl298_c.py` 摘要。B 的两份配置也嵌有这个摘要，但 B 不再运行，保持 v2 原样。
   - 预演：真实 C 之前，用一个快速、确定的桩替代共享核心 `score_ext`（不读真值，WOMD 输入照常），加行追踪，把 `cl298_c.py` 运行路径的每一行走一遍。包括 `run_seed` 第 132 行以后、`attempt` 写盘、`summarize`、RUN_2 与逐字节比较、RELABEL 与 `compare_relabel`、`tags_ok`、CHECKS、RUNINFO，以及停止分支。发现的缺陷同在 v3 中修正，并逐条列入冻结记录。
   - 然后跑一次 C，约 1 小时（本次一颗种子的核心约 9 分钟）。
   - B 的代码、配置、输出与访问记录都不动。
2. 保持 C 停止，本任务只交 B；C 另行派发。

另外：`main_run` 只捕获四类异常，其他异常不会留下 `STAND-IN_STOP.json`。是否顺带扩大捕获范围（只影响停止时的记录，不影响计算），由用户决定。按“只改修正所需”，执行方建议不改。

## 7　说明

- **本机取回了 B 的真实逐窗文件。** 包括 `exec/b_v2_fetch/real_b_v2/PER_WINDOW_B_s*.csv` 与取回用的 `exec/b_v2_fetch.b64`；ssh_log #531 的 stdout 也存有同一 base64。规格 §9 写“真实逐窗量留服务器”。这些文件只含各臂逐窗总收益与开关，已核对与本机已交付的 CL259/CL290 逐窗文件逐位相同，没有带来新的数值；只用于 §4.1 的本机复核，不列为交付物。审查方若要求，可删除本机副本（ssh_log 记录不动）。
- **执行方查看范围（B）。** 查看了 `B_VERDICT.json`、`B_CHECK_s*`（核对结论与计数）、`DEV_TRUTH_AUDIT_s*`、`DEV_TRUTH_STARTED_s*`、`RUN_B_META.json`、`B_REF_IDENTITY_s*`，以及 `PARAMS_B_s20261006.json` 的部分逐折选择（与 CL259 已交付值相同）。逐窗文件只经脚本逐位比较，执行方没有逐值查看。
- **ssh 调用。** 本任务的 ssh_log 调用是 #499–#527 与 #530–#534；同期的 #490–#498、#528、#529 是另一任务（CL286），与本任务无关。
- **未做的事。** 没有删除或改动任何已有服务器文件，没有终止或更改任何进程，没有 sudo，没有向已有终端发送输入，`/mnt/evo` 只读，没有用 VPN。

## 8　文件与写入清单

**本机**（任务目录 `T5\cl298_womd_one_forward_port\`）：
- `REPORT_CL298.md`（本报告）、`REPORT_CL298_STOP_01.md`；
- `CODE_FREEZE_CL298.md`、`CODE_FREEZE_CL298_v2.md`；
- `ACCESS_ENTRY_CL298_UNNUMBERED.md`、`ACCESS_ENTRY_CL298_V2_UNNUMBERED.md`；
- `exec/`：
  - `code/`：新代码、配置、测试与原样复制的绑定模块，现为 v2；
  - `deploy_v1.tar`、`deploy_v2.tar` 及其 `.sha256`，`build_deploy.py`；
  - `remote/`：各次 SSH 脚本；`tools/`；
  - `supp/`：`stub_guards_b.py`、`recheck_b_v2_local.py`；
  - `v2stub_fetch/`、`v2guard_fetch/`：预演取回；
  - `b_v2_fetch/`、`b_v2_recheck_local.json`：B 取回与复核；
  - `c_stop_fetch/`：C 停止状态取回；
  - 各次取回的 `.b64`、`.err`、`.sha256`；
- `SHA256SUMS_CL298.txt`：本机全部文件的 SHA-256 清单，含本报告，不含它自己。

**任务目录外**：
- 访问日志 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 第 44、45 条。第 45 条的补记之后文件 SHA 为 `b3b292f9…d4a5`；本报告定稿后再追加一行“查看结果”，引用本报告的 SHA。
- ssh_log 记录在 `T5\cl131_post_seed2_tools\phase_b\ssh_log\`。

**241 写入**：全部在 `/home/thsxw/cl131/cl298_womd_port/` 下。该目录开工时不存在，#502 新建；目录清单取自 #533。

| 子目录 | 文件数 | 字节 | 内容 |
|---|---|---|---|
| `v1/` | 30 | 825,475 | v1 代码（解包） |
| `timing_b/`、`timing_c/` | 2、1 | 7,621、5,305 | v1 计时 |
| `dry_b/` | 6 | 1,870,398 | v1 B 合成预演 |
| `real_b/` | 3 | 6,033 | v1 停止运行（审计、身份、元数据） |
| `v2/` | 31 | 866,115 | v2 代码与闭集测试输出 |
| `v2stub/` | 145 | 26,450,395 | 桩替代预演（合成） |
| `v2stub_guard/` | 21 | 169,423 | 补充防护分支预演 |
| `access/` | 2 | 12,495 | 第 44、45 条的未编号副本 |
| `real_b_v2/` | 20 | 2,890,198 | B v2 真实运行输出（§4.1） |
| `c_run/` | 0 | — | 只有空目录 `STAND-IN_RUN_1/` |
| `tmp/` | 0 | — | 运行用临时目录 |

此外，241 上该目录顶层还有各次运行的 `.sh`、`.log`、`.started`、`.done`、`.rc`、`.time`、`.stdout`、`.stderr`（stage1、timing_b、timing_c、dry_b、real_b、real_b_v2、c_run、real、real_v2）。

## 9　主要摘要

| 文件 | SHA-256 |
|---|---|
| `CODE_FREEZE_CL298.md`（v1） | `87d5b9e14594d50ecb3a60836a9a3420a487d9839d960cfb83dad64847139d6b` |
| `CODE_FREEZE_CL298_v2.md` | `39240ade80b3a78df72e8ca180946cbbd3049e093f1917639d85edd16d0c395d` |
| `REPORT_CL298_STOP_01.md` | `b3c91ce5b4c4bfee73e83d5a1baac6b8186d17d6b6b27fc35b395b863e0ddc49` |
| `ACCESS_ENTRY_CL298_V2_UNNUMBERED.md` | `c8bb8b97da9ec86d200963208ea3496da8028dddcbe3175898c6fc2a38cb5275` |
| `deploy_v2.tar` | `17ef27daae17fff751e4c05664a04adeae85ecac239c454a4ef768b9ae767a35` |
| `cl298_b.py`（v2） | `65bcd016bec94730dc5dfd9736ff367c36dd6b54d13bab3827efde8924075d8e` |
| `cl298_core.py` | `a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6` |
| `cl298_c.py`（v1 = v2） | `c8140c8cc1f51406d6c1b8da80c0322ce2768ce3da4861c6e67b5b74ba9dd1af` |
| 241 `real_b_v2/B_VERDICT.json` | `9f5c17f2b39ddf87b1a4013a821cea801f8c91619d0b8a5c70997a651a89c049` |
| 241 `real_b_v2/B_CHECK_s20261006.json` | `7d84c47b80fb3b43ea4d9584b4c812f02955bbd6d3e5576a3a310354893746b4` |
| 241 `real_b_v2/B_CHECK_s20261007.json` | `27f8a930ddfcec171488ef295f2da53194cb8b2dd45c00aca28dcad4e957e2ed` |
| 241 `real_b_v2/B_CHECK_s20261008.json` | `41403fba830d99138d185534f4f0904fd0841cc54b8bf66fb27c0ae03c6696b0` |
| 241 `c_run.stderr` | `13b9134b103b5f1bc16a7e152999a475fa9223180e5e1219d5b3b8b46548555b` |
| `exec/supp/recheck_b_v2_local.py` | `b751c2cbe04593f8b0bcead6e0fb6e5295716ad019b3e4663c8571f855d7327a` |
| `exec/b_v2_recheck_local.json` | `813ef2715ce37faba0bc90a743ab3357e8667da7a8eb82c0eec3b86671034979` |
| `DEV_TRUTH_ACCESS_LOG.md`（第 45 条补记之后） | `b3b292f9b1316735f5fd721ae233e1bd5a27bcdd09a1fbac89f0392f0d6ad4a5` |
