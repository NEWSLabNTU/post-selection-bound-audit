# Wayformer WOMD 生产与读取对照（CL1027 甲、乙技术附表）

以下行号以 records/wf_sources_r2.txt 中各 PREMISE 的 T5 相对路径为准。P 为 cl992_wayformer_womd_training_package/s3_exec，G 为 P/p6_p7_cl1020/code/p7g，C 为 G/cl807_wayformer_noise_production/code，D 为 dev35/womdr。仅核 PC 保存的生产定义和既有缓存计数，实际生产版本与封存摘要仍待本线提供。[N01]

## 1 管辖及读法

cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md 第 1、14、165–169 行明示草稿待裁，SHA-256 4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e。三颗按 20261006、07、08 作演练映射，正式名单和预测归属待签。第 16–32、46–84、145 行沿用 #1–8、#11–15、W4=N6−C-eval、W2=S(F0)−N6、W1 与 W3，槽位改 31，替换矩阵、边界、抽样和顺序均按本模型；独立绑定该模型 F0、训练表及折。第 145 行区分全集原字节序与最终存活窗的存储索引序，不能把窗口哈希排序当作其中任何一种。[C01]

对照 D/seed_main.py:243–262、items18.py:75–89、joint_main.py:305–306、scoring.py:64–66，#6 的 O 输入是缺口。主读移出噪声 #9、#10 及相应文字，保留策略家族中同名的 N1/N2 修正臂。模块未直接承接 dev35 后增的投影—符号、五项 FDE 和 S(F0) 行号披露，须显式指定适用性。按两次裁定，建议核改模块 142–143、147 行的先后、全闸和单次访问措辞，41–45、79–86、167 行的噪声可用性、合并判定和封存范围；#12a 仍按 145 行用全集序号。每次独立登记，主读取不等正幅。[C01][C02][C03][N01]

## 2 主账本逐项对照

- G/action_ledger.py:101–116、151–168 写外围 HEADER（seed、model、windows、actions、actions_by_kind 及引用摘要）、SEAL；G/wfledger/ledger.py:28–69 的内 HEADER 为 cl787-ledger-v1，packing、batch_size、model、cache_sha256、code_sha256、K、slots、store=full。对应 D/inputs.py:71–113 的 seed、cache_index_sha256、store=xy30，必须跨两层头核身份。[C03]
- 内 INDEX.json 是 header_sha256 加 windows。每窗 window_id 为 canonical(key) 的 SHA-256，key 包含 recording_id、anchor_us、center_id；另有 vehicle_day、slot_ids、candidate_ids、actions、input_sha256、batches、shard_sha256。以 recording_id 接 scenario_id，核 anchor 和 SDC；用原窗表补 superset_index。按 window_id 拼 .npz 对应原 file，shard_sha256 对应 sha256，actions 列表长度对应普通行计数。动作身份嵌入列表，替代外置 ACTION_IDENTITIES.jsonl 的连接；不得把 vehicle_day 当作场景键。见 G/wfledger/history.py:10–38、55–84 与 P/p6_p7_cl1020/code/p5x/build_candidates_wf.py:105–123。[C03]
- G/wfledger/adapter.py:46–57、117–122 与 ledger.py:60–69 写 trajectory[A,6,60,5]、probability[A,6] 两个 float32 和 top1[A] int16。前 30 帧 xy 对应 traj，概率对应 probs，Top-1 按首个最高概率核，S0 全行对应 full_s0。原生中心系直接取值，G/ref_xy30.py:135,158,176；P/p5_phase_a_cl1014/scripts/p5code_r2/unitraj_copy/unitraj/datasets/base_dataset.py:584–599,688–699 的目标以中心平移并旋转负航向。正式配置仍须绑定同一坐标约定。[C03]
- 各动作 kind、slot、candidate 对应 a_type、o_slot、i_index，另有 object_id、candidate_id 物理键。S0 两下标均 −1，D 仅 slot 有值，R 由 1 至 31 的槽位外循环和从 0 开始的候选内循环产生。无对应 ID 时为 null。ego 在 0，空槽在末尾，候选按 UTF-8 排序，有候选必满槽。G/wfledger/history.py:55–84 所列三类未写 order_traj、order_probs、order_top1。请本线提供独立 O 生产入口及物理键回执，或在签前裁定 #6；不能补零。[C03][N01]
- P/p6_p7_cl1020/records/BUILD_P5X_console.txt:18 的实际缓存为 5858 窗、3247 窗有候选、96660 个候选。按上述生成式，3150786 行含 S0 5858、D 148468、R 2996460。该数来自 P5X，不能据此认定已有 P7 账本。生产回执生成处为 build_candidates_wf.py:192–213。[C03]

## 3 评估源

P/p5_phase_b_cl1014/code/plan_B.json:4–10、build_eval_wf_b.py:74–116、P5X 记录及 dev35 正式配置证实同一份 WINDOWS.jsonl 摘要 cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f。P5 使用 formal_v1/converted 下 20 个分片的 raw_identity 映射。D/provider.py:81–112、283–297 要求原生筛除前完整普查和源摘要，原报告终态 14–15 行核 5867 份；5858 份缓存无法单独证明该集合、转换字节和本模型原生排除。可复用定位与摘要核对方法，签发前需绑定普查、全映射、SDC、转换源和 Wayformer 原生处理记录。[C03]

## 4 正幅读取

G/noise_r30.py:1–9、noise_wf.py:69–76、178–196、229–265；C/cl807_artifacts.py:40–81、139–159、176–197；C/cl807_forward.py:95–113、122–142、171–194。每套 share/HEADER.json 绑定 cl807-noise-v1、seed、checkpoint、formal、cache、code、窗口集摘要、method、amplitude_index、amplitude_m、version R、scope、packing、batch_size、store。INDEX.json 含 identity、header_sha256、windows；每窗记录 window_id、version、header_sha256、file、bytes、sha256。配套同名 JSON 的 meta 有 window_id、keys、input_sha256、batches、occupancy、L、n_angles，NPZ 的 side_json 以 uint8 重载 identity 和 window，另三数组同主账本字段及精度。[C03]

N1/N1b 只存 xy30，keys 为 q，L=0 不出分片；N2 存全量和物理动作键，包含 S0。以主账本/缓存补物理窗口、原序号和候选，再依 C/cl807_frozen.py:38–44 所取 CL286 核还原 q。联合键足以对位，单份正幅索引缺明确 scenario_id 和全集序号。届时对正幅首颗做独立幅度、键和位移核验；构造与伪真值核对应使用同一噪声评分路径。现阶段仅查格式。[C03][N01]

提取初版误请求超出 218 行文件尾的范围，records/wf_sources.txt 保留首错，records/diagnosis.txt 的手工行数 217 由 r2 打印的 218 纠正。新脚本保留原范围并打印 EOF，差异在 records/extract.diff。工具命令范围在 records/tool_scope.txt。dispatch、纪律、research-core 为背景，extract_wf 两版为工具，原始摘录各 PREMISE 段为上述四节按路径引用的前提。未访问远端或真实数据。[N01]

```claims
C01 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e
C02 | line | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "噪声不拖主线读数"
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\records\wf_sources_r2.txt | c074d973f37ce2927494388f7ea1e31bd2e9e80f9069270f1f0b07f304854fb5
N01 | nocode | Scope, limitations and proposed order of integration
```
