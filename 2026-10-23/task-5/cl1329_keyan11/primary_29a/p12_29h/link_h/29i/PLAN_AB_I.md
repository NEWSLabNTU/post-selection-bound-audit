# P12 29I AutoBot 原视图和目标到岭拟合计划 [C3200]

Tier 1 - 可换窗列与全窗列必须按同一原位交接，合成校准和原臂选参分开认定 [C3211][C3270]。
Action: none

## 1　第零步 [C3200][C3201][C3216][C3270][C3271]

同单第 2 项。已核首格本机输出，现接另一格。已交分列版只取有效回执和对应普通接口，未查旧拒件。已交的拟合端只到先验，下游动作须另接原岗，未见与分工相反的证据 [C3211][C3265][C3273][C3277]。

## 2　验收计划 [C3266][C3279]

逐项沿同一 verify_ab_i.py，行末 C3279 列出脚本位置和完整摘要。人工输入在脚本内，records/verify_ab_i.txt 只存对照。本例不测实际读取和选参 [C3200][C3266][C3279]。

- 只取原 06 可换三十六列。核原位及全窗二十列同速。改第三颗速度或只逆序位置应拒，误取第三颗特征应不符 [C3242][C3270][C3278][C3279]。
- 人工中间空窗无 B，两条等距替换沿物理顺序取第一个。单换成对象号排序应不符 [C3207][C3226][C3250][C3279]。
- 四世界三颗同一目标交原校准及五外折岭。全轴回交米制误差和可换位先验，误差少除一千须不符 [C3211][C3242][C3243][C3279]。

## 3　前提和扫描 [C3202][C3269][C3273][C3277]

绑定的 original_math 只按设计取五个普通源码中的纯定义。底单和扫描随本单终交。无站点调用 [C3200][C3243][C3279]。

```claims
C3200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESUME_PRIMARY_29I_r2.md | 28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180
C3201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESUME_PRIMARY_29I_r2.txt | 97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3207 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\HANDOFF_P12_SOURCE_29H.md | 80f049233b3e3229879eac08142919a1f904cfa5a629d869165d923dbbb331aa
C3211 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\HANDOFF_AB_SIM_FIT_29H_r2.md | 98a8761d5b49ddfb0d8c9603d721263b35cb5803e15f917ba1d930a3dd883ce4
C3216 | sha | T5\cl1329_keyan11\primary_29a\records\zero_29i.txt | d7b284627951394c570363fe5018459f3d63da2eb2fd5f951334e628ea76f352
C3226 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\intake_h.py | 6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf
C3242 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\autobot_fit_h.py | b0d6405338eaa225d6f9c94584ba22aad86311fba32730674b5ea5daf90e1a49
C3243 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\original_math.py | f1efcd2ee9fc85b5c9091179686e0a2f4e83ebb13fa5d6793b76116ea116e717
C3250 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\worlds_i.py | 86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a
C3265 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\verify_chain.txt | c067133fe4d34452a7206b2b9c384bac85f7afe2fc033e608e79fd74e65700c9
C3266 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\autobot_i.py | a6b853f4e3b3030055d6302f7638fe6a9cca3e8e608aa96d6511f68ab1d6682f
C3269 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\ab_source_i.txt | ecb79f17c59153df3ab1d026311f118028a11fbc7341c53ac685ece88a39dec8
C3270 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\HANDOFF_AB_P12_F0_SPLIT_29H_r2.md | e1f79f70bf9e206d9a233879fc0c887bec2ec7c0af605807b5c8c2cf1d7a6ffa
C3271 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\CLAIMS_HANDOFF_AB_P12_F0_SPLIT_29H_r2.txt | 0dac5a691484ef7e2aa8786b2c38f1af331c7f10990a252f29cda0a733954c4e
C3273 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\ab_views_i.txt | 6e4612afb909e68515588debb072cb76cbfed71abdd9a980df1074820175a51b
C3277 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\ab_binding_i.txt | 00e8cd50bbc05c2f961c5fd865a9f74fa05c2436f46d2492a8bf154646db768b
C3278 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\autobot_p12.py | 491c2e24c3e9db752ea0a43b7bd7742f17b64ae05486bab8bc7c12d9f9d5d365
C3279 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\verify_ab_i.py | 5296f05c73d2421fc0115b38778b3728265112343c984173feb24143b509155f
```
