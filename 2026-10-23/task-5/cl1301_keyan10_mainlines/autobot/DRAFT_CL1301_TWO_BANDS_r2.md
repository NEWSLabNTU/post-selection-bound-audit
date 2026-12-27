# CL1301 · AutoBot nuPlan 多对象 · 双带判读及披露裁定稿（未签） [C300]
Tier 3 - A mistaken interpretation could affect an irreversible read. Hold execution and preserve the evidence.
Action: none
Kind: ruling

科研（10） · 2026-12-15 21:23 台北 · 研究协调审查稿 · T5 / cl635_skills_release_active · v6 · research-core、research-analysis [C491][C492]

## 建议签署的文字

本稿限留出多对象的事前判读。设计页第 27–29、54–58 行保留，CL1225 原裁定第 6–9 行已确定扩模型依据，本次只请确认双带映射与展示范围。草稿不构成执行许可。[C141][C301][C300]

对三系统共同支持均值，逐个 k 取 2、3、5，主量为 S_k − N6。按窗计算对照损失减处理损失，录制内等窗、车日内等录制、车日等权，同一日先平均三系统，再按冻结规则分别出城市分层车日重抽带、车辆与日期双向聚类带。逐系统行并列，不能平均它们的端点。两种带都是名义带，不作跨 k 同时覆盖承诺。[C142][C143][C137][C144][C145][C103]

Δ 取 3.1852250056378315 mm，按未展示舍入的原值比较。[C142][C2001]参照值等于任一端点算在带内。[C142]

| 层次 | 拟定条件 | 报告 |
|---|---|---|
| 单带甲 | 点值、两端有限且带可用，下端严格大于 0，点值大于或等于 Δ | 点值等于 Δ 写“达到”，严格大于才写“超过”。下端等于 0 不判甲。[C146][C142] |
| 阳性 | 至少一个相同 k 的两条带都为甲 | 写该 k 的选择相对一次前向修正有正增量且点值达到 Δ。不得写两条带均高于 Δ，除非两个下端均严格高于 Δ。[C141][C300][C146][C142] |
| 阴性 | 三个 k 均有可用双带，六个上端逐一严格低于 Δ | 限本设计和 AutoBot 留出域。任一上端等于 Δ 就不满足。不能据此声称无收益或穷举组合无效。[C141][C300][C142] |
| 其余 | 各 k 按上述逻辑均未触发阳性且未满足全体阴性 | 未定，列点、两带及原因，不写方向句，不扩模型。[C141][C300] |

**冲突处理。** 日级支持甲而聚类不支持或反向，该 k 不触发阳性。不得跨 k 凑一对甲。两带对零的位置不同但两个上端均小于 Δ，仍可贡献阴性条件，因为该条件只判 Δ。某 k 双带均甲，别的 k 未定、相反或统计缺带，仍按存在一个完整阳性 k 的原逻辑报告，并列其余项。若同一份数据同时触发两个总条件，或带上下端倒置、来源或共同支持不符，隔离异常，先核原始回执，暂不作方向裁定。[C141][C142][C146][C300]

**缺项。** 点缺则该点及两带不可得。有限点缺一带，保留点及可用带，列缺失方法、原因和冻结 O15 的单带限定，不作该 k 的双带判读。两带均缺则只报有限点和两项原因。缺带不能判该 k 阳性，也不能代入六上端判阴。聚类非正先依第 113 行取最大分量回退，新增比较最大分量仍非正判不可用。仅聚类排除参照时并列实际两种标准误，不从带宽推断。统计退化与输入完整性失败分开，后者依原停线规则，不可降格成缺一带。既有两项对照的 24 项精确重现是前提。[C142][C143][C103][C137][C152]

**已定边界。** S_k − S 同样按 k 取同窗直接配对差及两条带，注明“看过 WOMD 与留出单对象结果后提出”。它只作描述，不触发也不否决扩模型。主量阳性仍依设计页第 57 行决定科学方向，后续模型的实验权限另办。主量为正可能全部来自单次替换已有收益，不能直接称为多换对象的额外收益。[C301][C141][C152][C436]

## 分组和用途（另选）

分组探索考察单次替换的 E＝损失 S 减损失 N6，方向与主表收益相反。固定 K 为 0–4、5–9、至少 10。无机会窗先核 E 精确为 0。严于下列条件的原规则继续适用，主表先固定。[C153][C115][C152]

| 选择 | 范围及损失 |
|---|---|
| A 优先 | 任一 K 档或任一非空机会子格少于 30 窗或 5 个车日，三档联动收起，仅报许可覆盖。L 或速度内部小格触发相应构成向量跨档联抑制。足量才保留允许的分档比较。[C153][C115][C300] |
| C 备用 | 事先选定只报许可覆盖和状态，放弃分档效应、机会率、条件均值、贡献、高低差和趋势。未经签署不得从 A 临时切换，完整性错误不靠切 C 继续。[C153][C100] |
| OFF | 不生成分组，不为此接入额外输入。主量、配对描述量和已签计次不变，放弃本次分组材料，不为补分组重开。须核定精简版用途及入口。[C100][C300][C152] |

若探索用途妨碍主表进度，建议先审 OFF。A、C、OFF 均不额外增加评估次数。新增 CPU 用时未测。B 不投入开发。[C100][C300]

## 裁定栏

- 科学映射（本稿第一节）　同意 □　修订 □　签名与日期 ______。[C300]
- 披露优先方案　A □　C □　OFF □　是否准许预定的 C 退路 ______。[C300]
- 目的范围　多对象主表和配对描述 ______　探索分组用途 ______。选择展示方案不自动增加用途。[C152][C300]
- 另件逐项办理　无标签配对、现场服务接入与演练、正式访问、目录创建、文件创建、每次再开。以上均不在本页授权。Q6 A 计次沿用，不再签一次。[C416][C154][C300]

## 原件定位

行号从 1 起。短码与文末 SHA-256 声明的对应关系如下，T5 为本机项目根。

Q00 [C300] · H91 [C491] · H92 [C492] · A41 [C141] · Q01 [C301] · A42 [C142] · A43 [C143] · A37 [C137] · A44 [C144] · A45 [C145] · A03 [C103] · A46 [C146] · A52 [C152] · H36 [C436] · A53 [C153] · A15 [C115] · A00 [C100] · H16 [C416] · A54 [C154]

```claims
C300 | sha | T5\cl1301_keyan10_mainlines\REQUEST_CL1301.txt | ddcee5e6fa31ce272cf1f11dbf7e664cf734bdef491db4987d5f93eaf6b1b840
C491 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C492 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C141 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C301 | sha | T5\cl1225_owner_q6_and_boundary\OWNER_CL1225_Q6_DESIGN.txt | b5c56d16be87a1c5fbfb9d507a7acf02615dbeead66c4c5cb5f0205c6bdb40e5
C142 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C143 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
C137 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_core.py | cb7279aa0fae83d1271e92048dd74911dfe4994f01df1cfb88d89e20268b5cb0
C144 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_glue_rehearsal\join_build\bound\postlabel_analysis.py | 37b506e8b0ab35cc05bc891c8ccc9e63c1c6c31acbfc84f9a22a64d3a830e28e
C145 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_glue_rehearsal\join_build\bound\day_bands.py | 6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4
C103 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\ho_label.py | e93511be76e366ec5eb2fa378c98dab4aee6dfeebe1380ee1e1327fa4066747c
C146 | sha | T5\cl1005_multi_object_autobot_dev\code\cl253_core.py | e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2
C152 | sha | T5\cl1225_owner_q6_and_boundary\DRAFT_CL1225_CL1208_Q6_AND_SCOPE.md | 9e342039cd208910345f6b08f4a67541b65c30adc82da0bace5ef6dab89c12c5
C436 | sha | T5\cl1220_multiobj_readiness_and_deployment\CL1183_LEDGER_READBACK.txt | 6982c85666e568f57c1c735a6bc13cfac8343da3ef6de68a5b99cf53ee567504
C153 | sha | T5\cl1232_heldout_small_cell_review\SIGN_CL1232_DISCLOSURE.md | 3e03ec9b2ae7444e056669ec4d1f6d8c00f07110bd08425ecc1b60caa5bf8b8c
C115 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\scene.py | 3495a47689bff88bd6cf1b39eac576aa1156d7cdb4ec39f0c376beb3db7ea38a
C100 | sha | T5\cl1294_autobot_service\REPORT_CL1294.md | 8601964c419258a8b4a3da8b204dd35ffe4f5df4f819e47e9bc15e226bb84f32
C416 | sha | T5\cl1235_q6_owner_record\OWNER_CL1235.txt | e54b331e8bd5579c1d7c632c65e3ea0a4a926deb00aa54cda355d00fb0d2cc98
C154 | sha | T5\cl1230_cl253_q6_interfaces\SIGN_CL1230_Q6_COUNTS_r4.md | 849c61725e61a191da18fd304ae5487341f9ad1376c011be3fce4e206b3037b1
C2001 | value | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 115 | Δ = ([0-9.]+) mm | 3.1852250056378315 | exact | single
```
