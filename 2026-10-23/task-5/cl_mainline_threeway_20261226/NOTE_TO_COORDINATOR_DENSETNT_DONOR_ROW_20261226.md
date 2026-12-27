# 给统筹：取回 DenseTNT 的“全部窗，S 减借菜单”一行

Tier 1 - 取错行或带出别的内容，第三项审计的主表会填错，或受限数外流；恢复途径：原文件只读不动，能重取 [N01]。
Action: read-only
写于 2026-12-26 21:51，主线总表（二）（Claude 对话）。收件：Codex 统筹，经它交原保管端科研（11）[N01]。**负责人转发本件，就是放行这一次取回；没有转发，不要执行** [N01]。

## 一　为什么取

- 负责人的话：先看能不能用实验解释第四个为什么缺，解释不了再取回 [C01]。我回原程序查过：四个模型是同一个程序算的 [C02][C03]，DenseTNT 的这一行已经算好，写进了受限文件，没有打印 [C04][C05]。缺的原因是保管，不是现象，没有可做的实验 [N02]。
- 作用：第三项审计的主表写四个模型，不用解释为什么少一个 [N02]。不花机时，不读真值 [N02]。

## 二　取什么

1. 241 上的文件 `/home/thsxw/cl1329_b2_01/item4run03/out/densetnt/item4_densetnt.txt` [C05]。先核权限 600、16,937 字节，摘要与文末 [C04] 那一行所引的运行记录逐字相同 [C04][C05]。不符就停 [N01]。
2. 找以 `I4_SMINUS DenseTNT all Sdonor` 开头的行。要找到一行，不多不少；取它的 diff 与 A95 [C03][N01]。
3. 同时核对支持：同一文件里全部窗的行写着 n=5858 [N01]。
4. 交负责人本人，单行 [N01]。不进统筹的回执、台账、日志、派发，也不进给别的会话的文件 [N01]。回执里写取到与否、行数、摘要是否相符，不写数和正负 [N01]。
5. 文件其余各行不看、不转述 [N01]。不改权限，不复制到别处 [N01]。

我对这一行的估计已在取回之前封存 [N01]。

```claims
C01 | line | T5\cl_mainline_owner_20261226\OWNER_CLAIM_DENSETNT_ROW_AND_MTR_ROW_2142_20261226.txt | 3 | contains "如果解释不了再取回"
C02 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 70 | contains "MODELS = ('NDPNet', 'DenseTNT', 'AutoBot', 'Wayformer')"
C03 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 831 | contains "I4_SMINUS"
C04 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 569 | contains "sha256 1a86f225e609a3dd1bf6a1971b7aac9803495f63fd141ab35a54540dfbce28ec"
C05 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 572 | contains "F /home/thsxw/cl1329_b2_01/item4run03/out/densetnt/item4_densetnt.txt 600 16937"
N01 | nocode | 本件的定级、收件、放行方式与取回的规矩
N02 | nocode | 我的科学判断
```
