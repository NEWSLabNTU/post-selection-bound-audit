# 28J　N10 父任务错配的工程修正 [C3401][C3484]
Tier 1 - 仅改本机候选的拒收归类，原科学判定与所有验收预期不动 [C13][C3400][C3486][C3488]。
Action: none
台北 2026-12-28 23:06。由原 MTR 开发岗单接。按第 07 版及 v4 全文核第零步、本单与原计划、回执填后摘要和末行。原稿、初次输出、诊断、原停报照交，保留 P5 首拒。本次单独在 T5/cl1332_mtr_nuplan_118/aux_nm_28j_parent 留修订和差异 [C1800][C27][C3401][C3402][C3486][C3487]。

原检查第 194 行预期 READBACK_ARGS，原输出第 33 行实际 READBACK_EXIT。原适配器第 237–245 行把 needs 与退出状态合判，父任务错配被挡但归类不符。准把 needs 对任务号的检查从 EXIT 条件独立移出，错父归原定 ARGS，保持先后合理、两处通过标志、退出码及余下检查不减。没有改变输入、阈值或预期的授权 [C3484][C3485][C3488]。

原验收 17 正 23 反整套保持，含此前未执行的尾项。原 28I 不跑。新检查器只改新候选绑定摘要、新版位置、关联计划及回执路径和排他留证位置等纯版本接线。保留原检查、原计划、原断言，先写差异原因，核逐处差异、两对原件和新件绑定，计划与脚本先定后执行一次，原始输出保留。回本机原出具证、新旧差异、前后摘要与回执。另有异常照原纪律停报。本次不发站，不动真实账、读数、评分、停点或其他任务 [C3488][C3486][C3484][C1800][C3401]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_and_pre_28j.json | 6a0e140cceaac5d996d55ee28caf4f15974a59d6413a4e79fef7cea313f083e7
C3401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PARALLEL_28J.md | 50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8
C3402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PARALLEL_28J.txt | e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408
C3484 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\accept_j.txt | d83a6c4c378f6fc755dc432efa102ee357c339b373cbcf191b0b23746fd13953
C3485 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\nm10_j.py | c6c5e9241e87eb6f111e2ed37498dc85459e42809eec62645ff8283b32df7249
C3486 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\PLAN_NM10_28J.md | b310eb374be969c0fd1ad198d38a6d0d8d4b9bffee7d10b062377126b2c71116
C3487 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\CLAIMS_PLAN_NM10_28J.txt | 66659b2bc5077b9656db9ff87ee3538e88676857042c91f108ca167545d5b0b1
C3488 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\accept_j.py | 3493f8e2e6af9f1279635702ae68a34d716c51c0d9e45580404201cbe9702682
```
