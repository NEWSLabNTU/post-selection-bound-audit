# 设计页第四版补充 01：加的那一项留存，负责人已定“存”

Tier 3 - 若这里记错，机制读取会少存或错存一样读后补不了的东西；恢复途径：本件不批读取，放行之前都能改 [N01]。
Action: none
写于 2026-12-26 11:54，主线总表（二）（Claude 对话）。收件：统筹，转科研（11）[N01]。本件只补设计页第四版第三节口径里待定的那一条，第四版其余各处不变 [C01][C02]。

## 一　负责人的话

- 原话：“存”。时刻记在原话记录件第 1 行 [C03][C04]。
- 他针对的是第四版里写明待他一句话的那一条 [C02]。这一条从现在起生效，不再待定 [N02]。

## 二　存什么

- 四格、每颗、每个外折、每条臂：选中的参数，和选它时用的内折效用 [C02]。
- 没有自己的内折效用的臂，存程序实际算出的那几样，并写明它没有效用 [C05]。
- 这些是首读程序本来就算的量。机制读取重算旧臂时会再算出来，存下即可，不多读真值 [C02]。
- 保护：与标签同级，留在主机；DenseTNT 的进受限文件夹 [C02]。

## 三　存下以后做什么

- NDPNet、DenseTNT、Wayformer 三格的“S 减按内折效用选出的直接修正”，用已存的逐窗增量和这次存下的效用算，不再读真值 [N02]。
- 选臂的规矩不变：每颗每个外折取内折效用最高的一条，并列按既定次序 [C06]。
- 这一行属于事后描述，不是登记结果 [N02]。

## 四　给验收计划加一行性质

| 性质 | 它护的是什么 | 该失败的例子 |
|---|---|---|
| 存下的效用就是程序选参时用的那一个：拿存下的效用重新选一遍，选中的参数与程序选中的逐折相同。AutoBot 另有一条：存下的效用与它首读记录里已存的效用相同 [N03] | 存的不是别的量 | 存成外折上的效用；存成另一条臂的效用 |

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r4.md 本件是它的补充，第四版仍是现行版 [N01]

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r4.md | 4024e2025d690f20cc18be036ceccb7a4154bfef855905760e6b832c534c1bed
C02 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r4.md | 63 | contains "加的一项留存，待负责人一句话"
C03 | line | T5\cl_mainline_owner_20261226\OWNER_STORE_INNER_UTILITY_1154_20261226.txt | 3 | contains "存"
C04 | line | T5\cl_mainline_owner_20261226\OWNER_STORE_INNER_UTILITY_1154_20261226.txt | 1 | contains "2026-12-26 11:54"
C05 | line | T5\cl_mainline_round_20261226\NOTE_TO_COORDINATOR_NUPLAN_READING_NULL_AND_FSTAT_20261226.md | 62 | contains "M1 和 N6-1se 没有自己的效用"
C06 | line | T5\cl_mainline_round_20261226\NOTE_TO_COORDINATOR_NUPLAN_READING_NULL_AND_FSTAT_20261226.md | 61 | contains "每颗每个外折取内折效用最高的一条"
N01 | nocode | 本件的定级、收件与范围
N02 | nocode | 这一条生效以后的用法；属于事后描述
N03 | nocode | 加的一行性质；检查由执行方写
```
