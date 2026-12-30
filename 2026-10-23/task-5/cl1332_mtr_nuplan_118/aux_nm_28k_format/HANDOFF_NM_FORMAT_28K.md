# 28K 续　MTR nuPlan 开发 N10 评分出口与跨颗输入 [C4000][C4020][C4022]

Tier 1 - 仅本机核普通源码。把源表摘要当作目标表凭据或自行规定舍入会改变身份和排序。保留第一段交付，停在未经绑定的转换之前 [C4000][C4021][C4003][C4024]。
Action: none
台北 2026-12-28 23:39。118 原岗交统筹。第一段原件与回执分别为 C4003、C4004，本文补充其第 27–29 行。无新增试验、科研读数、真实访问、外部费用或既有停点变更 [C4000][C4001][C4003][C4004][C4073][C4066]。

**第一缺件是 MTR 版目标程序及格式依据。** 请由原评分与描述程序出具方指认正式 actions 与 windows 的 CSV 生成器、CL152 生成及 CL168 包装和读取函数，给出版本、摘要、依赖和字段约定。此时只需普通代码或正式契约，不需要提供数据样例、实际表、票据或日志。先查既有转换，有则直接复用。独立的 T1_B1 和目标表预期摘要在正式接收时再核 [C4020][C4021][C4023][C4024][C4025]。

## 0　第零步 [C4000][C4001][C3770][C3771]

五份点名件按正文、两份相邻回执和本岗说明核符。回执均以 PASS 结束，填时摘要核符。第 07 版 research-core、research-analysis 与 v4 全文的绑定见 records/step0_format.txt 第 8–15 行。第 26–34 行给出范围及派发节选。所引原岗说明见 records/trace_format.txt 第 3 行。未见与派发理由冲突的原件 [C4010][C4011][C4067][C4002][C4071][C27][C1800]。

## 1　原程序与能够逐项确认的字段 [C4012][C4013][C4014][C4015]

- **查找范围。** 按件核 14 个文件的字节、函数定义、导入和格式标记。三个 CSV 命中是设备查询格式。另两个词面位置分别是启动文本的 export 与前段代码排除 CL152 的说明。在这组文件中未识别出供本计次使用的评分转表函数、CL152 生成器或 CL168 读表函数。此结论只限本单所列版本 [C3742][C3743][C3744][C3745][C3746][C3747][C3755][C3756][C3763][C3764][C3765][C3766][C3768][C3780][C4025][C4026][C4027][C4028][C4029][C4030]。
- **源出口。** 主评 scoring_entries.run 调 registered_scores.ScoreFiles，正式和证书各收各交。collect 按账原序写 canonical 行并追加换行，commit 在两个内存缓冲上各取摘要，绑定账本。wfledger.scoring.score_ledger 同样写两个 JSONL。半径程序对源动作流核窗口、完整动作和输入摘要及条数，使用的是原 JSONL。没有依据把半径读回当作跨颗读表 [C4031][C4032][C4033][C4034][C4035][C4036][C4037][C4038][C4039][C4061][C4062]。
- **窗和动作键。** 窗按 index 的 windows 原序，window_id 对应规范键摘要且不得重复。每窗按 S0、逐槽 D、按槽再候选的 R 排列。槽位紧排，候选按 UTF-8 字节序。动作含 kind、slot、candidate、object_id 和 candidate_id。原生的槽号和候选号、删除的候选号用负一，缺位身份用空值，不把它们合并为空串。每行动作另有本侧 input_sha256。它验证本侧输入，扰动前后不可用两侧输入摘要相等代替同窗同动作 [C4040][C4041][C4042][C4043][C4044][C4045][C4046][C4047][C4048][C4072][C4063][C4075]。
- **数值。** 损失以 30 帧、双精度运算、毫米为单位。动作的 losses 与 gains 各带首选、保留六路最小、全 64 路不再归一的加权 ADE，收益按本侧原生减本行动作。保留首选编号、描述性末帧误差、替换的删除与填充拆分及残差。原赢家误差和残差标志有触发条件，缺字段不可补零。窗口 best 只由严格更大的正向替换更新，并列保留原序最早者。源程序不证明目标 CSV 的小数位、舍入、空值编码或是否允许列裁剪 [C3744][C3747][C4049][C4050][C4051][C4052][C4053][C4054][C4055][C4056][C4068][C4069][C4076]。
- **支持差别。** 可评分窗写 best、vehicle_day 和 recording_id。掩码不足的窗保留不可评分原因且没有动作行。投影异常进入单独的异常清单并要求负责人处置，主窗口流跳过该行。两者不得相互替换。第一段的 standard_n2 只交单窗 rows 和 best，所接 meta 只含窗口、动作与输入摘要，不能由它补写真实录制、车日、资格和支持 [C4057][C4058][C4059][C4060][C4070][C4063][C4064][C4015]。

## 2　复用、独立项及验收边界 [C4020][C4021][C4023][C4024]

1. **可复用。** 按源码，第一段调用的逐窗函数和 ScoreFiles.collect 使用同一 score_window。窗口、完整动作、输入摘要、三类误差与收益以及 best 在这一层可直接沿用其返回值。分组、掩码处置及完备性仍需调用方从独立来源给出。原字段和顺序须保留。尚不能指认哪一项是目标 CSV 的同名或同义列 [C3744][C3747][C3765][C3780][C4048][C4057][C4058][C4063][C4064][C4069]。
2. **目标契约。** 需原出具方明确两表的精确表头、类型、键序、单位、有效位与舍入、缺省和不可评分窗表示、文本编码和换行。到件后先对同版已有适配。只有缺适配且能无损时才接原消费者，用其原规则测手造行，禁止把其他模型的列、位数或判据搬来。现没有目标纯函数供该单测，未新增自定义 CSV 或猜测转换，五项原例未重跑 [C4000][C4020][C4021][C4023][C4025][C4073]。
3. **独立依据。** 对每个本颗重测方向，原表与本幅扰动表各需动作和窗口 CSV，四个预期摘要由相应已核出具端给。JSONL 摘要只证明该侧 JSONL 字节。两份 T1_B1 分别来自各侧正式描述程序，含登记要求的平均空间及合规删除空间。不能由一行 best、三项 ADE 或改名的 JSONL 自证。统计程序、城市表、评分位置及 m_mm 继续按原绑定。标准、描述分别按登记办理，实物、余次、原执行权均未查 [C4022][C4023][C4024][C4074][C4035][C4036][C4003][C4004]。

**验收计划与执行。** 本段只作静态来源核对，本岗无从核对目标格式，未编造接口。trace_format.py 对每个点名源先核原摘要，再记录定义、导入与格式位置；keys_format.py 仅补上过滤行的词类和既定键序及视图边界。脚本首次执行前已取摘要，输出第 1 行及结束行复核。未输送任一行动作、窗口或预测。今后如获原读表函数，正例须以其原定义无损传递，单改一个键、丢行或数值不可逆均不得声称接通。此处只列未来边界，未执行这些例 [C4012][C4013][C4014][C4015][C4020][C4021][C4073]。

## 前提文件与本会话扫描 [C4016][C4017][C1800]

原样附 records/scan_f.txt，摘要 6270f4c3b959a807689755c5a324ff7868b53cbba5fc12e436303bab0b50551d。第 2–18 行从收到本单到交付前快照，只扫本会话调用输入共 14 项，破坏性词面命中为空。第 20–59 行列前提、背景及工具，含前段收尾与后续交付人工补项。未展开工具内部和动态变量，快照后只编写交件及核文证和摘要。没有远端操作或服务器读数。未将未获指认的程序当作文件缺失，不另列目录核不存在 [C4065][C4066][C4077][C4017]。

SUPERSEDED-OK access_io.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3742]。
SUPERSEDED-OK scoring_entries.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3743]。
SUPERSEDED-OK registered_scores.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3744]。
SUPERSEDED-OK preconditions.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3745]。
SUPERSEDED-OK mtr_binding.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3746]。
SUPERSEDED-OK scoring.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3747]。
SUPERSEDED-OK nm10_i.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3755]。
SUPERSEDED-OK nm10_parent.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3756]。
SUPERSEDED-OK noise_rows.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3763]。
SUPERSEDED-OK ledger_4090_r3.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3764]。
SUPERSEDED-OK ledger.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3765]。
SUPERSEDED-OK prepare.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3766]。
SUPERSEDED-OK history.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3768]。
SUPERSEDED-OK noise06_window.py 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3780]。
SUPERSEDED-OK HANDOFF_NM_28K.md 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C4003]。
SUPERSEDED-OK CLAIMS_HANDOFF_NM_28K.txt 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C4004]。
SUPERSEDED-OK DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3770]。
SUPERSEDED-OK CLAIMS_DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.txt 沿本单指定的已核版本作静态来源或前段依据，原件不动 [C3771]。

```claims
C4000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_N10_FORMAT_28K.md | 7cce5281aaa1987a0c3166c20433dd3794f1444181fdfd0ad159177e9dbcf84c
C4001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_N10_FORMAT_28K.txt | cd6414a4f1ee70b70b137a9492c8a7ade552ae4fb334ca6dec277bfc6dff1340
C3770 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md | 48bf9338a01895eaa76919d51a688041c62e47113d912d174bc5ee71090e13ed
C3771 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.txt | ea3e3c3fe5ab5655b29f939c20b1d88bd60d96900e46bd08a0167f55235f800c
C4002 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nmk_interface_28k.json | c1c007a4144f15a0fec8fbe81904771d50f9dc849eef66888dff07c75133a2ed
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3742 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C3743 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C3744 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9
C3745 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C3746 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\mtr_binding.py | e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde
C3747 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e
C3755 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9
C3756 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\nm10_parent.py | f0cf5bb84d96e3e8475d1a4e34a4698f8a0531b07d9f1ccc7348ee58673fcebb
C3763 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\noise_rows.py | 2c032be31edcaffa6e386410259c72f14bc9f76b9d5771ace5a989d0b3fa9475
C3764 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\ledger_4090_r3.py | b98bcae8e26bd6cac6a4e3076601a4f3018590922f564bde8ed3f058c2f87865
C3765 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C3766 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C3768 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C3780 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | d73c14a97dcb6d73dce1fd23f0e7c9c0ba7ad24ee699a9d296d658d637094495
C4010 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step0_format.py | f3a1b6e203dbb81c52aa80fba3c97f788bc9c7c2b2e9d5cddeed5ee9ea50ed6b
C4011 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\step0_format.txt | 6b8a6ad21ebfab8e4ba4d77550abae148f5cb53426bdc048463d9b12ab59051f
C4012 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\trace_format.py | b6ec77e75c4bff503db24b93935c160f6a6052bee30f4f0a8d6abf38598b501a
C4013 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\trace_format.txt | 1917a9a7b1982efe4e1f410b9bd9cc54f60b80e243ef3fb28db9f92f66a5a080
C4014 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\keys_format.py | a350124b3609e5140db7843e4c2553f5aff9235c29d29108e361bd542d14bf7f
C4015 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\keys_format.txt | 981c14cb85ec85ca25541a142217889f18bfcb00e1af4c6e381fb877858748b1
C4003 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\HANDOFF_NM_28K.md | 8bddfe798c20333f9ac717a60a57c3254d606160f6a1df9691be776740706db0
C4004 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\CLAIMS_HANDOFF_NM_28K.txt | 2a033f03a6de0938c30962df0c52ad7eedca7408c1c157efaa397a4d8d428a1b
C4016 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\scan_f.py | ff91d352d358479ed03e308c57d379620a9257ba59a9d7aa85eae0b870676f02
C4017 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\scan_f.txt | 6270f4c3b959a807689755c5a324ff7868b53cbba5fc12e436303bab0b50551d
C4020 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_N10_FORMAT_28K.md | 4 | contains "先核实际字段、单位、精度、行顺序和键约束"
C4021 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_N10_FORMAT_28K.md | 6 | contains "给出最早准确缺项，不为凑验收而做包装"
C4022 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md | 7 | contains "N2 两档标准评分与后续描述"
C4023 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\HANDOFF_NM_28K.md | 28 | contains "另需 MTR 的 CL152 版本、参数、依赖和该档描述用途的独立受托令"
C4024 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\HANDOFF_NM_28K.md | 29 | contains "两边各 actions、windows、T1_B1，前两类共四份预期摘要"
C4025 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\trace_format.txt | 251 | contains "Source count 14 direct ordinary PC files."
C4026 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\trace_format.txt | 197 | contains "--format=csv,noheader"
C4027 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\trace_format.txt | 198 | contains "--query-gpu=memory.used"
C4028 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\trace_format.txt | 215 | contains "--query-gpu=index,memory.used"
C4029 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\keys_format.txt | 3 | contains "only matched keywords observed ['export']"
C4030 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | 123 | contains "No CL152 computation, persistence, transfer or access is performed."
C4031 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 13 | contains "from registered_scores import Labels, ScoreFiles"
C4032 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 112 | contains "formal_files.collect(formal, labels, first=True"
C4033 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 127 | contains "cert_files.collect(cert, labels, first=False)"
C4034 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 115 | contains "'ACTIONS.jsonl': self.actions.getbuffer(), 'WINDOWS.jsonl'"
C4035 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 117 | contains "actions_sha256=hashlib.sha256(files['ACTIONS.jsonl']).hexdigest()"
C4036 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 118 | contains "windows_sha256=hashlib.sha256(files['WINDOWS.jsonl']).hexdigest()"
C4037 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 109 | contains "self.actions.write(canonical(row)"
C4038 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 112 | contains "self.windows.write(canonical(window)"
C4039 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 113 | contains "'ACTIONS.jsonl', directory / 'WINDOWS.jsonl'"
C4040 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\ledger.py | 75 | contains "self.windows = self.index['windows']"
C4041 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\ledger.py | 79 | contains "wid != digest(canonical(row['key'])) or wid in seen"
C4042 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\ledger.py | 85 | contains "ledger action identities, count, order, or input hashes differ"
C4043 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\ledger.py | 36 | contains "kind=a.kind, slot=a.slot, candidate=a.candidate"
C4044 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\history.py | 76 | contains "Action('R', o, i)"
C4045 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\history.py | 65 | contains "UTF-8 byte order"
C4046 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\history.py | 82 | contains "key['object_id']"
C4047 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\history.py | 83 | contains "key['candidate_id']"
C4048 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 25 | contains "row = dict(window_id=meta['window_id'], action=action, input_sha256=input_sha,"
C4049 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 36 | contains "G_del_mm=del_gain, G_fill_mm=fill_gain, T6_residual_mm=t6"
C4050 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 29 | contains "loss['native_winner_ade_mm'] = query[base_mode]"
C4051 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 42 | contains "window_residual_exceeded=True"
C4052 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 53 | contains "dtype=np.float64"
C4053 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 57 | contains "1000.0 * fsum(row) / FRAMES"
C4054 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 58 | contains "all 64 without renormalisation"
C4055 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 67 | contains "top1_endpoint_3s_mm=1000.0"
C4056 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 74 | contains "action['kind'] == 'R' and gain > value"
C4057 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 110 | contains "scorable=True, best=best, vehicle_day=meta['vehicle_day']"
C4058 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 111 | contains "recording_id=meta['key']['recording_id']"
C4059 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 105 | contains "scorable=False, reason='not all 30 scoring frames valid'"
C4060 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 121 | contains "status='owner_disposition_required'"
C4061 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 151 | contains "radius action identities disagree with the stored scores"
C4062 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 174 | contains "radius source has excess action rows"
C4063 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | 108 | contains "input_sha256=tuple(side['tensor_sha256'])"
C4064 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | 129 | contains "return rows,best"
C4065 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\scan_f.txt | 18 | contains "call count 14 lexical flags by byte offset []"
C4066 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\scan_f.txt | 60 | contains "No server or SSH action in this task."
C4067 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\step0_format.txt | 26 | contains "Five named files, release, v4 and skills."
C4068 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 21 | contains "base[metric] - loss[metric]"
C4069 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 16 | contains "'top1_ade_mm', 'minade_mm', 'weighted_ade_mm'"
C4070 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 102 | contains "self.invalid.append"
C4071 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\trace_format.txt | 3 | contains "另有一个实际接口缺口"
C4072 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\keys_format.txt | 27 | contains "candidate: int = -1"
C4073 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_N10_FORMAT_28K.md | 6 | contains "已完成的五项手例不重跑"
C4074 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\HANDOFF_NM_28K.md | 28 | contains "平均 H′ 和合规删除平均 Hdel′"
C4075 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\HANDOFF_NM_28K.md | 29 | contains "动作键缺失须停"
C4076 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 60 | contains "minade_mm=min(per_mode[int(m)] for m in kept)"
C4077 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\scan_f.txt | 64 | contains "No directory search or live observation."
```
