# AW　Wayformer WOMD 开发评测窗的 A04 历史接口

Tier 1 - 原评测窗、截断前对象和可换性混用会改变范围。只交本机定义和缺项，实取未发 [C1][C3][C5]。
Action: none

## 0　结论与适用范围 [C1][C2][C3][C4][C5]

按第 07 版两技能和纪律 v4 先核 28D 及相邻回执、历史便条与回执、本人新答。原便条第 19–20 行的范围以新答第 17 行和本单第 9–14 行为准。本岗只办 Wayformer WOMD 开发评测。前单 AW、AW2 各沿本人条款，未重办其他项目。未见与本单理由相抵触的原证 [C1][C2][C3][C4][C5][C6][C7][C8][C24][C25][C26][C27]。

**可接 P5X 已建历史缓存的定义。现有材料未证完整 A04 汇总，也未证本次实读条件。** 原 P5 工程回执只证固定槽。P5X 的旧演练已有改未来不变、身份对照和候选检查。构建回执函数第 200–211 行的池规模含自车，分位也不满足便条第 30–34 行。原技术对照第 17 行是缓存规模证据，不能代交全窗、可换窗、对象数交叉及动态分布。前单 W05 的虚构映射、行政身份和原尺子表、响应表都不能补齐这些量 [C1][C3][C8][C9][C18][C19][C20][C21]。

## 1　原域最短接点 [C9][C10][C13][C14][C17]

- 由原 241 Wayformer WOMD 岗在另行受理后核现成 P5X。C9 第 50–89、105–126、147–149、187–199 行给出来源和排序。C13 与 C14 字节相同。其第 203–259 行的 load_cache_index 和 load_window 是原核验接点。用已有独立索引摘要核历史版式、原窗表、P5、投影与源码绑定，按原序验分片与历史身份。原技术对照 C20 第 13–21 行区分全集与模型支持。若与其他模型合并，另须有相同顺序、支持和历史口径的证据 [C1][C9][C10][C13][C14][C20][C32]。
- C10 第 74–88 行核登记场景，C9 第 114–123、149 行及 C17 第 102–106 行按原 scenario_id 即 recording_id 的 UTF-8 字节序取窗。内部键为 recording_id、anchor_us 和 center_id，锚点时刻取第 20 帧秒数转微秒，中心须对应原 SDC。缓存 window_id 是该键的规范摘要，只用于验身，不按摘要重排。P1 的同名字段是场景标识。不能以相同窗数、车日或完整普查序号推断同序 [C9][C10][C13][C14][C16][C17][C20][C23]。
- 已存分片按 C13 第 217–226 行只写历史对象、候选及地图。原装入器见 C14 第 246–259、C16 第 75–82 行，会校验并解码整个分片，含地图。只把核准的历史列交共用计算。若原权限仅含对象列且不覆盖该装入方式，须先在原域取得已鉴真历史专用投影。勿运行 C9 的重建入口，其第 110–113 行先反序列化再清未来。禁由混存源切片补历史。P5 单独缺槽外对象，P7 预测内容也不需要 [C1][C3][C9][C13][C14][C16][C22]。

### 给共用程序的内存字段，零起算 [C9][C10][C11][C12][C13]

|字段|原约定及交接|
|---|---|
|时间与有效性|0 至 20 共 21 帧含锚点 20，名义 0.1 秒步长。obj_trajs[...,32] 是秒时间戳，源转 float32。按真实 obj_trajs_mask 取有效帧，零填帧不能作时间或观测，实际间隔及断帧须在原域核。C10 第 33、42–48、152–165 行绑定的 C11 和 C12 版本核符 [C9][C10][C11][C12][C13][C32]。|
|自车与运动|原 S0 第 0 槽，center_id 等于首槽，track_index_to_predict 为 0。obj_trajs 最后一维 39 列。33、34 为相对锚点航向的正弦、余弦，按 atan2(33 列,34 列) 还原弧度。35、36 为旋转后的速度分量，锚点模长单位 m/s。37、38 是固定坐标分量差分，首帧复制次帧，不直接充当沿自车方向的加减速。见 C11 第 350–365、422–439、542–582、652–670、692–706 行 [C10][C11][C13]。|
|距离|s0 和 candidates 两组均取 obj_trajs_pos[...,0:2] 或同源 obj_trajs 前两列。用同帧双方均有效的平面距离，单位米。末帧只在 20 取，历史最小遍历历史共同有效处。排除自车和补位，不能用最后有效位置顶替当帧或只看原 31 槽。无有效对按缺失。见 C11 第 601–632 行 [C1][C3][C9][C11][C13]。|

共用侧由科研（11）按第 18–22 行统一差分、环绕、缺帧、短历史和统计定义。保留 0.5 与 5 m/s 的原档，低于 0.05 m/s 另列。未知不补零。本岗不另定算法或重跑手例 [C1][C3][C5]。

## 2　截断前对象与实际可换性 [C1][C9][C13][C14][C15]

1. 原生池按 0–20 中至少一帧有效纳入，锚点无效的历史对象仍可能在池内。C9 第 63–88 行把原生排序延至全池并核身份，C11 第 601–624 行说明锚点无效排后。核原 32 槽与 P5 同源、占用连续、无重复、候选与占用无交集且为剩余对象的 UTF-8 原序。令 k 为非空槽数减 1，L 为槽外候选数。截断前不含自车的周边数为 k＋L，按不多于 14、15 至 31、大于 31 分组。不得仅数锚点有效对象 [C1][C9][C11][C13][C18]。
2. 用 C14 第 55–84、101–125、170–196 行的 validate_ids、actions_for、action_key 和 build_action 规则。R 须 k＝31、原槽在 1 至 31、候选在 0 至 L−1，含两端真实身份，删除该槽后压紧并在尾部换入。按原槽外循环、候选内循环。经原窗及物理候选核实，有合法 R 即可换，核完整且无 R 才不可换。缺证为未知，身份或顺序冲突停报。S0、D、噪声重复序号、增益和对象数分档都不作可换凭据 [C1][C8][C9][C14][C15]。
3. 优先用获准原域的真实 P5X 槽及候选身份和绑定过的正式动作规则。C15 第 63–69、85–104 行及 C17 第 151–153 行可作已批准的正式动作身份对照依据。若需独立确认实际动作与原评测支持，只要原岗对同源有序键、槽、候选及物理 R 列表的受托证明。无需调用预测读取函数。现有三颗行政关联不证明以上逐窗对应，也未证明可与另一模型共用一表 [C1][C9][C14][C15][C17][C20][C21]。

**待衔接。** 原岗需取得覆盖上述历史专用载入范围的既有许可和同批有序支持签收，核原评测窗与 P5X、实际合法候选及实际时间轴。统筹核科研（11）的共用口径、合成验收及本次手续后再安排。仅在原域传历史数组、有效位、非自车总数和三态资格，逐窗值和身份均不出域。旧保管、噪声及实读停点保留 [C1][C3][C5][C6][C7][C20][C21]。

## 3　前提与审计 [C27][C29][C30][C31][C32]

C29 来自本岗本次 Codex 会话的 16 条本机取文、名称定位及摘要命令。逐条列前提或背景及支撑节次，公共变量定义合并在首行。C22、C23 为原序和固定槽背景，C28 仅作原行政定位。C30 为行政工具，按 C31 在首次执行前定摘要。C32 实退 0，28 件逐项、5 对回执摘要和尾行、两项投影绑定及两份 history 同版均核符。新查源码摘要只定位本机版本。16 条命令均退 0，扫描及人工复核未见破坏性命令。未覆盖部分仅为底单、行政审计、交接写入及原交接工具。既有代码只读文字。未接站、未开研究件、结果、原日志或留出，未导入执行研究程序，未新造试验 [C1][C6][C7][C22][C23][C27][C28][C29][C30][C31][C32]。

核本机 P5B 代码目录时未见同位置的 Unitraj 副本文件。C29 第 9 条的路径检测及第 7–9 条工程名定位留存。所需源码从原 C20 指明的 P5A 普通副本取得，按 C10 的固定摘要核对，未推定现场路径或另读部署件。没有应到而未到的指定原件。实际权限、同序与现场身份仍未核 [C10][C11][C12][C20][C29][C32]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C3 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C4 | sha | T5\cl_mainline_range_table_20261224\CLAIMS_NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.txt | dc63a752b72a89f0ca8b952ba2ab0a2ce7d8ddd7f3c1b76fe5dc7c01720eef67
C5 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_A04_diagnostic_28d.json | d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d
C6 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md | 1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba
C7 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_ENGINEERING_WOMD_28A.md | c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4
C8 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\HANDOFF_AW2_W05_PC28.md | cc8b0fd6801ef6e1f660d9f2211bcd6b8c0ff067b0a24b532ebd2d8a25e1d02e
C9 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\build_candidates_wf.py | d97014797459471ad88ed13f330d043dfe0838f5b864cc14a2f42036cbde5bf0
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\code\build_eval_wf_b.py | 794f404bfda400530e23646a07c64dab2604d28b1f19a20272959e960de5b452
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\p5code_r2\unitraj_copy\unitraj\datasets\base_dataset.py | c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\p5code_r2\unitraj_copy\unitraj\datasets\wayformer_dataset.py | d2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490
C13 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C14 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\action_ledger.py | d46f53970b7158bdbadc3b3b8026f8ce6948fe63c1cd33aef6d10cf50905a001
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_30_BATCH2A_P5X_SEG2_20261212.md | 33029e5d71413d1b6af3274c19522f395180f5ca8838d77c8e580353e920e9be
C19 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\DELIVERY_P5B_CL1014_05_20261211.md | 23a506a711e277f40c8bb3cc6bbacd5cf9c260b85edfed36230d18896fcab9db
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988
C21 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\HANDOFF_WF241_IDENTITY_AM28_r2.md | c10d19e711a6991cc620424ad839c605bf6c5f36f2f4e8b26258a418286c19f8
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\ref_xy30.py | e5e30cf44a05cec987a11a800134f5578d23ff79d4e648e344c68ca64d3b7393
C23 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01
C24 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\CLAIMS_HANDOFF_AW2_W05_PC28.txt | 30d3cbfa4a78f32c6792ce6be1dfa39139e3f5c0e8780da3536f9ac3aa0c43e3
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_ENGINEERING_WOMD_28A.txt | 53e929b323500cb2eb1a9582db95bcf45ad298e3b788e2136b6c1caa579932ad
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_AUX_FOUR_PC_EVIDENCE_20261228.txt | 511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c
C27 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C28 | sha | T5\cl1304_keyan10_execution\wayformer\RECEIPT_WOMD_CL1304.md | 3e29ab2039fed9aacca9c1d9db233be1e13d66c6cb34d9f6d381852a3fe7ab2d
C29 | sha | T5\cl1328_wf_origin\range_a04_28d\records\actions28d.jsonl | 0f6e2abb78463be9076eb6428a5f221b7137ba84765311b1d021fdf3cc4c39fd
C30 | sha | T5\cl1328_wf_origin\range_a04_28d\administrative28d.py | f6450eb8bf44c630c37cb87a7c4630ec30c1a20d2d0fa9d148bf3ae0b8e34663
C31 | sha | T5\cl1328_wf_origin\range_a04_28d\PLAN_A04_PC28D.md | cf0ba97880113a3fba1b4db2f89ac98b89cdca7665e76da474ce6db3c80536d7
C32 | sha | T5\cl1328_wf_origin\range_a04_28d\records\administrative28d.txt | 86bbd09e8cd4262e3ced14194421441cd924ffc1dbef44b5a6249cafd337d397
```
