# CL1027 甲段附表 · NDPNet 与 DenseTNT

本表为摸查证据，随主报告提交。路径相对 T5。脚本 audit_nd.py 在 PC 只读取下列程序、条文和无标签身份表，records/ND.txt 含逐个来源的路径、摘要、原行及计数。依据范围按下文编号列出。

## 1 管辖与证据层级

- A = cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep，B = cl993_ndpnet_densetnt_seed08_ledger_criticalpath，P = A/post_checkpoint_executor/work，V = cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr。
- A/analysis_spec/REVIEWED_WOMD_ANALYSIS_SPEC_r2.md 第 1–6 行为协调审阅底本，59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10。两线依同一本，模型差别见 2、4。
- B/contract_r3/DRAFT_CONTRACT_R3_20261211.md 第 266–276 行为首稿读取器变更，08b8c54d4f7cbafdfc60c028f08b541d316c5f863f6506faf11dd9e6e78fc0f4。cl1026_contract_r3_review/REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md 第 16–19、35–79 行要求改七处再复审，d90c18844ef04a37afef9fb417e837d4dde754f5801aba77747499f9e543a618。
- B/contract_r3/DRAFT_CONTRACT_R3_20261212_r2.md 第 1–3 行明示未冻结，8e3153ca10a8223644bac9bc72652835ded006ae15e3e04f14d3d9fe4a5d8b7a。仅作变动线索。终审与负责人批准字节待统筹提供。第 200、227–229、293–299 行涉及两线各自三颗、独立主读与噪声访问、模型级门槛、S5/S6 和输出边界。第二稿存在这一事实无法判定是否已送达统筹。

## 2 逐字段对照与两条适配

共同写出处 P/predict_ledger_r4.py 第 38–40、53–63、78–87、95–109、122–124 行。另核 A/first_seed_ledger/prep133/predict_ledger_133.py、B/dense08_ledger/entry_s08/predict_ledger_133.py、A/first_seed_ledger/predict_ledger_243_ndpnet_next_progress_DRAFT.py 的建表、元数据、形状、转换与插入共八行逐份相同。最后一份只证明草案结构。各颗部署版本与最终库的身份由各自 receipt.json、启动回执及实际库摘要回答，本次未碰服务器。dev35 消费见 V/inputs.py 第 14、35–49、74–113 行，V/scoring.py 第 26–58、79–81 行。

| dev35 | 两线写出与移植 |
|---|---|
| HEADER.json 的 seed、store、cache_index_sha256 | predictions.sqlite 中 metadata(key,value JSON) 含 model、seed、checkpoint、checkpoint_sha256、rehearsal、frame、xy_dtype、xy_shape、scores_dtype、mode_order、comparison、action_table_sha256、adapter_sha256、action_code_sha256。另有 receipt.json 中 predictions、sqlite_bytes、prediction_sha256。按整库、动作表与代码摘要绑定。 |
| INDEX.json 按 scenario_id、superset_index，逐窗 file、sha256、actions | predictions 表以 (window_id,action) 为无 rowid 复合主键，逐动作重复 model、seed、checkpoint_sha256、window_id、sdc_id、anchor=20。全集序号由 cache 按 ID 联接，动作数从 windows.jsonl 核对，库内没有独立分片摘要。 |
| ACTION_IDENTITIES.jsonl，a_type、o_slot、i_index | P/shared_actions.py 第 1–12 行生成 S0、D:i、R:i:j、O:i。i 从 1 开始，j 从 0 开始。逐行 consumed_ids 为有序 JSON，outgoing、incoming 是物理 ID。S0 两者空，D 仅 outgoing，R 去 i 后将 outside[j] 追加，O 去 i 再追加原 i。按数值 i、j 和真实名单对齐，禁用 SQLite 字符串顺序。 |
| traj、full_s0 | 所有动作均写 xy60，世界坐标米，little-endian float64、6×60×2，评估取前 30 帧。NDPNet 将局部 xy 乘 raw20 朝向逆变换再平移，DenseTNT 直接取模型返回的第一项。S0 同表，未提供原五通道 full_s0。 |
| probs、top1 | scores 为六个原生分数，little-endian float64。top_index 是原始顺序首个最大值的零基下标。不得走原概率归一检查后冒充概率。 |
| order_traj、order_probs、order_top1 | O:i 行以相同 xy60、scores、top_index 三字段随库提供。主账本含 O，N2 的设计排除 O。 |

## 3 同一评估集合与不同源文件

P/build_native.py 16–19、38–61 以原始 stage0、cache 和排除表决定名单。从原生记录裁至历史、清除标注后保存 pb.gz。P/readback_118_r3.py 10–32 绑定三张名单。脚本本机重算 P/final_evidence_r4/native/windows.jsonl、P/indexes/stage0/windows.jsonl、P/indexes/cache/WINDOWS.jsonl。stage0 共 5867 个 ID，其摘要在 dev35 签发 CODE_MANIFEST.json 中。native 5858 个 ID 与 cache 逐位同序，cache 有 5858 个不同全集序号。两线须从 cache 补回该序号，名单行号不能替代。每窗 anchor、SDC、roster、outside、动作数均与 stage0 分割及计数式一致。

每模型每颗按名单有 5858 个 S0、148468 个 D、2996460 个 R、148468 个 O，共 3299254 个动作。3247 窗有候选且占用 31 槽，2611 窗无候选，至少 32 名候选的有 1121 窗。未据此断言哪颗已写齐或通过未来有效帧筛选。

历史 pb.gz 不能提供真值。V/provider.py 81–112、211–218、286–305 要求转换场景、场景与 SDC 对应、注释绑定、源摘要与有效帧。若同一组转换 pickle 及定位表获重新授权，可沿用按摘要核身的逻辑。实际转换副本与定位表是否相同，需正式源清单、逐文件身份复核及新放行件。当前名单核对只证明上游队列对应。

## 4 两线读法差异

- r2 第 22–28、34–46 行要求保留六个原生模式含重复，取 raw21–50 全有效窗，Top-1 在世界坐标算逐帧欧氏距离均值转 mm，整条轨迹取 minADE。特征按 raw20 前向 x、左向 y 变换。按 K31 重新取上下文、排名、slot/31 和动作面板。主 F0-29 去掉六权重及差距，敏感性 F0-36-weight6 在相同折和支持集另拟合 N6、S。NDPNet 用 sigmoid 分数除总和，DenseTNT 对 NMS 后六个 log 分数做 softmax。原 pwADE、概率 F1 和概率加权残差行不可用。
- 第 39–46、52–61、67–72 行保留校正、嵌套拟合、原输入第二轮、W4=N6−C-eval、W2=S−N6、W1、CV 闸、真实残差安慰剂与适用的残差分层。S 按数值槽位与候选序取第一个最大值，严格过阈才执行，弃权保留 C-eval。W3 依赖独立 C-train 表。A04 以外的 dev35 FDE 扩展及专用落盘键未在所列合同主行中获得移植依据，待明确。原 S1 与混在主读取中的噪声路径不移入两线主入口。
- 第二稿第 200、227–229、293–299 行拟用三颗 20261006、20261007、20261008，NDPNet 对应 S5、DenseTNT 对应 S6，均属扩展站。先核主账本全部回读，噪声封存先后据实披露，另读前核模型三颗闸与正幅清单。后备、站点句式与噪声实施继续等定稿。行差是对拟议范围的比较，未据此签发任何访问。

## 5 前提与工具

records/ND.txt 中 SOURCE 行列出全部前提及摘要。r2、r3、review、draft2 支撑 1、4，common、dense、dense08、ndp_draft、actions、inputs、scoring 支撑 2，build、identity、三份名单、manifest、counts、provider 支撑 3。工具 audit_nd.py 运行前后 SHA-256 均为 2a597c7e88dd06be4c597012ecf3c7c27ccf81a84895b6e4e698801318ffdeff，原始输出 8e0014a64482429e69e24d684a6deb5346d76c9df2631352ab99d6a1f8286913。运行前为本机 Python 3.9 去掉 zip(strict=True)，用显式三表数量断言替代，未改变核对范围。本组只做本机程序、文件名、合同与无标签身份表勘查，命令见 records/COMMANDS.txt。未读真值、封存件、访问日志或受禁目录，未运行生产程序，未连接服务器。
