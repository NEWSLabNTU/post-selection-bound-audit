# P12 29H AutoBot 原域读入器本机接线

Tier 1 - 接有序原轴、原折、物理动作、米制首选轨迹与 F0。实物许可和实际身份仍由原岗按本次逐件核。
Action: none

## 可用接口与合成接通

`autobot_p12.py` 提供 `load_autobot(source, axis, cache_sha256, tools_sha256, feature_view=...)`。它返回仅含 `cell, axis, columns, seeds` 的共用对象。各颗为既定 06、07、08 顺序，行使用 `key, fold, slots, outside, actions, top_m, x`。可先单独调用 `load_prediction_rows`，之后用 `load_features` 接特征。原轴由独立无标签名单提供并与每颗 INDEX、身份行、原折和特征逐行核序。空替换窗仍保留。动作含 S0、删除与替换，零基位置沿完整原行序。米制 xy 由各行六模式的第一个最大概率选出，保留原本锚点航向坐标；减原生及乘千留给共用侧。[C01][C03][C05][C12][C16][C17]

`AdmittedBuffers` 在调用读能力前核本次逐件许可、整件无标签、生成者版本及与首次绑定的摘要相等；再从唯一 bytes 验实际摘要并解码。分片在 INDEX 与本次许可双匹配后读入。后续核 NPZ 闭合成员、有限值、整数动作轴、首峰、原生全长切片、顺序对照块及逐颗同一动作。该模块不打开路径，守护只收逐件委托的回调。外部保管岗仍须将回调锁定原域静态白名单并保留现场打开记录。[C03][C05][C06][C07][C12][C17]

首轮合成三颗两窗，三十四项符合分别预定的期望，退出码 0。保留非字典顺序、空替换窗、首次并列取首峰和全物理动作，独立消费检查只换算一次单位。校验合同、合成入口和读入器在首轮前固定，前后摘要一致。本轮合成正例选用 CL279 的二十列全窗视图，原上下文空值反例的拒绝原样保留。未用此例决定现场 F0 视图。[C03][C17][C18][C19][C20]

## 原生成关系及来源缺口

1. **分片和身份。** 原 06、07 对应 CL250 的 `forward_cl250_r3.py`，08 对应 `forward_cl250_s3.py`。两件代码实算与原阶段报告的绑定一致，输出构造来自 `cl131/ledger.py:77–106` 的模型预测、概率、首峰和类型／槽／候选下标，再加顺序对照预测与全长 S0。两版 forward 的 161–203 行限定身份整行依次包含窗键、原索引、槽列表、候选列表、数字动作三元组及顺序槽。索引包含对应窗键、原索引、分片名、摘要与行动计数。源码闭合列证明新写出的这些格式只有预测和身份。续跑分支可复用已有分片，故仍需凭原首读绑定及本次整件证明逐件许可，不能由当前读出了哪些键反推实际旧文件。两版的动作身份文件即使相同也逐颗独立准入。未复用旧例外。[C05][C06][C07][C08][C12][C17]
2. **原折及历史特征。** 原 CL279 `adapters.py:197–219,246–302` 以历史缓存的 superset 索引排序，按同序独立写原折、历史表和分颗 S0 表。原折文件关联原轴和索引，并按原折公式逐行核对。公式只校验原表，缺表便停。历史全列为场景键、ego 速度与路径、按百缩放的 N 和 L、v0、原 N 和 L，以及按原次序的十八个上下文字段。上下文上游是 CL162 历史有效帧及原生槽。S0 十五列来自 CL244，依次为六概率、概率差、原 S0 首选在三段末端的 xy 与末端坐标离散。CL279 写端版本与报告所列摘要相符，可证明这批历史、折及所列分颗 S0 的写出定义。原报告列了两颗 S0，第三颗另须原产物的正式冻结绑定和生成者证据。本轮未核任何实物。现有实现只接受已列版本的特征写端，若后来原证显示第三颗生成者不同，应先审该版本再扩充许可。[C09][C10][C11][C12][C13][C14][C15][C17]
3. **全宽 F0 的明确缺项。** CL279 all 原定义为二十列，适用于全窗。replacement 的三十六列只对可替换窗写上下文。原历史表在无替换窗保留场景却将上下文列留空。共用契约要求每窗一个有限同宽向量，故原表无法直接提供包含这些窗的三十六列对象。本机接口保留两个明确的视图选择，原三十六列缺项在合成反例中停下。本次未补零、未删窗、未重拟，也未选用不同特征口径代替现场判据。[C03][C09][C10][C11][C17][C20]

正式接续还缺原有序无标签名单、三颗首读绑定到本次逐件许可的链、实际历史表及原折的签名对应、第三颗 S0 原写出证据，以及共用侧对全窗 F0 表达的已定口径。没有这些无从填写实际来源字段。旧 canonical 的跨格私表入口、旧整程序及其评分返回值均已断开。未接站、未打开正式成员、未碰标签或日志，A19 停点沿用。[C01][C03][C17][C21]

## 第零步、前提及扫描

29H 首单及共用约定均与相邻回执的填后摘要匹配，末行为 `RESULT: PASS`。原第 07 版两技能与 v4 版本相符，派发理由与已核普通依据无矛盾。前提按正文各段引用。变更仅为本目录新增模块、合成核验、计划与记录，原件字节保留。合成首份输出和逐调用底单见 `records`，现场调用及 SSH 编号为空。[C01][C02][C03][C04][C19][C20][C21][C22][C23]

```claims
C01 | sha | cl_mainline_coord_resume_20261226/takeover/P12_FIRST_PAIR_29H.md | fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067
C02 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIRST_PAIR_29H.txt | 84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c
C03 | sha | cl1329_keyan11/primary_29a/p12_29h/CONTRACT_P12_29H.md | 9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c
C04 | sha | cl1329_keyan11/primary_29a/p12_29h/CLAIMS_CONTRACT_P12_29H.txt | 6929085c0b8be9b67e202e017fae20286e9d999643b2d3594ba8e19024bbc039
C05 | sha | cl1329_keyan11/deep_1225/deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C06 | sha | cl250_womd_eval_ledger_forward/forward_cl250_r3.py | c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21
C07 | sha | cl250_womd_eval_ledger_forward/forward_cl250_s3.py | 1ba435b13441ab0a93792f1731942d6863289211609dcecbd564e5f48dc53b07
C08 | sha | cl250_womd_eval_ledger_forward/REPORT_CL250_SEED3.md | b7226958c4ff6e08f40595b324c80a7ca354df6075c5206e5215149417a40ec8
C09 | sha | cl279_womd_analysis_port/port/adapters.py | 3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481
C10 | sha | cl279_womd_analysis_port/port/features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
C11 | sha | cl279_womd_analysis_port/SPEC_CL279_v1_1.md | cc7bb5639572b36140b1dd0602b940d95e26069f270a3d2dbe8988b9457556b7
C12 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C13 | sha | cl162_policy_pipeline_code/code/cl162/features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C14 | sha | cl253_swap_information_final_and_cg_f1/code/cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C15 | sha | cl279_womd_analysis_port/REPORT_CL279.md | a4f7502ac9e4169bd1f96a0159868a0c5bc46f88a1d639563f47c76ec93fc142
C16 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C17 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/autobot_p12.py | 491c2e24c3e9db752ea0a43b7bd7742f17b64ae05486bab8bc7c12d9f9d5d365
C18 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/check_autobot_p12.py | 3f5e0e6a047d78345762b58140f6de0f95f4f2cfaff3f18431a89897b665bcef
C19 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/PLAN_AB_P12_29H.md | 5ae8e42a9c1cd0a45b08bccd91cff4cd8bcb3d195a1b9863f889246718b7bde6
C20 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/records/synthetic_first.txt | 9ef863c2d48adef94cedc97793e45a0496985bdb8a0671592f4b274876d3a8ac
C21 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/records/command_scan_29h.txt | 3d0a3905967d13e268f5e2e6eafda0192ecc1099139168f9106b7cef79708c69
C22 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C23 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
