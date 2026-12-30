# P12　29H 第一项本机源码定位计划 [C01][C02]

Tier 1 - 误把快算写成全程办理会误导接收方。只核原纸面依据和程序文本，不执行历史程序，不出运行令 [C01][C03][C05]。
Action: none

## 0　第零步 [C01][C02][C03]
派发与原交付各自相邻回执的末行和填后摘要已核。第 07 版 research-core 与 research-analysis 摘要随接单原输出按发布表逐项保存。原交付第二节、第三节与第一项理由相符。上游输入分块不属本岗，未复验，未见与本岗要求相矛盾的普通文证 [C01][C02][C03][C04][C05][C06][C07][C08][C09][C17]。

## 1　原文正例和仅改一字段的内存文本反例 [C01][C03][C19]
|范围|脚本和摘要|正例与依据|反例 [C03][C19]|
|---|---|---|---|
|四种生成与正式两种|同目录 source_h.py `e3f12acdcd975843aa19cb4bf3eb6ad09f33b6ef8f5af3706c75e630c327953b`|原交付四段配置前五项相同，角色依原门顺序为双、空、仅 A、仅 B，正式映射只有双和空。逐项核组装函数及同名限制 [C05][C10][C12][C13][C14][C15][C19]。|只将第三个角色改成双信号，应与原序不同 [C15][C19]。|
|锚、噪声、信号、池和舍入|同目录 source_h.py `e3f12acdcd975843aa19cb4bf3eb6ad09f33b6ef8f5af3706c75e630c327953b`|以原交付说明及所指源码为准核函数及参数所在行。提取器保留首选与第二类替换，类别为零号和二号 [C05][C13][C14][C16][C19]。|只把替换类改为一号，二元组应不匹配 [C16][C19]。|
|视图与适用范围|同目录 source_h.py `e3f12acdcd975843aa19cb4bf3eb6ad09f33b6ef8f5af3706c75e630c327953b`|快算从 F0 的 N6 和 S 两臂构造差值，与两份正式读回的引用对照。明列维度和跨格未证事项 [C04][C10][C11][C14][C19]。|只把 S 的视图改成 F1，两臂身份应不匹配 [C14][C19]。|

## 2　前提、版本和输出 [C03][C08][C19]
本计划 C13 只核原交付第二十行点名。该普通生成程序名含受保护字样，原门不直接核该文件。本岗脚本中编号 13 是原路径及当前摘要，照原名核全长与正文，随交班交原始输出，绝不把文证门写成已核该文件的历史版本。其余引用按原路径绑定。仅查原交付直接绑定范围，不跟读任何记录 [C01][C05][C08][C13][C19]。
首跑前固定本计划和相邻回执，核对只读文本，输出存 records/source_h.txt。旧验收不重做，不重放、不抽样、不接站。前提底单与本轮扫描随交班 [C01][C03][C09][C17][C18][C19]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 只核原第九十行造数出处 [C04]。
SUPERSEDED-OK DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md 仅用于历史入口与造数设计引文 [C05]。
SUPERSEDED-OK CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt 只核同版交付的原回执 [C06]。
SUPERSEDED-OK ACCEPTANCE_PLAN_PRE06_20261225_r2.md 只用当时的生成规则与快算限制 [C10]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_GENERATOR_SOURCE_29H.md | aa01db4d6d2b30ad134f7f5da09ed9e58d7aabbe4fbaa99990916d49015ae26a
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_GENERATOR_SOURCE_29H.txt | 73664eaa86843ceee484141092519816e45d6eddad6900af499024b1c5108024
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt | ae511986df02db2ac3dca0bcec888533ea15f03f14be0dfe6d50f867f18faab8
C07 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C08 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\intake_h.py | 66b6a3157ecdc92e3e4cbc95dce9d63612b54063b5b6a411c7020252fa41f885
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\ACCEPTANCE_PLAN_PRE06_20261225_r2.md | 26557dd4302e867a09a81175c7a36cdb563f3844d6b7f389b32b672332700c2d
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\read54.py | 7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\pre06_54.py | e6192f7d36ee5cea1c0d4cd8ade9304f5025a35f29f1ab103247a6cfffe5a363
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\try53.py | 881603808cdfaa912b755bd8712c93a2f72d39d2efc44408303618bcd58cd6d9
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\gate54.py | 79624d16dd36377794e303732588769fb1ec3b42679fbb9978d6607e6a0be7a7
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\cut53.py | ff231f7de04baeb04d8a6dc29c8746dbd3841cd2605ec911c85e6be0907a5248
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\records\intake_h.txt | d34340e4cce19093b046bad655b90b7f8150c3498533dfc5864bd34f7161199c
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\paper_h.py | e21602f61370cbbde8328dec457f0ba630974467bd6f25ffe82253b1ccdb0f9b
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\source_h.py | e3f12acdcd975843aa19cb4bf3eb6ad09f33b6ef8f5af3706c75e630c327953b
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 20 | contains "truths53.py"
```
