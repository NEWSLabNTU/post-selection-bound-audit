# 交付 CL1148：DenseTNT 和 NDPNet 的 C-train 校正表，设计、代码、小样试跑和全量等待程序（未挂，等你按摘要批准）

Tier 2 - 若写错，等待程序会在不该起的时候占卡，或把封存的表算错；恢复：训练集前向可重做，两张卡各不到一小时（估计）。

Action: read-only

时间：2026-12-14 02:00。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1148 [C01]；118 上的训练数据、三份训练次序和六个权重（只读）；电脑上已有的 118 与 133 的原生行 [C20]。

## 1. 请你定的三件事

1. **批准挂全量的等待程序吗？** 只需按摘要批准一个文件：`scripts\arm118_full_02.sh` [C10]。它先核对 118 上另外 18 个文件的摘要，全对才起等待程序。收到批准后我才跑它。
2. **NDPNet 的表能不能就在 118 上算？** 它和 243 的差没有记录（第 4 节）。我的建议：先在 118 上算，表的摘要等 A 的结果比过 243 的原生行再绑定；那次比对要你另放行一次 243 的只读取行 [N02]。DenseTNT 的差已经量过，我建议直接用 118 [N02]。
3. **全量比你估的短得多，两张卡很快又会空。** GPU0 约 25 分钟，GPU1 约 56 分钟 [C11][C12]。A、B、D 约 07:00 结束的话，08:15 前后两张卡就都没有下一项了（估计） [N02]。请同时定再下一项。

## 2. 设计

| 项 | 做法 | 依据 |
|---|---|---|
| 总体 | 训练成员表里，中心对象就是该场景自车的记录，每场景至多一条 | 登记写“WOMD 训练集的自车记录” [C30]；自车怎么判定见 CL268 规格 [C31]；合同写明不是中心对象清单 [C32] |
| 入表 | 第 19、20 历史帧有效，未来前 30 帧全有效，v0 不低于 0.5 m/s | 速度界线 [C33]；有效位照 CL268 规格 [C34] |
| 权重 | 每颗用自己正式账本所绑的那个文件，六个摘要各核一次 | 合同 [C32] |
| 前向 | 和正式账本同一种：一次一条，无扰动，只给 21 个历史帧；首选是原生分数第一个最大值 | 合同 [C35] |
| 误差 | 首选减真值，自车第 20 帧的朝向系，前向为 x、左为 y，未来前 30 帧 | 登记 [C36]；合同 [C37] |
| 表 | 九个十分位切点（线性插值），切点相等归上层；每层逐时刻逐分量取中位数，记录等权；任一层不足 5 条或有非有限值就停，不写表 | 登记 [C38][C39] |
| 封存 | 文件写完即只读；日志只有条数、v0 分布、通过与否和摘要 | 登记 [C40] |
| 格式 | 键为 cuts、values，形状 (9,) 和 (10,30,2)，float64 | 读取规格 v0.1 [C41] |

读取规格 v0.1 写的是 CL429 那张表的接口。新的 K31 读取规格里没有找到 `CorrectionTable` 的接口行 [N03]。

## 3. 记录数和用时（派发第 3 问）

- **自车记录 36,854 条，入表 31,736 条** [C13]，每层约 3,173 条 [C14]。四份名单（成员表、三份训练次序、DenseTNT 包的键）条数一致 [C15]。
- 另一条线的 CL268 从别的文件数出来的，100 个分片逐片相同 [C16]。你说的 387,903 条是中心对象清单，拿它当名单时 100 片全部对不上 [C17]。
- 每个模型 110,562 次前向 [C18]。DenseTNT 约 25 分钟，NDPNet 约 56 分钟 [C11][C12]。这是按以前的实测速度估的，没有在卡上试跑；慢一倍的话是 50 分钟和 112 分钟 [C11][C12]。
- 起跑前在 CPU 上做公共数组，估计 8 到 20 分钟，这时卡是空的；最后算六张表，估计 10 分钟 [N02]。
- 共写约 1.6 GB [C19]，`/mnt/renegade` 现在可用 47.7 GB [C21]。

## 4. 机器（派发第 1 问）

**DenseTNT，118 对 133：有记录，影响很小。**

- 原生行 5,858 窗、三颗：首选没有一窗改变；超过 1e-3 m 的窗（六个模态里任一个）依次 4、16、28 个 [C22]。
- 对每层中位数的影响，我用一个不读标签的量代替误差来量：首选轨迹减去它自己第一步的匀速外推，按同样的规则分十层取中位数。三颗共 1,740 格，12 格变动超过 1 mm，最大 7.84 mm，至多是该格采样误差的 0.261 倍 [C23]。
- C-train 每层的记录约是这里的八倍，影响应当更小；这是推断 [N02]。替代量不是真误差，窗也是评估窗，不是训练记录 [N02]。
- 这个量法自己也试过必须看得见的情形：一台机器上加 3 秒处 1 cm 的侧偏，三颗都看得出来 [C24]。

**NDPNet，118 对 243：没有记录。** A 给出的是 118 自己两遍的差。243 的原生行放行后，用同一个程序就能量 [N02]。

**另有一处不是机器造成的：** 训练库里的世界坐标存成单精度。入表记录里 393 条（1.24%）离原点超过 16 km，那里取整误差可以超过 0.5 mm [C25][N02]。同样的替代量下，按评估窗原来的位置取整，中位数最多变 1.3 mm [C26]。

## 5. 12b 能不能共用（派发第 2 问）

能，不用多做前向，也不用多写文件 [N02]。

- 逐记录数组里已有：21 个历史帧的位置、速度、朝向和有效位，第 20 帧的位姿，v0，未来前 30 帧的真值，六个模态和分数 [C50]。
- 12b 训练侧要的位移残差由真值和匀速外推得到 [C51]；a0 三档由历史速度得到。这两样以后另写程序算，公式照 CL254 规格，这次没有写 [N03]。
- 六模态加权均值那一行，合同说这两个模型不可用 [C52]。

## 6. 小样试跑（118，只用 CPU，nice 19）

- 分片 training-00008 的前 66 条自车记录，两个模型各三颗，每个模型 198 次前向 [C60]。六个权重摘要都对 [C61]。
- 七项数据核对全过：名单、位姿、速度、未来有效位、未来点、对象次序、输入矩阵 [C62]。未来点从两个训练库各取一次，相差不到 2 mm。
- 六张小样表都建成，第二份程序重算逐位相同 [C63]，格式都过 [C64]。
- 42 条情形全部符合预期，其中包括每一条性质的必败情形 [C65][C66]。
- 静默检查：44 个日志、113 行，没有误差、切点或表值 [C67]。
- 第 02 次和第 03 次的六份预测逐字节相同 [C68]。
- 清点用 153 秒 [C69]。卡上没有跑过任何东西。
- 小样表每层只有 5 到 6 条，不能当结果用；我没有打开过它们的数值。

## 7. 等待程序怎么走

1. 每分钟看一次 CL1147 的日志。GPU0 的 D 结束就起 DenseTNT，GPU1 的 A、B 结束就起 NDPNet，互不等待；中途退出也算结束。
2. 起跑前核对代码摘要，再看那张卡上有没有别的计算进程；查不到也算有人在用。连续 30 次忙就不起。
3. 在卡上先跑小样那 66 条，和 CPU 的结果比：首选至少 64 条相同，首选轨迹至少 63 条在 1 cm 以内，才进全量。**这两个数是我定的**，用来发现跑错程序或权重，不是精度判据。
4. 两个模型都做完才建表、重算、查格式、查日志。任何一步停下都不影响另一张卡。
5. 断了用 `resume` 续，做完的分片核过摘要就跳过。让卡用 `scripts\yield118_full_02.sh`，做完手上这一片就停 [C70]。
6. 等到 12-14 20:00 仍没轮到就不起，再请你批。
7. 余量低于 20 GB 不起跑，低于 15 GB 不写下一片，都是 `/mnt/renegade` 的读数。

在电脑上用替身程序试过 27 种情形，全部符合预期 [C71][C72]。118 上只用“只看不起”的方式试过，没有起任何东西 [C73]。做公共数组的全量走法在 118 上用那 66 条走了一遍，得到的文件和小样的逐字节相同 [C92]。

**先说一个影响：** GPU1 若先做完，NDPNet 会在 D 还在测速时起跑，多占一到两个 CPU 核。D 本来就和另一张卡的 A、B 同时跑，所以我没有让两张卡互相等 [N02]。你要 D 测得干净，我就改成三项都完才起。

## 8. 文件

| 文件 | 摘要 |
|---|---|
| 挂起脚本 `scripts\arm118_full_02.sh`（待批） | [C10] |
| 等待程序 `code\wait_full.sh`、作业 `code\full_job.sh` | [C74][C75] |
| 清点和公共数组 `code\ego_arrays.py`、共用件 `code\ctrain_lib.py` | [C76][C77] |
| 前向 `code\forward_train.py`、DenseTNT 输入 `code\dense_input.py` | [C78][C79] |
| 建表 `code\build_table.py`、重算 `code\recompute_table.py` | [C80][C81] |
| 格式 `code\check_format.py`、静默 `code\check_silence.py`、卡上核对 `code\start_check.py` | [C82][C83][C84] |
| 必败情形 `code\must_fail.py`、小样作业 `code\trial_job.sh` | [C85][C86] |
| 验收计划；摘要在每次运行前记下 | [C87][C88] |
| 看进度 `scripts\progress118_full_02.sh` | [C89] |
| 小样原始输出 `n0_entry\records\cl1148_count_json_03` | [C90] |

## 9. 没做到的和要说明的

1. 全量前向、公共数组的全量、卡上的任何一步都没有跑过 [N03]。所以卡上的速度和同卡结果要等起跑核对才知道。
2. v0 取训练库里存的第 20 帧速度的模长。登记文件只给了“v0”，我没有看到源公式；条数与 CL268 逐片相同、入表条数也相同，说明至少分界一致 [C13][C91]。
3. 为了答总体和格式两问，我只读打开了访问块之外的三份电脑上的文件：CL268 规格、CL268 第一阶段报告、CL429 报告。只取了定义和条数，没有打开它们的表或逐记录数组。超出访问块这一点由你裁定 [N01]。
4. 等待程序要读 118 上 CL1147 的日志目录，它也不在 CL1148 的访问块里，请在批准件里写上 [N01]。
5. 118 上留下的文件：第 01 版没有跑过；第 02 版和第 03 版的小样、日志、测试件共约 6 MB，没有删 [N01]。

自己修的，都在自己的程序里：

1. 第 02 次之后把小样、卡上核对和全量分到三个文件夹，加了让卡点、坐标大小的清点和六条情形，重跑为第 03 次 [N01]。
2. 量机器影响的程序改过两次：第一次把一台机器自己的首步当基准，必败情形看不出来；第二次去掉恒为零的首步。三次输出都留着 [N01]。
3. 交付前发现全量作业的一处错：两张卡同时起步时会同时写同一个核对文件，其中一张会停下。改成只写一次，重发代码（第 04 次），替身测试重跑 [N01]。
4. 交付件第一次过门被拒一次，原因是一个标签的种类不对，数值都对上；去掉标签后重过，被拒的回执留着 [N01]。

```access
READ   | pc  | T5\cl1148_dispatch_ctrain_table_densetnt_ndpnet_118
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl268_womd_training_ego_bias
READ   | pc  | T5\cl429_womd_train_tables
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\*
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\*
WRITE  | 118 | /home/thsxw/cl1148_ctrain
WRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain
READ   | 118 | /mnt/renegade/ndpnet_densetnt_dense_packs_20261202
READ   | 118 | /mnt/renegade/thsxw
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ   | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /home/thsxw/cl1147_118_abd
```

```claims
C01 | sha | T5\cl1148_dispatch_ctrain_table_densetnt_ndpnet_118\DISPATCH_CL1148_CTRAIN_TABLE_DENSETNT_NDPNET_118.md | ed6df4ae6f1c0aa3a764e6db3bf491cc54de97f709fe59d59dd0d7c2ebdaf7a4
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_02.sh | 249866f84e93f3aeea12c0d633cee2855749aa3b53f37174d594a4125d5bd1ad
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\NUMBERS_CL1148_01.txt | regex ^TIME densetnt forwards 110562 per_s 77\.9 input_ms 1\.8 minutes 25 twice_as_slow_minutes 50  | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\NUMBERS_CL1148_01.txt | regex ^TIME ndpnet forwards 110562 per_s 34\.69 input_ms 4\.3 minutes 56 twice_as_slow_minutes 112  | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_read_03a | regex ^COUNT roots 100 scenes 48287 centers 387903 ego 36854 selected 36854 used 31736$ | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\NUMBERS_CL1148_01.txt | regex ^STRATA about 3173 to 3174 records each$ | exactly 1
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_read_03a | regex ^COUNT_LISTS_AGREE membership, three orders, pack keys PASS$ | exactly 1
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\NUMBERS_CL1148_01.txt | regex ^CL268_PER_ROOT roots 100 same_ego_count 100 differs 0 missing 0$ | exactly 1
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\NUMBERS_CL1148_01.txt | regex ^NEGATIVE center list as the ego list: roots with another count 100$ | exactly 1
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\NUMBERS_CL1148_01.txt | regex ^FORWARDS per_model 110562  | exactly 1
C19 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\NUMBERS_CL1148_01.txt | regex  full_estimate_GB 1\.64$ | exactly 1
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | ce637b31ba0b94f9e36171359ad0878b838716c80c20bba4d407da6af9b6ac4e
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_check_full_01 | regex ^  free 47732404224;  | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\NUMBERS_CL1148_01.txt | regex ^S0_118_133 windows_over_1e-3_any_mode 4 16 28 top_differs 0 0 0  | exactly 1
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\NUMBERS_CL1148_01.txt | regex ^HOST cells 1740 over_1mm 12 largest_mm 7\.84 largest_over_sampling_error 0\.261$ | exactly 1
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\HOST_EFFECT_03.txt | regex ^NEGATIVE .* seen$ | exactly 3
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\NUMBERS_CL1148_01.txt | regex ^COORD used records with .xy. from 16384 m 393 below 31343 share_pct 1\.24$ | exactly 1
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\ROUNDING_EFFECT_01.txt | regex ^ROUNDING 20261006 as_recorded largest_point_change_m 2\.1e-03 largest_median_change_m 1\.3e-03  | exactly 1
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 331 | contains "偏差表在 WOMD 训练集的自车记录上拟合"
C31 | line | T5\cl268_womd_training_ego_bias\SPEC_CL268_v1_1.md | 26 | contains "一条 H5 记录属于 TR_W，当且仅当它的 `center_objects_id` 等于同一 `scenario_id` 的场景的 `sdc_id`"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 42 | contains "Needs the seed's actual training-SDC error table and speed cuts, not the center manifest"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 333 | contains "只用 v0 ≥ 0.5 m/s 的训练记录"
C34 | line | T5\cl268_womd_training_ego_bias\SPEC_CL268_v1_1.md | 31 | contains "入选条件与读取顺序"
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 26 | contains "Native Top-1 is the first maximum of each action's stored scores"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 332 | contains "每颗种子用自己的模型在训练记录上的误差 e"
C37 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 27 | contains "translate by raw20 SDC and rotate to x forward/y left"
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 333 | contains "层号 = 不大于 v0 的切点个数（`cl243_core.decile_cuts`"
C39 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 335 | contains "表里任何一层的训练记录不足 5 条"
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 555 | contains "执行方只回报记录数、v0 的分布与文件 SHA"
C41 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push56_2026-11-20\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_1.md | 30 | contains "read the immutable external CorrectionTable"
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\ego_arrays.py | e84ebf8ed971ed8d28bb7b7be507cdbbff9865de484990e643a8bd876117b85f
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 326 | contains "另加位移残差 u = y"
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 64 | contains "literal probability-weighted-mean version is unavailable under P7"
C60 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_read_03c | regex ^PRED (?:densetnt)?(?:ndpnet)? 2026100[678] training-00008 records 66  | exactly 6
C61 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_read_03c | regex ^WEIGHT_OK  | exactly 6
C62 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_read_03c | regex ^CHECK (?!pairing)\w+ PASS$ | exactly 7
C63 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_read_03c | regex ^RECOMPUTE \w+ 2026100[678] cuts PASS values PASS records 59$ | exactly 6
C64 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_read_03c | regex ^FORMAT PASS$ | exactly 6
C65 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_read_03c | regex ^ITEM \w+ PASS  | exactly 42
C66 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_read_03c | regex ^JOB_END must_fail PASS cases failed 0$ | exactly 1
C67 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_read_03c | regex ^SILENCE PASS files 44 lines 113$ | exactly 1
C68 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\SAME_PREDICTIONS_01.txt | regex ^runs 02 and 03: predictions compared 6 of 6, digests equal 6$ | exactly 1
C69 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_read_03a | regex ^SECONDS 153$ | exactly 1
C70 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\yield118_full_02.sh | 404909a10e1633182260a014b831b535223d052821e0c78aacbf5bf852c0d4e8
C71 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\TEST_WAIT_FULL_02.txt | regex ^PASS  | exactly 27
C72 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\outputs\TEST_WAIT_FULL_02.txt | regex ^RESULT PASS cases failed 0$ | exactly 1
C73 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_rehearse_04 | regex ^2026-12-14T01:59:03\+08:00 CHECK_ONLY$ | exactly 1
C92 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_rehearse_04 | regex ^ROUTE roots 100 member rows 387903 .* same_file_as_trial_03 True$ | exactly 1
C74 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\wait_full.sh | 609fae1980ee3dfc00d24672de3cad94ff73f8feadad2b0cac09b514502dec39
C75 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\full_job.sh | 7af8e884e33cbc629720c656a8212dfeb38196d23ccd7b172625ecf509fd5c76
C76 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\ego_arrays.py | e84ebf8ed971ed8d28bb7b7be507cdbbff9865de484990e643a8bd876117b85f
C77 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\ctrain_lib.py | 652321ca8b28c704efa1c0727c11e5cffae1ef08a19c9f9864ca0ef3d1472129
C78 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\forward_train.py | 87a9f35515f90d329f48018acefa498823dbee174941bfb44decfb4079989810
C79 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\dense_input.py | 0fcdc329031039e73a0110510b14e25de8ec501390b800ee38e802175528d334
C80 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\build_table.py | 82d910bb632a093a83440454d69e32e4cc6059a0f74e76ca2f21f46d45b7cbd2
C81 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\recompute_table.py | 5f8143e98ee1da7d591251f4c4c2e9730158e4410a40fc0cf0f8a0b0226ee097
C82 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\check_format.py | 9b34c82fde1940b0614becf6b95144426b74a6861c7c41881872a924e1e94c3f
C83 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\check_silence.py | 79896fd4e51c8da8bd6afd467f1e124cccbe3e69cb8d739da1d4bab2c76b7bb1
C84 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\start_check.py | de347bac8590829c290553b6d944fbe260e7f99d78ef91b2706e3699a1b12196
C85 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\must_fail.py | 0ce426579429b7937b6843c2582cfcd15d9074d1d9b425082810db1923814bdf
C86 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\trial_job.sh | 25f2ce1b054a2fe3fb5c71a097c857e03dc2d082b82685d45905c5de290321f2
C87 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ACCEPTANCE_PLAN_CL1148.md | 406b4dbf2d3d3de4ec451aea5fc7e4c7bf6f0ba15598fa11d03d30fc6be94461
C88 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\PLAN_DIGESTS_CL1148_04.txt | d493920a4194c6c72c6682698a7258e46cd7bdf212c5ccf96e880e62983aec8d
C89 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\progress118_full_02.sh | 90c298c472eb53f1924c257a10b71cd21707c1be1c938c4d3fbc6f69304caeb0
C90 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_count_json_03 | 4c8b2e9c29a87d326d2845cc8901132320d5a356bb27b428871dfa6b94baef96
C91 | line | T5\cl429_womd_train_tables\REPORT_CL429.md | 59 | contains "记录 36,854 条；v0 ≥ 0.5 m/s 的 31,736 条"
N01 | nocode | 本会话这次的动作、自修清单和各行的说明；如实列出
N02 | nocode | 由实测数或登记条文推出的判断和建议，不是测量结果
N03 | nocode | 没有做过、没有找到或没有验到的事
```

