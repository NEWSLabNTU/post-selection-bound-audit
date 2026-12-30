# Wayformer WOMD　W05　原窗、槽位与物理动作的内存索引

Tier 1 - 若把压紧的行号当原窗号，会错配方向和对象。新增映射可按原手例复核，实物认证与分读仍待办 [C1][C5][C9][C20][C23]。
Action: none

## 0　范围与复用 [C1][C2][C3][C4][C5][C6][C7][C8]

按第 07 版和纪律 v4 先核派发、前单、AW2 交接及对应回执。三份回执末行 PASS，记录的摘要与所收版本一致。按文字核派发 18、前单 20、AW2 交接 25 项，不展开总表和其他岗的引文。本人项未见与派发理由相冲突的证据。只做 W05，本机不接站 [C1][C2][C3][C4][C5][C6][C7][C8][C19][C23]。

上次 AW2 对三组各十件核幅度、数量、顺序和缺键，paper_only 返回状态，未交出逐窗物理映射。本次复用 aw2_keys.py 的方法和纸样种子声明及第 55–67 行两个函数。上次四例按原证沿用，未调用旧造例和验收入口 [C5][C17][C18][C20][C21][C27]。

## 1　接口及单位 [C10][C11][C12][C13][C20]

window_index.py 第 49 行 paper_index(full, share, aw2) 只收内存纸样。full 按原 recording_id 的 UTF-8 顺序，每窗依次给记录名、窗名、32 槽原表和候选表。share 沿 AW2 的一个虚构种子、方法、方法内幅度序号、文字档位及同件有序行。aw2 为核过版本的旧辅助函数集。只收 paper- 字符身份，不接路径、预测或读取器。一次返回一件的 ShareIndex，不作跨件集合或读次裁定 [C1][C5][C10][C11][C15][C17][C20][C21]。

- windows 逐窗给出原号 ordinal、记录和窗名、k、L、该件行号 share_row、动作条目和 N2 方向表。按全序先编号。空候选窗在 N1、N1b 的行号为空、条目为空，保留全序位置。N2 保留 S0 和适用删除。Position 为窗内序号、批号、批内偏移，均从零开始 [C10][C11][C13][C14][C20]。
- N1、N1b 每条保留 q 和受扰槽、原对象、方向位置。只有 N1 另带槽内重复号。联合扰动的一条含全部占用槽。N2 核原动作五字段并单列窗内原生及候选方向表，区分动作所在位置与对象方向位置。原槽从 1 开始，候选从 0 开始，方向位置均为原窗内下标，没有生成方向向量 [C12][C13][C14][C15][C16][C17][C20]。

## 2　独立手例覆盖 [C20][C21][C22][C23]

先锁代码与计划，再于本机首次执行，脚本、索引和 AW2 源前后摘要不变。退出 0。三种方法各取一个纸样档位，共四个虚构窗。以下均为结构下标，不含实验结果 [C17][C20][C21][C22][C23][C24]。

1. 第 31–33 行。两处空候选后仍为原号 0、1、2、3，各件行号分别为空、0、空、1。将末窗号改为压紧行号可检出 [C11][C22][C23]。
2. 第 34–36 行。跨批后批内偏移回到 0，窗内位置和 q 继续为 128。只将窗内位置改成 0 可检出 [C13][C22][C23]。
3. 第 37–39 行。L 为 5 时 q 为 128 对应原槽 26，重复号 3。只把受扰对象改成候选 3 可检出 [C12][C14][C22][C23]。
4. 第 40–42 行。N1b 同一 q 保留 31 槽，上一抽末位 3967，本抽槽 1、26、31 的方向位置为 3968、3993、3998。只把槽 26 的方向位置改为 q 可检出 [C12][C14][C22][C23]。
5. 第 43–45 行。N2 核空候选窗、S0、删除及跨批替换。窗内位置 128 为原槽 20 与候选 1，两个方向位置为 19、32。只改输入候选身份，保留键数与顺序，适配器拒绝为 N2_PHYSICAL。前四项反例由手例比对识别输出错误，第五项由入口拒收错误输入 [C13][C14][C15][C21][C22][C23]。

## 3　实读前仍缺的依据 [C1][C5][C9][C10]

原岗尚须独立认证三颗每颗十件的同源覆盖，以及权重、正式来源、缓存、代码、完整窗序、原序号与窗键、槽表、候选表、批界、输入身份、零幅前置和逐窗有序键。单份正幅总索引不足以给出全部对应。正幅首颗的独立幅度、动作键及位移核验，构造与伪真值同路径核验，均未由本机纸样完成 [C5][C10][C11][C13][C15][C16][C23]。

SIGN_WF_TRAIN_CL1304_r2 第 29 行将后两次分组列为建议。仍需本模型条文写定读次分组、各段方法和可写结论、必要的最小跨次留存、每次所需前件与独立授权。不得由十件排列推出分组，也不借其他模型的支持或截取规则。原停点和既有作业均不变 [C1][C5][C7][C9]。

## 4　底单与异常 [C19][C24][C25][C26][C27]

C24 为本会话 x159–166 八条命令的原序记录，逐条列用途和对应节次。C21 文件表列出其核对的 19 件普通文证和源码，另核 C20。C25–C27 为扫描脚本、范围和原输出。八条退出均为 0。New-Item、CreateNew 为新建，Replace 仅处理换行。exec 仅加载锁定的两份纸样代码，旧造例中的 pop 未执行。随后仅留底单、审计、交接及文档核验。无应交未到的本机文件、意外拒绝、重试或服务器命令。没有打开研究实件或产生真实请求 [C1][C17][C19][C20][C21][C23][C24][C25][C26][C27]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_W05_W10_NEXT_PC_28.md | 2c52e9d9a30e89fe38466d992c237f5b2a5d2411876b7a057f3e11a709510a94
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_W05_W10_NEXT_PC_28.txt | d670527f4b529c6d3843638579bed73502bbbb9229974ed48ad6898ca3243595
C3 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C4 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_matrix28.json | 1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b
C5 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\HANDOFF_AW2_W05_PC28.md | cc8b0fd6801ef6e1f660d9f2211bcd6b8c0ff067b0a24b532ebd2d8a25e1d02e
C6 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\CLAIMS_HANDOFF_AW2_W05_PC28.txt | 30d3cbfa4a78f32c6792ce6be1dfa39139e3f5c0e8780da3536f9ac3aa0c43e3
C7 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_ENGINEERING_WOMD_28A.md | c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4
C8 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_ENGINEERING_WOMD_28A.txt | 53e929b323500cb2eb1a9582db95bcf45ad298e3b788e2136b6c1caa579932ad
C9 | sha | T5\cl1304_keyan10_execution\wayformer\SIGN_WF_TRAIN_CL1304_r2.md | 10d8ffe1548f24f7c3cbe124261565ce49fab0a919edf5bffcf1bb33f152fc32
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C13 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl807_wayformer_noise_production\code\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C14 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl807_wayformer_noise_production\code\cl807_reference.py | e3bc5b58c3c0bb99ce42671d7865f7152803dc81fcae709babc5d51a4e8d4368
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C17 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\aw2_keys.py | d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca
C18 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\records\cases.txt | 57ab1062d9af6e4444c896bc69b56e764e0e3a37e9d255ea03a426eaeded2465
C19 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C20 | sha | T5\cl1328_wf_origin\aux_w05_index28\window_index.py | e082079e714dc5f346e9460a1e7341c42a3a4ff4a84223e66fd9ec6dc9a55e9a
C21 | sha | T5\cl1328_wf_origin\aux_w05_index28\witnesses.py | a1312f025e86c0614073e60006bf57aef4b41f1776bfe5bb7af848a7cee1c1c1
C22 | sha | T5\cl1328_wf_origin\aux_w05_index28\plan.txt | 9d86e8e649372539e7f69597d5a8ff04c61673d3caaa68bb9fb726195829a8d2
C23 | sha | T5\cl1328_wf_origin\aux_w05_index28\records\witnesses.txt | c0fb4a4cc38c79bec226acea3850548bfc8a366b946eedd396c173c9c50b1c85
C24 | sha | T5\cl1328_wf_origin\aux_w05_index28\records\commands.tsv | 9e7ad27a3b52eb29e457c1def698efb5e0e3ab6b7e4e536db48a5e45e4d03f4a
C25 | sha | T5\cl1328_wf_origin\aux_w05_index28\scan.py | 863686b54331cc361e42275c0a5444571c288d9b4d00fe86c0b109a49737224f
C26 | sha | T5\cl1328_wf_origin\aux_w05_index28\scope.txt | d4d635b098f1438cebe940a6660e85a1ec0a2cd8f22be9ee653473a7f8a7c368
C27 | sha | T5\cl1328_wf_origin\aux_w05_index28\records\scan.txt | 731d7b3618f28b3db958eb51f1ebb3493e45e39bb65527ab84319ef7c46b3e55
```
