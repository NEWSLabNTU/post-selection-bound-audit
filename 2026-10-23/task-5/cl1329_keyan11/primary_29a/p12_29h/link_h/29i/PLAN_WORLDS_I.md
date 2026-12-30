# P12 29I 共用端首件验收计划 [C3200]

Tier 1 - 造数、单位和空菜单错误会传给三颗，逐一与原函数和独立手例比对 [C3200][C3207][C3213]。
Action: none

## 1　第零步 [C3200][C3201]

派单旁证存在、尾行通过、绑定及来件摘要相符。旧交接留缺的生成段现已定位。原交接第 2 节与四行配置相符。仅限本机普通程序和新造输入，与派单理由未见相反实证 [C3205][C3207][C3215][C3216][C3240][C3241]。

## 2　逐项验收 [C3250][C3253][C3254]

各行末同一 C3254 固定检查程序 verify_worlds.py 的路径及完整摘要。原始输出写 records/verify_worlds.txt，首跑前固定全文和回执 [C3249][C3254]。

- 生成段取原 17 至 70 行与四组配置。原段及顺序须相同，只换归一化分母须不匹配 [C3207][C3241][C3250][C3254]。
- 06 原锚、窗名噪声与主视图按原序。三颗故意不同，06 须相等，单换颗号或噪声名各须不等。只换视图名或键序各须被拒 [C3213][C3226][C3234][C3253][C3254]。
- 四世界原序先加噪声再按开关加两信号，原舍入后交毫米。输入按逐项加法应完全相同，每种各翻一位须不同 [C3207][C3241][C3254]。
- 只取原序合法替换，平手取首个，空菜单只留噪声不离轴。每窗替换等距时保留首行，换成删除位必须不等，只将最后一窗改可换必须不符 [C3207][C3226][C3253][C3254]。
- 三颗同时接原 Wayformer 校准，目标要求同一只读对象，单把第三颗目标换成副本须不符。只核折迭代交接，折内训练与重抽另接 [C3209][C3222][C3223][C3254]。

## 3　前提文件及扫描 [C3202][C3216][C3241][C3252]

本次仅核原函数、共用端、原拟合入口与小型人工输入。前提、命令扫描和未覆盖项并入本单终交。未接站，无实物读入 [C3200][C3241][C3250][C3253]。

```claims
C3200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESUME_PRIMARY_29I_r2.md | 28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180
C3201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESUME_PRIMARY_29I_r2.txt | 97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3205 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\HANDOFF_LINK_29H.md | ee7c8f9c1a56a561d0971d531c69a8b563b3e7ba251042e7a4b331213c144c33
C3207 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\HANDOFF_P12_SOURCE_29H.md | 80f049233b3e3229879eac08142919a1f904cfa5a629d869165d923dbbb331aa
C3209 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\HANDOFF_WF_FIT_29H.md | 73d44a406f975319c387d584cd8da7c6a408b4ef7a4e960af524069e9c3ed872
C3213 | sha | T5\cl1329_keyan11\range_a04_28e\CONDITIONAL_REGISTER_28E.md | 2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328
C3215 | sha | T5\cl1329_keyan11\primary_29a\zero_29i.py | b1b98305df8788b76f1917431f29fa6182574912585dd61b9c99e6d36e7d8364
C3216 | sha | T5\cl1329_keyan11\primary_29a\records\zero_29i.txt | d7b284627951394c570363fe5018459f3d63da2eb2fd5f951334e628ea76f352
C3222 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\prepare_h.py | bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75
C3223 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\choose_h.py | e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28
C3226 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\intake_h.py | 6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf
C3234 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CONTRACT_P12_29H.md | 9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c
C3240 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\sources_i.py | 50dcdc66f1b762340ccc6873027f95e18d279f964c04337d83c8389a800fc5bb
C3241 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\sources_i.txt | 6b73e35f4b0ff80f87a6665c7f8b2763e018e2c165812a728c8f7ec3c4ed4300
C3249 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\gate_i.py | 1a796b7d135fb5421cfaa0890407a254b5cd7cef49bf276bf96071cf5b80aea7
C3250 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\worlds_i.py | 86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a
C3252 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\port_sources.txt | 2e08609780a3bb0e125ddf3905ef97cfc6aa76cfad32663bafa16f653c2791c4
C3253 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\artificial_i.py | 993a976f67d8259aff808ec8e89f8daf78c2c7616b0a926fd5566f0859082b11
C3254 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\verify_worlds.py | 8a1a20aa6a8fc78b55cd9ff0d39196da5073d045d5389d44f2e86a4520b66068
```
