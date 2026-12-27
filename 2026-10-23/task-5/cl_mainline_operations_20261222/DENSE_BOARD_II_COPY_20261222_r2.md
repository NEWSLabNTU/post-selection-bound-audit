# DenseTNT WOMD　主线总表（二）内部副本核验

Tier 3 - 本件记录本人授权的本地副本及核对方法。研究规范见 [C13]。限原账户内向负责人交付总表〔[C01]–[C06][C10][C12]〕。
Action: none
Kind: supplement

首稿未给目标 T 的区间标注附完整来源，被文证检查退回〔[C22]〕。本版补列原计算和区间定义，副本与其读回记录不变〔[C12][C20] 271–282 [C21] 21–32〕。

## 授权和范围

本人在主线总表（二）回答“授权”，原问题明确限定为使用已核准的汇总副本完成五模型总表。原问与原答保存在 [C01]。这次限该会话、该用途和原账户。原件、日志正文、逐窗数据、私表与指纹均不随副本交付。外发权限保持关闭，未连接服务器或读取标签，未发起任何实验或重算〔[C01][C02] 11–21 [C04] 11–17、28 [C07]–[C10][C12][C14][C19]〕。

主线在本机核对 #10458 已收主补表及 #10471 已收四组。两份来源均核原账户、访问权限、原号、退出、请求与收件摘要。四组另按原协议核对输出摘要、绑定及允许字段。先用合成件检验缺项、不完整状态、汇总范围和六类错误，再在专属新目录写入单份副本并读回。交付时间为台北 2026 年 12 月 22 日 16 时 37 分 33 秒，计 20973 字节。存放位置由 [C10] 的 DEST 和 NAME 确定。整件及各部分摘要以 [C12] 的 sha256、section_sha256 为准。本文档的依据检查只用行政证据与程序，不交付数值文件给检查程序〔[C02]–[C05][C07]–[C12][C14][C15][C19]〕。

## 核对结果与使用说明

- primary 的 passing 和 rows 保留三个种子和联合行，共 32 项。每项为显示列名和原行。行内依次是模型、过门说明、视图、单位、组别、成员、参照值、字段、点值、A95、未定义抽次数、判级与可用状态。逐颗和联合的六项主表值各按种子、字段和浮点原值核验，共 24 个指纹相符。B、N6_S0、S_S0 对应 C_eval、N6、S。未判级与数值缺失分开〔[C02][C04] 17 [C07][C08][C10][C12][C17] 6–46 [C18] 8–54、56–81〕。
- supplement 保留原字段名和四行各 33 列。原逐颗及合并 W2 在主补表中逐项完全相同。合并行标记 mean，主表和四组的合并标记为 joint，支持数按原字段读，不另造共同分母〔[C07][C10] 46–70 [C12][C17] 47–75〕。
- groups 仅含四组既有汇总。各成员八个比值、十三个臂，另有六个方向和三对诊断。原收件没有报告缺对。S 和 N6 相对校准的八组点值、区间及未定义抽次数逐项与主表 W1、W4 相同。合并比值沿原逐颗比值均值，方向的原带与每个目标 T 的 A98 带分列。T 按两条入向的同抽比值逐抽平均，A98 的分位点按原表 LEVEL 读〔[C20] 271–282 [C21] 21–32〕。分项均值不构成完整分解。空池数只在供体口径有意义〔[C04] 17–28 [C06][C09][C10][C12][C15][C16] 15–36、128–186、213–282〕。

写后按原对象逐块核对规范字节，完整文件与写入前一致。保留原数值精度、符号、空值和抑制状态。上述核对证明同源副本的一致性。原 K6 限定例外、诊断和科学解释边界仍按 [C02] 第 19 行及 [C04] 第 28 行处理〔[C01][C07]–[C12][C15]〕。

```claims
C01 | sha | T5\cl_mainline_operations_20261222\OWNER_DENSE_BOARD_II_20261222.json | 8a8a1561466b58c6af09db1bca45d51f595f74dbaa2d1797217b304ce7feb868
C02 | sha | T5\cl_mainline_operations_20261222\DENSE_T1_ADMIN_RECEIPT_20261222_r2.md | 13dad8ae9b6e5527af915127e9005e4132588b71ecbdad063441e0122c7836fa
C03 | sha | T5\cl_mainline_operations_20261222\CLAIMS_DENSE_T1_ADMIN_RECEIPT_20261222_r2.txt | b36828f47d17d71820d12c7fbeba1777a85d6f421e97de70974d23e238a626cb
C04 | sha | T5\cl_mainline_operations_20261222\DENSE_FOUR_RECEIPT_20261222_r2.md | 8ff6ad15c48c623792e2ed6ad2268946b510eadff9738fd96e7c7d031dbcc49d
C05 | sha | T5\cl_mainline_operations_20261222\CLAIMS_DENSE_FOUR_RECEIPT_20261222_r2.txt | 7991cb17c74d058ecfb6e7cc2d41c90dec226575312b244dd55997d8f283d98a
C06 | sha | T5\cl_mainline_operations_20261222\DENSE_SUPPLEMENT_SCOPE_20261222_r3.md | 56752c07dbf8e4dffceaf275bed3b4d1428b16cd07aba2c15033c64820250b0b
C07 | sha | T5\cl_mainline_operations_20261222\dense_admin_closed01.py | b0bef7ddfafe697d09a774d0d1e0c77db069a1a64e25618041ec96195f08dd01
C08 | sha | T5\cl_mainline_operations_20261222\dense_fingerprints_01.py | 4f153378b717149e1d9eebd7f2b03c5cda26f957f2f165b7dddb2ad9ebd69bf7
C09 | sha | T5\cl_mainline_operations_20261222\dense_four_ownercheck01.py | 7074b4b29b8e5289a0e7d47db3edb30e71ea00a63d1f8aecb35cbc3f26308626
C10 | sha | T5\cl_mainline_operations_20261222\dense_board_ii_view01.py | 486b4064b9ef23dfd0aa766f9fc9e2001958f1c5bf9a1f85d27091ae9709dd7b
C11 | sha | T5\cl_mainline_operations_20261222\records\dense_board_ii_view01_synthetic.txt | 986f38aacbaef2f78b7e2946d627fd855a74a13f92dbdd7bf4de2779d5e598ac
C12 | sha | T5\cl_mainline_operations_20261222\records\dense_board_ii_delivery01.txt | 57abf597f9f1a5279c031cda757ee4c11dfaa71e11b14906c9ea18d57dfd5a57
C13 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C14 | sha | T5\cl1330_keyan10\t1\exit_custody\owner_only.py | 25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\four_pc01\validate.py | 0924d4a62fc238eec2370ce8f3c1629734eafbbffcd1467af5f0e8b040a6b15f
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\four_pc01\four.py | 024a49efdc6b4673e15ff848066dfedeebc652692f4727950be290efdeec751a
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\paper1309.py | b5131c09da4522c27622458d7ff6a30297c2aaaca6f2e9625d1a5b725c65bcf2
C19 | sha | T5\cl_mainline_operations_20261222\records\DENSE_10471_ADMIN_01.json | cc984a689eb6aca1c8eda4d31077f4a31cf026e5e9d39a8c874d369eb1092a17
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\common.py | 01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4
C22 | sha | T5\cl_mainline_operations_20261222\CLAIMS_DENSE_BOARD_II_COPY_20261222.txt | c4b436bf5ad08bfd27d5355bee5f8dd5ed15b3ac6bff14f72bd8c3f5fbd2105a
```
