# Wayformer WOMD · CPU28 安装版本补核

Tier 1 - 若把冷装交接当作已加载写端的凭据，会误判三颗提交的来源。保留原记录，分开认定静态规则与实用版本 [C1][C2]。
Action: none

## 差异与结论

**1　抄录缺口已补。** 本次仅依续单取 C2912 指定的 cpu28 下原软件和 C2913、C2914 两份既有摘录，三个路径和三个 SHA-256 均与续单相符。原第四节停报、首错及原件保留。本件只补安装身份。#9767 能支持当时的冷装交接，不能单独证明后来实际加载了同一写端 [C1][C3][C4][C5]。

**2　按来源分层。** 下列行号为 records/static.txt 各行首的原件编号与行号 [C5]。

- C2912 第 4–19 行限制主机、账号、目录、占用与解释器身份。第 15 行对已有 .entry27 作目录及非链接测试，该行没有逐项比对 81 件。第 22–31 行指定安装器字节并核其摘要，以隔离的解释器将内嵌安装包和两个固定参数交给安装器，随后要求打印 MANIFEST.json、prepared.json 两摘要及准备记录。仅核外层文本，未展开内嵌包，未把参数顺序推定为回传的两摘要 [C4][C5]。
- C2913 第 2–5 行摘记 #9763 准备、#9767 退 0、原 .entry27 的 81 件通过且 issued=false，另记 #9771、#9772 派发和受理。81 件通过的依据限于原交接。第 6–7 行的旧汇总接收也没有单列实装清单与各颗入账的对照 [C5]。
- C2914 第 365–369 行显示订单范围带有 run、prepared、manifest、receiver 和 handler，确认代码只摘到辅助函数。第 198–200、313–320、97–102 行可定位写端登记成员、对约简成员和提交核符、合并入口按成员摘要核回的代码。上述字段和代码约束均无法给出当次实际取值 [C5]。

**3　第一项独立缺证。** 原 241 保管岗的 #9767 行政记录须能把当次准备回执与安装清单的完整身份连到原入口清单及写端成员。现有摘录未带回这一对身份。随后才可与 #9771、#9772 同单受理时真正采用的版本逐值核对。即使两者相符，06、07、08 各自的提交成员及写端关系仍须独立凭据。本次未证不代表不符，也未判断原岗是否另存。若需继续，应由统筹另列原岗原有行政绑定的最小核对范围，只回核符状态和缺项。未从本单取得现场、重发或新接收权限。原噪声及其他停点保持 [C1][C2][C5][C10][C11]。

## 第 0 步、验收计划与前提

- 按第 07 版 research-core、research-analysis 及核对纪律 v4。续单与旁证正文摘要、末行 PASS、15 条旁证逐行匹配，未见与本次派发理由相冲突的记录。15 条比的是回执文本，仅三项任务原件实际按路径核字节。并行令及其回执沿用，未重做旧清点 [C1][C2][C5][C9][C10][C11]。
- 先存计划和核对程序，再运行本机文本核对一次，实退 0，程序前后摘要一致。C3 记范围、前提、命令和成立与不成立的情形，C4 为程序，C5 为比对原始输出。长编码行仅留长度，摘要在节选中以同值代号显示，不按片段配对。未执行安装器，未接站，未开原实物日志、研究件或候补项。所缺实证见第 3 项，不据此查目录 [C3][C4][C5][C7]。
- 本岗自有会话扫描见 C6–C8。底单 14357–14434 行，11 次工具输入。14365、14372 为第 0 步，14401、14408 支撑第 1–3 项。14426 因扫描脚本内含匹配样式被自动标前提，实际分类为工具。29 处词法命中中两处为帮助函数字符串替换，其余 27 处为扫描式自身。未执行这些动作。底单不展开会话内函数，实际读入为上述指令与纪律、C2912–C2914、本岗会话及本轮工具和输出。扫描尾段后只有文证整理、核门与交接核验，写入限 close_cpu28。无远端命令 [C6][C7][C8][C9]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_CPU28_PATH_PC_20261228.md | 604ee499ff3ab595d39c66cf93ca132c2dc32a7d503f59d2872dede9beafd450
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_CPU28_PATH_PC_20261228.txt | 113e240311fa2431becaab1eb005ca023196de55af64ee463ed089c770994cc8
C3 | sha | T5\cl1328_wf_origin\pc_receipt_trace_1228\close_cpu28\scope.txt | 19971f2f95267c1be7e47085814bf4218887e75304b2c32167f8f2202fd13132
C4 | sha | T5\cl1328_wf_origin\pc_receipt_trace_1228\close_cpu28\check_cpu28.py | b2c56ac8317830835bc32d865b1d4b94961292c5daffb928ce39e7d9d2bb121e
C5 | sha | T5\cl1328_wf_origin\pc_receipt_trace_1228\close_cpu28\records\static.txt | efcd0a8c3f9730d32be28a5a71117aebb6a68ba9f6f984a011ac96cbfce148e3
C6 | sha | T5\cl1328_wf_origin\pc_receipt_trace_1228\close_cpu28\scan_cpu28.py | 22573c06002129d2f127ebf8c5cc9d7c43d85ab0fa848d50e065fe101e9b28f3
C7 | sha | T5\cl1328_wf_origin\pc_receipt_trace_1228\close_cpu28\records\calls.tsv | c8dae07ea3d5a9b797691fa077be512331f4c67d475d0ffaada78e82468b917f
C8 | sha | T5\cl1328_wf_origin\pc_receipt_trace_1228\close_cpu28\records\scan.txt | ac24bfa4e3f2601526f0782f6c838bc90641e4001418a8f72fa1e73f02c70343
C9 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
```
