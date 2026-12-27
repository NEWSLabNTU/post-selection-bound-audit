# E-7｜DenseTNT 第一颗主读取输入清单
Tier 1 - 供统筹一次收件。本页记录既有证据和缺口，不证明远端文件今日在线，不授权移动或打开任何来源。[C01][C02][N01]
Action: none

建议在已获单独许可并持有转换源的机器上读。优先核实 241 的旧路径是否仍可用。若仍在，留真值原地，只传 133 的无标签抽取件。保留原库，先在源端将每颗整库与回执及签收绑定。[C01][C08][C09][N01]

**路径缩写。** P 为 PC 的 T5/cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work。A 为 133 的 /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203，B 为 133 的 /var/tmp/thsxw_dense08_root_20261211。V 为 241 旧配置 /mnt/evo/thsxw/womd_eval/formal_v1。F 为 PC 的 T5/cl436_womd_reader_implementation/s12/records/cl436_formal_presign。L 行中的库和回执分别为 predictions.sqlite 和 receipt.json。各行末 C 编号在文末指向原始依据。[C05][C07][C08][C09][C11][C12][C16]

|项|输入|生产者|位置及来源|绑定方式|现状与需补件|
|---|---|---|---|---|---|
| L06 | 20261006 主库、回执、读回签收|DenseTNT 正式前向|133 A/ledger_densetnt_20261006/，A/checkpoints/densetnt/20261006/last.pt|固定回执 SHA，核 prediction_sha256、sqlite_bytes、行数、checkpoint_sha256、动作与脚本摘要|主库齐的依据为 CL1084。S0 已核，整库摘要与接受读回证明待交。权重仅绑定身份，无需读权重 [C01][C05][C11][C16][C17][C21]|
| L07 | 20261007 同三件|同上|133 A/ledger_densetnt_20261007/，A/checkpoints/densetnt/20261007/last.pt|同 06，逐颗独立签收|需回执原件及整库读回签收。06、07 前向摘要 68cce20c… [C01][C11][C16][C17][C21]|
| L08 | 20261008 同三件|同上|133 B/ledger_densetnt_20261008/，B/checkpoints/densetnt/20261008/last.pt|同 06，前向 cbe4d07f… 单列|已有终态报告，首窗 962 行逐行，整库核计数。需原回执、摘要及签收，不能把首窗核对写成全表逐行验过 [C12][C16][C17][C21]|
| MENU | 顺序动作生成器、K31 名册、SDC、anchor、pose、历史索引|历史裁剪及 shared_actions.py|P/final_evidence_r4/native/windows.jsonl、P/shared_actions.py，133 A/native_v1/windows.jsonl 由入口引用|表 7ebad77d…、代码 36419fc0…，三颗元数据一致。完整值见 records/BASIS_RAW.txt|PC 已有。08 实际输入根待回执，不由检查点位置推断。用原序 D、R、O 还原 consumed_ids 和进出对象 [C05][C06][C11][C16][C18]|
| CACHE | 5867 初始名单、9 项排除、5858 缓存名单及全集序号|Stage 0 与 cache 生产方|P/indexes/stage0/windows.jsonl、P/indexes/cache/WINDOWS.jsonl，旧 V/cache。旧 census 在 241 /mnt/evo/thsxw/cl436_a_dev35_02/inputs/census|stage0 968ef870…、cache cde6c99c…，按 ID 恢复 superset_index，另算未筛 5858 的 UTF-8 序号，终窗再编紧凑序号|两索引已核。需实际排除表与原生前全集绑定，勿继承 cache 内 14 槽计数，勿假设旧 census 仍在 [C07][C10][C13][C16][C18][C20]|
| HIST | raw0–20 全历史、有效位、速度、物理排名、上下文 18 列和动作特征|历史构建方提供 payload，读取线重算|133 A/native_v1/ 加名册 payload 相对路径。V/cl279_port/FEATURES_WOMD_HISTORY.csv 仅作旧来源线索|逐窗解压内容核 payload_sha256，绑定生成器、描述符和特征表摘要。按 P3、P5、D3 重建 n＋L、L、v0、slot/31|历史包现存位置及 K31 特征表待交。不能照搬旧上下文。几何由本颗 S0 及 pose 派生 [C03][C07][C11][C13][C18]|
| FOLD | 场景折及最终有序名单|读取线，复核旧折表|旧 241 V/cl279_port/FOLDS_WOMD.csv，旧摘要 400fcf47…|逐 ID 以 D8 加盐 SHA 模 5 重算。最终名单、折、动作身份与矩阵逐颗比对|旧表可作候选，核实或按规则派生，不按行号取折。最终资格仅在获准 T1 内形成 [C03][C07][C19][C20]|
| SOURCE | 转换场景、SDC 定位表、注释和轨迹计数、原生解码环境|旧 CL436 来源绑定，专门授权的管理方核现场|历史 241。F/FORMAL_RELEASE_PRESIGN_BODY.json 所载逐 ID locators 为旧定位依据，旧部署 /home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json。旧注释路径见 C10 第 24 行|需新签发的对应表、场景摘要、注释摘要、proto、逐场景 Track.id 计数与 SDC 唯一性。沿用元数据核对逻辑，不沿用授权|已知 241 曾两次完成 S4。当前场景根和环境需保管方确认。未列、未开实际文件，历史 pb.gz 无未来 [C08][C09][C10][C13][C14]|
| GATE | S0、CV、有效掩码、成对场景、共用抽次|历史及读取线|L 行、HIST 与获准 T1 的 raw21–50|按历史最后两有效点及时间差外推，缺两点 CV 不可用。全 30 帧有效后算原生减 CV，场景等权共享前 2000 抽，95% 上端严格小于零|真实门值未产生。保留 n 和小格处置；门结果不能作为事前输入要求 [C03][C07][C15][N01]|
| TRAIN | 独立同模型同种训练 SDC 校正表和 12b 训练侧统计|训练侧提供|未获有效路径|逐颗核训练身份、生成代码、切点、10 层各至少 5 个有限样本、30×2 中位数与支持数；表和训练侧统计单独绑摘要|缺。W3 及依赖项 pending。不能用训练中心名单、零表或 C-eval 代替，不阻断 W4、W2、E9 [C03][C04]|
| AUX | 同输入复测、原输入第二轮、边界及顺序对照、item 12a 供体、投影|预测线和读取线|原库 O 与 S0/D/R、历史、T1 内存。独立复测与其他外部件的可用路径待交|核同输入与代码身份，第二轮只用原输入。供体同一抽，投影按 S6 另流。逐项列外部依赖及缺失处置|不能把 S0 抽取件当复测。须接齐适用非噪声条目，噪声及曲线不是 T1 前置 [C03][C04][C17]|
| BIND | 模型逻辑、软件环境、根、容量、放行与记录|读取线准备，统筹核，负责人签发|新根和部署位置待定；旧 F 仅供核身份方法|核依赖、适配、配置、主入口、控制器、回执、三颗签收、可用资源及 K6 证据。每颗单独绑定，按 E8 检查|缺正式冻结、正对照、访问排次及签发。旧 dev35 和旧放行均不覆盖本模型 [C01][C03][C04][C08][N01]|
| MOVE | 无标签传输件|建议预测线从 133 输出，读取线验收|源端 L06–08，目标待确认|先校验全 60 帧及身份，按绑定名册的确定次序写动作序号与数值块；原库摘要、回执、布局、各片范围、散列和接收后总散列齐备|未制作。须先确认所有消费者只需前 30 帧，并批准这种派生格式；否则传原库 [C01][C03][C05][C16][N01]|

**体积估算。** 每颗 3,299,254 行。六路前 30 帧双坐标 float64、六分数 float64、首选 uint8、动作序号 uint32 共 2933 字节／行，约 9.677 GB／颗，三颗 29.030 GB。名册和回执另计，不含压缩收益、目标临时文件和结果。序号须可通过名册与动作生成器唯一反解，源端先验证每个物理键。整库每颗约 28.96 GB。若需保留 60 帧，单是坐标和分数就约 19.16 GB／颗。接收端需独立验证派生布局，不能把它冒充 SQLite。仍需现场可用空间和有效带宽才可排期。[C05][C06][C12][C16][N01]

```claims
C01 | sha | T5\cl1084_dispatch_reader_stage_e_dense_real_inputs\DISPATCH_CL1084_READER_STAGE_E_DENSE_REAL_INPUTS.md | 56ab986a1227e624f52c5e782cad490e7a636d2a96b13bf16a1998c6913da30d
C02 | sha | T5\cl1087_supp_cl1084_s0_rows_source_correction\SUPP_CL1087_CL1084_S0_ROWS_SOURCE_CORRECTION.md | 73c53b9902aca8e20a361f31d10570d68d9e13e0762262b57e56ac0576d803cd
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C07 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C08 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_SOURCE_BOUND_SIGNING_PACKAGE_R2.md | f11b30338f75addd5bca707347d6bb276205c02d55120fcdd76b4edcd3ea3634
C09 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_FORMAL_TERMINAL_241.md | 7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a
C10 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_FORMAL_PRESIGN_R2.md | defd67ab72248f0ca5b346c1576dc76838889fb69eecdbbe0a07f217cee69aaf
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\adapt.sh | d5d95e0ebf586e75ff3c959a0bba7925ef50e04fab60eac1cde3174c08ff0705
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | d80531db763207715ff27e40c1e97b2226409d993a59cfb90064ffdd6fef1dac
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\nd\ND_APPENDIX.md | bb281fec895c0fdc84fdd0d858bc54ce867a820a058c98091509721e7a580ac4
C14 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc
C15 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl247_core.py | 4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\BASIS_RAW.txt | 85f2ce4b6506fb4ceb78855a5014801a86c49e2208c06b6519e45f30853387ac
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\S0_RAW.txt | 7c6b74b7b303d5808ea4307e55e2d1af965b7016421c0baac774b3fd0d058e58
C18 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\build_native.py | c3e5e31079d9ef1c46d962889b5d3035cfe1cdd609a97666986c01ea32670a6d
C19 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\common.py | 01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4
C20 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\census.py | aaa31d297b64d1b306852f1ee4e8e5d8da7f06b5f561acc4759e66ccf75384e7
C21 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\step0.txt | 6b752eb528f93ced46047df1a483bc6252d0617cdb40637f52ee520087d38f00
N01 | nocode | 本轮边界、处置建议与未执行事项
```
