# P12 共用续件　AutoBot 同轮原值与门的接法 [C3304]

Tier 1 - 跨轮或遗漏内折会改变训练响应，重算的显示分也不能代替实际门分 [C3306][C3308][C3311]。
Action: none

## 1　第零步 [C3304][C3305][C3310][C3315]

同单新动作文稿、回执、原程序和选参定义均已核。原动作端接四个参数，内部已拟合。旧适配约定不能直接复用。直接传一层局部函数转交同轮原值，不动原模块，不接站。未见与来件理由相反实证 [C3266][C3306][C3308][C3313][C3326]。

## 2　计划 [C3326][C3327][C3328]

各项 C3328 为 verify_packets.py 的路径与完整摘要。所有新造输入均在脚本内，记录写 records/verify_packets.txt。原校准、门选择和物理动作只调用同一轮，增量核到交接，不另训学生或重解 [C3304][C3326][C3327][C3328]。

- 十六窗中十五窗可换，保留中间空窗。fit_actions 只调一次，十五个颗折按原序。改速度层至越界应拒 [C3306][C3308][C3328]。
- 对可换训练位逐窗独立算双排校准中位数，按每窗四个外折三颗核一百八十项。只拿掉外折排除，至少一项应能区分 [C3242][C3308][C3313][C3328]。
- 原分、原行、对象对与门位在两套规则及两份菜单下对应。原始选择八百五十五项，只改原分或只改成删除位各须拒 [C3306][C3308][C3326][C3328]。
- 唯一高速度组窗无供窗，三条供体相关选择在十五块合计四十五个空位。反换留缺，只当作本窗赢家须不符 [C3245][C3308][C3327][C3328]。

## 3　前提和扫描 [C3202][C3315][C3328]

原程序按设计加载已绑定的普通纯定义。本次人工输入不引入其他实件。差异、手补和扫描随终交 [C3243][C3313][C3326][C3327]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 按本次原第十六版签字附页执行 [C3245]。

```claims
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3242 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\autobot_fit_h.py | b0d6405338eaa225d6f9c94584ba22aad86311fba32730674b5ea5daf90e1a49
C3243 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\original_math.py | f1efcd2ee9fc85b5c9091179686e0a2f4e83ebb13fa5d6793b76116ea116e717
C3245 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C3266 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\autobot_i.py | a6b853f4e3b3030055d6302f7638fe6a9cca3e8e608aa96d6511f68ab1d6682f
C3304 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_COMMON_FULL_29I.md | 519c86dcd90cf432cc8892f370e41ddac9bd4aa86b84af46185067e99b4af439
C3305 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_COMMON_FULL_29I.txt | c53d595d0724e724c8958038d197ad57a1edd44497b206ea9d8a556d23efc4f9
C3306 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\HANDOFF_AB_ACTIONS_29I.md | 5e50deaf5285be75112327bbf8a9ee3fedc2cce8b91800efd5c5254f7970f2b8
C3308 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\autobot_actions_29i.py | 96b31e4d3e78b380c98e68c8386c9c937c91ac057f3bd6ab97263b5f962af2b0
C3310 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\records\zero_next.txt | 4e1bd559f389b71d7cf20024d8f157059cc8ae9a16f604b542213644fefa8deb
C3311 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\CLAIMS_HANDOFF_AB_ACTIONS_29I.txt | aedab41bfd75663297f8f947d8a1c5444a381bdcfcd9fa411611787d725a6faf
C3313 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\original_selection.py | cf165c9e143ced55fa2ecada535bcbb35ab85309ac196a5f772e645bb8556bb2
C3315 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\records\ports_next.txt | 9d05cb92f0cbc7852ad4139efa9ba0ce56d3dcf04f1f00b861f99d604798f1d9
C3326 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\ab_collect.py | 8bc785784ce766080373772c4e79e3d356535b529ae4638a38d70cfbadf6e19d
C3327 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\autobot_next.py | 5b2f8e7e1f5959dc88da59e47e54a3b1bf00c98aa75659e0ab55f3b7b70bcc31
C3328 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\verify_packets.py | 36bf0a8aae503892056bdd760a07473f4da730ab56d6dc4e1359c65a0ba946df
```
