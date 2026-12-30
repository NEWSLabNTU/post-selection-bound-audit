# P12　AutoBot 同次调用计数修复 [C4390][C4395]
Tier 1 - 本机合成，实际研究输入仍不进此单。原测试结果和方法各不变 [C4328][C4038]。
Action: none
台北 2026-12-29 10:11。按 v4、原第零步及第 07 版两技能。统筹已核首错，第 89 行拒绝保留。C4390 第 48–50、75–89 行仅按 C 的网格宽度计第一项，但原动作端 C4326 第 94–107 行的两个循环均调用 corr_gain。第 119 行选中步另调一次 n6_corr，不再调 corr_gain。按实际循环对齐计数，第一项应为 alpha 数乘以 C 尺度数与 N6 步数之和。另两项分别按非零尺度循环和 N6 步数循环，各加最后一次选中回算。禁止放松进入次数或删断言，门位和参数以原选择为准 [C27][C1800][C4326][C4390][C4391][C4395]。
科研（11）现在照工程条款另版修正并续验，不等其他岗。先留原始诊断，按原循环逐维核回，确认所有计数不符原因，再改接头。原检查件只许更新必要绑定和定位，原观察项与预期全保留。只在原 next 同级新目录或 next 下新子目录重验本增量。原世界计量不重跑。后续如果接头另有工程缺陷仍可继续按同一工程权限修复，每次保留首证、原因、差异、前后摘要、验收单、记录、扫描和回执。实际原算法、拟合次数、阈值和许可不变。触及方法、原题定值、权限、标签或名单即停报。不接站 [C13][C4038][C4328][C4329][C4392][C4393][C4394][C4395][C4326]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4326 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\autobot_actions_29i.py | 96b31e4d3e78b380c98e68c8386c9c937c91ac057f3bd6ab97263b5f962af2b0
C4328 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_COMMON_FULL_29I.md | 519c86dcd90cf432cc8892f370e41ddac9bd4aa86b84af46185067e99b4af439
C4329 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_COMMON_FULL_29I.txt | c53d595d0724e724c8958038d197ad57a1edd44497b206ea9d8a556d23efc4f9
C4390 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\ab_collect.py | 8bc785784ce766080373772c4e79e3d356535b529ae4638a38d70cfbadf6e19d
C4391 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\autobot_next.py | 5b2f8e7e1f5959dc88da59e47e54a3b1bf00c98aa75659e0ab55f3b7b70bcc31
C4392 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\verify_packets.py | 36bf0a8aae503892056bdd760a07473f4da730ab56d6dc4e1359c65a0ba946df
C4393 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\PLAN_PACKET_NEXT.md | c684a84faa1900dee9f353d0c80ce9b30dc0d80e930252864eeb3e1141872567
C4394 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\CLAIMS_PLAN_PACKET_NEXT.txt | ac30925fd1361e1cf713a8f3529aea56a88f5914bc2ef19d1eb7a9d866feb3e8
C4395 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\records\verify_packets.txt | ec7bbe07de523a25f557984d17cfc9bf1e3c456d3bd178656b6923982eb1594d
```
