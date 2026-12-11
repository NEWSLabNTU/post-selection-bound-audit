# CL807 种子 20261008 门验收计划 r1（分片 CPU 门、合并与对照）

Tier 2 - 判断错误会让 08 的生产放行建立在错配种子、错绑定文件、错合并或漏窗的门回执上；全部写入 142 上新的 s08 根目录，不封存、不读标签，可重跑。
Action: none
开始写于 2026-12-06 23:08（台北时间，写前读钟），会话「CL462 接续」（执行方）。依据：派发 46d78c38 第 0 节第 4 条、第 1–4、8 节 [C01]；r4 第 2.1、2.3 节 [C02]；负责人约 23:00 的消息（08 B 部分接受；08 CPU 门现在开始；新命名的绑定文件加入 08 DELIVERY 里 final_checkpoint.json 所指的检查点，07 仍用 d23bf877…；建 s08_gates_r1 与 s08_shard_test_r1；首跑前记计划摘要，然后跑 S4 与分片门；可与 07 的八个分片同时在 142 上跑，内存按第 4 节先起 1 个分片测量再定其余七个）；负责人约 20:00 的规则（自己工具的缺陷直接修、直接重跑，每版与输出都留；被测模块或门代码有情形不符、想改情形或预期值、或要碰每窗计算、序号来源、回执字节、种子绑定则停报）。

范围：08 的 CPU 门（绑定文件、种子绑定修订、分片、合并、S1–S6）与它触及的 r4 行。GPU 段在 07 的生产离开 MIG 之后（派发第 1 节），生产候选与未签放行另做；它们不在本计划里。

## 0 第 1 步读数（#2206，23:02:13，写入前）

`records/S08_STEP1_READINGS_JSON.txt` [C17]：08 正式账本 INDEX 23f2999d…（等于 08 DELIVERY 的 formal_index）、HEADER 1be7a84d…、COMPLETE 在；账本头 checkpoint 112099a1…、epoch 150、store full、batch 128、code_sha256 2225b8a1…（与 06、07 相同）、cache 7f5ba0c4…。final_checkpoint.json（b8c79ed2…，DELIVERY 所列）记 seed 20261008、finished、150 epoch、路径 `/tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints/epoch=150-b38af0583069d4375.ckpt`、sha256 112099a1…；该检查点文件在 142 上现算的 sha256 也是 112099a1…。daemon：formal-s20261008-v1 finished/150，无在跑训练。三颗种子都无活的证书启动；MIG 无进程。cl807 下无 s08 根。/tmp3 可用 2,635,137,073,152 B；MemAvailable 456,170,888 kB；load 28.79（07 的八个分片在跑）。

## 1 性质行

| 条款 | 检查脚本及摘要 | 期待值与来源 | 通过例 | 改一个字段的拒绝例 |
| --- | --- | --- | --- | --- |
| B 08 绑定文件（派发第 2 节） | `records/build_s08_bindings.py` [C15] 生成 `PRODUCTION_BINDINGS_CL788_S08_20261206.json` [C14]（已在本计划前生成，输出 `records/BUILD_S08_BINDINGS_OUTPUT.txt` [C18]）；打包脚本 [C13] 把它放进包内路径 `cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json`，替换 06 的这一成员 | 新文件 = d23bf877… 原样加 `checkpoints["20261008"]`（epoch 150、上述路径、sha256 112099a1…），去掉 `pending_checkpoint: 20261008`；格式由同一 dump 逐字节复现原文件后再写；九项核对（DELIVERY 列的 final_checkpoint 摘要等于 142 上现算、记录的种子/状态/epoch、路径在本 run 的 checkpoints 目录、文件 sha256 = 记录 = 账本头）全 PASS。放在原包内路径的理由：修订只许改第 27 行的摘要常量，第 87、183 行与生产模块都按这个包内路径读绑定文件，路径不改。来源：派发第 2、3 节 [C01]；负责人 23:00 的消息 | 实际生成 | 打包脚本：包内该成员不是 e05e764a… 即拒绝；06 的其余 29 行清单任一变化即拒绝；修订里 BINDINGS_SHA 退回 d23bf877… 由 A1 自检报出；包内绑定文件与 BINDINGS_SHA 不符时，每个进程的构造器以 `model binding file changed` 拒绝（r2 第 87 行，未改） |
| A1 修订差异（派发第 3 节允许的差异） | `records/check_s08_revision_ast.py` [C03]，比较 `run_cl807_r2.py` [C04] 与 `run_cl807_s08.py` [C05]；后者由 `records/derive_s08_code.py` [C06] 对 07 的修订 `run_cl807_s07.py` [C16] 做 3 处计数替换生成（SEED、BINDINGS_SHA、拒绝信息里的种子） | `AST_CHECK PASS`：只差 SEED=20261008、BINDINGS_SHA=e05e764a…、第 83–84 行拒绝信息、第 85 行派发绑定加 `GATES_DISPATCH_SHA`=46d78c38…、一条 `cl807_shard_records` 导入、四个新方法、7 条解析器语句与 main 的两个分支；其余 AST 相同。来源：派发第 3 节 [C01] | 实际这对文件 | 自检 5 例各改一处，均须报出：SEED 改 20261007；BINDINGS_SHA 退回 d23bf877…；`zero_scope` 里一处无关改动；合并里 P 门改用 positive；`window_evidence` 的序号改取分片内位置 |
| S1 覆盖 | `records/test_cl807_shard_records_r3.py` [C07]（与 07 同一文件；本机目录 fsync 以空操作替身，输出里注明；142 上不替身）；`records/s07_tools/s4_compare.py` [C08]（与 07 同一文件，142 上真实 08 记录）；门代码 `cpu_merge` 调 `check_directory` 并核各分片完成记录的窗数和 [C05][C09] | 每个范围每个登记窗恰一条已提交记录；合并拒绝缺、多、重复窗号。来源：派发第 3 节 S1 [C01] | 5 个合成窗经 2 片与 3 片提交后合并 = 单进程；142 上真实 5 窗的完整副本通过 | 删一条记录 → `missing per-window records`；另名复制一条 → `extra or repeated per-window records`；142 上真实记录副本缺分片 1 的第一窗 → `missing` |
| S2 每窗计算相同 | A1 的 AST 脚本 [C03]：`window_evidence` 的语句等于 r2 第 145–162 行；`cpu_merge` 里只做一次的步骤等于 r2 第 132–138 行（含 `check_mapping` 及其后三步）；r3 的 S2 记录侧情形 [C07] | 序号取全缓存映射 `self.wids[wid]`（r2 第 92 行 [C04]），记录里的位置、序号、身份须等于登记值。来源：派发第 3 节 S2 [C01] | 实际修订；序号等于缓存序号的记录可载入 | AST 自检“序号取分片内位置”须报出；记录的序号写成分片内位置 → `cache ordinal differs` |
| S3 合并保留每个键 | r3 的 S3 情形 [C07] | 合并用 `Counter.update`，零计数键保留，与单进程逐键相等。来源：派发第 3 节 S3 [C01] | 带零键的合成记录两片合并 | 同一批记录改用 `+` 合并 → 零键消失，与单进程不等 |
| S4 演练范围逐字节相同（全量之前） | `records/s08_tools/s4_job.sh` [C10]、`s08_tools/s4_single_reference.py` [C11]（由 [C06] 从 07 版计数替换：测试根与入口改为 08）、`s07_tools/s4_compare.py` [C08]，在 142 的 `s08_shard_test_r1` 跑 | 演练 5 窗：2 片（`cpu-shard 0 2`、`1 2` 并行）+ `cpu-merge 2` 写的 9 份回执，与同一修订里未改动的 `cpu()` 循环单进程写在 `single/records` 的 9 份逐字节相同，状态 pass、范围 rehearsal；单进程跑完演练 RECON 即停。来源：派发第 3 节 S4 [C01] | 实际运行 | 分片 1 漏掉它的第一窗（真实记录副本）→ 合并覆盖检查拒绝；回执副本改一个字节 → 比较报不同 |
| S5 全量与 06 对照（合并之后） | `records/s08_tools/s5_compare.py` [C12]（由 [C06] 从 07 版只改措辞 seed-07→seed-08，逻辑不变），只读 `s08_gates_r1/records` 与 `r4_scopefix_a03/records` | 18 份回执的 `evidence` 与 06 同名回执相等，`window_set_sha256` 相等，`binding` 键集相同、只在 seed、checkpoint_sha256、formal_sha256、code_sha256 上不同，且这四项等于 08 WAVE 的值。来源：派发第 3 节 S5 [C01] | 实际合并结果 | 副本里 RECON 的 groups 加一 → 报 evidence 不同；副本里 binding 的 cache 摘要改掉 → 报四项以外不同。有任何不同：停在 R/V 之前报，不改写 |
| S6 续跑 | r3 的 S6 情形 [C07]；`s4_compare.py` 的 S6 情形 [C08]（S4 合并后再跑一次 `cpu-shard 0 1`，事先放一个未完成的临时文件） | 已提交记录核验后跳过，未完成临时文件被清掉，在飞的窗重算；截断的记录不被当作已提交。来源：派发第 3 节 S6 [C01] | 合成续跑；142 上重启跑续跑 5、重算 0、临时文件消失 | 去掉末尾换行 → `not a complete commit`；只留一半字节 → `not complete JSON`。不对在跑的分片发信号 |
| 合并写训练守卫读数 | `s4_compare.py` [C08]；门代码 `cpu_merge` [C05] | `records/cpu_training_measured.json`：样本数为各片与合并之和，最大比值取最大。formal-s20261008-v1 已 finished/150（第 1 步），期待样本 0、最大比值 1.0 | S4 的合并 | 文件缺失即判不符 |

## 2 r4 第 2.1、2.3 节里被这次修订触及的行

| r4 行 | 触及方式 | 检查 | 通过例 | 拒绝例 |
| --- | --- | --- | --- | --- |
| 2.1.1–2.1.7、2.1.9、2.1.10 九份 CPU 回执 | 由 `cpu_merge` 从合并后的每窗证据写出；九个 `self.gate` 调用与 r2 第 166–174 行 AST 相同；每窗断言在各分片里原样执行；2.1.10(a) 的 `check_mapping` 在合并里执行一次 | A1/S2 [C03]；S4 [C08]；S5 [C12] | 演练 5 窗 2 片合并 = 单进程；全量 18 份 = 06 | AST 自检“合并里 P 门改用 positive”；S5 自检 |
| 2.1.8 R、2.1.11 V、2.1.12 B10、2.1.13 全账本名次 | 代码未改，用 08 WAVE 与修订在 07 生产离开 MIG 后跑 | 不在本计划 | — | — |
| 2.3 第 1 条 回执写明范围、种子、窗集 | binding.seed=20261008、window_set_sha256；修订只接受 20261008 的 WAVE | S5 [C12]；A1 [C03] | 08 回执 | AST 自检 SEED 改 20261007 |
| 2.3 第 2 条 08 的门在其正式账本被接受后、用摘要相同的代码跑 | 派发第 0 节第 1 条：08 的处置完成后与 07 同样计为已被审查方接受 [C01]；08 处置（include）已由 B 部分写入 DELIVERY（负责人 23:00 接受）；包里 06 的 29 个成员逐字节不变，绑定成员换为 08 绑定文件（见 B 行），另增 4 个文件（修订、记录模块、本派发、本计划）；每个进程的构造器核账本头 checkpoint 112099a1…、150、full、128、code_sha256 2225b8a1…、cache 7f5ba0c4…（r2 第 96–101 行，未改） | `records/build_s08_package.py` [C13] 逐行核 06 清单，只许绑定这一行换成 e05e764a…；构造器在 S4 与每个分片里执行 | 29 行保留、1 行替换、新增 4 行 | 任何其他 06 成员字节变 → 打包脚本拒绝 |

## 3 启动条件（派发第 4 节，不作性质行）

- 每个分片与 S4 作业按 06 的 CPU 启动器设置：`CUDA_VISIBLE_DEVICES` 为空、三个 BLAS 各一线程、`nice -n 15`、`ionice -c 3`、`/tmp3` 至少 1 TB 空闲。与 07 的八个分片同时跑（负责人 23:00 的消息）；08 的状态与启动脚本只匹配 `s08_gates_r1`，07 的合并启动脚本只看 `s07_gates_r1` 下的分片进程。
- 分片数 8：先起分片 0，等它提交第一个窗后读它的常驻内存与 `MemAvailable`；8 倍常驻内存小于 `MemAvailable` 的一半才起另外 7 个，否则按这个界起能起的数目并报。
- MTR B0：08 第一个分片启动前现取，取启动前最近一个完整的服务器时钟小时（与 07 同一算法）；这一小时里 07 的八个分片在跑，B0 与之前六个完整小时都写进 08 的启动回执。每次状态读数记最近完整小时的中位数与对 08 B0 的比值；超过 10% 只记录，不减不停（派发第 6 节 3a）。

## 4 运行顺序

1. 记下本计划摘要（本机记录）。
2. 跑 A1 的 AST 检查（含自检）与 r3 本机测试，这两次算本计划的运行。
3. 打包（`build_s08_package.py`，参数为本计划摘要）、建根、经 SFTP 部署到 `s08_gates_r1` 与 `s08_shard_test_r1`，安装时按摘要核对每个成员。
4. S4 作业（内含 142 上的 r3）。S4 不符：按派发第 1 节第 3 步改为单进程跑并报。
5. 现取 B0，起分片 0，再按内存规则起其余分片。
6. 各片完成后合并、S5；S5 不符停在 R/V 之前。

自己工具的缺陷：另存新名修正、重跑，每版与输出都留，在交付里列出；被测模块或门代码的情形不符、想改情形或预期值、或要碰每窗计算、序号来源、回执字节、种子绑定，则停报。

```claims
C01 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_S07_S08_GATES_20261206.md | 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b
C02 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C03 | sha | cl807_wayformer_noise_production/records/check_s08_revision_ast.py | 688390f35364c485b0514338d9b04144deacbef194d7ee7bd8938fdffdb79059
C04 | sha | cl807_wayformer_noise_production/code/run_cl807_r2.py | 41dddca1cc74eca8e116aa0bfa19a36c2c4fe6e54bcbb756746e37c019c5bc32
C05 | sha | cl807_wayformer_noise_production/code/run_cl807_s08.py | 0545e0fb192c632cdf972b77ce2440029825d2848f3c754d86564ade27240741
C06 | sha | cl807_wayformer_noise_production/records/derive_s08_code.py | 5e67882833727569be837d4001ec00398af557696d36c4b14d14031cfba7e6f1
C07 | sha | cl807_wayformer_noise_production/records/test_cl807_shard_records_r3.py | 66f6317daec952cdc8c8749c21c342d616661d1c3ad41956e2c21aefd8ade689
C08 | sha | cl807_wayformer_noise_production/records/s07_tools/s4_compare.py | 352813562f34630cb1ba45f1fe053864512b262b992682b0bf75d7ec353217ad
C09 | sha | cl807_wayformer_noise_production/code/cl807_shard_records.py | 7bcde2f59f15e33f052cd6bdb9eafbdaa23104e8fc71011a7cedb678452b3324
C10 | sha | cl807_wayformer_noise_production/records/s08_tools/s4_job.sh | 3b738a193f795c2481bf0d3661297796059045fec4c0ea4e93722f45f161fdbd
C11 | sha | cl807_wayformer_noise_production/records/s08_tools/s4_single_reference.py | a19f48df79d274e548ac27b8cdb72dbb252570a0ecacc51972d3e0cbbe554679
C12 | sha | cl807_wayformer_noise_production/records/s08_tools/s5_compare.py | 51e3ff71084bb406c664800c0d54de79cfccf268ac571ff92c7cab51688d1ba5
C13 | sha | cl807_wayformer_noise_production/records/build_s08_package.py | 81640ff5663770a5c18028a23d56429d5c2a112f36bec8f5e0a5417650f97c96
C14 | sha | cl807_wayformer_noise_production/PRODUCTION_BINDINGS_CL788_S08_20261206.json | e05e764a9b7d165f924e4e49dae83ab90702b16825e4e4624e87f3a37f903aa4
C15 | sha | cl807_wayformer_noise_production/records/build_s08_bindings.py | 1d46a7e600f4241a4c05a3e886158135599d3d7ad4b6abb893f25d0213bd333f
C16 | sha | cl807_wayformer_noise_production/code/run_cl807_s07.py | ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722
C17 | sha | cl807_wayformer_noise_production/records/S08_STEP1_READINGS_JSON.txt | 810c20fcd96c8721cf7fd820e94b3f91e2d123a0af2f47607ea3ac0c2b13372d
C18 | sha | cl807_wayformer_noise_production/records/BUILD_S08_BINDINGS_OUTPUT.txt | d1e91a6657bb30484ca935a5f47fbf800087c2bdf4aab1f210cebe0a81aa65a8
```
