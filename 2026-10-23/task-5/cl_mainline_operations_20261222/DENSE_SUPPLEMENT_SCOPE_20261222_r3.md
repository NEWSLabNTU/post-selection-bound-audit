# DenseTNT 首读前确定的补充汇总范围

Tier 3 - 这份记录区分已有汇总、条件性提议和执行授权。仅供主线内部核对。〔[C01][C02]〕
Action: none
Kind: supplement

**时间与权限。** 本版澄清上版第二项中“两来源”的缺失规则，以及原主表和另取四组汇总的不同准入条件。上一版及回执保留，提议原文、时序、范围及次数不变〔[C01][C03][C08][C13]–[C15]〕。 主线总表（二）转来讨论中的原文 [C01]，核对消息 01a29bfa-4dc1-7032-94a1-440e010a5fb7 后，在本岗见主表前固定清单。本件不改变原批准的八列主表和 33 列补表，不发导出命令，不修改运行程序。NDPNet 仅记同一候选范围，不能沿用 DenseTNT 的执行权。〔[C01][C02] 7–17 [C03] 2–9〕

**一次导出的前提。** 限 [C01] 指定的原 241 保管端和原号。待三颗闭合、两端真实退出 0、主表及补表均完整收妥核符才具备申请执行的条件。只允许按已有汇总字段讨论可行性。〔[C01]〕三份种子摘要须和原日志相同，joint 内 receipts 只是对照来源。C_eval、N6、S 对应 B、N6_S0、S_S0，连同 W1、W2、W4 均须按原精度与已收主表逐项比对。不符则停，只报字段名。不得为了核摘要去打开逐窗文件、重跑 accepted、接真值、重算缺项或重新合并。〔[C01][C03] 8–9 [C05] 303–327、360–381 [C06] 8–10、56–81〕

主表和补表的原件及交接完整性均须按原链复核。若仅补表的内容核验失败，保留核实的主表，补表留空。此时不取后述四组。不能把缺交接凭据视同内容缺格〔[C01][C02][C03] 8–9 [C13] 88–101〕。

**只取 [C01] 四组。** 依据 [C04] 所列程序说明字段用途。下文是代码路径，未检视任何未收产物。〔[C01][C04][C05]〕

1. 原六项比值用逐颗 placebos 的点、原带、支持与空池数。H/E 和 Hcomb/E 用 summary 的原值。合并沿原 mean_of_ratios。三颗都通过才称三颗均值。过门不齐时注明名单，不自行补三颗平均。〔[C05] 192–198、215–219、254–286 [C07] 301–346 [C10] 193–200〕
2. 普通跨颗照搬的方向均值及原带取前 2000 抽，目标上界与对应比值为点值。目标 T 必须有两条入向，缺任一条就留空。仅两颗过门时二者间仍可有双向照搬，所有目标 T 均缺。两条入向均齐时按原程序对同一抽各自的比值取均值，用全 20000 抽的原 A98 带，保留未定义与抑制。只取已存项，不另算方向清单或区间〔[C08] 221–284 [C09] 13–17、21–32 [C11] 243–248〕。
3. 只核 [C01] 的秩相关、剔除、同选与同弃、赚平亏及换出、换入、配对三个均值。赚平亏的支持限来源有动作，按原正负 m 分界。三项不能加作完整分解。禁止导出极值、分位数和整行。〔[C08] 209–218、256–270 [C11] 233–269、442–455〕
4. F0-29 用原先已存的相对折外校准的臂及其原带，N6 和 S 分别用 W4 和 W1，W2 是两臂间差。不能把其他臂的总量事后相减补入。每颗先按原过门规则，合并为至少两颗时的原集合。未定义和小样本抑制均保留。〔[C05] 205–215、234–252、273–300 [C06] 56–81 [C08] 209–218〕

未涵盖本次提议以外的逐窗判别分析、噪声或曲线。核对依据的两份技能指纹沿 [C12]。〔[C01][C03]〕

```claims
C01 | sha | T5\cl_mainline_operations_20261222\DENSE_SUPPLEMENT_QUOTED_20261222.txt | 3ed48b89ff2a46317968bf03562bff06c70056238d8b1179e232d339d726ee70
C02 | sha | T5\cl1330_keyan10\t1\DECISION_T1_r4.md | d5f47d3f3a8ef842fcabbf8168880eba4224caa28b9988e4f7fdb936488e7979
C03 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\FILES.json | c1a7f7cf6b420a92119493af257aa0a949d09959864068a48f62873d5f859fd5
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\paper1309.py | b5131c09da4522c27622458d7ff6a30297c2aaaca6f2e9625d1a5b725c65bcf2
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\common.py | 01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 04d531e3a355d53c6ecfadad2eb30b43ee927c420c34db949b7f5cfcc15b1783
C12 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
C14 | sha | T5\cl_mainline_operations_20261222\DENSE_SUPPLEMENT_SCOPE_20261222_r2.md | 72f2ff9cba19a3b461046c9431a1f9bac166eaa2050ee1579df8b23734093ffa
C15 | sha | T5\cl_mainline_operations_20261222\CLAIMS_DENSE_SUPPLEMENT_SCOPE_20261222_r2.txt | dcbc119600d20c178f8c5667886c716ccdfe0df9418d431fbd83104e058aaa3a
```
