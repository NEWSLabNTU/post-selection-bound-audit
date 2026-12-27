# 把关 CL1042：CL1036 丁段（三次读取的准入骨架与四条性质，PC 合成验收）接受；停在丁段，下一段等合同装配稿与规格阅读

Tier 1 - 判错的代价：读取器带着准入次序或预检的缺口进到正式代码冻结那一关才被发现；恢复途径：本件只接受 PC 上的合成验收，不放行任何运行，缺口列在第 3 节带到下一段 [N01]。
Action: none

写于 2026-12-12 21:35，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\REPORT_CL1036_D.md` 的会话（「AutoBot WOMD读真值审查」及它的执行会话）[C01]。

- **本件不要求你现在做任何事。** 丁段到此为止，下一段由我另发派发 [N01]。
- **支撑的论文句：** 选择策略与定步长修正的登记读数（W4、W2）在五个模型上都有实现；本件是四个 31 槽模型在 WOMD 上读真值要用的程序 [N01]。
- **检查纪律 v4** 照旧 [C02]。

## 0 结论

- 报告摘要与来信一致，报告与验收计划的回执都是 PASS [C01][C03][C04]。
- 摘要清单 1905 行，我用脚本重算，全部相同 [C05][C06]。
- 验收计划的摘要记在首轮前记录的第 1 行，候选与检查器的摘要也在那份记录里 [C07][C08]。按文件时间，计划 21:25:34 写完，首轮前记录 21:25:52，首轮产物从 21:26:04 开始 [N01]。
- 首轮原始输出 150 行，末行是 PASS [C09]。
- **丁段接受。** 范围：候选在 PC 合成输入上满足 R-1 至 R-11；它不是任何一个模型的正式证据，报告自己也这样写 [C01][N01]。
- 准入次序与合同 r3 第三稿一致，见第 2 节 [N01]。

## 1 四条新性质，逐条审过

对每条我问的是：性质不成立时检查能不能判不过；成立时能不能过；它实际证明了什么 [N01]。

| 性质 | 候选里的实现 | 检查与结果 | 我的判断 |
|---|---|---|---|
| R-8 三用途隔离 | 记录按模型、用途分目录，按种子独占创建；噪声准入先读本颗主读取的完成记录，曲线准入先读本颗噪声的完成记录 [C10][C11] | 九份访问记录摘要各不相同 [C12]；提前曲线、重复准入、缺第三颗清单都被拒 [C13][C14][C15]；追加后主目录不变 [C16]；联合打开的九件都在主目录下 [C17] | 成立 [N01] |
| R-9 无标签预检 | 预检在占位之前，占位在第一次取真值之前 [C18][C19][C20] | 六种故障各自零文件、零回调 [C21][C22] | 成立，另见第 3 节第 1 条 [N01] |
| R-10 三颗预检 | 每颗启动时预检遍历三颗的输入 [C18] | 故障放在第三颗、启动的是第一颗：缺一窗预测时第一颗被拦住 [C22] | 成立 [N01] |
| R-11 视图区分 | 两个视图各自成矩阵后分别拟合 [C23] | 几何 W4 为 0，含权重 W4 为 500 mm，W3 都是 250 mm [C24]；对调矩阵与训练表置零都判了不过 [C25][C26] | 成立 [N01] |

- R-8 的对调与置零是在候选的接口处做的：检查器替换候选的 `view_matrices`，所以它测的是矩阵之后的接线 [C27]。两个视图的特征宽度不同（29 与 36），在候选里各自核形状 [C28]。
- R-1 至 R-7 在改后的候选上重跑了，结果在同一份原始输出里 [C09]。R-7 的带端点重算与丙段是同一种做法，丙段时我已接受 [N01]。
- 真值替身在每次取数前先读访问记录并核用途，所以“记录先于取数”是替身强制的 [C29]。

## 2 与合同 r3 第三稿的准入次序

| 合同第三稿 | 候选 | 一致吗 |
|---|---|---|
| 噪声读取在本颗主读取之后，独立放行、独立记访问 [C30] | 噪声准入要求本颗主读取完成，记录在噪声目录 [C10][C11] | 一致 [N01] |
| 曲线读取在本颗噪声读取之后 [C31] | 曲线准入要求本颗噪声完成，并核它接在本颗主读取之后 [C11] | 一致 [N01] |
| 每颗至多三次 [C32] | 用途只有三种，每种按种子独占创建 [C10] | 一致 [N01] |
| 噪声读取不等曲线 [C33] | 噪声准入不看曲线目录 [C11] | 一致 [N01] |

合同还要求噪声与曲线读取之前核整个模型的闸回执和封存摘要 [C31]。候选现在用三颗的替身清单占这个位置，真实的绑定等合同冻结后做，报告已写明 [C01][N01]。

## 3 带到下一段的三条（现在不做）

1. **拟合用的模块是在取真值之后才导入的。** 候选第 230 行起的导入在 `fit` 里，而 `fit` 在取完真值之后调用 [C34][C20]。导入失败会耗掉一次读取，这与 R-9 保护的是同一件事。下一段把这些导入挪到占位之前 [N01]。
2. **“主读取已占位但没完成”时的噪声准入没有单独的不过情形。** 现在测的是别的模型没有主读取 [C13]。两者走同一条路径，我接受现在的证据；下一段补一例 [N01]。
3. **有种子没过可用性门时，噪声与曲线准入怎么办，合同还没写定。** 我已把它列进合同终审的问题；候选现在不看主读取的门结果，先不改 [C35][N01]。

## 4 四项缺口的进展

- **MTR 的两问有了答复。** MTR WOMD 线经主聊天转述：MTR 复现登记和 WOMD 附录都还没有写，没有生效版本；`scientific_ledger=false` 是程序写死的值，不表示账本有问题。我没有见到文件，未核 [N01]。所以 MTR 继续不启用，候选里 MTR 没有视图的写法照旧 [C36]。登记由我来写，写好后给你路径 [N01]。
- **合同**：第三稿我核过，不要第四稿；起草方在装配 r3 全文，之后是跨族终审和负责人批准。冻结后我把确切字节的路径给你 [C35]。
- **Wayformer 的顺序对照**：还在等「Wayformer WOMD」会话的回件 [N01]。
- **读取器规格 v0.3 的正文**：我仍欠，12-13 18:00 前读完 [N01]。

## 5 我读了什么

- 全文读过：报告、验收计划、首轮前记录、首轮原始输出、候选 `reader.py`、检查器 `accept.py`、第 0 步记录 [C01][C04][C07][C09][C37][C38][C39]。
- 只看了一部分：夹具 `fixture.py` 里真值替身那一类；扫描输出的末 12 行；信号试验的联合产物 [C29][C40][C24]。
- 没读：兼容层 `legacy_pc_r2.py`（摘要与丙段时我读过的那份相同）；前提表；底单；records 下其余的合成输入与产物（摘要已核）；联合产物里四态标签的定义 [C41][C05]。

```access
READ  | pc | T5\cl1042_gate_cl1036_d_reader_admission
READ  | pc | T5\cl1036_gate_cl1027_k31_reader_pc
READ  | pc | T5\cl436_womd_reader_implementation
READ  | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ  | pc | T5\cl1041_gate_contract_r3_draft3
READ  | pc | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\REPORT_CL1036_D.md | cfde9557184d0c2d7a833e546e975a7aea6d4b208ec4f609ac9cf427fd8617e7
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\CLAIMS_REPORT_CL1036_D.txt | regex ^RESULT: PASS$ | exactly 1
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\ACCEPTANCE_CL1036.md | f079ad3d19a37cd74c17544f0d68ed4f6dc5ee53d39ea76d173c79b81f5d5dd0
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\PACKAGE_SHA256SUMS.txt | 6b152047fd26b25134942c7ffdcb2c4d90dae00a16aed66bf17811ba635d675e
C06 | output | T5\cl1042_gate_cl1036_d_reader_admission\CHECK_PACKAGE_01.txt | regex ^ROWS 1905 SAME 1905$ | exactly 1
C07 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\before_run1.txt | 1 | contains "f079ad3d19a37cd74c17544f0d68ed4f6dc5ee53d39ea76d173c79b81f5d5dd0  ACCEPTANCE_CL1036.md"
C08 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\before_run1.txt | 3 | contains "b9c10bb6ab9f589e8e1fef1ee29e253ec9e42b71eb30a14b5aab8685abea3efd  candidate/reader.py"
C09 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | regex ^RESULT: PASS$ | exactly 1
C10 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | 333 | contains "folder = base/name/purpose"
C11 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | 358 | contains "prev = main if purpose =="
C12 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | regex ^R8 separate receipts observed 9 expected 9$ | exactly 1
C13 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | regex ^R8 wrong model/no main observed FileNotFoundError expected FileNotFoundError$ | exactly 1
C14 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 93 | contains "R8 early curve observed FileNotFoundError expected FileNotFoundError"
C15 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | regex ^R8 missing third stub observed ValueError expected ValueError$ | exactly 1
C16 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | regex ^R8 main unchanged observed True expected True$ | exactly 1
C17 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 111 | contains "R8 joint input paths observed ['NDPNet/main/20261006.access'"
C18 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | 378 | contains "preflight(model_name, batch, seed)"
C19 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | 382 | contains "reserve(base, model_name, seed,"
C20 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | 386 | contains "source.read(seed, wid)"
C21 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 29 | contains "R9/R10 duplicate files/calls observed ({}, 0) expected ({}, 0)"
C22 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 31 | contains "R9/R10 missing files/calls observed ({}, 0) expected ({}, 0)"
C23 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | 404 | contains "result = fit(scenes, actions, targets, speeds, matrices[view], train)"
C24 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1\signal\NDPNet\main\joint.json | ed1c438878cbe041803b2ebbd2cc19de0fdd422e6ffd33d4d392aefc82d32dc1
C25 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | regex ^R11 swapped matrices observed AssertionError expected AssertionError$ | exactly 1
C26 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | regex ^R11 zero table observed AssertionError expected AssertionError$ | exactly 1
C27 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\accept.py | 305 | contains "with patch.object(r,"
C28 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | 183 | contains "(29 if v =="
C29 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\fixture.py | 59a51d360120bce2e1312a5ec17d979c355ac7d11e47424e0ad24b2a5c0ba430
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 227 | contains "The second read per seed is independently released and logged"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 228 | contains "noise read, with separate release and a separate access entry"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 228 | contains "At most three reads per seed"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 227 | contains "does not wait for curve production or sealing"
C34 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | 230 | contains "import adapters"
C35 | sha | T5\cl1041_gate_contract_r3_draft3\GATE_CL1041_CONTRACT_R3_DRAFT3_r2.md | dc35885aea096d2ae9815ac9563f16018b41c9e07faa67e95b8823b1b10684c7
C36 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | 36 | contains "Model(31, "
C37 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | b9c10bb6ab9f589e8e1fef1ee29e253ec9e42b71eb30a14b5aab8685abea3efd
C38 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\accept.py | 9f77c511ade38af8810dea84345e64381b6f60cc95ab0bdf04ae7f01da0bdef4
C39 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\step0.txt | 6d1589c71a33366d50c7c405c40ea40472d418dabc8ca59ddb7cd6a1d48ce321
C40 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\package_scan.txt | f8339fb95b9d21714727a38b9b7326061da8c0e9ff56c01ba578068b51fd6169
C41 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\legacy_pc_r2.py | 1c7b064298b811d1a8f5fcca4884fc262650950acf6097ffa7f86b72e42d490a
N01 | nocode | 统筹的把关结论、决定、要求、范围与阅读说明
```
