# 科研十一 · 第八号启动依赖增量验收计划 [C9300][C9301]
Tier 1 - 只作本机普通软件装配，不受理现场任务 [C9300][C9314]。
Action: none

## 第零步及适用范围 [C9300][C9301]
本次沿第八号独核委托，仅在统筹追加批准的两个启动常量范围内改动。原单及相邻回执填时核符，原始拒绝原因仍未确定，不重验已过的分支 [C9304][C9314][C9315][C9336][C9338]。
原第七号启动器和前台只作同形源码基线，绝不执行。用本地绑定的 NumPy 做一次独立导入观察，保留原守卫、独立观察和受托边界，无业务输入 [C9137][C9138][C5328][C5329][C9338]。

## 首跑前固定的检查 [C7012][C9341]
以下各行检查均以 checkenv08.py 为主，脚本与依赖的完整 SHA 见本件绑定，逐项打印观察和预期，首轮输出定于 records/checkenv08.txt [C9339][C9340][C9341]。
- E1 原启动行的六个线程常量为一，仅增两个 MAIN_FREE 常量且各为一。只改 OPENBLAS 线程数应拒绝，已加过两项也拒绝重复添加 [C9137][C9336][C9339][C9341]。
- E2 前台、父端就位前和派生时的两项同为一应通过，每次仅将其中一项置零或省略均须拒绝，原工作者版本及两种环境写入禁令须不变 [C5328][C5329][C5331][C9336][C9339][C9341]。
- E3 只更新独立监督程序、旁件和签发程序的对应三行，原部署八件及清单不变。两处签发锁必须等于新程序，错用旧锁或在来源末尾多一个字节须拒绝，新件独占写出后逐字读回 [C9334][C9339][C9341][C8005][C8414]。
- E4 依 C9338 的软件版本和两个独立条件，numpy08.py 用启动行中八项常量导入本机库，环境设置与删除观察数均须为零。只缺其中任一常量按 E2 拦在导入前，不故意触发业务写入 [C9336][C9338][C9340][C9341]。

## 前提及覆盖 [C9312][C9313]
沿原登记、独核和早先底单，仅增本单所列普通软件和本岗本机操作。本件与检查脚本将在终交合并本会话原始命令扫描和前提底单，无站端动作。新件不由旧安装回执证明 [C9302][C9314][C9334][C9336][C9338][C9341]。

```claims
C5328 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\service_q3.py | 01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d
C5329 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\worker_q3.py | dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562
C5331 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\parent_q.py | 09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C8005 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\side4.py | dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0
C8414 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_issue_30a.py | 4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7
C9137 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\pack07.py | 08b70caa77fc50601d82e8a50f257fe9732dc0a55bf82f95ee5c26a8d333f2da
C9138 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\foreground07.py | 48b550a0d598f6cf0e2e23961c0cf6b475e2241c4e893b996926868fe610db99
C9300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ND_AUTHORITY_30I.md | 447881f1dd767bb298a995515c642c9f3f3d4e50272307022b53295f9c8f9bdf
C9301 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_AUTHORITY_30I.txt | 3d2265c2149c08dd3f86b9cc654bb67de869b6a33d451941921986b8f804513e
C9302 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P12_ND_29Q08_30I_register.json | eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7
C9304 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\i08\records\zero08.txt | baf3085f055023964e93a3c7188735c82dbdc47fb14de7b01667109431e70206
C9312 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\i08\records\audit08.txt | f332c12bfbf3c80584266607c06423097a4e1230e9050001af8a293c5fa0c000
C9313 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\i08\records\premises08.tsv | fabb6280607b1306872c507e2990a541fcc9a0c2b490f70175838daebbd30885
C9314 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\i08\REVIEW_I.md | 051097366681fecf93a6db91831bd019a839c8bdad019b30aff2b754d1ba0c2a
C9315 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\i08\CLAIMS_REVIEW_I.txt | 4b4dcf0981e7aba018a76b40485a198edd2d2693821d402e6fca9777cc0c347c
C9334 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\i08\records\SW08_PINS.tsv | 1691070a9d14a1362f6a02a66513ea5dd884d99d02dd3f6112c22a34bd3c834f
C9336 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\i08\records\envsrc08.txt | f20d78baa746ba8bbb8901ea8c1961a0f5cdd8fba311ab476bb79f1df0684549
C9338 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\i08\records\depend08.txt | 3cc3e003c87f0b1190c898367eb3b72b4bfad60d9e237252d2e3f64872a6855f
C9339 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\i08\env08.py | 36cbb580c61a291e56f6c544e83e4865bbe4eff94d3bbd1c694802a460ee58a7
C9340 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\i08\numpy08.py | 908a6ca66dcc69450c5c259cfd22012a7de5e3c1e7f31c876a83adae27cd8dd1
C9341 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\i08\checkenv08.py | fb13e2d1bac2a81c8a6c68e2f407033d95cbc241a3bf4be7a184025c81db6bd3
```
