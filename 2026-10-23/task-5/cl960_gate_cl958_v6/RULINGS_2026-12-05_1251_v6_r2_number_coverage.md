# 裁定记录：v6 r2 的数字覆盖漏洞（负责人 2026-12-05 12:51）

级别 1 - 写错的代价是修订范围与裁定不符；恢复途径是对照负责人在会话「防错架构」里的原消息重核。
Action: none
写于 2026-12-05 12:53，会话「防错架构」。所涉对象是复核记录 [C01] 与统筹的重现用例 [C02][C03]。

## 裁定的内容（负责人原话，逐字）

R1 “先不启用。统筹「科研（2）」在 r2 上重现了一个漏洞，用例与回执在 T5\cl961_keyan2_v6_r2_probe（u8、u9）：”
R2 “一句里有两个以上的数时，只要其中一个绑了 value 声明，其余的数不受检查。”
R3 ““带为 0.110 至 1.780 [C01]”只绑下端，错的上端 1.780 通过；再加一个无出处的 0.95 也通过。”
R4 “来源是 CL958 的 P2 按句触发、不按数触发。”
R5 “请出补充：范围内句子里每个触发的数都须对上该句某条 value 声明的写出值，或由 nonvalue 点名豁免。”
R6 “只改这一处；你加用例复核后再来请启用。”

## 审查方补充（待确认）

- 审查方在 r2 上原样复现了两个用例，两份回执都是 PASS [C04][C05]。
- 这是审查方 CL958 规格的错：P2 写成“含小数或百分数的句子须带 value 标签”，按句而不按数；r2 复核时审查方的用例每句只有一个数，没有覆盖到。

```claims
C01 | sha | T5\cl960_gate_cl958_v6\GATE_CL960_CL958_R2_REVIEW.md | 43e292145d35cdc817783a72101a181b6e077952e2406be973ef446478a0b622
C02 | sha | T5\cl961_keyan2_v6_r2_probe\u8.md | 9f9f365a65a1819d83d28b3f8de4df24905b6736d13938cdf366b325d7de62b3
C03 | sha | T5\cl961_keyan2_v6_r2_probe\u9.md | d21f85764ecf4a2667a6c606b61bc72cc758887eeddc5e45a1144419581dcfe6
C04 | output | T5\cl960_gate_cl958_v6\probe_u8u9\CLAIMS_u8.txt | regex ^RESULT: PASS$ | exactly 1
C05 | output | T5\cl960_gate_cl958_v6\probe_u8u9\CLAIMS_u9.txt | regex ^RESULT: PASS$ | exactly 1
```
