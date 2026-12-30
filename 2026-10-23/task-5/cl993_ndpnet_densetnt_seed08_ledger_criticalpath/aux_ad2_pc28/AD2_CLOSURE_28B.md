# AD2 | W09 / W10 本机工程行政回执 [C01][C02]
Tier 1 - 错认机扫结果会损失审计证据，原拒件、诊断、原清单和判据均保留 [C04][C05][C07][C08][C09]。
Action: none

## 1 范围与第零步
按第 07 版 research-core、research-analysis 和核对纪律 v4 办理，技能版本摘要见原清单 [C27][C28]。
28B 与 28A 及各自相邻回执、另两份行政依据共六件相符，两对回执均为原文填后摘要并以 PASS 结尾 [C01][C02][C11][C12][C13][C14]。
前次停报所述两处警报与首扫、诊断及原程序相符，未发现与本次人工复核理由相反的证据 [C03][C07][C08][C09][C10]。

## 2 原清单用例
沿用原计划及首次运行记录，正例 5 项与单字段反例 28 项均命中所列结果，原用例退出 0，计划、用例和核对函数的运行前后摘要一致 [C03][C04][C05][C06][C15]。
以虚构字符验证三颗模型级回执、逐颗四件的原方法和幅度序号、非空成员、正式 B 对应分支、共同场景和动作顺序、原 U32 与区间、拟读颗 T1 完成及可用性 [C02][C03][C04][C05][C06]。
非拟读颗不可用不豁免其模型级回执，曲线缺席不阻断 T3，误加曲线依赖会被识别 [C03][C04][C06]。

## 3 原机器警报与逐条人工复核
原扫描按方法名匹配，未区分接收对象类型，两个 remove 命中，原预期为 0，机扫退出 1，仍为首拒 [C07][C08][C09][C16]。
- ad2_join.py:112 的 needed 是第 103 行用内置 set 在函数内新建的字符串集合，来源为第 10 行的虚构种子元组 [C03][C31][C32][C33]。第 104–111 行先核集合成员、严格字符串类型及回执，第 112 行移去一个已匹配的 g.seed 字符串，第 113–114 行判断有无余项并按需返回固定类别 [C03][C33][C34]。前后均为内存操作，未打开、改写或删除文件 [C03][C09]。
- ad2_join.py:128 的 remaining 是第 119 行集合推导式新建的内置集合，成员为种子、方法、原幅度序号三字符串元组 [C03][C35][C36]。第 125–127 行构造 key 并核三项均为严格字符串且属于该集合，第 128 行移去这一个元组，第 129–140 行拼接字符、核对虚构绑定并检查余项 [C03][C36][C37][C38][C39]。前后没有文件操作，移去成员可使重复键在下次成员核对时被识别 [C03][C06][C09]。
结论限定在上述两处原调用及合成上下文。保留机扫首拒，依 28B 并列人工排除两项文件操作嫌疑。未更改扫描器，未重跑原扫描、诊断或主件 [C01][C07][C08][C09][C17]。

## 4 交接边界
原保管方仍须逐项认证模型级通过凭据、分颗封存清单和成员、与正式 B 同源、最终场景和动作键及 U32 一致性、本颗 T1 完成且可用、独立读口及验收和本次放行与访问条件 [C02][C18]。
大幅生产终态本范围未证，T3 不等曲线。合成检查不证明实物齐备，未产生实际授权 [C02][C18]。

## 5 前提与命令记录
原底单、首扫全文及诊断仍在原位，本次人工补列后续命令和文件角色 [C07][C08][C09][C17][C19][C20][C21]。底单为本会话可见命令的规范化记录，非会话存档全量扫描。未覆盖系统调用或后续文证工具内部行为 [C07][C17][C19]。
本件只交本机行政证据，未接站或读取研究材料。未核实项不作文件不存在的判断，实际读取另单 [C01][C02][C17]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_RECEIPT_CHECK_28B.md | 89f9ca488ff25ebc3fafd6839763c7249b3c70a6f616b5e477b5e56fb31e96b2
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_ENGINEERING_WOMD_28A.md | c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\ad2_join.py | 739ae52ed738d84f5a3231ec5b1ee8feac35796f721293b6f3c3a1b1af0b464a
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\fixtures.py | 094ca778c9ecce2fa8c7379a471e32ac70cec880f47d868bd7d4c0715403e778
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\acceptance.plan | 723362689fa16154dfdc5569d0dab31eeb0d0b8e238f1c829416de9d95b899ee
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\records\cases.post | da18d8e79d6ff931842baa5058bb064c1592b5877189f4bd51d39df270bda81d
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\records\scan.post | dd61a23d65421e804935a52f50894af70f24f445eb8e59844eb87f7ad1838ba6
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\scan.py | 63794f14270093d836ba4c329c21dc68fb5cbf783b966199d38d5cf45a9d3e3d
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\records\diagnose.post | fedc86d288aa49d53d23c0168fe2e64bee0f4e73f8e11e7d32febad9dc7b12b8
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ad2_pause28.json | a0011e775b86d0a7feb09311eee250e033c8345fc0722b979c158dea107a497b
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\records\step0b.pre | 53e0c1f8e8493ed92a633fa1f0b0df5b1ed22a2f9295a120743f6ac16d5cb2b9
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\records\step0b.post | 01d8d966056542c5448c8c6e5d735ee66fb89ef14026f5f854fd4491a5ea7878
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\step0b.py | e7a9d756fa12cbc14aef33cbbd47ce12b74f832731b166351b5ee529a5796100
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\step0b.plan | cefa4aaa4e539c2905f42d528a4b1962fdf5d437a127a5671fa6a7699d8f93d0
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\records\cases.pre | d12907e17ae1f61e344e35695bd7b7506f44de83a976e18e417db426b4a2a64a
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\scan.plan | edb207cadc5f4e1e528e22031adc3c9a1ceac45c667c4f875b9b3ed02866d90b
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\records\tail28b.tsv | 10a505ef12a3d86af3d57019311cafbd26d5a59f7ff925b1a58704c212aed493
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\aux_d_28.json | 463446203888f57b2731e6cd50d1796c1d451773fb73b94345dfd7ee81b640cf
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\records\operations.tsv | d21639a9d61093033a02f0e492de6436dbe4bfa20d531f9a42f8de285e3b1a74
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\diagnose.py | 4fda2fa4c84f6fc708783eb52c89756b60d80c380899206c9b92dc123d250636
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\records\scan.pre | 8be0fb79c3b86f266c882b0dbbcf19d5aa64c0bfdd76ebe3d98ac32acac61e19
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C28 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\ad2_join.py | 10 | contains "SEEDS = ("
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\ad2_join.py | 103 | contains "needed = set(SEEDS)"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\ad2_join.py | 112 | contains "needed.remove(g.seed)"
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\ad2_join.py | 108 | contains "type(g.seed) is not str or g.seed not in needed"
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\ad2_join.py | 119 | contains "remaining = {(s, m, i) for s in SEEDS for m, i in ARMS}"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\ad2_join.py | 125 | contains "key = (p.seed, p.method, p.index)"
C37 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\ad2_join.py | 126 | contains "not all(type(k) is str for k in key) or key not in remaining"
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\ad2_join.py | 128 | contains "remaining.remove(key)"
C39 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_ad2_pc28\ad2_join.py | 129 | contains "tag = ":".join(key)"
```
