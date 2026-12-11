# CL788 r5 与 I1–I3 验收计划

Tier 1 - 错验会把固定置换现象归给错误机制，或使正式账本绕过原验收。用替身和四窗原始证据复核。
Action: none

先用本机 `test_rehearsal_r5.py` 验证实现。实机只使用原四窗、原控制回执、种子 20261007 的原末轮和同一指定 MIG [C01][C02][C03][C04]。

| 项 | 值及依据 | 正对照 | 单处变化对照 |
| --- | --- | --- | --- |
| R5 控制入场 [C01][C04] | 仅固定置换超线时可生产，T5 原门及输入回执均核对。 | 原 T5 通过、固定置换超线的替身 hold。 | 将一行 T5 概率差改为 2e−6。 |
| R5 账本头 [C01][C04][C05] | 两种账本绑定同一控制原始字节及摘要，保持 hold 和逐项内容。 | 替身正式账本把原回执含换行保留。 | 改一个控制文件字节，摘要门拒绝。 |
| I1 生产源码 [C02] | 在 142 复算绑定模型的摘要，查绑定数据集排序段。 | 对两个路径复算等于开训绑定。 | 同名未打补丁数据集有不同摘要。 |
| I2 成因 [C01][C04] | 对相同 4 窗和每窗 4 个置换，在诊断模型内同步重排槽位置参数。16 次都不超过 1e−3 m 且 Top-1 相同，支持位置参数足以解释本轮差异；仍有超线则查字段和其他依赖。 | 含槽位置参数的替身，重排后 16 次通过。 | 同一输入置换而不重排位置参数，产生原控制超线。 |
| I3 槽序 [C02][C04] | 对 S0 与每个 D/R 枚举所有已占用非目标有序槽对，另将所有候选与槽 31 比较。用历史锚帧 XY、无效哨兵 1e10。 | 排列不减且无效对象在末尾。 | 只把第 1 槽的锚帧距离增加到超过第 2 槽。 |

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_03_CL788_PERMUTATION_HOLD.md | cf6226c8dbcd112d4a0c9dcf442a9791c33d807f0f19ace1b2a028dddcc98abd
C02 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_04_CL788_I1_I3_SCOPE.md | 3461fa4777a7de7fe6326ebe02087cf57c8f6c06bc3146db98f38561230ff777
C03 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r5.txt | 5d87e52a72f648e2e99ea97cc4cc8a953c393ee15af461c5305407e22ac89a8a
C04 | sha | cl788_wayformer_ledger_stage_b/code/test_rehearsal_r5.py | f0e0f881e21cb85932eb8f3f012343166c9fdcda4327d6097b454e50ebbb275a
C05 | sha | cl788_wayformer_ledger_stage_b/records/RUN_STAGE_B_R4_TO_R5.diff | 10fc5eeebdefb5d33d3e5d4bc970b37087dd29f041bd1ce6f657bb5a76928d28
C06 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_174_SUMMARY_RAW.txt | f1cbfd14b0c49fb07ba34eae399ed875273dce5309885a3c510501722b65ff9f
```
