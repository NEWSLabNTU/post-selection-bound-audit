# 派发 CL965 第二阶段：11.21 四项绑定与受保护核对接上真实链路（dev 子集演练）、接标签后的分析代码与日级带调用层（合成数据端到端）、删除脚本回执绑定与运行时点

Tier 1 - 写代码，在 dev 子集的无标签链路和合成数据上演练，可重做；写错的代价是 7b 凭据第 9、10 项没有可用的实现，或者删除在读取方读完之前就运行。本件不放行 7b、任何真值读取、封存、真实拟合、留出集访问，也不在任何服务器上删除文件。[N01]
Action: run
写于 2026-12-05 23:00，会话「留出线7b」。收件方：交付了 `T5\cl965_heldout7b_apply_entry\exec\REPORT_CL965.md` 的执行会话 [C01]。第一阶段派发 [C02] 与把关记录 [C03] 照旧有效；本件是第一阶段派发里写明“另发派发”的第二阶段 [C04]，另加两件第一阶段之后才定下来的事。交付发给「留出线7b」。[N01]

## 0 为什么做

7b 凭据清单的第 9、10 项还缺 [C05][C06]：
- 第 9 项：11.21 要求绑定四项，即录制到锚点的枚举器、时间网格与场景配置、键序列化、独立覆盖比较器，各自要有版本与 SHA-256 [C07]。
- 第 10 项：4.2 的日级带薄调用层、分析代码的摘要、合成数据端到端测试的凭据 [C06]。
第一阶段的受保护构建只在替身上跑过，枚举器也只认合成时钟 [C03][C08]。机器、位置与环境已经定在第 9 项草稿第 3 版里 [C09]：场景在 243 转换，H5 在 241 写到 /home。那条链路已用 3 段 dev 录制、55 个锚点演练过，留下的产物可以直接用作本件的输入 [C10]。[N01]

## 1 A 部分：四项绑定与受保护核对，接上真实链路

1. A1 枚举器：从录制本身和冻结的时间网格、场景配置，独立导出期望键（录制、锚点时间戳、轨迹标识）[C07][C11]，不从 H5 或既有 ego 清单反推。[N02]
   - 先读清当初产出 dev 锚点清单的真实代码与配置，沿实际调用路径读，再写枚举器。11.21 引的定义处列在 [C07]。[N02]
   - 正对照：枚举器对 3 段 dev 录制导出的键，要与 dev 锚点清单 `dev2915.cbound.json` [C12] 里这 3 段录制的行逐个相同。期望值由脚本从该文件读出，不手抄。[N02]
   - 枚举器若读数据库文件，报出它在链路上的位置，以及每批数据库最后一个读取方结束的时点（第 3 节要用）。[N02]
2. A2 时间网格与场景配置、A3 键序列化：两侧（枚举器侧与 H5 侧）用同一个序列化函数。四项各记版本与 SHA-256。[N02]
3. A4 覆盖比较器：两侧分别查重，按两个方向核对遗漏与多余，在前向之前出具回执 [C07]。[N02]
4. A5 受保护核对：调用 `eligibility_v1_0_1.py` 的 `ego_evaluation_eligibility`（第 217 至 253 行，摘要 0de57301）[C13]，对每个键把 30 位评分掩码与 H5 的权威评分位逐位核对，并要求 30 帧全有效 [C13][C14]。SDC 移动距离豁免与非 ego 车辆的原生过滤照 11.21 原文 [C13]。[N02]
   - 输入：241 上补充 07、08 写出的 55 个锚点 H5（`/home/thsxw/cl968_h5rehearsal/h5/`）[C10]，以及 243 上补充 06 的场景 `out_h0_a/`。[N02]
   - 只送安全键与资格标志给决策进程。第一阶段 P1 的读集证明 [C03] 要在这条真实链路上再做一次。[N02]
5. 源文件位置：`eligibility_v1_0_1.py` 和 `cl78_window_counts_v2.py` 若不在本机任务目录内，第 1 步只读找出摘要与登记相符的那一份（CL82 报告第 65 行记有前者在本机的出处 [C15]），报出路径。找不到，或者在访问块之外，就停下问，不要扩大检索范围 [C03]。[N02]

## 2 B 部分：接标签之后的分析代码（第一阶段派发所说的第二阶段）

1. B1 十二项目录的日级带薄调用层，照 4.2 [C16]：
   - 每个有效车日恰一行，B≡1，D 为当日配对贡献；
   - 签名去重排序后，从本批新建的 PCG64(20261021) 按序生成索引束；
   - 调用前核对签名与束；
   - 完整性错误与统计上的不可用分开处理。
   θ1–θ4 照 4.2 所写的历史报告器调用方式 [C16]。冻结的 `stat_inference.py`（摘要 f102a34b）[C17] 与 `report.py` [C18] 的字节不改。[N02]
2. B2 双向聚类带照 4.3，含 12:54 的回退规则 [C19]：θ 的零宽回退与新增对比在最大值 ≤ 0 时不可用，两者分开实现。[N02]
3. B3 读法与表：照 4.4、4.5 的分支 [C20][C21]，写出点值、两条带、可用性、原因、固定表注与四种情形的判读。A-S 的精确等概率平均照 6.7 [C22]，从封存的门与菜单计算，接标签后才算。[N02]
4. B4 合成端到端：用合成的“标签前封存物”加合成标签走完 B1 至 B3。[N02]
   - 位移份额模块里的聚类带 `bands.py`（摘要 9d394c0e）[C23] 是另一份实现。在同一合成输入上，把它与 B2 的结果比一次 [C24]。[N02]
   - 不接开发集或留出集的任何标签。[N02]

## 3 C 部分：删除脚本与运行时点（统筹 22:49 的四条 [C25]）

1. 回执绑定：回执内必须含本批清单的 SHA-256，脚本核对一致才放行 [C25]。修改的是补充 08 交付的 `cl968_delete_extracted.py`（摘要 8ca5baa8）[C26]，另存新文件名，原件不动。改后在本机合成目录重跑原来的 15 个情形，再加一个必须失败的情形：用别的清单的回执 [C25][C33]。[N02]
2. 用法写进接口说明：ROOT 只给解开数据库的目录本身；地图目录参数传共用地图目录，不传运行目录下的副本；第一批真删前先用 `--check-only` 跑一遍，报回条数 [C25]。[N02]
3. 运行时点：按 A1 查出的读取方，写明删除排在哪一步之后。前提是“该批数据库的全部读取方都已完成” [C27]。回执由那一步写出，内含本批清单的摘要。[N02]
4. 压缩包不补备份；142、118 不追查 [C25]。[N02]

## 4 验收性质（写进验收计划，摘要在第一次运行前记下）

- P1 枚举器独立且正确：期望键不来自 H5 或 ego 清单；对 3 段 dev 录制与 `dev2915.cbound.json` 的对应行逐个相同。应失败的情形：从 H5 读键 [C28]。[N03]
- P2 比较器双向：遗漏、多余、重复各自计数。应失败的情形：只做一个方向 [C29]。[N03]
- P3 受保护核对只送安全输出：决策侧的实际读集不含 H5 目标字段、场景未来轨迹或评分；掩码核对只输出计数。应失败的情形：决策进程打开 H5 [C30]。[N03]
- P4 调用层的签名与束：同签名共用一束，束的城市、形状、种子与次数在调用前核对。应失败的情形：两个车日身份不同但每层日数相同的签名共用一束 [C31]。[N03]
- P5 完整性错误与不可用分开：重复车日行报完整性错误，缺期望层报不可用。应失败的情形：把重复车日行当作单带缺失 [C32]。[N03]
- P6 删除回执绑定本批：回执里的清单摘要不符，整批不删。应失败的情形：用别的清单的回执 [C33]。[N03]

## 5 约束

1. 不读真值：不构造真值读取对象。A5 的掩码核对属构建侧核对，只输出计数，不打印、不保存任何轨迹、误差或评分数值；不打开 241 /mnt/evo 上的 dev H5。[N04]
2. 不碰留出集：不打开、不列出留出集的清单、数据或结果；不打开切分清单；输出经录制名过滤。[N04]
3. 冻结的写入器、资格函数、`stat_inference.py`、`report.py`、v1.1 模块与 CL449 冻结包的字节不改。[N04]
4. 任何服务器上都不运行删除脚本，不删除文件。[N04]
5. SSH 经包装器 [C34]，只连 241 与 243，每次先执行 `nvidia-smi` 与 `free -g`；只用 CPU，`nice -n 19`。[N04]
6. 为了让某项性质通过去改判据、种子或冻结文件，不允许；看不懂或两处原文相抵，停下问。[N04]

交付放在 `T5\cl965_heldout7b_apply_entry\exec2\`：代码与摘要、接口说明、验收计划及其摘要、A 至 C 的记录、报告（中文，最前面写 A1 的正对照结论和删除时点）、前提清单。报告带声明块并过提交检查，交付后停下。工程问题在第 5 节约束内自行解决，记进报告。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同第一阶段派发
```access
READ   | pc  | T5\cl965_heldout7b_apply_entry\*
READ   | pc  | T5\cl968_heldout7b_cl965_supp01\*
READ   | pc  | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md
READ   | pc  | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md
READ   | pc  | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md
READ   | pc  | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md
READ   | pc  | T5\cl162_policy_pipeline_code\code\*
READ   | pc  | T5\cl949_heldout_v1_1_scripts\exec_r2\*
READ   | pc  | T5\cl133_dev_to_241_and_783\*
READ   | pc  | T5\cl82_dev_v1_evidence\*
READ   | pc  | T5\cl131_post_seed2_tools\tools\cl131\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl965_heldout7b_apply_entry\exec2\*
READ   | 241 | /home/thsxw
WRITE  | 241 | /home/thsxw/cl965_stage2
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl965_stage2
FORBID | 142 | *
FORBID | 118 | *
```
```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\exec\REPORT_CL965.md | 0ae03ab7c347f46c3ca5134c2f1c746328761d572b84ec3d14385f27bc00861f
C02 | sha | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.md | aec31af47f2812f91c8d6f2cfe824dcc905ebbd056a5b7e0a84b81af24c93257
C03 | line | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE1_DELIVERY.md | 1 | contains "把关记录 CL965 第一阶段交付"
C04 | line | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.md | 19 | contains "那是第二阶段，另发派发"
C05 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 296 | contains "11.21 的录制到锚点枚举器"
C06 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 297 | contains "4.2 日级带薄调用层"
C07 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "7b 前须绑定录制到锚点的枚举器"
C08 | line | T5\cl965_heldout7b_apply_entry\exec\protected_builder.py | 20 | contains "Derive expected keys from recording clocks and SDC identity"
C09 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | c3015cd09d3fe981f8b9fac7ac7e0892b8a68d93663bc888bac92edb886ee342
C10 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 165 | contains "BYTES 0.h5: SAME"
C11 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 343 | contains "由已绑定枚举器从获批录制及冻结时网、场景配置独立导出期望键"
C12 | sha | T5\cl133_dev_to_241_and_783\deploy\inputs\dev2915.cbound.json | 7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d
C13 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 341 | contains "0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945"
C14 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 97 | contains "checks its 30 scoring bits against H5 for each key"
C15 | line | T5\cl82_dev_v1_evidence\CL82_REPORT.md | 65 | contains "NL\task_A\code\eligibility_v1_0_1.py"
C16 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 101 | contains "4.2　带的范围与算法"
C17 | sha | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C18 | sha | T5\cl162_policy_pipeline_code\code\cl162\report.py | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa
C19 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 111 | contains "4.3　双向聚类计算"
C20 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 115 | contains "4.4　正文与摘要的四种措辞"
C21 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 117 | contains "4.5　带不可用"
C22 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 145 | contains "6.7　A-S 与取舍"
C23 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C24 | line | T5\cl962_keyan2_handoff_heldout_7b_line\HANDOFF_CL962_HELDOUT_7B_LINE.md | 102 | contains "聚类带是新写的实现"
C25 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2249.txt | 4 | contains "回执内须含本批清单的 SHA-256"
C26 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\cl968_delete_extracted.py | 8ca5baa83fa8dd485e5c556b2b733e793d9e5fe25fa16e087e32bac11940928f
C27 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 5 | contains "该批数据库的全部读取方都已完成"
C28 | plan | CL965S2.P1
C29 | plan | CL965S2.P2
C30 | plan | CL965S2.P3
C31 | plan | CL965S2.P4
C32 | plan | CL965S2.P5
C33 | plan | CL965S2.P6
C34 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 本会话的安排、理由与交付要求；不是对代码行为的断言
N02 | nocode | 要做的步骤与性质，由执行方读原文、写脚本
N03 | nocode | 验收性质，由执行方的验收计划落实
N04 | nocode | 约束
```
