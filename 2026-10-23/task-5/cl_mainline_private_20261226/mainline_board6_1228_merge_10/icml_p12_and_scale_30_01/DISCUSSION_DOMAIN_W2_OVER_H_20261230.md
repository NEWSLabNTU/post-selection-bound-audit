# 读前讨论稿　Wayformer 与 MTR 的跨域预测

Tier 1 - 若混用校准起点和原生起点，可能把共同校准的变化归给对象选择。可以回到两域已交均值复核。[C01][C02][C15][C16]
Action: none

供本人讨论。承接原讨论稿第四节的毫米预测，另列本次提出的占比预测，两个尺度同时报告，不按结果挑尺度。没有改登记或放行读数。下列数为已交汇总的再计算，未开逐窗数据。[C01][C04][C09][C15][C16]

## 问题和参照

**预测。** 对 Wayformer、MTR 分别预计，nuPlan 留出上 S 相对 N6 的全窗平均改善占原生单换事后上界的比例，高于各自 WOMD 的同口径比例。方向从已见的 AutoBot 提出，不把 AutoBot 当验证格。论文主对照仍为独立选参 CG(F0)，本预测沿两个数据集已有共同读数的 N6 提出。[C01][C04][C09][C12]

| WOMD 全窗 | S−N6，mm | 事后上界 H，mm | 比值，约 | 依据 |
|---|---:|---:|---:|---|
| Wayformer | 1.445 | 44.172 | 3.271% | [C01][C16] |
| MTR | 0.591 | 41.234 | 1.433% | [C01][C16] |

分子和分母按各自域的原聚合分开求平均，再相除，不平均逐窗比值。以同支持、同起点和正分母为前提。表中参照按印刷精度，不用三位小数裁决极小差距。有全精度时同源替换。毫米差的预测原样留档，若仅份额增大，论文只写相对份额。[C01][C09][C16]

## 哪句话会被推翻

- 两格点差都向上，只算所测配置的方向复现。任一格为负就不符合两格都提高的点预测，恰为零也不算提高。另行判断区间，含零写未分出。若要说两格差异均得到支持，须两格对应跨域差的下端都在零以上。没有直接区间便只报点值。[C01][C09]
- 若原授权与留存容许，跨域差的重抽应保留同域各臂与上界配对，WOMD 按场景，nuPlan 沿原车日和录制聚合，同域同批模型使用相同抽样单元。无效分母不换抽号或补零，不据不完整的抽次判正。两模型共用录制，训练和评价流程亦随数据集改变。即使都同向也不单独识别数据集成因。[C01][C04][C09]
- 先看 S、N6、共同校准各自相对原生的改善，再看 S、N6 相对校准的额外改善。只对 N6 成立时限于该对照；CG 的结果独立报告。[C01][C04][C09][C12]

## 已见的动机，非验证结果

AutoBot 的 H 在 WOMD 和 nuPlan 留出为 75.106 和 64.377 mm。下表都是改善除以各自 H。旧汇总仅补 nuPlan 的校准和 H，W1、W2、W4 已与唯一总表交叉核对。[C01][C02][C15][C16]

| 从哪里起算 | WOMD | nuPlan 留出 | 后者减前者，百分点 | 依据 |
|---|---:|---:|---:|---|
| 校准相对原生 | 8.70% | 22.16% | +13.45 | [C16] |
| S 相对校准 | 22.12% | 9.82% | −12.30 | [C16] |
| N6 相对校准 | 20.51% | 3.93% | −16.58 | [C16] |
| S 相对原生 | 30.82% | 31.98% | +1.16 | [C16] |
| N6 相对原生 | 29.21% | 26.09% | −3.13 | [C16] |
| S 减 N6 | 1.61% | 5.89% | +4.28 | [C16] |

各格按未截断的中间值计算，再逐项舍入。共同校准改变两臂分项叙述，在二者作差时抵消。点值支持相对差扩大，不能据此把原因归给 N6 单方或数据集本身。按毫米，从原生起算两臂改善均较小，分别少 2.563 和 5.148 mm。[C15][C16]

复算用 [本机脚本](recheck.py) 与 [原输出](records/recheck.txt)。输出末段的时间算术单列，按本轮提供的计时与补充 03 的历史模拟计时分别换算，不能推定现场工期。未做任何云端复测。[C03][C15][C16]

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r5.md 仅用于追溯 nuPlan 校准与原生单换上界，主表仍沿第七版。[C01][C02]

```claims
C01 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C02 | sha | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506
C03 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C04 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5
C09 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_policy_bounds_30_02\POLICY_BOUNDS_AND_DOMAIN_20261230_r2.md | 48b1bc34c5bb3c2e16ae44076ab9d4d54048be758f168064bec12fe2505e5263
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C15 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_p12_and_scale_30_01\recheck.py | 42b2743e484f1b73bfe83b58b72f85acd1e39ff371a4d930efe2411a4f887aa2
C16 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_p12_and_scale_30_01\records\recheck.txt | 69694ad5f75105e62f15c1605741ada0ce3e4ac44cd4c923da3222332f42830a
```
