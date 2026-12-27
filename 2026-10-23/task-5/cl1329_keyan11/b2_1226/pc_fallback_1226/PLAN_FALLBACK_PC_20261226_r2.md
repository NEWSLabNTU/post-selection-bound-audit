# 科研（11）｜修正在先、换对象补位的本机验收计划

Tier 2 - 把零收益误判为未出手，或把同窗三颗当作独立样本，都可能颠倒事后解释。先锁合成例及输出边界 [C01][C23][N01]。
Action: none

## 第 0 步

核派发字节、相邻回执末行与填时后摘要，再核所列二十项、便条第二份回执、两份续单相关回执，见相邻 records 下 zero_fb、pins_fb 及 source_map 的原输出。转发与排期一致。没有发现本单与上述证据矛盾。甲部能取总量不保证能还原逐窗门，未确认缺位不准代理。四格实核及 MTR 合并均未授权给本轮本机程序 [C01][C02][C04][C05][C07][C09][C10][C11][C12][C13][C23][C24][C26][C27][C29][C30][C31][C32][C33][C34]。

## 先定后跑

以下均为新构造的毫米手例。脚本在本页同目录，完整路径与运行前 SHA 逐行按方括号查附表。每一拒例只改变一个字段。脚本与本页摘要先交本会话，原输出进 records，失败保留。实核时不改原判据 [C23][C35][C36][C37][C38][C39][C42][N01]。

合成窗 A、B、C、D 的校准增益依次为 10、3、−7、12。前三窗可换。前三臂次序为 CG、S、借菜单，末臂 N6。A 的 CG 逐颗为开零、关零、开负三，另三臂分别为 6、3、开零。B 的 CG 关，其余为 −3、−4、1。C 的 CG 为 3、S 为 −1、其余关。D 全关。用 AAAD、BBDD、ABCD 各两次。旧式 N6 存位对照与非零对照分别设锚，均不取真实数 [C01][C08][C23][C39][N01]。

| 性质 | 脚本及来源 | 必过及原预期 [C23][C39][N01] | 单改必拒 |
|---|---|---|---|
| 逐颗合成并核四式 | synthetic.py [C39] 调 [C35][C36]，依 [C01][C04][C08][C23] | A 的四差颗均依次为 2、1、2、−5。逐臂关时为零。含真开零和关零 [C39][N01] | 每次只改 A 一差一个单位。另改 B 已关的 CG。以代理顶替真开或缺位证据未确认各拒 [C39][N01] |
| 资格、支持及配对 | synthetic.py [C39] 调 [C35][C36]，依 [C04][C08][C23][C25] | 四差全窗点为 (−1,2,−2,−1)/4，自己可换除以 3。首差带全窗 [−1.5,1.5]、可换 [−3,2]。添 DDDD 后只缺可换带。逐颗全窗关闭 2、3、2，其中 S 开 1、2、1 [C39][N01] | 颗、窗序、折、可换位、已有总数或某折计数任一单错均拒 [C39][N01] |
| 原乙部核对 | synthetic.py [C39]、paper_g.py [C38]，依 [C06][C08][C22][C23][C28] | 替身真位为 −0.25 [−0.25,0]，非零位为 1.25 [0,4.5]。另从公开正文引用的底值核三处显示及原精度往返。逐窗真核未做 [C06][C38][C39][N01] | 只换列、翻一个零收益位、反点号、下端移动一浮点档、错上端或错显示各拒 [C39][N01] |
| 合并后接入 | synthetic.py [C39] 调 [C35]，依 [C14][C15][C16][C17][C18][C19][C20][C23] | 无通过颗空，单颗只列本颗，至少两颗才并。三颗手例首差 −0.25。原抽流仅用于四个虚构窗 [C39][N01] | 单换抽号或单换出手表顺序摘要均拒 [C39][N01] |
| 交付隔离 | synthetic.py [C39] 调 [C37]，依 [C01][C23] | 构造普通三格与受限一格分件，双流空、同件读回、全成才有完成件 [C39][N01] | 复占原落点拒。另只令最后一路抛出含标记的异常，双流空、无普通表或完成件、留置件不含片段 [C39][N01] |

## 前提文件与破坏性命令扫描

前提为本页各行的正文、来源、回执和候选。工具为本页脚本、核证、扫描与原文证门。其余为背景，不据以判断实际数据。原始操作底单为本会话自扫 records/pre_scan.txt，词命中 del 是源码草稿释放内存，未删文件。扫描不展开工具内变量，手补本页创建、文证门按设计读取正文及绑定件、原输出记录。无服务器命令、无实件、无正式入口调用。真门证据、现场权限和真实验收保留待项，不以候选代替 [C23][C29][C30][C31][C32][C33][C34][C35][C36][C37][C38][C39][C40][C41][C42][N01]。

SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md 主方案与补页合读 [C14][C15][C16]。
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md 沿用可用名单规矩 [C14][C15]。

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md | 7891d3aec209916b00def29e4a2e852c43d615f6414afe2980601d755ddb6e1a
C02 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_2.txt | 28089ff3b7e987a6b27d1f597a420015b5331d6d3b55b67eec0083e8f55c48fe
C04 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C05 | sha | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc
C06 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_FALLBACK_TRANSFERRAL_20261226.txt | 9019e95e139e179ab586108609df829de18a584875ee5870ee4578ed842532e4
C08 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.md | b396f77a1e747ff8ef125e117463330f8709a9e5e8d9cd7edb02fafa835a6a6d
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.txt | 1518795cf47d34f98aada56ec77b27dffc449292bb7d2df5c01956178c242f1a
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_WOMD_AFTER06_20261226.md | 106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_WOMD_AFTER06_20261226.txt | 687bd470af65b1a5e9dd049fde1ac444151ca2f6daa6e341c87fb4828fa517a9
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C14 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP02_DONOR_ROW.md | eecf4388106061f0e83c170106333822b23ad78bafbb2a77c74d810932cf4847
C15 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md | 1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82
C16 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\supp02rows.txt | 54a1eab63a86e2426da5e86fd02b7a36b049f27be108d822055964d65418c803
C22 | sha | T5\cl1329_keyan11\b2_1226\make_b3_tables_03.py | 138ce74c24b07654bbb2feb049159c1806c0b08885b7cef5c6a1acb50ae30ef0
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_FALLBACK_PC_20261226.md | c966943896b750615e8b8059c5c37929423dc4eb2dae75a0723bb0e14577f4c1
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_FALLBACK_PC_20261226.txt | 0b97ea805fa913f71eb583ce70373476a666d27f9f37401ae7de9fba8a320e07
C25 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C26 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C27 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C28 | sha | T5\cl1329_keyan11\b2_1226\make_b2_tables_01.py | 502a84f4f0cb609fd9bd585e33925a2b422eec23de59389bd4815ad903157955
C29 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\zero_fb.py | eb40784ffc6a29818911980a943e6d73a5270bbe0f4a880eee74db93331dc455
C30 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\zero_fb.txt | 0850740528b382a26fc21d8a7640d2d321bc1ac21e4329dbaa62c51d2bd423bf
C31 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\pins_fb.py | 072de1607d1779c698ef8109c1d393437f74a5cbc155672488c07e601e6bddd6
C32 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\pins_fb.txt | b300941142579d2db73098760b4e3ffd89f5df4db7feb79a4fcd75d85d5d299d
C33 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\source_map.py | 525e8a57b75e6fec4b8696b73c88e52f1f92eb287a9f76a13b54e8c128bb448a
C34 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\source_map.txt | 3f1ace53a6f4108b241ff47f6be767224a3367191bacfef083290cb12cb63437
C35 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\fallback.py | f91673ba66f56722d6925bfe4befa9363fce33f4af6d5a5495039ac718c77a2b
C36 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\columns.py | 044f6e2c8e8cc1d7e6107e4b8fc545f11ac63c8f970072b57fa84ca537f3659c
C37 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\run_fb.py | e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579
C38 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\paper_g.py | 75098c6681e20ef7ecea3a2e5461cde6ed4ac66d3f940983c7ae2036b911c8d7
C39 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\synthetic.py | 55dcdad3affbae7d02cc8361f68dd16acbc0660bf781882df625454db7c6a203
C40 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\scan_fb.py | bdb586b14ec21b80b24fd6b5612fdeb8c12e59af962bdf648daa243270267a1f
C41 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\pre_scan.txt | 2910d73cb8293c4b6c1d6328f57da191ea110230a2ce4c6f5a378a4945e506f7
C42 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\v6_fb.py | 6471ea7729c5b80451c2499c4b10e3b95006103e27642958be7d21025aae3e7c
N01 | nocode | 本机工程安排、纯构造手例及需另核的前提，不替代现场批准。
```
