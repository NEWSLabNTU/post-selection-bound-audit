# DenseTNT WOMD　同一次补充汇总的授权与比对基准

Tier 3 - 仅记本人许可及从原签收封装提取的核对依据，不含主表数值。本文不向站点发令。〔[C01]–[C05]〕
Action: none
Kind: supplement

首稿的签署归属句缺少逐字引用，第二稿将已更正的首稿直接列为依据，替代检查拒绝。第三稿的原话与出处被句末标点隔开，本版将出处放在同句，三份退件留存〔[C01][C24][C25][C26]〕。

2026-12-22 负责人原话“批准这一次四组汇总和三条日志核对，这个过程中工程不要出错，不要导致科学问题”〔[C23] [C01]〕。

原答与所答问题合存在 [C01]，原四组范围及事前摘录以 [C02][C06] 为准。原 r4 一次执行已终收。仅原 241 保管岗可在原号下一次只读导出，限三份 seed.json、joint.json、restricted_summary.json 的既定汇总和三条对应 closed 的身份与摘要。不得读取任何逐窗文件、私表、真值、其他日志记录或原始输入，不得重新打分、重抽、补算、合并、调参、重跑原 accepted 或再次调用首收。NDPNet 没有由此获发权限。〔[C01]–[C06][C13] 84–105、161–184 [C14] 303–327、354–381〕

主线独核原主表及补表到齐，复用原签收封装上的身份与权限检查。两份汇总的点值来自同一原计算，二者相等只能证明相应字段一致。原种子必须另核各自同号提交记录的身份及文件摘要。只允许检查附属于该条记录的同名提交目录的存在和类型，不列目录。不得仅凭 joint 中的自报摘要认定三颗一致。〔[C01][C02][C04][C11]–[C16]〕

**基准。** 在三颗及原联合各核 F0-29 的 C_eval、N6、S、W1、W2、W4。由 B、N6_S0、S_S0 和三个同名项取数。生成阶段与交付阶段排列不同，按成员、视图、单位和字段逐一绑定。每项对未舍入的有限双精度点值按原号、视图、单位、带成员名的指标名及十六进制浮点表示取摘要。指纹件仅用于本次内部全精度核对，不含明文结果。〔[C02][C04][C07][C09]–[C12][C14] 235–252、265–301 [C15] 8–10、37–44、56–81 [C16] 6–8、22–47〕

比对工具的合成试验逐项改变为相邻浮点数，24 个变动均检出，另核身份、错种子、字段、非有限值等 13 个拒绝用例及目标重复。随后只在本机原权限内取得 24 项指纹。不对科学数据作任何运算或输出。原值比对不符即停，只报字段名。已存的缺项、未定义与小样本抑制仍按原状。上述仅证本机基准，未替原岗作正式收件。〔[C01][C02][C07]–[C12]〕

原有配对带的抽数、支持与缺入向规则按 [C02]。只收原有均值、金额、计数和对应原带，不取极值、分位数或整表。方向平均改善与目标保留率 T 的原带不同。原 07 的界用于来源确有出手的赚、平、亏计数，不能按正负零重分。换出、换入、配对是原五项账中的三项，不能用三项相加解释全部改善。〔[C02][C06][C17] 301–346 [C18] 209–284 [C19] 222–269、441–468 [C20] 13–34 [C21] 173–200〕

两项科研规范指纹沿用 [C22]。〔[C22]〕

```claims
C01 | sha | T5\cl_mainline_operations_20261222\OWNER_DENSE_FOUR_20261222.json | e320ed4e43f6fc10ede7f69e02de2b2dde1fa22fbe1237c008a443f0c8e295e1
C02 | sha | T5\cl_mainline_operations_20261222\DENSE_SUPPLEMENT_SCOPE_20261222_r3.md | 56752c07dbf8e4dffceaf275bed3b4d1428b16cd07aba2c15033c64820250b0b
C03 | sha | T5\cl_mainline_operations_20261222\CLAIMS_DENSE_SUPPLEMENT_SCOPE_20261222_r3.txt | 7c71ffe571b0a47542cd47d5d701177a12c2591d269758834e828de30f421795
C04 | sha | T5\cl_mainline_operations_20261222\DENSE_T1_ADMIN_RECEIPT_20261222_r2.md | 13dad8ae9b6e5527af915127e9005e4132588b71ecbdad063441e0122c7836fa
C05 | sha | T5\cl_mainline_operations_20261222\CLAIMS_DENSE_T1_ADMIN_RECEIPT_20261222_r2.txt | b36828f47d17d71820d12c7fbeba1777a85d6f421e97de70974d23e238a626cb
C06 | sha | T5\cl_mainline_operations_20261222\DENSE_SUPPLEMENT_QUOTED_20261222.txt | 3ed48b89ff2a46317968bf03562bff06c70056238d8b1179e232d339d726ee70
C07 | sha | T5\cl_mainline_operations_20261222\dense_fingerprints_01.py | 4f153378b717149e1d9eebd7f2b03c5cda26f957f2f165b7dddb2ad9ebd69bf7
C08 | sha | T5\cl_mainline_operations_20261222\records\dense_fingerprints_test01.txt | a90ca88ffd6e88e464b67ab861564abbad6c112c399dd4fb8afa388dd838fb8a
C09 | sha | T5\cl_mainline_operations_20261222\records\dense_fingerprints_owner01.txt | 0130a7753b5dcde35f9ce3ef69bf4a2c03dd8d966787eed326cae31d09daa965
C10 | sha | T5\cl_mainline_operations_20261222\records\DENSE_FOUR_POINTS24_01.json | 2b6e2977d6e643e00db2a450920e2a8f3d61c82bb186ba15b28ba32c52871489
C11 | sha | T5\cl_mainline_operations_20261222\dense_admin_closed01.py | b0bef7ddfafe697d09a774d0d1e0c77db069a1a64e25618041ec96195f08dd01
C12 | sha | T5\cl_mainline_operations_20261222\records\dense_admin_closed01.txt | baeab284f40cdf9b7c3db4d5f3836eef4b563d2642cfd876f4e3eb5c0608f7c1
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\registrar24.py | 45f4110fb50b269e19a414a6cfe2342debe140025fec8f2cd94500ee62ab7c03
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\paper1309.py | b5131c09da4522c27622458d7ff6a30297c2aaaca6f2e9625d1a5b725c65bcf2
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 04d531e3a355d53c6ecfadad2eb30b43ee927c420c34db949b7f5cfcc15b1783
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\common.py | 01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C22 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C23 | ruling | T5\cl_mainline_operations_20261222\OWNER_DENSE_FOUR_20261222.json | 10 | contains "批准这一次四组汇总和三条日志核对，这个过程中工程不要出错，不要导致科学问题"
C24 | sha | T5\cl_mainline_operations_20261222\CHECKLOG_DENSE_FOUR_AUTH_REFERENCE_20261222_r2.txt | c1a32c573b87e6ddfe7c8520bbd1845e7f802e3162f3c9bee4693c0673493e44
C25 | sha | T5\cl_mainline_operations_20261222\CLAIMS_DENSE_FOUR_AUTH_REFERENCE_20261222.txt | e8e5fd463f63669272a3e7e08f9b4c66cab4ce65c76aa676abc7868c4f1e7c2b
C26 | sha | T5\cl_mainline_operations_20261222\CLAIMS_DENSE_FOUR_AUTH_REFERENCE_20261222_r3.txt | 86ad9a37d731d4f39a3fd2bdbce9fa3509a32c5893318256bbf037eaf02e8e0c
```
