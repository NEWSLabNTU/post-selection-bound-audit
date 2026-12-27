# 事先页补页 01｜MTR WOMD 低速分组次要分析：采用 Codex 读前意见里的读法

Tier 1 - 这是次要分析的读法；写错了，论文会把“两组各自的带”误读成“两组有差别”；恢复途径：06 开标签之前都能再改，之后照实际时序披露 [N01]。
Action: none
写于 2026-12-26 16:44，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 统筹 [N01]。本件补充事先页，不替换它；两处不一致的地方以本件为准 [C01][N01]。
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md 本件是它的补页，原页其余部分仍然有效 [N01]

## 一　为什么补

- Codex 主线总表的读前意见和统筹的读前记录都写在 06 开标签之前 [C02][C03][C06]。两份我逐条核过，接受 [N02]。
- 我原页读法表的第一行，用“D0 的带在零以上、D1 的带含零”来支持“优势落在静止窗上” [C04]。这一步推不出来：一条带离开零、另一条含零，不等于两组之间有差别 [N02]。这是我原页的错 [N02]。
- 原页第 4 项已经要报 D0 减 D1，但读法表没有用它 [C05][N02]。

## 二　改定的内容

1. **叫法。** 主分组的两组叫“最低三层”和“其余七层”，不先叫静止与行驶；MTR 的切点还没有算，最低三层是不是静止要看切点 [C07][N02]。固定口径（速度小于 0.05 米每秒）那一组才叫近静止 [C07][N02]。两套分组都报窗数；两套结论不一致就写“依赖分组” [C07][N02]。
2. **组间差。** 记 I 为 D0 减 D1，同一批抽号里先各自求组内均值再相减，带取同一套分位 [C08][N02]。带的端点不相减 [C06][N02]。
3. **全窗分解。** 全窗的 S 减带门整段修正，等于最低三层的占比乘 D0，加其余七层的占比乘 D1；两项各报贡献 [C08][N02]。
4. **回退对照。** 带门整段修正在最低三层退回校准、其余照旧，记 R 为全窗上 S 减它的均值 [C09][N02]。R 等于最低三层占比乘该组 S 相对校准的均值，加其余七层占比乘 D1；计算时用这条等式核一遍 [C09][N02]。
5. **各臂的起点。** 首读记录里各臂存的是总量，先减去校准那一列，再谈增量；回退是把增量置零 [C10][N02]。
6. **可用的颗数。** 照首读的正式可用名单。两颗以上可用才给合并值；剩一颗就列单颗并写明；次要分析不改首读的颗数安排 [C11][N02]。

## 三　替换后的读法表

| 结果 | 论文可以写的 |
|---|---|
| D0 的带与 I 的带都在零以上 | 最低三层上替换相对带门整段修正有正差，而且强于其余七层 [N02] |
| D0 的带在零以上，I 的带含零 | 最低三层有正差；两组有没有差别没有分清 [N02] |
| I 的带在零以下 | 排序相反 [N02] |
| D0 的带含零 | 已读两格上的样子在第三格没有确立；带全在零以下才叫相反 [N02] |
| 最低三层里带门整段修正相对校准的带在零以下 | 这一组里修正净受损 [N02] |
| 最低三层里 S 相对校准的带在零以上 | 这一组里替换净改善；与上一行可以同时成立，两行分开写，不互相归因 [N02] |
| R 的带在零以上 | 加了回退规则，替换仍然领先这一条对照 [N02] |
| R 的带含零 | 没有分清 [N02] |
| R 的带在零以下 | 加了回退规则的修正更好 [N02] |

- D1 的带含零，不写“优势都在最低三层” [N02]。
- 三格合写的条件：已读两格按同样的两套分组补出 D0、D1、I、R 以后，三格都是第一行的结果，才写三个模型上排序相同；同时写明前两格是事后分析、第三格的读法写在开标签之前 [C12][N02]。
- 三格用的是同一批场景，新模型上重现不算在新场景上重现 [C12][N02]。

## 四　不变的

- 对象、两套分组的定义、重抽表、各臂、中段与高段只作描述，都照原页 [C01][N01]。
- 登记的终点、首读的程序和顺序、标签的读取，一概不动 [C01][N01]。

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62
C02 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\OPINION_STATIONARY_MTR_WOMD_20261226.md | 756a2cafd6838b2f634359d4970af5347655dea19d76663b6939d19170942420
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NOTE_COORD_STATIONARY_BEFORE_06_20261226.md | efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402
C04 | line | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | 27 | contains "D0 的带在零以上，D1 的带含零"
C05 | line | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | 19 | contains "D0 减 D1，同一批抽号"
C06 | line | T5\cl_mainline_coord_resume_20261226\takeover\NOTE_COORD_STATIONARY_BEFORE_06_20261226.md | 5 | contains "此刻统筹未给 06 起跑令，尚未开标签"
C07 | line | T5\cl_mainline_private_20261226\review_stationary_20261226\OPINION_STATIONARY_MTR_WOMD_20261226.md | 14 | contains "两种口径结论分歧就写“依赖分组”"
C08 | line | T5\cl_mainline_private_20261226\review_stationary_20261226\OPINION_STATIONARY_MTR_WOMD_20261226.md | 22 | contains "按同一抽号直接作差"
C09 | line | T5\cl_mainline_private_20261226\review_stationary_20261226\OPINION_STATIONARY_MTR_WOMD_20261226.md | 25 | contains "CG 低层返回校准，余窗和拟合原样"
C10 | line | T5\cl_mainline_private_20261226\review_stationary_20261226\OPINION_STATIONARY_MTR_WOMD_20261226.md | 53 | contains "先减 baseline"
C11 | line | T5\cl_mainline_private_20261226\review_stationary_20261226\OPINION_STATIONARY_MTR_WOMD_20261226.md | 16 | contains "至少两颗可用才给合并"
C12 | line | T5\cl_mainline_private_20261226\review_stationary_20261226\OPINION_STATIONARY_MTR_WOMD_20261226.md | 29 | contains "三格都支持低层正且更强"
N01 | nocode | 本件的定级、收件、与原页的关系
N02 | nocode | 我核过以后接受的读法与我自己的判断
```
