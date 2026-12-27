# CL1244 | MTR WOMD 正式批与单行证书的全量预测比较 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 02:44 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 核对结论 [N01]

**已核。** 每颗 5,858 窗、3,150,786 个动作 [C48][C49][C61]。三颗共 17,574 个种子与窗口配对，9,452,358 对动作，35,148 份预测分片均可读。动作身份不符 0，未补、未换、未剔除。完整 64 路首选编号变化 4,738 次，六个 kept_ids 的有序向量变化 50,965 次，其中成员集合变化 17,923 次。次数以动作计，不等于策略选中动作发生变化的次数 [C17][C18][C45][C46][C47][C48][C49][C50][C51][C52][C60][C61][C63]。

**来源订正。** 06 证书文件虽在 241，只有零基序号 [0, 718) 在 241 生成，[718, 5858) 来自 133。07 全在 139。08 正式均来自 139，证书的 [0, 3645) 来自 139，[3645, 5858) 来自 133。按实际生成主机划分，同机 5,615,421 对动作中首选变化 2,782 次，跨机 3,836,937 对中变化 1,956 次。仅同机组可作摆放差异解读，跨机组混有主机差异，不用组间差估计主机作用 [C01][C02][C03][C04][C05][C13][C14][C17][C61][C63][N01]。

**已核与推导。** 全部配对中最大的首选峰值为 12,426.740 mm，出自 08 的 139/139，两侧首选编号不同，不能把这一距离当成同一条轨迹的坐标差。即使限定首选编号相同，三颗同机组也都可由已测二维距离推出原登记 1 mm 坐标线超限。此结论只需要同一编号中一个坐标越线。下文给出计算，未求全部 64 路逐坐标最大值。装批比较保留，原因尚未定位到具体算子，继续暂停科学解读 [C62][C63][C66][C67][C68][C69][N01]。

**范围。** CL1240 原第 1 步已撤销。本次只读现成预测，未前向、未拟合、未评分，未打开评估源，未动原账本或校验。08 两个零幅段的 1,358 窗仍暂缓并入。全量检查预测不改变这一处置。MTR WOMD 主比较不进论文或台账结论。本次不能判定 S 的选择、是否出手、N6 的修正变化或 W2 数值 [C08][C09][C17][C18][C19][C39][C40][C53][C70][C71][N01]。

## 一　按生成主机拆分 [N01]

表内主机顺序为正式批 / 单行证书。“六序”计任一位置的编号变化，含纯重排。“六集”仅计成员变化，已含在六序中。“纯重排”为六序减六集。“变窗”计至少一个动作首选改变的窗。各颗总体只作清点 [C17][C18][C47][C61][C63]。

| 种子 · 主机 | 窗 | 动作 | 首选变 | 六序变 | 六集变 | 纯重排 | 变窗 [C61] |
|---|---:|---:|---:|---:|---:|---:|---:|
| 06 · 241/241 | 718 | 432,760 | 162 | 1,927 | 581 | 1,346 | 48 [C61][C63] |
| 06 · 241/133 | 5,140 | 2,718,026 | 1,367 | 12,096 | 3,864 | 8,232 | 387 [C61][C63] |
| 07 · 139/139 | 5,858 | 3,150,786 | 1,472 | 17,368 | 6,408 | 10,960 | 449 [C61][C63] |
| 08 · 139/139 | 3,645 | 2,031,875 | 1,148 | 12,914 | 4,674 | 8,240 | 294 [C61][C63] |
| 08 · 139/133 | 2,213 | 1,118,911 | 589 | 6,660 | 2,396 | 4,264 | 176 [C61][C63] |
| 06 | 5,858 | 3,150,786 | 1,529 | 14,023 | 4,445 | 9,578 | 435 [C50][C51][C52] |
| 07 | 5,858 | 3,150,786 | 1,472 | 17,368 | 6,408 | 10,960 | 449 [C50][C51][C52] |
| 08 | 5,858 | 3,150,786 | 1,737 | 19,574 | 7,070 | 12,504 | 470 [C50][C51][C52] |

每个动作各取两侧 64 路存储概率的第一个最大值，平手取最小原编号，先核与各自账本所存首选一致。两侧首选若不同，直接比较各自胜出轨迹。距离为每帧两点的二维欧氏距离，坐标转为双精度后相减并换算为毫米。30 帧内最大值记“峰值”，30 帧算术均值记“帧均”。表内是跨动作等权的线性分位及最大值，单位 mm。帧均对应修订 03 第 2 节的 e(a)，没有对误差或收益打分 [C17][C18][C38][C66][C67]。

| 种子 · 主机 | 量 | P50 | P90 | P95 | P99 | 最大 [C61] |
|---|---|---:|---:|---:|---:|---:|
| 06 · 241/241 | 峰值 | 0.367 | 1.144 | 1.527 | 2.571 | 2720.445 [C61] |
| 06 · 241/241 | 帧均 | 0.170 | 0.579 | 0.780 | 1.333 | 944.514 [C61] |
| 06 · 241/133 | 峰值 | 0.336 | 1.125 | 1.536 | 2.731 | 9385.064 [C61] |
| 06 · 241/133 | 帧均 | 0.150 | 0.574 | 0.796 | 1.454 | 3054.487 [C61] |
| 07 · 139/139 | 峰值 | 0.365 | 1.228 | 1.669 | 2.910 | 6365.148 [C61] |
| 07 · 139/139 | 帧均 | 0.165 | 0.621 | 0.863 | 1.549 | 1920.321 [C61] |
| 08 · 139/139 | 峰值 | 0.372 | 1.225 | 1.640 | 2.823 | 12426.740 [C61] |
| 08 · 139/139 | 帧均 | 0.168 | 0.617 | 0.837 | 1.479 | 3669.156 [C61] |
| 08 · 139/133 | 峰值 | 0.348 | 1.204 | 1.623 | 2.829 | 5511.199 [C61] |
| 08 · 139/133 | 帧均 | 0.155 | 0.607 | 0.832 | 1.484 | 1682.282 [C61] |

## 二　分开看首选序号相同和改变的动作 [N01]

看到大距离后追加这张解释表，仅读本轮派生记录，未重开原分片。两组之和与各来源主表动作数相等，两组最大值取大与主表一致。下表“同号”和“变号”只指查询编号。量纲均为 mm，最大与中位数均基于逐动作峰值 [C53][C54][C55][C56][C57][C58][C59][C60][C62][C63]。

| 种子 · 主机 | 同号动作 | 同号最大 | 坐标下界 | 变号动作 | 变号中位数 | 变号最大 [C62][C63] |
|---|---:|---:|---:|---:|---:|---:|
| 06 · 241/241 | 432,598 | 58.682 | 41.494 | 162 | 773.851 | 2720.445 [C62][C63] |
| 06 · 241/133 | 2,716,659 | 59.496 | 42.070 | 1,367 | 904.054 | 9385.064 [C62][C63] |
| 07 · 139/139 | 3,149,314 | 48.500 | 34.294 | 1,472 | 853.182 | 6365.148 [C62][C63] |
| 08 · 139/139 | 2,030,727 | 67.502 | 47.731 | 1,148 | 887.700 | 12426.740 [C62][C63] |
| 08 · 139/133 | 1,118,322 | 58.499 | 41.364 | 589 | 835.011 | 5511.199 [C62][C63] |

**推导。** 对同号动作，达到二维峰值 d 的那一帧，两个坐标的绝对差至少有一个不小于 d / √2。它属于登记全部 64 个同编号查询中的一个。以上下界用未舍入 d 计算，再向下截至 0.001 mm。不同编号的距离不能这样用。表中下界不代表超线动作总数，也不能代替完整的逐编号普查 [C17][C60][C62][C63][C66][C67][N01]。

**原条款。** 附录 W 第 266 行引入 MTR 设计第 293–298 行和修订 03 第 9、14–20 行。坐标差超过 0.1 mm 触发调查，超过 1 mm 在查因前不进入科学判读。仅首选变化本身不判失败。完整概率和、首选变化的两侧概率间隔及最大概率差、全部查询逐坐标极值等未在本次范围内重新验收。本报告不能用作正式评分的完整性放行 [C17][C38][C66][C67][N01]。

## 三　L 与动作分层 [N01]

L 是候选个数。每个来源先列三个互斥的 L 档，再列 S0、删除与替换，最后两行拆开替换。窗内正式批零基第 0 行为 S0，行号小于 128 的替换与 S0 同批，其余是后批。长表中 R 表示替换，与零幅 R 检查分开。不存在的组合用 NA，同一窗口可同时有多种动作。不可将重叠的分组相加 [C06][C17][C18][C47][C61][C71]。

| 种子 · 主机 | 分组 | 动作 | 首选变 | 六序变 | 峰 P99 | 峰最大 | 帧均 P99 | 帧均最大 [C61] |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 06 · 241/241 | L = 0 | 5,880 | 3 | 15 | 3.263 | 2407.884 | 1.632 | 872.755 [C61] |
| 06 · 241/241 | L = 1–3 | 3,947 | 3 | 19 | 2.977 | 2720.445 | 1.618 | 944.514 [C61] |
| 06 · 241/241 | L ≥ 4 | 422,933 | 156 | 1,893 | 2.558 | 2078.759 | 1.324 | 637.324 [C61] |
| 06 · 241/241 | S0 | 718 | 0 | 0 | 2.688 | 5.095 | 1.385 | 2.330 [C61] |
| 06 · 241/241 | 删除 | 18,378 | 10 | 75 | 2.950 | 2407.884 | 1.527 | 872.755 [C61] |
| 06 · 241/241 | 替换合计 | 413,664 | 152 | 1,852 | 2.555 | 2720.445 | 1.322 | 944.514 [C61] |
| 06 · 241/241 | 替换同批 | 38,347 | 16 | 178 | 2.873 | 2720.445 | 1.524 | 944.514 [C61] |
| 06 · 241/241 | 替换后批 | 375,317 | 136 | 1,674 | 2.514 | 2078.759 | 1.298 | 631.833 [C61] |
| 06 · 241/133 | L = 0 | 44,542 | 30 | 181 | 3.505 | 3907.513 | 1.878 | 1135.416 [C61] |
| 06 · 241/133 | L = 1–3 | 24,694 | 15 | 128 | 2.774 | 1159.968 | 1.479 | 343.671 [C61] |
| 06 · 241/133 | L ≥ 4 | 2,648,790 | 1,322 | 11,787 | 2.715 | 9385.064 | 1.445 | 3054.487 [C61] |
| 06 · 241/133 | S0 | 5,140 | 4 | 26 | 3.296 | 1067.423 | 1.767 | 330.450 [C61] |
| 06 · 241/133 | 删除 | 130,090 | 71 | 543 | 3.083 | 3907.513 | 1.648 | 1135.416 [C61] |
| 06 · 241/133 | 替换合计 | 2,582,796 | 1,292 | 11,527 | 2.710 | 9385.064 | 1.443 | 3054.487 [C61] |
| 06 · 241/133 | 替换同批 | 262,710 | 111 | 1,263 | 2.862 | 3762.547 | 1.530 | 1028.237 [C61] |
| 06 · 241/133 | 替换后批 | 2,320,086 | 1,181 | 10,264 | 2.692 | 9385.064 | 1.432 | 3054.487 [C61] |
| 07 · 139/139 | L = 0 | 50,422 | 22 | 282 | 3.723 | 2040.102 | 1.992 | 633.378 [C61] |
| 07 · 139/139 | L = 1–3 | 28,641 | 11 | 146 | 3.150 | 2696.956 | 1.660 | 897.902 [C61] |
| 07 · 139/139 | L ≥ 4 | 3,071,723 | 1,439 | 16,940 | 2.893 | 6365.148 | 1.539 | 1920.321 [C61] |
| 07 · 139/139 | S0 | 5,858 | 2 | 34 | 3.432 | 804.140 | 1.823 | 232.364 [C61] |
| 07 · 139/139 | 删除 | 148,468 | 59 | 790 | 3.297 | 3812.537 | 1.768 | 976.440 [C61] |
| 07 · 139/139 | 替换合计 | 2,996,460 | 1,411 | 16,544 | 2.889 | 6365.148 | 1.537 | 1920.321 [C61] |
| 07 · 139/139 | 替换同批 | 301,057 | 138 | 1,712 | 3.053 | 6278.421 | 1.625 | 1748.487 [C61] |
| 07 · 139/139 | 替换后批 | 2,695,403 | 1,273 | 14,832 | 2.870 | 6365.148 | 1.525 | 1920.321 [C61] |
| 08 · 139/139 | L = 0 | 30,984 | 14 | 199 | 3.666 | 2541.193 | 1.936 | 1026.337 [C61] |
| 08 · 139/139 | L = 1–3 | 17,518 | 9 | 111 | 3.041 | 1987.419 | 1.609 | 672.197 [C61] |
| 08 · 139/139 | L ≥ 4 | 1,983,373 | 1,125 | 12,604 | 2.804 | 12426.740 | 1.469 | 3669.156 [C61] |
| 08 · 139/139 | S0 | 3,645 | 3 | 23 | 3.922 | 2011.396 | 2.171 | 569.331 [C61] |
| 08 · 139/139 | 删除 | 92,683 | 52 | 624 | 3.260 | 2914.403 | 1.741 | 1026.337 [C61] |
| 08 · 139/139 | 替换合计 | 1,935,547 | 1,093 | 12,267 | 2.796 | 12426.740 | 1.465 | 3669.156 [C61] |
| 08 · 139/139 | 替换同批 | 189,358 | 84 | 1,102 | 3.046 | 4873.230 | 1.606 | 1370.129 [C61] |
| 08 · 139/139 | 替换后批 | 1,746,189 | 1,009 | 11,165 | 2.767 | 12426.740 | 1.448 | 3669.156 [C61] |
| 08 · 139/133 | L = 0 | 19,438 | 11 | 125 | 3.555 | 4266.504 | 1.879 | 1328.938 [C61] |
| 08 · 139/133 | L = 1–3 | 11,123 | 6 | 71 | 2.559 | 5511.199 | 1.298 | 1318.751 [C61] |
| 08 · 139/133 | L ≥ 4 | 1,088,350 | 572 | 6,464 | 2.817 | 5504.988 | 1.479 | 1682.282 [C61] |
| 08 · 139/133 | S0 | 2,213 | 1 | 16 | 3.072 | 1118.684 | 1.579 | 328.056 [C61] |
| 08 · 139/133 | 删除 | 55,785 | 31 | 369 | 3.079 | 4266.504 | 1.625 | 1328.938 [C61] |
| 08 · 139/133 | 替换合计 | 1,060,913 | 557 | 6,275 | 2.814 | 5511.199 | 1.476 | 1682.282 [C61] |
| 08 · 139/133 | 替换同批 | 111,699 | 43 | 723 | 2.880 | 5511.199 | 1.507 | 1318.751 [C61] |
| 08 · 139/133 | 替换后批 | 949,214 | 514 | 5,552 | 2.806 | 5504.988 | 1.472 | 1682.282 [C61] |

完整交叉表共 192 行，见同目录 TABLE_CL1244_ALL.tsv。筛选 seed、formal_host、single_host、L、class 即可对照两种量各五个统计数和变化计数。single_host = all 为种子合计，07 与唯一来源相同。L 用 0、1-3、4+ 和 all，class 用 S0、D、R、R_first、R_later 和 all。R_first 与 R_later 合成 R。窗口变化数在各组内去重。TABLE_CL1244_TOP.tsv 给出同号与变号的各分位，TABLE_CL1244_SOURCES.tsv 给出来源和坐标下界 [C18][C47][C53][C60][C61][C62][C63]。

## 四　身份、执行和留档 [N01]

- 逐颗先对已交付的正式与证书清单、头文件、回读及运行身份，06 同时核合并记录。核模型种子、检查点摘要、源码和运行配置标识、选择集及缓存头。按两侧独立清单逐窗核文件摘要、窗序与窗标识、目标、槽与候选顺序、帧、原始输入和固定字段摘要。对每个动作再核类型、出槽、入选索引、枚举行序、操作后编号及其摘要、输入张量摘要。核对的是已有身份与摘要，不重新开原始输入或加载权重 [C01][C02][C03][C04][C05][C06][C10][C12][C13][C14][C17][C21][C22][C23]。
- 241 和 139 由服务器 tmux 在专用目录各运行一次，低优先级 CPU，GPU 不可见。落地及启用前按清单分别核 209 和 218 项。解释器和库为本轮现场指纹，来源清单有独立交付摘要。两机退出码 0，分片在使用前逐一验证。回传逐颗汇总原字节后核 SHA256、分组计数及分位顺序。两机时钟不同，回执并列保留主机原时刻与 PC 收发时间，不用时钟差推算吞吐 [C07][C11][C15][C16][C19][C20][C24][C25][C26][C27][C30][C31][C39][C40][C41][C42][C43][C44][C45][C46][C47][C48][C49]。
- 逐动作记录留在各计算端 /home/thsxw/cl1244_mtr_pair_v1，241 存 06，139 存 07、08。actionSS.bin 按窗序与动作行序存储，SS 替换为两位种子尾号。schemaSS.json 为 NumPy 字段布局，checkedSS.tsv 为逐窗清单与配对数，unmatchedSS.jsonl 单列身份不符，三份均空。两份 RECEIPT_CL1244_HOST.txt 列出各文件完整路径和摘要。逐动作文件不外传 [C17][C45][C46][C48][C49][N01]。
- 同号拆分方案初稿有两句未标验收属性，文档门禁拒绝。补上属性后 r2 通过才执行，脚本未换。分组汇总使用同一批派生记录，无新增前向、评估或主分析结论 [C53][C54][C55][C56][C57][C64][C65][N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv | c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M0_CERTIFICATE_DIGESTS_20261213.tsv | 4cc26e17f05e278cd84d3be5fb837e4b959b975bcdaad06d65dd8ec2a292c4c7
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_07_cert08.txt | b58b942ab939c00863fe01ed8567847cb572a543217124a7dfc11ac3c43c670e
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\cert08_m3\RUN_IDENTITY.json | 96877d12e9cf8ca5eae8a3af26bea7b6ced18740d8967c2637adaa1ad271716d
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_certificate__MERGE.json | 170b43c3675032d2d92eaa3d7d49867422ecb8391d10b2a3287299f4972a2e77
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C07 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C08 | sha | T5\cl1242_mtr_womd08_step1_binding\REPORT_CL1242_CL1239_NOTE_CL1240_HOLD_r2.md | ba55fd804612256664c37f420feed6a402dc86381ed3ac9d83c504c44a138f32
C09 | sha | T5\cl1243_mtr_womd_scoring_artifact_audit\REPORT_CL1243_MTR_WOMD_FITS_AND_W2.md | 57711d20c3ff74b8988b1f0e00f24d3459767b44e45cb903e2d11024e6f859fb
C10 | sha | T5\cl1244_mtr_womd_formal_single_compare\bind44.py | 1b11674c0ac22d4de1dcd777d0b3e278fbc395059c0255a9f2c454eeec33a51f
C11 | sha | T5\cl1244_mtr_womd_formal_single_compare\connect44.py | 6da76b8e02232fed71b27e5f4d2f72d4552a3626684751742948418c5959c5a6
C12 | sha | T5\cl1244_mtr_womd_formal_single_compare\site44.py | 736699fb2dbc8ebb1b583c7d2bab16f2bd6c533ae95352772602e64b03c78c43
C13 | sha | T5\cl1244_mtr_womd_formal_single_compare\site1_241.out | 2dd57ad5d1753c39662d2e8909824d637b38e641bf29aacbff8eaebfa5d53856
C14 | sha | T5\cl1244_mtr_womd_formal_single_compare\site1_139.out | be4909ab00108b95029802884ef42e786776b636642bc954a2e81b6ffed2ba63
C15 | sha | T5\cl1244_mtr_womd_formal_single_compare\deps1_241.out | 055d4356ebc0cc0fe09ef65c5102a66fe8144668c9a24ad219b0c9e18ca7d2a3
C16 | sha | T5\cl1244_mtr_womd_formal_single_compare\deps1_139.out | 2f2812053ee338aa7d05b12f4b721574af0aef4e57aba46d970510c18226de97
C17 | sha | T5\cl1244_mtr_womd_formal_single_compare\pair44.py | 01edd0b72001fb1c3e051dddc1bc67c09bf38e1b9645a93d388df69ec888e7a3
C18 | sha | T5\cl1244_mtr_womd_formal_single_compare\summary44.py | 02f4e2cb865b06ab957019072d0dd7b27ac917cd0ce525707039dbc49d9ee63e
C19 | sha | T5\cl1244_mtr_womd_formal_single_compare\run44.sh | aea9413943961e94fefdf58a8922de172e91652c320ebca408c40b897dbc40b5
C20 | sha | T5\cl1244_mtr_womd_formal_single_compare\build44.py | 6c2688c475ad276ba475fcde0b09116e1a19133723b95a2eeb20b5846d9fb4c7
C21 | sha | T5\cl1244_mtr_womd_formal_single_compare\roots06.json | 3d213705448a1abd7d9132504d3fe4953988b2f5b15a8bf7a6952296846ed983
C22 | sha | T5\cl1244_mtr_womd_formal_single_compare\roots07.json | da0775179b0d173ce31f1ae820de14fd31787cd120d9cfb681673d8ed583cda9
C23 | sha | T5\cl1244_mtr_womd_formal_single_compare\roots08.json | dd3b16885e0aa0f41f8dd531eca63ca33f4d8868189307f63236ba2a10b1c6dc
C24 | sha | T5\cl1244_mtr_womd_formal_single_compare\deployment_241.txt | 411e126c8e3dd4c56d574942b8978dae7e2ecdb20ddb639d6518aea98ce6afb2
C25 | sha | T5\cl1244_mtr_womd_formal_single_compare\deployment_139.txt | 45cb3872ac4931af2aca10009cbd4ad7ccdbbe8bc64041051813c26eb9aeda02
C26 | sha | T5\cl1244_mtr_womd_formal_single_compare\stage_241.sh | 75d74296f1a17fb49dec61fe9265794c9cf9b0495241263defbadb910e57a9cc
C27 | sha | T5\cl1244_mtr_womd_formal_single_compare\stage_139.sh | e701bfe62da4b65d94ea4de45496e395dc1be906ecc7173989d8106fd6180ebc
C28 | sha | T5\cl1244_mtr_womd_formal_single_compare\status_241.sh | 7caca922b8bc8c4be9d0a518ea26bef4764adcfac549141b22aa17075248ccb8
C29 | sha | T5\cl1244_mtr_womd_formal_single_compare\status_139.sh | 7caca922b8bc8c4be9d0a518ea26bef4764adcfac549141b22aa17075248ccb8
C30 | sha | T5\cl1244_mtr_womd_formal_single_compare\read_241.sh | 017f16ee240a5364c398ac8ed2ee9cfb34c9121842de81aa7ef16fad6655f6f3
C31 | sha | T5\cl1244_mtr_womd_formal_single_compare\read_139.sh | a44a1755796188bbc469b2cd431b832a2507a581ae275e5f4987de190e027f74
C32 | sha | T5\cl1244_mtr_womd_formal_single_compare\check_241.sh | d6ffcba153fdb6743c1c153e0a1d0e22f0f99f6090b80854eb6a10d99827e7ee
C33 | sha | T5\cl1244_mtr_womd_formal_single_compare\check_139.sh | d26b66842f4e65525e706af479af052817312d3a2a46801cc83eb09c59e62e05
C34 | sha | T5\cl1244_mtr_womd_formal_single_compare\site1_241.json | 6342ec03f712a9d542efaaf81b4bcb75ff9858257e65230265ec161120153526
C35 | sha | T5\cl1244_mtr_womd_formal_single_compare\site1_139.json | d8d3f93b191bb6baf70ad3275ce7f17285dd93c22967aabbd1e1a6f25071d406
C36 | sha | T5\cl1244_mtr_womd_formal_single_compare\deps1_241.json | 208e5b3263fe1013dd4aa652bb0951a2b1bdae6e9aaaead8ab6394451a4ead89
C37 | sha | T5\cl1244_mtr_womd_formal_single_compare\deps1_139.json | 2465e495a101c3f3365418ce63f9ab9e9dd1d51bfa6d8639a1f4ce111174beb6
C38 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C39 | sha | T5\cl1244_mtr_womd_formal_single_compare\PLAN_CL1244_EXISTING_PAIRS.md | 9ba15dd2463b666e7a1d4c0f866fd5e0027729661aa39372bf3666690755d2b0
C40 | sha | T5\cl1244_mtr_womd_formal_single_compare\CLAIMS_PLAN_CL1244_EXISTING_PAIRS.txt | 4f66fb0ee64a1611c9824748ebdb7045fd4557a5b218ee56f256940a912c24d6
C41 | sha | T5\cl1244_mtr_womd_formal_single_compare\start1_241.out | 4a2067da1d2d3763291908904ff2ba581eca929892dc71dc724e6b053e8e482c
C42 | sha | T5\cl1244_mtr_womd_formal_single_compare\start1_139.out | 2bf2c94433347edff0911599c55fcf860a8f7ec225c962d71bdc8971ecf6adaa
C43 | sha | T5\cl1244_mtr_womd_formal_single_compare\done1_241.json | cff607fe3db031019469ef526928c0be76daf96883134ac551d3a65ffb956db1
C44 | sha | T5\cl1244_mtr_womd_formal_single_compare\done1_139.json | 419d648a6b2b8ee41a74ff2a9dc7993b2cb06d203b97381745d3ee405b75c0f8
C45 | sha | T5\cl1244_mtr_womd_formal_single_compare\done1_241.out | 4fe09bc20f7f9fc48f9dc49133050cc4d32f82218b866b36b5c527ccd6ff228c
C46 | sha | T5\cl1244_mtr_womd_formal_single_compare\done1_139.out | 078951577ad59b1546c2cf0f1e18af60122000aea85bdb3c3d808da119c44c4f
C47 | sha | T5\cl1244_mtr_womd_formal_single_compare\collect44.py | a3a9e50a7f36d4f92efe90d3f6a5ccf6dd5bb7af6226bd80ac387fdf975f675c
C48 | sha | T5\cl1244_mtr_womd_formal_single_compare\RECEIPT_CL1244_241.txt | 32ed9bcbf3663a39bb575d72847d22af6c140b97bec4679e7c48cc773ca4c6b9
C49 | sha | T5\cl1244_mtr_womd_formal_single_compare\RECEIPT_CL1244_139.txt | 17af5ebb59613dda42ecd2698fe64ca2bfed08542b8b098fcbe71aecb4beb14f
C50 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_06.tsv | c5ef5d162a8201d4f3a29a213c1a5fe2829984c7f016c056cf03856f37628830
C51 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_07.tsv | 651dddea90278c63f44ce5f88281ed49dab40711ec4f219183627b9c0bd7a331
C52 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_08.tsv | fe025b7e61e97fc9ed776e6e00be0542c36e5108a837674f06c0075cd7f80d26
C53 | sha | T5\cl1244_mtr_womd_formal_single_compare\top44.py | 541898e008fcfea8a95db851ac8544e3601b99dae6eaceaa107cb73468c2ec93
C54 | sha | T5\cl1244_mtr_womd_formal_single_compare\PLAN_CL1244_TOP_BREAKDOWN_r2.md | 9ffafa940b888f151564aebb3f8fd576bbb3071e5c22f7f4b7d2628a1ba1b0ab
C55 | sha | T5\cl1244_mtr_womd_formal_single_compare\CLAIMS_PLAN_CL1244_TOP_BREAKDOWN_r2.txt | 3bec3183300d04e9e441fa4179ddf77ac70e92f2593d1dd1b3b443ac8d082d2e
C56 | sha | T5\cl1244_mtr_womd_formal_single_compare\topread_241.json | 4f3b3463e3e589658e5bb21745310255d9d5ae61e197dab6e2ddca5882866eb2
C57 | sha | T5\cl1244_mtr_womd_formal_single_compare\topread_139.json | 12ba53fb25ec0233b823d880fc055da56a618a24d8dc65921b0f44a59a727d89
C58 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_TOP_241.tsv | 684371ece67918feb5ad02a08914db541f5c2f6772107c2d27dd770138c94ab7
C59 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_TOP_139.tsv | 856818d2cc24f80c9d4639e2b94281e41c250ae68c17eb69af5f825ffcdedf1e
C60 | sha | T5\cl1244_mtr_womd_formal_single_compare\tables44.py | 6eef25a784423e2f790de7875ec59be0de06ced3c3c8ed4a0523be7dd8f2ed2f
C61 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_ALL.tsv | 9af205d74c308344a8eae805c8fdf3b068aaf63900176596ded6521e75c6da45
C62 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_TOP.tsv | d64d07fec3b5cc8237776bd39fa2af77695ecc598a29710f859f96b4eb9c27fe
C63 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C64 | sha | T5\cl1244_mtr_womd_formal_single_compare\CLAIMS_PLAN_CL1244_TOP_BREAKDOWN.txt | 80d5d241c5956459d98fcec0c4a3bdd5b4fa47866694bb1b70be1f0f765cf381
C65 | sha | T5\cl1244_mtr_womd_formal_single_compare\gate_REPORT_CL1244_MTR_WOMD_FORMAL_SINGLE.txt | 1601fb172c8ef942e1132b032a522d289e4a0c069358e93c2aa18ae48e341b5a
C66 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C67 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C68 | sha | T5\cl1239_mtr_position_length_241\REPORT_CL1239_POSITION_LENGTH.md | ac5db3ad6c49aa1c133460cfdd436bddd3334619f81651f893d9ec66ee103c7c
C69 | sha | T5\cl1242_mtr_womd08_step1_binding\REPORT_CL1242_CL1239_NOTE_CL1240_HOLD_r2.md | ba55fd804612256664c37f420feed6a402dc86381ed3ac9d83c504c44a138f32
C70 | sha | T5\cl1234_mtr08_r_diagnostics\REPORT_CL1234_MTR_R_r2.md | d3e43db96f736b009e79ad5e8bef508869e4515abcb96050930865f0a1c115b5
C71 | sha | T5\cl1238_mtr_womd_batch_provenance\REPORT_CL1238_MTR_S_N6_BATCH.md | 3ee2c1a60823cb168a03b349ae65ca6220f011de7727e182427301c3acc43071
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
