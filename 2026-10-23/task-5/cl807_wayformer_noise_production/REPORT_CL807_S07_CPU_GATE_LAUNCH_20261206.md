# CL807 种子 20261007：S4 通过，8 个 CPU 分片已起（中期交付，2026-12-06 20:30）

Tier 2 - 若有错，07 的 CPU 门回执会绑错种子、合错窗或漏窗；全部写在 142 的新根 s07_gates_r1、s07_shard_test_r1，未封存、未读标签，可重跑。
Action: none（分片在跑；合并与 S5 在全部分片退出后做）
会话「CL462 接续」（执行方）。派发 46d78c38… 第 1 节第 1–4 步的前半段：已建根、记计划、过 S4、起全量分片。08 的任何东西未碰，08 的 CPU 门未开。

## 1 统筹已核的两项（写进交付）

- 账本头 checkpoint 1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f 等于 `PRODUCTION_BINDINGS_CL788.json`（d23bf877…）里 20261007 的条目。本会话打包脚本也从包内这份绑定文件取这一条目写进 07 WAVE，路径 `/tmp3/thsxw_wf/train/formal-s20261007-v1/checkpoints/epoch=150-b0f892601a67d454b.ckpt`。
- 账本头 code_sha256 2225b8a1572fc896b643461e9fb0079af2be46f25873dc6de5f194972e2fcac2 等于 06 账本头的值；06 用同一个包通过了准入。07 包里 wfledger 的 9 个文件和 06 包逐字节相同（见第 4 节），构造器在 S4 的每个进程和每个分片里都核了这一项（`run_cl807_r2.py:96-101`，未改），都通过了。

## 2 第 1 步读数（#2179，19:35:35，`records/S07_STEP1_READINGS_RAW.txt`）

07 正式账本：INDEX e1ff1f45…、HEADER cb7754bb…、COMPLETE 在；checkpoint 1ed3f76a…、epoch 150、store full、batch 128、code_sha256 2225b8a1…、cache 7f5ba0c4…。daemon：formal-s20261008-v1 finished/150，无在跑训练。MIG 无进程；GPU1 MTR pid 632320。cl807 下当时无 s07/s08 根。/tmp3 可用 2,635,976,802,304 B；MemAvailable 477,885,952 kB；load 4.72。

## 3 种子绑定修订与差异

- `code/run_cl807_s07.py` ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722，由 `records/build_s07_revision.py`（808e41de…）对 r2（41dddca1…）做 8 处计数替换生成；记录模块 `code/cl807_shard_records.py` 7bcde2f59f15e33f052cd6bdb9eafbdaa23104e8fc71011a7cedb678452b3324。
- 文本差异：`records/RUN_CL807_R2_TO_S07.diff`（d876685f…，138 行）。
- AST 检查（计划行 A1/S2，计划记录后的计数运行）：`records/PLAN_S07_A1_AST_CHECK_OUTPUT.txt`（6bdbc6c4…）：AST_CHECK PASS；自检 4 例全部报出（序号取分片内位置、zero_scope 无关改动、合并 P 门改用 positive、SEED 改 20261008）；未改的一对 PASS。

## 4 种子绑定（派发第 2 节）

07 WAVE 8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48，相对 06 WAVE（46b3ad57…）只改了 6 个字段：seed、checkpoint、formal（`.../seed_20261007/formal`，INDEX e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59，取自 `S07_DELIVERY_20261206.json` cd018fd1… 的 `artefacts.formal_index`）、entrypoint、code_manifest_sha256（1ce1ee30…）、gates_dispatch_sha256（46d78c38…）。cache、rates_path、b10_orders、windows、original_windows、dispatch 与 volume 与 06 相同。

- 代码包：06 的 30 个成员逐字节保留（打包脚本逐行核 06 清单，`seed06_members_kept=30`），新增 4 个：修订、记录模块、本派发、本计划；共 34 个代码成员，归档 37 个成员，778491882ce53163022a1642986709523622cbd4ea9d9d85a36541c7d34acda6。
- B10 名单沿用 06 的字节（f2450491…）：其产生器 `records/package_cl807.py:97-113` 只读缓存一侧的逐窗占用数（s05_full_01 WINDOW_COUNTS）、演练四窗与测速名单，按 `access_spec(windows, counts)` 与 `orders(k)` 生成，不读任何账本或 checkpoint。
- 逐窗率表沿用 06 的字节（b77fc966…）：其产生器 `cl788_wayformer_ledger_stage_b/code/rank_rates_s06.py` 绑的是历史缓存归档（INDEX 7f5ba0c4…）、冻结噪声代码与写入器出处；其中 `SEED = 20261117` 是噪声根种子（CL286 登记值），不是模型种子；不读账本或 checkpoint。

## 5 验收计划与它的运行

- `ACCEPTANCE_PLAN_CL807_S07_GATES_r1.md` b6928f9615fe8000aeb2ad9a96bacf74023a824006f00c7dfcc38fdcbe64126f，20:09:20 记下（`records/PLAN_DIGEST_RECORD_S07_GATES_r1.txt`），13 条摘要声明 13/13 相符（`records/PLAN_S07_GATES_r1_CLAIMS_CHECK.txt`）。记录前在草稿上改过两处：一处行号区间（132–138），一处写成时间（20:20 改为实际的 20:08）；草稿上跑过一次声明核对（13/13 相符），那份输出被记录前的这份取代。
- 计划记录后的计数运行：A1 AST（见第 3 节）；r3 本机 29/29（`records/PLAN_S07_R3_LOCAL_OUTPUT.txt` 0047e661…，目录 fsync 以空操作替身）；r3 在 142 上 29/29（S4 作业第一步，不替身）。

## 6 S4（`s07_shard_test_r1`，20:12:16–20:18:13，#2185 启动，#2189 读结果）

- 2 片并行 + `cpu-merge 2` 的 9 份演练回执与单进程未改动循环的 9 份**逐字节相同**，状态都是 pass、范围 rehearsal：P e54ecec9…、T b64e35eb…、U f859e61c…、K f2234e1c…、PREFIX d27ed25e…、PSEUDO 094719fb…、CONSTRUCTED_LOCAL 1effc47b…、ZERO_RS 7e01bd5b…、RECON 354fd61e…。
- 同一作业里的其余情形：分片完成记录 3 窗和 2 窗、全部现算；合并写出 `cpu_training_measured.json`（samples 0、maximum_ratio 1.0）；重启跑 `cpu-shard 0 1` 续跑 5、现算 0，预先放的临时文件被清掉；真实记录副本缺分片 1 的第一窗 → `missing per-window records`；完整副本通过；完整真实记录可载入，截断（去换行、只留一半）都被拒；回执副本改一字节被报出。S4_TOTAL 19，UNEXPECTED 0，S4_RESULT PASS。作业各步 rc 全 0。
- 单进程参照把回执写在同一测试根的 `single/records`（访问块只给一个测试根），跑完演练 RECON 回执即停；这在计划 S4 行里写明。

## 7 全量分片启动（`s07_gates_r1`）

- 启动回执 `launch/LAUNCH_RECEIPT_B0.json`（#2190，20:20:50 现取）：**B0 = 0.8172 s**，小时 2026-12-06 19:00（4,365 个间隔）；之前六个完整小时 18:00 0.8105、17:00 0.8396、16:00 0.9171、15:00 1.0286、14:00 0.9004、13:00 0.8552。未用 18:00 那一小时作 B0。
- 分片 0 于 20:20:51 起，20:23 提交第一窗（演练窗 298784bf…，128.9 s）。内存规则（#2192，`launch/LAUNCH_RECEIPT_MEMORY.json`）：分片 0 VmRSS 2,072,632 kB，8 倍 16,581,056 kB < MemAvailable 一半 228,768,902 kB → 8 片全起；分片 1–7 于 20:23:32 起。环境照 06 的 CPU 启动器（`CUDA_VISIBLE_DEVICES` 空、三个 BLAS 各一线程、nice 15、ionice 3、/tmp3 ≥ 1 TB）。
- 第一次状态读数（#2193，20:26:49）：8 片都在跑、都在提交，生产 40 窗、演练 5 窗、临时文件 0；load 41.83；MemAvailable 444,066,868 kB；/tmp3 可用 2,635,956,916,224 B；MIG 上无进程。MTR：最近完整小时仍是 19:00（比值 1.0）；20:00 这一小时到 21:00 才完整，届时的读数记录比值，超过 10% 只记录。
- 时间：只有开头几分钟的速率（约 12 窗/分钟，合计 2,915 窗约 4 小时，即 00:30 前后），这是早段速率外推，不是预测；06 的经验是后段窗更快。

## 8 自己工具的修正（按负责人 20:00 的规则直接修、直接重跑，旧版与输出都留）

| 工具 | 旧版 → 新版 | 原因 | 输出 |
| --- | --- | --- | --- |
| 记录模块测试 | `test_cl807_shard_records.py` 6de97d2f → `_r2` 08391411 → `_r3` 66f6317d（由 `build_test_shard_records_r3.py` df9c316d 生成） | 辅助函数 `record_for` 的关键字与位置参数相撞（先 wid、后 position）；r3 改为只能按关键字传的 `as_position`/`as_wid`，不认识的覆盖名直接拒；跑前用 `scan_record_for_calls.py`（1adae5a9）静态扫描，14 处调用 0 冲突 | `TEST_SHARD_RECORDS_RUN1_LOCAL_OUTPUT.txt`、`TEST_SHARD_RECORDS_R2_LOCAL_OUTPUT.txt`、`SCAN_RECORD_FOR_CALLS_R3_OUTPUT.txt`、`STOP_TEST_SHARD_RECORDS_R2_20261206.md` |
| 打包脚本 | `build_s07_package.py` adc4236b → `_r2` 3cb091bc | `formal_index` 在交付 JSON 的 `artefacts` 下；r1 在写任何文件前因 KeyError 退出 | `CL807_S07_PACKAGE_BUILD_RAW.txt`、`CL807_S07_PACKAGE_BUILD_R2_RAW.txt` |

计划 C13 绑的是打包脚本 r1（adc4236b）；实际产出包的是 r2，差别只在上表那一行与说明行。被测模块与门代码没有出现不符的情形。r3 的三个 S2 拒绝例得到的是同一条通用错误信息（身份、范围、窗、位置或序号不同）；每例只改一个字段，所以拒绝的原因就是那个字段。

## 9 还没做的与要你定的

- 全部分片退出后：`cpu-merge 8 --scopes both`、然后 S5（`s5_compare.py` 对 r4_scopefix_a03/records，只读）。S5 不符停在 R/V 之前。
- 我在本机放了一个后台等待：每 30 分钟用只读状态脚本读一次（同时记 MTR 比值），8 片都退出或有分片非零退出时把我叫醒；上限 7 小时（依据：06 速度下 8 片约 3.9 小时，留出余量）。醒来后合并和 S5 我直接做。
- **GPU 段**（派发第 5 节：zero → rehearsal → access）要等合并后的生产范围 CPU 回执，并且 MIG 空。负责人说 08 证书结论是 investigate、处置前不动 08；08 的登记调查是否要用 MIG，我不知道。合并与 S5 通过后、起 07 的 R/V 链之前，我先问你一次。

## 10 本次 142 调用

#2183 建根、SFTP 上传 4 个文件（rc 0）、#2184 安装（两根各 37+6 个成员，安装前后按摘要核对）、#2185 起 S4、#2186–#2189 S4 读数、#2190 B0 与分片 0、#2191 等第一窗、#2192 内存规则与分片 1–7、#2193 第一次分片读数。本机演练：安装逻辑在本机替身根上试跑通过（`S07_INSTALL_DRYRUN_LOCAL_OUTPUT.txt`）。
