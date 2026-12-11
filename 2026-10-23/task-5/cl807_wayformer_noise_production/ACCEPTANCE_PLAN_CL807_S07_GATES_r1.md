# CL807 种子 20261007 门验收计划 r1（分片 CPU 门、合并与对照）

Tier 2 - 判断错误会让 07 的生产放行建立在错配种子、错合并或漏窗的门回执上；全部写入 142 上新的 s07 根目录，不封存、不读标签，可重跑。
Action: none
写于 2026-12-06 约 20:08（台北时间），会话「CL462 接续」（执行方）。依据：派发 46d78c38 第 3、4、8 节 [C01]；r4 第 2.1、2.3 节 [C02]；负责人约 20:00 的消息（同意 r3；自己工具的缺陷直接修、直接重跑，每版脚本与输出都留、事后写进交付；只有被测模块或门代码有情形不符、想改情形或预期值、或要碰派发的科学约束时才停报；先记本计划摘要，再跑计划里的检查，使这次运行直接算数）。

范围：本计划管 07 的 CPU 门（种子绑定修订、分片、合并、S1–S6）与它触及的 r4 行。GPU 段（R/V、演练、B10/RANK）与生产候选、未签放行按派发第 5、6 节另做，它们在本计划里只列出各自要交的回执。

## 1 性质行

| 条款 | 检查脚本及摘要 | 期待值与来源 | 通过例 | 改一个字段的拒绝例 |
| --- | --- | --- | --- | --- |
| A1 修订差异（派发第 3 节允许的差异） | `records/check_s07_revision_ast.py` [C03]，比较 `run_cl807_r2.py` [C04] 与 `run_cl807_s07.py` [C05]；后者由 `records/build_s07_revision.py` [C06] 计数替换生成 | `AST_CHECK PASS`：只差 SEED=20261007、第 83–84 行拒绝信息、第 85 行派发绑定加 `GATES_DISPATCH_SHA`=46d78c38…、一条 `cl807_shard_records` 导入、四个新方法、7 条解析器语句与 main 的两个分支；其余 AST 相同。来源：派发第 3 节 [C01] | 实际这对文件 | 自检 4 例各改一处，均须报出：SEED 改 20261008；`zero_scope` 里一处无关改动；合并里 P 门改用 positive；`window_evidence` 的序号改取分片内位置 |
| S1 覆盖 | `records/test_cl807_shard_records_r3.py` [C07]（本机，目录 fsync 以空操作替身，输出里注明；142 上不替身）；`records/s07_tools/s4_compare.py` [C08]（142 上真实记录）；门代码 `cpu_merge` 调 `check_directory` 并核各分片完成记录的窗数和 [C05][C09] | 每个范围每个登记窗恰一条已提交记录；合并拒绝缺、多、重复窗号，同窗二次提交被 `os.link` 拒绝。来源：派发第 3 节 S1 [C01] | 5 个合成窗经 2 片与 3 片提交后合并，结果与单进程循环相等且与片数无关；142 上真实 5 窗的完整副本通过 | 删一条记录 → `missing per-window records`；把一条记录另名复制一份 → `extra or repeated per-window records`；142 上真实记录副本缺分片 1 的第一窗 → `missing` |
| S2 每窗计算相同 | 同 A1 的 AST 脚本 [C03]：`window_evidence` 的语句等于 r2 第 145–162 行（r2 第 163 行的窗计数由合并按记录数累加，第 164–165 行的事件行换成分片事件）；`cpu_merge` 里只做一次的步骤等于 r2 第 132–138 行，其中含派发点名的 `check_mapping` 及其后三步；r3 的 S2 记录侧情形 [C07] | 序号取全缓存映射 `self.wids[wid]`（r2 第 92 行 [C04]），记录里的位置、序号、身份须等于登记值。来源：派发第 3 节 S2 [C01] | 实际修订；序号等于缓存序号的记录可载入 | AST 自检“序号取分片内位置”须报出；记录的序号写成分片内位置 → `cache ordinal differs`；位置改一 → 拒绝；身份里 WAVE 摘要改一 → 拒绝 |
| S3 合并保留每个键 | r3 的 S3 情形 [C07] | 合并用 `Counter.update`，零计数键保留，与单进程循环逐键相等，规范字节相同；`Counter.__add__` 丢掉非正计数。来源：派发第 3 节 S3 [C01] | 每窗都带 `S0_mismatch=0` 等零键的合成记录，两片合并 | 同一批记录改用 `+` 合并 → 零键消失，与单进程证据不等 |
| S4 演练范围逐字节相同（全量之前） | `records/s07_tools/s4_job.sh` [C10]、`s4_single_reference.py` [C11]、`s4_compare.py` [C08]，在 142 的 `s07_shard_test_r1` 跑 | 演练 5 窗：2 片（`cpu-shard 0 2`、`1 2`，并行）+ `cpu-merge 2` 写的 9 份回执，与同一修订里未改动的 `cpu()` 循环单进程写的 9 份逐字节相同，状态 pass、范围 rehearsal。单进程回执写在同一测试根下的 `single/records`（回执写入器拒绝已存在的文件；访问块只给一个测试根，所以用分开的回执目录代替分开的根），跑完演练范围的 RECON 回执即停。来源：派发第 3 节 S4 [C01] | 实际运行 | 分片 1 漏掉它的第一窗（真实记录副本）→ 合并的覆盖检查拒绝；回执副本改一个字节 → 比较报不同 |
| S5 全量与 06 对照（合并之后） | `records/s07_tools/s5_compare.py` [C12]，只读 `s07_gates_r1/records` 与 `r4_scopefix_a03/records` | 18 份回执的 `evidence` 与 06 同名回执相等，`window_set_sha256` 相等，`binding` 键集相同、只在 seed、checkpoint_sha256、formal_sha256、code_sha256 上不同，且这四项等于 07 WAVE 的值。来源：派发第 3 节 S5 [C01]；06 回执由 06 的生产入口从该根接纳 | 实际合并结果 | 副本里 RECON 的 groups 加一 → 报 evidence 不同；副本里 binding 的 cache 摘要改掉 → 报四项以外不同。有任何不同：停在 R/V 之前报，不改写 |
| S6 续跑 | r3 的 S6 情形 [C07]；`s4_compare.py` 的 S6 情形 [C08]（S4 合并后再跑一次 `cpu-shard 0 1`，事先在窗 77b17ca1… 放一个未完成的临时文件） | 已提交记录原样保留并被核验后跳过，未完成的临时文件被清掉，在飞的窗重算；截断的记录不被当作已提交。来源：派发第 3 节 S6 [C01] | 合成续跑：2 窗已提交、1 窗临时文件 → 续跑 2、重算 1、字节不变；142 上重启跑续跑 5、重算 0、临时文件消失；完整真实记录可载入 | 去掉末尾换行 → `not a complete commit`；只留一半字节加换行 → `not complete JSON`（合成记录与 142 上真实记录各做一遍）。说明：不对在跑的分片发信号（ssh 包装器不经负责人同意不允许 kill），真实中途停下的情形若在全量中发生，按 S6 续跑并报 |
| 合并写训练守卫读数 | `s4_compare.py` [C08]；门代码 `cpu_merge` [C05] | 合并写 `records/cpu_training_measured.json`：样本数为各片与合并之和，最大比值取最大（r2 第 176 行 [C04]）。第三颗训练 formal-s20261008-v1 已 finished/150（第 1 步读数），所以期待样本 0、最大比值 1.0 | S4 的合并 | 文件缺失即判不符 |

## 2 r4 第 2.1、2.3 节里被这次修订触及的行

| r4 行 | 触及方式 | 检查 | 通过例 | 拒绝例 |
| --- | --- | --- | --- | --- |
| 2.1.1 P、2.1.2 T、2.1.3 U、2.1.4 K、2.1.5 前缀、2.1.6 伪真值、2.1.7 构造（已存在的两项）、2.1.9 零幅 S=R、2.1.10 对账 | 九份 CPU 回执改由 `cpu_merge` 从合并后的每窗证据写出；九个 `self.gate` 调用与 r2 第 166–174 行 AST 相同；每窗内的断言（零幅、正幅、与登记逐窗表 `compare_group` 对账、K 往返、伪真值输入）在各分片里原样执行；2.1.10(a) 的 `check_mapping` 在合并里执行一次 | A1/S2 的 AST [C03]；S4 [C08]；S5 [C12]；门代码对不过即抛错，只有通过才写 status pass | 演练 5 窗 2 片合并 = 单进程；全量 18 份 = 06 | AST 自检“合并里 P 门改用 positive”；S5 自检 |
| 2.1.8 R、2.1.11 V、2.1.12 B10、2.1.13 全账本名次 | 代码未改（AST 相同），用 07 WAVE 与种子绑定修订跑，按 06 的链条顺序 zero、rehearsal、access | 各回执 status pass、binding 为 07；在派发第 5 节的步骤里核 | 待 MIG 空出后运行 | 回执状态非 pass 即停（派发第 9 节） |
| 2.3 第 1 条 回执写明范围、种子、窗集 | binding.seed=20261007、window_set_sha256；修订只接受 20261007 的 WAVE | S5 [C12]；A1 的 AST（拒绝条件与 SEED）[C03] | 07 回执 | AST 自检 SEED 改 20261008 |
| 2.3 第 2 条 07 的门在其正式账本被接受后、用摘要相同的代码跑 | 负责人裁定 07 账本按“已被审查方接受”计 [C01]；包里 06 的 30 个成员逐字节不变，只增 4 个文件（修订、记录模块、本派发、本计划）；每个进程的构造器核账本头 checkpoint 1ed3f76a…、150、full、128、code_sha256 2225b8a1…、cache 7f5ba0c4…（r2 第 96–101 行，未改） | `records/build_s07_package.py` [C13] 逐行核 06 清单并打印保留数；构造器在 S4 与每个分片里执行 | 30 行全保留、新增 4 行 | 任一 06 成员字节变 → 打包脚本拒绝 |
| 2.3 第 5 条 先于三份账本齐就开正幅生产要写明次序变化 | 07 放行记录写明（派发第 6 节） | 放行文本核对时检查 | — | — |

## 3 启动条件（派发第 4 节，不作性质行）

- 每个分片与 S4 作业按 06 的 CPU 启动器设置：`CUDA_VISIBLE_DEVICES` 为空、三个 BLAS 各一线程、`nice -n 15`、`ionice -c 3`、`/tmp3` 至少 1 TB 空闲。
- 分片数 8：先起分片 0，等它提交第一个窗后读它的常驻内存与 `MemAvailable`；8 倍常驻内存小于 `MemAvailable` 的一半才起另外 7 个，否则按这个界起能起的数目并报。
- MTR B0：第一个分片启动前现取，取启动前最近一个完整的服务器时钟小时，按第 1 步同一算法（同一 epoch 内相邻 end_s 的间隔中位数，跨 epoch 的间隔不计；end_s 为单调钟，用文件 mtime 锚定）；B0、它的小时与之前六个完整小时写进 CPU 启动回执。每次状态读数记最近完整小时的中位数与对 B0 的比值；超过 10% 只记录，不减不停（派发第 6 节 3a，转发即签）。

## 4 运行顺序

1. 记下本计划摘要（本机记录）。
2. 重跑一次 A1 的 AST 检查与 r3 本机测试（这两次算本计划的运行；A1 在本计划写成前已跑过一次，结果 PASS、自检 4/4，照列）。
3. 打包、经 SFTP 部署到 `s07_gates_r1` 与 `s07_shard_test_r1`，安装时按摘要核对每个成员。
4. S4 作业（内含 142 上的 r3）。S4 不符：按派发第 1 节第 3 步改为单进程跑并报。
5. 现取 B0，起分片 0，再按内存规则起其余分片。
6. 各片完成后合并、S5；S5 不符停在 R/V 之前。

自己工具（检查脚本、辅助函数、本计划列的测试与比较脚本）的缺陷：另存新名修正、重跑，每版与输出都留，在交付里列出；被测模块或门代码的情形不符、想改情形或预期值、或要碰每窗计算、序号来源、回执字节、种子绑定，则停报。

```claims
C01 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_S07_S08_GATES_20261206.md | 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b
C02 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C03 | sha | cl807_wayformer_noise_production/records/check_s07_revision_ast.py | afb9a25cb972f93d90961e33641c6e21f4b7482f0d4ba0c580c735debb144e22
C04 | sha | cl807_wayformer_noise_production/code/run_cl807_r2.py | 41dddca1cc74eca8e116aa0bfa19a36c2c4fe6e54bcbb756746e37c019c5bc32
C05 | sha | cl807_wayformer_noise_production/code/run_cl807_s07.py | ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722
C06 | sha | cl807_wayformer_noise_production/records/build_s07_revision.py | 808e41de772fd58d202dfa25b30f76c6abac5dd6330b98312d00b94cb863aec0
C07 | sha | cl807_wayformer_noise_production/records/test_cl807_shard_records_r3.py | 66f6317daec952cdc8c8749c21c342d616661d1c3ad41956e2c21aefd8ade689
C08 | sha | cl807_wayformer_noise_production/records/s07_tools/s4_compare.py | 352813562f34630cb1ba45f1fe053864512b262b992682b0bf75d7ec353217ad
C09 | sha | cl807_wayformer_noise_production/code/cl807_shard_records.py | 7bcde2f59f15e33f052cd6bdb9eafbdaa23104e8fc71011a7cedb678452b3324
C10 | sha | cl807_wayformer_noise_production/records/s07_tools/s4_job.sh | 275b16dc50ac83c1d1c14c4ba5d2bdcc227bde0e2bdedc8cc6bc6375d9c18837
C11 | sha | cl807_wayformer_noise_production/records/s07_tools/s4_single_reference.py | 72dab7292d1e0b360314bac7189b55134f6b7aec7c5ce4e8513e95258e564719
C12 | sha | cl807_wayformer_noise_production/records/s07_tools/s5_compare.py | 642e076faa33a21821bbd2c97216babc04dd592804f0b765da58efb66e5fbfd3
C13 | sha | cl807_wayformer_noise_production/records/build_s07_package.py | adc4236b466c103f15cb91ee2893e7ea2990c44dfb59f7f5f7de1fe5495cfa75
```
