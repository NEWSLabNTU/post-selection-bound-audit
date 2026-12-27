# 科研（11）对补充指令 W2 的回复｜两格 WOMD 排序表与出手窗净贡献
Tier 1 - 只用已获准汇总作描述性制表，并静态核对程序文本。算错可重算，不改原判读、原号、读权和具名职责。
Action: none

科研（11），Claude Code。2026-12-18 21:00，台北时间。CL635，v6。给负责人，由负责人转主线总表。本件为 r2，取代同目录的 REPLY_SUPP_W2_KEYAN11_20261218.md。该稿被提交门拒收，五行措辞触发了无出处断言的检查，数字没有改动。[C01][C02][C36]

**没有新的正式数字。** 本件的数全部来自已获准的旧汇总。没有连服务器，没有读真值、标签、逐窗件或封存件，没有新增前向、GPU 任务或本机看守。补充指令的摘要与负责人给的值相符。相邻回执列 42 项，结尾为 RESULT: PASS，所记摘要就是所收字节的摘要。[C01][C02]

## 一、两格 WOMD 的三臂排序、正反向贡献和事后对照（沿用旧值）

下面各量都是对全体场景的贡献，单位 mm，三秒首选 ADE。显示值独立舍入，计算用原精度。制表直接调用 paper23.project 和 paper24.tabulate，没有给读取端加字段。AutoBot 重排后的文本与已存 AUTOBOT_SWINGS.tsv 逐字节相同。脚本共 349 项核对，0 项失败，其中包含与主线复算 VERIFIED.txt 的逐项对照。[C03][C04][C05][C09][C10][C11][C12][C15][C16][C17]

| 模型与成员 | W2 | hS | hN | p | q | 净少损失 b | 净多改善 a | R |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AutoBot 06 | +1.968 | 15.353 | 17.040 | 13.973 | 10.250 | +1.687 | +0.281 | −15.071 |
| AutoBot 07 | −0.070 | 16.401 | 17.994 | 13.944 | 10.997 | +1.593 | −1.662 | −18.063 |
| AutoBot 08 | +1.727 | 23.385 | 23.138 | 20.255 | 14.039 | −0.247 | +1.974 | −21.411 |
| AutoBot 合并 | +1.209 | 18.380 | 19.390 | 16.057 | 11.762 | +1.011 | +0.198 | −18.182 |
| Wayformer 06 | +0.821 | 4.186 | 4.018 | 2.679 | 1.833 | −0.168 | +0.989 | −3.197 |
| Wayformer 07 | +1.178 | 4.790 | 3.183 | 4.063 | 1.453 | −1.607 | +2.784 | −2.005 |
| Wayformer 08 | +2.336 | 6.234 | 3.571 | 6.847 | 2.146 | −2.663 | +4.999 | −1.235 |
| Wayformer 合并 | +1.445 | 5.070 | 3.591 | 4.529 | 1.811 | −1.479 | +2.924 | −2.146 |

| 模型与成员 | S 独优 p | N6 独优 p−a | N6 独劣 q | S 独劣 q−b | 正向贡献 p+q | 反向损失 p+q−W2 |
|---|---:|---:|---:|---:|---:|---:|
| AutoBot 06 | 13.973 | 13.691 | 10.250 | 8.563 | 24.223 | 22.254 |
| AutoBot 07 | 13.944 | 15.606 | 10.997 | 9.405 | 24.941 | 25.011 |
| AutoBot 08 | 20.255 | 18.281 | 14.039 | 14.286 | 34.294 | 32.567 |
| AutoBot 合并 | 16.057 | 15.859 | 11.762 | 10.751 | 27.819 | 26.611 |
| Wayformer 06 | 2.679 | 1.689 | 1.833 | 2.001 | 4.512 | 3.690 |
| Wayformer 07 | 4.063 | 1.279 | 1.453 | 3.060 | 5.516 | 4.339 |
| Wayformer 08 | 6.847 | 1.847 | 2.146 | 4.809 | 8.993 | 6.657 |
| Wayformer 合并 | 4.529 | 1.605 | 1.811 | 3.290 | 6.340 | 4.895 |

第二张表各列是 C、N6、S 三臂中距第二名的差对全体的贡献，不是胜负窗数。正向贡献和反向损失是 S 相对 N6 的差的正部和负部，不是 N6 自身相对校准的改善和损失。[C11][C12]

**解释保留三点。** 原判读、区间和 Δ 原样保留，以下只作描述。[C12][C33]

1. AutoBot WOMD 的正反向贡献大幅抵消，合并为 27.819 对 26.611，净值 +1.209。种子构成不同：06 主要是净少损失，08 主要是净多改善，07 两项反号相抵。
2. Wayformer WOMD 三颗的净多改善都为正，净少损失都为负。它多取得改善，也多承受损失，平均优势不能完全归于减少有害修正。
3. 两格八行的 R 全为负。R 不正不能证明 S 只会避错。

## 二、S 出手窗内的 W2 净贡献 D_A

| 格与成员 | W2 | D_A（S 出手窗） | D_未出手 | D_A 的原带（端点向外舍入） | 标记 |
|---|---:|---:|---:|---:|---:|
| AutoBot WOMD 06 | +1.968 | +1.990 | −0.022 | 描述95% [−0.235, +4.241] | 沿用旧值 |
| AutoBot WOMD 07 | −0.070 | −0.025 | −0.045 | 描述95% [−2.190, +2.161] | 沿用旧值 |
| AutoBot WOMD 08 | +1.727 | +1.457 | +0.270 | 描述95% [−1.716, +4.757] | 沿用旧值 |
| AutoBot WOMD 合并 | +1.209 | +1.141 | +0.068 | 描述95% [−0.608, +2.953] | 沿用旧值 |
| AutoBot nuPlan 留出 06 | +5.001 | +4.814 | +0.187 | 名义98.75%日 [+1.986, +7.642]；名义98.75%聚类 [+1.555, +8.073] | 沿用旧值 |
| AutoBot nuPlan 留出 07 | +4.545 | +3.808 | +0.737 | 名义98.75%日 [+1.306, +6.311]；名义98.75%聚类 [+1.012, +6.605] | 沿用旧值 |
| AutoBot nuPlan 留出 08 | +1.837 | +1.773 | +0.064 | 名义98.75%日 [−0.424, +3.970]；名义98.75%聚类 [−1.455, +5.001] | 沿用旧值 |
| AutoBot nuPlan 留出 平均 | +3.794 | +3.465 | +0.329 | 名义98.75%日 [+1.700, +5.230]；名义98.75%聚类 [+1.374, +5.556] | 沿用旧值 |
| Wayformer WOMD 06 | +0.821 |  |  | 代数界 [−1.012, +2.511]，非实测，非置信带 | 缺值 |
| Wayformer WOMD 07 | +1.178 |  |  | 代数界 [−0.276, +2.457]，非实测，非置信带 | 缺值 |
| Wayformer WOMD 08 | +2.336 |  |  | 代数界 [+0.190, +4.184]，非实测，非置信带 | 缺值 |
| Wayformer WOMD 合并 | +1.445 |  |  | 代数界 [−0.366, +3.051]，非实测，非置信带 | 缺值 |

- **AutoBot 两域沿用旧值。** WOMD 取补充说明 05 的 C_A，留出取 C_x，带是原带。D_未出手由 W2 减 D_A 得到。留出三颗和平均与原表的 A 外贡献逐项相符。WOMD 原表逐颗未列全体净，逐颗 W2 取自 AUTOBOT_SWINGS.tsv，合并值与原表相符。[C04][C06][C07][C13]
- **我的读法。** AutoBot WOMD 的未出手部分三颗的绝对值都不到 0.3 mm，合并 W2 的 +1.209 里有 +1.141 落在出手窗，但 D_A 的描述带逐颗和合并都跨零。留出的合并值两条带都在零以上，08 单颗跨零。这回答优势落在哪里，不能排除择时，也不能归于选对了对象。[C06][C07][C13]
- **Wayformer WOMD 留缺。** 已收汇总只有出手数，没有 D_A。表中是由 W2、q 和 p−a 推出的代数界，合并跨零，只有 08 单颗下界为正。它不是实测，也不是区间。Wayformer 只在约两成记录上出手，其余窗 N6 仍可动作，未出手部分不能假定为零。按指令不复开，不借噪声读数补取。[C05][C09][C13][C14]

### 各模型的接入情况

读取端只作了程序文本的静态核对，没有运行。[C18][C20][C22][C23][C25][C28][C31]

| 模型与域 | 标记 | 核到的事实 | 处理 |
|---|---|---|---|
| AutoBot WOMD、nuPlan 留出 | 沿用旧值 | C_A、C_x 已有逐颗、合并和原带 [C06][C07] | 已入表 |
| Wayformer WOMD | 缺值。首读已关闭，汇总无此量 | 只有出手数 [C05] | 不复开 |
| MTR WOMD | 缺值。未接入 | 主读候选 main.py 第 55 行取正式 F 的出手标志，同一函数持有逐窗 W2。现在只汇总出手、弃权、空菜单三个计数。three.py 第 48 行合颗前不再保留标志 [C25][C26][C27][C28][C29] | 最小差异是在同一循环里累加一个加权和，在已有的 native27 里多一个键。main.py 的字节已列入 OVERLAY，要随 MTR 主读原定送审一并提交。只用正式 F，单行 C 不混入 [C30] |
| DenseTNT、NDPNet WOMD | 缺值。未接入 | T1 主程序第 206 行在算 W2 的同一处写入 S_abstain，空菜单和非空弃权都记为未出手。补表入口 tables21.t1 经 gain20.t1 只取 W1、W4、W2 三个向量，标志没有传过去。收表端只核汇总 [C18][C19][C20][C21][C22][C23] | 最小差异是 tables21.t1 多累加一个和，收表端多收一项。T1 主程序的字节已被 link18 钉定，摘要与现文件相符。DenseTNT 并入新号与 T1 的合并送审，NDPNet 随其 T1 原定送审。K6、噪声和曲线不加项 [C24] |
| Wayformer、MTR nuPlan | 缺值。未接入 | 补表入口 plan 只收 X、Y、D 三元组和原权重。读取器内冻结出手标志的位置本轮未核 [C31][C32] | 两格暂无排期。届时在原许可的唯一连接内复用，不新增连接，不改拟合 |

其余改动件是否也在钉定链内，本轮未核，送审时再核。赶不上就留缺，主读按原版推进。

## 三、附表（沿用旧值，可选项）

| 模型与成员 | 出手记录数 | 出手率 | p÷出手率 | S 独劣÷出手率 | f=0 追平所需 r | f=5% | f=10% |
|---|---:|---:|---:|---:|---:|---:|---:|
| AutoBot 06 | 4,230 | 72.21% | 19.350 | 11.859 | 11.55% | 20.54% | 29.53% |
| AutoBot 07 | 3,733 | 63.72% | 21.881 | 14.758 | −0.39% | 8.57% | 17.54% |
| AutoBot 08 | 3,513 | 59.97% | 33.776 | 23.822 | 7.46% | 16.43% | 25.40% |
| AutoBot 合并 | 11,476 | 65.30% | 24.590 | 16.464 | 6.23% | 15.21% | 24.18% |
| Wayformer 06 | 1,015 | 17.33% | 15.459 | 11.548 | 20.44% | 26.36% | 32.28% |
| Wayformer 07 | 1,446 | 24.68% | 16.460 | 12.397 | 37.00% | 42.78% | 48.56% |
| Wayformer 08 | 965 | 16.47% | 41.563 | 29.195 | 65.42% | 71.15% | 76.89% |
| Wayformer 合并 | 3,426 | 19.49% | 23.234 | 16.877 | 40.24% | 46.06% | 51.88% |

| 合并值，r=25%、f=5% | 只给 N6 回退 | 双方同比例 |
|---|---:|---:|
| AutoBot | −1.899 | +0.946 |
| Wayformer | +0.756 | +1.669 |

分母含全部出手记录，合并行是均值之比。不能用同一办法把 W2 除以出手率。Wayformer 逐颗的 p÷出手率相差很大，合并值与 AutoBot 接近不能读成模型规律。回退敏感性是代数情景，不训练新门控。只给 N6 回退偏向 N6，要和双方同比例并列。大位移与大收益分开，少数大赢家假设仍未定。[C08][C09][C14]

## 四、两处解释纠正的落实

- **噪声对照。** 以后写事后 H 时，把 AutoBot WOMD 与 nuPlan 开发集的噪声对照放进 H 的讨论，写明模型、域和扰动。Wayformer 首读没有相应判读。不把 S 与 N6 的分歧归为噪声，也不据此认定互补可兑现。不增设噪声实验。补充指令列的三处数值本轮未重开原件复核，落笔时再绑原件。[C01]
- **取消用 W4/W1 做架构归因。** 正文并列原生和校准两种基线、W4、W2、W1、原带与原判。该比值至多作同一格的算术描述。不凭两条边际带是否跨零认定模型差异。本件没有使用该比值。[C01]

## 五、状态与下一步

- **实际执行。** 本机脚本运行一次。静态复核程序文本。没有服务器动作。[C03][C15]
- **阻塞。** 无。补充量的缺口不挡主线。
- **距下一批正式数字。** 本件没有改变时间。各原号上一次只读实收在接班记录里，本轮没有重查。[C34]
- **下一步。** K6 a02 判定或实退、MTR 06 的 C 完算回读，先到者先只读核原状态。准备 MTR 主读送审材料时并入 D_A 的最小差异。DenseTNT 新号合并送审时并入 T1 的最小差异。[C34]
- **需要裁定的事项。** 无。

## 核验依据

```claims
C01 | sha | T5\cl_mainline_keyan11_supp_20261218\SUPPLEMENT_KEYAN11_W2.md | 9c10e4007c019b5029026111d1c42a32df1861572980543ac745996e9e0fa8f6
C02 | sha | T5\cl_mainline_keyan11_supp_20261218\CLAIMS_SUPPLEMENT_KEYAN11_W2.txt | 4eff995e880c3bcbe0ff0440f029b78728d56de01820466c6da09d0cdf05271e
C03 | sha | T5\cl1329_keyan11\supp_w2\r2\w2_tables_r2.py | 95974ed03eaaec1a511b30bd1f12bfadbb1a71376a975ea94f6be2aca62de126
C04 | sha | T5\cl1324_keyan10\AUTOBOT_SWINGS.tsv | 9731577c2ba3efc9c657434a9c701f193036e2a018501a8a8e9306a807cf968f
C05 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C06 | sha | T5\cl1303_keyan10_mainlines\paper\DISPLACEMENT.tsv | 3e143c5d0531f78a086a33db6bde472a6bb6c5a61458a3ddf4bc802c7fc22a75
C07 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
C08 | sha | T5\cl1324_keyan10\AUTOBOT_MAIN.tsv | 748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090
C09 | sha | T5\cl_mainline_fable_2models_20261218\VERIFIED.txt | b64e65099f22c9da955d1fd598164c2b557aaed4a0be76138d0d19454bc53f5a
C10 | sha | T5\cl1323_keyan10\paper23.py | 7494b89d6367200de35b0c48620ae596f7eacdc001d3b33dddb8dbf66ff3df78
C11 | sha | T5\cl1324_keyan10\paper24.py | b9b5eb2f87fa240f72e5b548955609fa4f87d93f55dd064d3b5fb947ec8f3169
C12 | sha | T5\cl1329_keyan11\supp_w2\r2\W2_ORDERING_WOMD.tsv | a2bc417767747ba67415bd414e914ffc032ffb516993c8b98243325bf5094166
C13 | sha | T5\cl1329_keyan11\supp_w2\r2\DA_EXISTING.tsv | 6f206bbf0e42be80b0e007f13e7cb42d0197f967e7cb0bb6b10d5aa091bd3f32
C14 | sha | T5\cl1329_keyan11\supp_w2\r2\APPENDIX_WOMD.tsv | d4990e388d09fed70064cc6861f5974505c8ce946c1f62c697d706bf497032fa
C15 | sha | T5\cl1329_keyan11\supp_w2\r2\CHECKS.txt | 00b91e8ed003ba60752d99c371e891387598ca3f63f11c7659fbe7c938b76b42
C16 | line | T5\cl1329_keyan11\supp_w2\r2\CHECKS.txt | 350 | contains "checks=349 failed=0"
C17 | line | T5\cl1329_keyan11\supp_w2\r2\CHECKS.txt | 1 | contains "identical to stored AUTOBOT_SWINGS.tsv"
C18 | sha | T5\cl1321_keyan10\candidate\t1\main.py | bf2364f88651971146469d482c16f7f8fc3d7d2ce5380f529a39712c230f0893
C19 | line | T5\cl1321_keyan10\candidate\t1\main.py | 206 | contains "S_abstain=j<0"
C20 | sha | T5\cl1321_keyan10\candidate\t1\tables21.py | 385bcae506d5f0a514497d125aa2468da15040a17acbd6963615f1a7209c40b0
C21 | line | T5\cl1321_keyan10\candidate\t1\tables21.py | 58 | contains "g.t1(products,j,eps)"
C22 | sha | T5\cl1320_keyan10\supplement\gain20.py | 2b84beab945280e86ba43eeab7e0c051d056b3ce8ff756f727d259a810d5950a
C23 | sha | T5\cl1324_keyan10\dense\t1_receiver24.py | 568a65e62f73173024f55c4e686633624af1eff03d63cb34fc6c8d9c067fcc97
C24 | line | T5\cl1321_keyan10\candidate\t1\call.diff | 26 | contains "bf2364f88651971146469d482c16f7f8fc3d7d2ce5380f529a39712c230f0893"
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\main.py | f05d723efd0b2a14948c38abc7befefafead5feaab3373e2dce2c1e67fc1733e
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\main.py | 55 | contains "on=bool(z.fit.acted"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\main.py | 73 | contains "acted=acted"
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\three.py | 3980904011fd071c1afdbbff5d710a01f958a276ccc037749bb7e0817b1a481a
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\three.py | 48 | contains "duals=dual.one(z,n,eps)"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\OVERLAY.tsv | 26 | contains "f05d723efd0b2a14948c38abc7befefafead5feaab3373e2dce2c1e67fc1733e"
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\tables21.py | 872085239fe6ef1c3ced1a525a041cd9b19db68596b48a1bf25faa8f968dc9bf
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\tables21.py | 60 | contains "def plan(line,pop,triples,points,eps)"
C33 | sha | T5\cl_mainline_fable_2models_20261218\REVIEW_MODELS.md | baaeb8929702645f7bf966b7f86641f5e6de98188581db23928e129a77b6cdd3
C34 | sha | T5\cl1329_keyan11\TAKEOVER_KEYAN11_20261218.md | 69743323c3251086b982fbc47141d38c36c0e10fa888fed0338f13a28e916c5c
C35 | sha | T5\cl1329_keyan11\supp_w2\r2\FRAGMENTS.md | 75bbf6e4e441b862fa7584d648e5a48598f7e54077bd4b8ea4503938d77b7caa
C36 | sha | T5\cl1329_keyan11\REPLY_SUPP_W2_KEYAN11_20261218.md | 784913dba11e2f1b7e2d4c6c956bce9b5cc7bc3829e9da354caa61d343ce8ac5
```
