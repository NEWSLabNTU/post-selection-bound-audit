# 28I 本机独立续验与复用修正 [C13][C3100][C3101]

Tier 1 - 保留首次结果，不改任何科学口径或原判 [C13][C1800][C3100]。
Action: none
台北 2026-12-28 22:22。两岗各只接本岗续件，独立进行。按第 07 版及纪律 v4 全文，先核本单、相邻回执和本岗原文。原验收程序、计划、手表、原输出、已交代码全部保留，不在原件上改后重跑。以下仅批准新的本机工程和独立预定的检验，均不用真实输入、标签、受限件或现场，不放行真实评分和读取 [C13][C27][C1800][C3100][C3101][C3102]。

## MTR WOMD 原岗 [C3140][C3141][C3142][C3143][C3144][C3145][C3146]

首次 I3 不符保留为失败。原分段定义中段为层号 3 至 6 含端点。按原假表输入，原点中段位置是 2、3、7、9，第二抽为 2、7、9，窗数分别四和三。高段原点与第二抽均为三。第九号位置是层号五，手表漏归中段。该条冲突可以独立由输入与原定义确定，不能据此给未完成的其他项判过 [C3140][C3141][C3142][C3144][C3146]。

批在本岗同级 aux_28i_recheck 做独立第二套验收。保留原分段、归约器原字节、原精确比较和全部八项性质、三种正例与十三反例的覆盖。旧手表保留作冲突出处，不修旧单，不用首跑观察数填写预期。另立未使用的虚构样本，与原例不同的窗序、层序及重复抽号，预先用独立标量法从定义生成可复算的手表，先单核手表各层位号、边界、分母、分项和闭合再锁定，再运行原归约器作对照。另以原输入静态核首次手表的全部差异，不把原错误归入通过。程序、手表、判据与计划先固定，原拒及新差异、输出、回执并交，其他已通过工作不重跑。若仍不符按纪律停报 [C3140][C3141][C3142][C3143][C3144][C3145][C3146][C1800]。

## 科研（11）原岗 [C3130][C3131][C3132][C3133]

原四支首跑依据保留。A25 的 _match_g 对标识调用数组相等，混合类型复合键在转换时可能被统一为字符串。例如同一个场景加整数一与该场景加文本一。该风险只指旧 G 复用，尚无真实数据错配证据。现有形状检查不足以证明逐字段同一。在独立修正前不可据这项返回复用 [C3130][C3133]。

批在本岗同级 aux_28i_key 仅修标识逐项比对。按原同键语义，保留复合键各字段类型、层次及原序，窗口、种子、抽号分别核，不让数组转换混同数字与文字。掩码、数值、签名、对照、分母和抽序原要求不减。新小例先定后跑，核同型复合键可配，单改窗口内类型、种子或抽号类型、顺序及原掩码分别拒。交独立可用版本、差异和前后依据。不可变更旧指标、代理范围或重新执行其他三支。不得查实际材料、开启保护件、拟合或施用。收到即办 [C3100][C3130][C3131][C3133][C3134][C3135][C1800]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_28i.json | 86636aace6cd0e95c5e64c4581c778e8724eac8490e4b810dfcf2b29fa299311
C3101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_28I.md | 545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7
C3102 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_28I.txt | 6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c
C3130 | sha | T5\cl1329_keyan11\aux_28i\HANDOFF_AUX_I.md | 5afef24b5a29abb6bb25f7730c3203d7fab1f8c1a0ac986c2a71339dc10a6479
C3131 | sha | T5\cl1329_keyan11\aux_28i\CLAIMS_HANDOFF_AUX_I.txt | 45efb737a9262cf8b95aeb7c77241ba0fc62a7b1f1ae9826bf675caeb00b1e0f
C3132 | sha | T5\cl1329_keyan11\aux_28i\records\verify_i.txt | 7f42468237739b2167180be50415fccf9a016e51933e0b6831b68a52fe49866b
C3133 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C3134 | sha | T5\cl1329_keyan11\aux_28i\PLAN_AUX_I.md | 2ac7051c5b03c18ff8d2dbee9ca5e351b430672c6dc1dfcda0faaf42eab965e9
C3135 | sha | T5\cl1329_keyan11\aux_28i\CLAIMS_PLAN_AUX_I.txt | e8af02573be5e384d12d5b272c1c0a0079bcc554a76f588974f55730a3f71c80
C3140 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\manual_i.py | 33293410c491963eb8755889d01d9061af1015bbdf3ed10c4bd46db304dae7fb
C3141 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\check_i.txt | 54ccc5cb551d3f983baca80b72b046592844fc8a3b168eba662020e81d3e6d89
C3142 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\PLAN_PAIRING_28I.md | 99f57056ae617d63c7140ec667ae7a6784a3d2fa4a44f65b39973bd8e7da76c6
C3143 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\CLAIMS_PLAN_PAIRING_28I.txt | f807f7c200acb3019d5f34fbd3c462a4603b6c1cbfc6ce69754779b2c950d751
C3144 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\paired_i.py | 573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4
C3145 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\check_i.py | e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa
C3146 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\segments.py | 2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09
```
