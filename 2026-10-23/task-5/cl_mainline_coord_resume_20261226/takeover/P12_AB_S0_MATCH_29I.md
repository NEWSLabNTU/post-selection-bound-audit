# P12　AutoBot 第三颗 S0 的同版验证 [C4038][C4406][C4408]
Tier 1 - 只做本机工程与合成。旧件全字段不清不打开，原输入和验收均不扩 [C3875][C4038]。
Action: none
台北 2026-12-29 10:14。第 12772 号实退，十二个固定位置和五份程序符合。第三颗 S0 仍未有独立写出实证。原预检只查覆盖和若干列，不能证明没有其他字段。C4406 第 54–58、277–302 行给出了完整写出顺序、CSV 格式及列，C4408 的 ledger_summary 只接同窗原生预测和概率。C4409 在本机原签表里独立指定三颗特征摘要 [C4302][C4356][C4364][C4366][C4405][C4406][C4407][C4408][C4409][C4410][C4411]。
CL436 原岗续本机实接。若已找到合格同版依据先沿用。否则按如下办法消除对不明文件的读取。先核原纯计算及数值格式，再用人工小例演练。日后仅从本次已准且已独立确认为无标签的原账同一缓冲，按正式全集同序、同一原生行、同版写法逐字节在内存重现原 S0 文件，直接比对首读正式配置中早已固定的全件摘要。若完全一致，等价字节可在该次进程内按原解析取用，不打开旧 S0，不另落盘。不能用重建反过来核准自身。未能验证同序、全集覆盖、类型、数值格式或全件摘要则留缺报出。不改格式试配，不重读，不动支持和原题定值。不得为此扩大账本名单、引入旧私表或混存。若本单既有获准成员不足以逐字重现，先报缺哪种来源 [C4038][C4030][C3875][C4302][C4404][C4406][C4408][C4409]。
已做过的不重复。按两技能第 07 版、核对纪律 v4 全文、原第 1 条及第零步。在原 29i 另建增量，先定验收与摘要，保留同序正例及错行或错摘要拒例、原始输出、扫描和回执。只准普通原软件与合成件，不运行旧入口、接站、读研究实物或标签、启动正式程序 [C13][C27][C1800][C4310][C4311][C4038]。
SUPERSEDED-OK features.py 指 C4408 已校的 cl298 纯定义，其余同名前缀不作替代 [C4356][C4408][C4411]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3875 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md | 7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e
C4030 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_PRIMARY29_20261229.md | 06cc2f37ca9979539939e21a64804676d63b82f411e8ad430bad5c91664dc8d4
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4302 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\HANDOFF_AB_ACTIONS_29I.md | 5e50deaf5285be75112327bbf8a9ee3fedc2cce8b91800efd5c5254f7970f2b8
C4310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_PRIMARY_29I.md | e4cdc053d492daef8f03737f259643afdd72de0c5ba9da80adb9bf5ce7eeff31
C4311 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NEXT_PRIMARY_29I.txt | 80e85a22fadbc76571a408fe5179f2dde9a1a9a528ba1a9eaeebd7be66d1c2c3
C4356 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\ab_p12_prereq_29i_r2.sh | 5ebea2b86c0786bef03acc0ef6c1534c1301afcba2e7fd49fb598d65a0cc683d
C4364 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12772_10.4.42.241\meta.json | dba2c79e44ede39ce56afd1e98397985b7d3363fa603f3780b38280d85b29399
C4366 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12772_10.4.42.241\stdout.txt | 6fe8f3a55d6a4a97c10a77bedd7b5056c60dda90aeffb9604ad385ee4e01962a
C4404 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\inputs.py | 9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99
C4405 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C4406 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\adapters.py | 3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481
C4407 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\preflight.py | 91487a8bd37d53ef1d8faed6cf36fa33e1dfa8e227dba539efeeded43a66ff7f
C4408 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
C4409 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C4410 | sha | T5\cl_mainline_coord_resume_20261226\takeover\verify71_72.py | c506cb0bef18a1f2171fd062c418687beb43a0df946f6af9e7b455c2c875a5e6
C4411 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify71_72.txt | 40fcf4b2486c0d2a741adc15c04e0b9b67bb37d3fa905db71eb07590a9c75120
```
