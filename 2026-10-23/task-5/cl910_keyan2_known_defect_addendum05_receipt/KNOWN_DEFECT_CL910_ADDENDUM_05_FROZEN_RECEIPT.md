# 已知缺陷说明 CL910：补充说明 05 冻结件旁的提交检查回执是 REFUSE

级别 1 - 一份说明文件；写错的代价是以后的会话在第 0 步对冻结件的身份判断有误，可由重算摘要改正。本件不改冻结件的任何字节，不放行任何运行或真值读取。
Action: none
写于 2026-12-04 22:35（UTC+08:00），统筹会话「科研（2）」。由审查会话「模态翻转做强」12-04 22:21 提出，负责人转达。在 skills 发布 `T5\cl635_skills_release_active` 下写成。[N01]

## 1 缺陷

冻结件 [C01] 同目录的回执 [C02] 末行是 RESULT: REFUSE，旗标 3 条；22 条核对声明全部 MATCH。执行方第 0 步“回执末行为 PASS”的检查在这份文件上会不过。[N01]

三条旗标都落在冻结件自己新增或继承的状态行上，不在登记的定义、读法或核对里：[N01]

1. 冻结说明一段引用了候选稿 r3 的摘要，没有带声明标签 [C03]。
2. 同一段提到行号，没有带声明标签 [C03]。
3. 继承自 r3 的“写于”一行带着已填好的时刻；r3 过检查时这是占位符，由检查填入 [C04]。

## 2 成因

冻结件是统筹用脚本从 r3 生成的：新标题、一段冻结说明、一行保留的原抬头，其后与 r3 逐字节相同。统筹在生成之后对它跑了一次提交检查，检查按规则拒绝并在旁边留下了回执；设备端不能删除文件。这次检查本来不该跑：冻结件不是派发，它的依据是 r3 已过检查加逐字节相同。这是统筹的操作失误，记在这里。[N01]

## 3 以后的会话在第 0 步怎么引用

对补充说明 05 的冻结件，第 0 步用下面四项代替“回执末行为 PASS”：[N01]

1. 冻结件的摘要等于 [C01]。
2. 候选稿 r3 的摘要等于 [C05]，r3 自己的回执 [C06] 末行为 PASS。
3. 冻结件自第 6 行起与 r3 自第 2 行起逐字节相同（统筹写本件时在设备上用 `cmp` 核过；冻结件 111 行，r3 107 行）[C01][C05]。
4. 冻结件的字节已随登记仓库的提交 6a6fee3b161025b028008cfd17b1e3690ae2cca1 推送，推送脚本的报告 [C07] 记有新克隆的字节核对通过。

四项都成立时，冻结件的身份成立，REFUSE 回执不构成停止理由。任何一项不成立，停下报告。[N01]

## 4 不做的

不改冻结件，不重出冻结件，不重推。回执文件原样留着。[N01]

```claims
C01 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
C02 | sha | T5\cl909_keyan2_womd_addendum05_freeze\CLAIMS_WOMD_REGISTRATION_ADDENDUM_05_FROZEN.txt | 45517d15586457c7b9edb9960855de22b778b08a82d99f7d675885f31b57b31a
C03 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 3 | contains "冻结于 2026-12-04 22:09"
C04 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 9 | contains "写于 2026-12-04 22:07"
C05 | sha | T5\cl908_keyan2_womd_addendum05_candidate_r3\WOMD_REGISTRATION_ADDENDUM_05_CANDIDATE_r3.md | 3087d01e943f7f8071d51feddbc487565277abd29fe58ec5c06114e7d16a8c98
C06 | sha | T5\cl908_keyan2_womd_addendum05_candidate_r3\CLAIMS_WOMD_REGISTRATION_ADDENDUM_05_CANDIDATE_r3.txt | 76f56a7622975bf32f657c82ef7216d27e4388449bc904e283184a2827ffaae0
C07 | sha | T5\cl909_keyan2_womd_addendum05_freeze\REPORT_CL909_PUSH.md | 44689935036e3f00b3eb523d29c88396c965d14ab01e804a36a1f1ea8dbdd094
N01 | nocode | 缺陷的描述、成因、替代的第 0 步检查与不做清单；所引的文件各有 C 声明
```
