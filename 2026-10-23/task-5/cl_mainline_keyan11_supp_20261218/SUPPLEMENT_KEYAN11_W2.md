# 给科研（11）的补充指令｜换对象的净收益出现在哪些窗口

Tier 3 - 保护既有一次性读取和冻结口径。补充量有问题就留缺，不补开数据。
Action: none
Kind: supplement

CL635 · v6。供科研（11）接续，以下为主线总表复核与 Fable 评议合并后的取舍。[C19] 65–135 [C20] 7–53

**优先取得第三个模型的正式论文数字。** DenseTNT、MTR 谁先满足原条件就先交谁，AutoBot 多对象留出并行。沿用原执行顺序、具名分工与服务器自主接续。以下工作并入现有读取准备和下一份 Markdown 交付，不单开实验，不等专项报告。[C01] 7–31 [C28] 8、45–57

## 一、后续正式读取优先同次补一个数

**请在下一次尚可接入的正式读取中，逐颗计算 S 实际出手窗口内的 W2 对全体净贡献，统一记作 D_A。** 先查现有同义量，能复用就不改读取器。没有现成量时，趁进程内同时持有原出手标志和配对差值时累加。原主表及其校验优先，描述量随原补表交付。新增量限这个加权和，未出手部分由原 W2 相减得到。[C02] 11–15 [C04] 25–33 [C06] 31–46 [C19] 98–106、135

- 沿用单次替换 S(F0)、同信息一次前向修正 N6、三秒首选 ADE，单位 mm。逐颗逐窗令 `D = ADE(N6) − ADE(S)`，正数表示 S 更好。A 取 S **实际执行合法替换**的原标志或已确认语义的动作行号。空菜单、非空弃权记 0，实际替换记 1，即使位移或收益恰好为 0。不能用“有候选”、赢了、位移非零或两臂同时出手反推 A。[C03] 5–15 [C04] 25–26 [C06] 39、44–46
- **每颗先算 `D_A = Σ wᵢ Aᵢ Dᵢ`，再按原规则合并。** 权重 w 在原合格全集上和为 1，保留未出手窗，不除以出手率。WOMD 先在同场景用各颗自己的 A 乘 D，再依过门规则合颗、等权平均场景。nuPlan 沿用各自原定的窗、录制、车日权重与合系统规则。保留原折、支持集及抑制规则。已核实全体弃权则贡献记 0，标志缺失则记 NA。[C02] 11–15 [C04] 31–33 [C06] 37–46
- `D_未出手 = W2 − D_A`。同流按原精度核两部分之和及已有出手计数。未出手时 S 回到校准 C，故这部分是 C 相对 N6 的净贡献，允许为负。若出手部分超过总量，说明其余窗拖累了净收益。若总量为正而出手部分不正，则优势由未出手窗提供。不能把出手贡献全归于选中了正确对象。[C06] 39 [C19] 98–106

| 模型与域 | 直接处理 |
|---|---|
| **DenseTNT、NDPNet WOMD** | 随各自获准的 T1、F0-29 做。优先核实出手标志是否与 W2 在同一处可用。在仍有逐窗差值时取出手标志，收表端只核汇总。K6、噪声及曲线均不加项。[C02] 15 [C16] 29–50 [C43] [C17] 122–123 [C27] 138–154 |
| **MTR WOMD** | 只用正式 F 的实际定选动作和配对差。单行 C 属于数值对照，不混入这里的校准 C。[C17] 122 [C18] 34–36 [C28] 55 |
| **Wayformer、MTR nuPlan** | 各自在原许可生效后的唯一连接内，优先复用已冻结的出手标志和同义贡献。不得新增连接或改变拟合。[C02] 15 [C18] 17–32 |
| **AutoBot 两域** | WOMD 补充说明 05 的 `C_A`、nuPlan 留出原 `C_x` 就是这项。直接引用已有带及逐颗结果。留出四项分解仍只随获准的 Q6 同次补齐。HP07 不计真实收益，单换和多对象分列。[C04] 25–33 [C05] 13 [C06] 39、50 [C07] 2–21 [C28] 51 |
| **Wayformer WOMD** | 首读已关闭。已收汇总有出手数，未查到 D_A 实值，留缺。仅由现有点值推出的可行范围跨零，不作实测或区间。不为此复开或借噪声读数补取。[C12] 44–56 [C13] 3 [C19] 100–104 [C24] 14 |

**已有结果可立即入表**，下列三列均为对全体的贡献，单位 mm。保留原精度计算及各自的带，显示值独立舍入。[C07] 8–9、19–21 [C08] 28 [C25] 38–40

| 模型与域 | W2 | S 出手部分 | S 未出手部分 |
|---|---:|---:|---:|
| AutoBot WOMD | +1.209 [C31] | +1.141 [C32] | +0.068 [C33] |
| AutoBot nuPlan 留出 | +3.794 [C34] | +3.465 [C35] | +0.329 [C36] |

这回答“优势出现在哪里”。只看出手窗也不能排除择时的作用。要进一步问“固定出手时机后，挑选哪个替换动作是否重要”，沿用 AutoBot 留出 S 对同窗全部合法替换等概率平均的 +7.076 mm 描述结果 [C37]。该量不移植到别的模型，也不把对象身份解释成因果机制。[C22] 10–13 [C19] 106

## 二、用旧汇总完成三臂排序、正反向贡献和事后对照

两格 WOMD 现在即可制表。后续模型沿用同一版式，逐颗和合并各一行，缺哪格留哪格。原 W2 和此前四个汇总 hS、hN、p、q 足够完成下面的运算。直接复用现有制表逻辑，勿给读取端再加字段。注意 paper24 中 N6_positive_mm 等三列取的是 **S 相对 N6 的差**，不要误标成 N6 自身相对校准的改善和损失。[C41][C42] [C14] 7–13、26–54 [C15] 7–31 [C19] 65–82 [C20] 7–22 [C21] 10、22

| 要回答的问题 | 按原未舍入点值计算 |
|---|---|
| 多取得多少改善，少承受多少损失 | 净少损失 b＝hN−hS，净多改善 a＝W2−b。保留正负号。 |
| 谁优于或劣于另两臂 | 在 C、N6、S 中，S 独优幅度 p，N6 独优 p−a，N6 独劣 q，S 独劣 q−b。均按距第二名的差对全体贡献，非胜负窗数。 |
| 净差背后抵消了多少 | 正向贡献 p＋q，反向损失幅度 p＋q−W2。两者之差还原 W2，和为逐颗逐窗绝对差的均值。 |
| 完美回退能否追平 | 事后逐窗取 C 与 N6 中较好者，S 相对它的优势 R＝W2−hN。R 不正不能证明 S 只会避错。 |

**解释保留三点。** AutoBot WOMD 的正反向贡献大幅抵消，种子构成有差异。Wayformer WOMD 三颗均多改善也多损失，平均优势不能完全归于减少有害修正。两格 R 均为负。以上分解仅作描述，原判读、区间和 Δ 原样保留。[C03] 9–19 [C12] 27–40 [C19] 38–82、110

已有按原权重汇总且大于 0 的出手率时，附表可列 p 除以出手率及 S 独劣幅度除以出手率，分母含所有出手记录。不能用同一办法把 W2 除以出手率。大位移与大收益分开，少数大赢家假设仍未定。附录可用原均值推算回退敏感性。若 N6 能挽回有害损失的 r 份额，却牺牲有益改善的 f 份额，则 S 的新优势为 W2−r·hN＋f·(W4＋hN)。两臂都按同一对份额回退时为 W2−r·b−f·a。这是代数情景，不训练新门控。[C19] 84–120 [C20] 38–53 [C29] 5–8、13–16

## 三、纠正两处解释

**噪声对照已有实证。** AutoBot WOMD 与 nuPlan 开发集均做过。WOMD 在场景独立假设、名义 98.75% 界下 [C38]，等次数的 0.1 m 单对象或全体共同平移所得至多为平均 H 的五分之一 [C39]，各检查点原赢家保留至少 80% 的相对跨种子迁移归一化超额 [C40]。将这两项放在事后 H 的讨论里，写明模型、域与扰动。大幅度曲线另作描述。Wayformer 首读不含相应噪声判读。[C08] 26 [C09] 1339–1349 [C10] 204–245 [C11] 166–168

前述证据削弱了“同次数小平移就足以产生同量事后收益”的解释。它没有检验决策前能否预测 S 与 N6 在每窗的胜负。不要把分歧直接归为噪声，也不要据此认定互补可兑现。数值复现误差、输入扰动和供体替身对照分开叙述。本次不增设噪声实验，原定噪声读取照原安排。[C08] 24–26 [C09] 1730–1753、1823–1824 [C12] 38 [C20] 36

**取消用 W4/W1 做架构归因。** 各模型合法菜单、出手频率、校准残差、拟合与门控不同，分母 W1 也不同。该比值至多作同一格的算术描述，不作跨模型证据或贡献归因。正文并列原生和校准两种基线、W4、W2、W1、原带与原判。不能凭两条边际带是否跨零认定模型差异。[C08] 24、33 [C12] 12–25、40 [C19] 20–36 [C23] 5–11 [C26] 7–11

## 四、交付从简

原有四项沿用原记录。新增的出手贡献跨模型汇总注明已知 AutoBot 与 Wayformer 结果及实际纳入时点。原来已经登记的指标保留原身份。**仅在现有权限与输出范围内同次做。** 若白名单、冻结字节或用途确需调整，只把最小差异并入该模型下一次原定送审。赶不上就留缺，主读按原版推进。仅补充量有缺口不挡主线，涉及原主量、身份或配对错误才按原规则处理。[C02] 7–15 [C24] 14 [C28] 17–19、31–32

下次交付在原表旁标明“沿用旧值／同次实得／仅已接入／缺值及原因”，优先报正式数字。不另办评审轮次，不回读封存件，不新增前向、标签连接、GPU 任务或本机看守。本文不变更任何原号、读权和具名受理职责。[C01] 20–31 [C28] 45–57

## 核验依据

```claims
C01 | sha | T5\cl1329_keyan11\TAKEOVER_KEYAN11_20261218.md | 69743323c3251086b982fbc47141d38c36c0e10fa888fed0338f13a28e916c5c
C02 | sha | T5\cl1320_keyan10\RECORD_CL1320.md | e6a3a4876757d332b40d30d588b7fed81555041869a8d77de346c561394398bc
C03 | sha | T5\cl1320_keyan10\OWNER_SECTION2.txt | bc4287382f3e7898c9f6e4d49e2da2e252a6a69cfc48f4c4db175ee67704b191
C04 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
C05 | sha | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\WOMD_REGISTRATION_ADDENDUM_05_ERRATUM_01_FROZEN.md | 2cc536e03e1240c8b570f2809c4ce9d61ed68aa11a04f193a1f45c091d467634
C06 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C07 | sha | T5\cl1303_keyan10_mainlines\paper\DISPLACEMENT.tsv | 3e143c5d0531f78a086a33db6bde472a6bb6c5a61458a3ddf4bc802c7fc22a75
C08 | sha | T5\cl990_keyan3_gate_cl989_womd_readings\GATE_CL990_CL989_WOMD_READINGS.md | 6ba417df52dc97cbfcbcb28e039fa274ffcb6fa6b513904770a676bb96856b51
C09 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C10 | sha | T5\cl1303_keyan10_mainlines\work\MEMO.md | 606c504a07ba05349765eea248754a378bedf10941e30e835cea3ba094e05631
C11 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C12 | sha | T5\cl_mainline_next_after1328_20261218\WAYFORMER_WOMD_FIRST_READ.md | 5f42b7040c21f25bc80d2d760c801eabd0b330f185c0b79b3f25084a6d3d8761
C13 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C14 | sha | T5\cl1323_keyan10\paper23.py | 7494b89d6367200de35b0c48620ae596f7eacdc001d3b33dddb8dbf66ff3df78
C15 | sha | T5\cl1324_keyan10\paper24.py | b9b5eb2f87fa240f72e5b548955609fa4f87d93f55dd064d3b5fb947ec8f3169
C16 | sha | T5\cl1324_keyan10\dense\t1_receiver24.py | 568a65e62f73173024f55c4e686633624af1eff03d63cb34fc6c8d9c067fcc97
C17 | sha | T5\cl1324_keyan10\DELIVERY_CL1324_r1.md | db8a99ff6946eb34e55c04a48b788265ecc71b5939c3566b2ddfbc28fd11dc24
C18 | sha | T5\cl1323_keyan10\paper_routes23.py | 69aa79a3c1a34a0d64b944d6147c48939dd30968f35cb423d8ba78cfadbffbec
C19 | sha | T5\cl_mainline_fable_2models_20261218\REVIEW_MODELS.md | baaeb8929702645f7bf966b7f86641f5e6de98188581db23928e129a77b6cdd3
C20 | sha | T5\cl_mainline_fable_2models_20261218\ANSWER_MODELS.md | 9dbdf56baf24800720c8686b771031f9122efc3cd7932391df4178d10338094e
C21 | sha | T5\cl_mainline_fable_2models_20261218\VERIFIED.txt | b64e65099f22c9da955d1fd598164c2b557aaed4a0be76138d0d19454bc53f5a
C22 | sha | T5\cl1304_keyan10_execution\paper\CONTROL.tsv | 5181dc44cf5ffbecf8b90d9136bcf32cb191bf3f45fc5d1d2439319c08a5bba3
C23 | sha | T5\cl1303_keyan10_mainlines\work\LEDGER.txt | 24f601f0e50474a4b22fff2086d6788ef0260d139977b8df1b594e5bcfb294b5
C24 | sha | T5\cl1328_keyan10\SUMMARY_CL1328_r2.md | 7e6dcb725b5c65bccd6939ac3ee5f1585a5c73164bed599b5a06023110f8aec1
C25 | sha | T5\cl1303_keyan10_mainlines\paper\REPORT_TABLE_r2.md | 9400e27c6d3454297ab72aabe7cd183ac561609d4fe06f581de8039891437422
C26 | sha | T5\cl_mainline_fable_2models_20261218\QUESTION_MODELS.md | b644fe2e1768c905e139a3656f1d0683421ef42534bc88e6f45031a19c0bb782
C27 | sha | T5\cl1320_keyan10\supplement\gain20.py | 2b84beab945280e86ba43eeab7e0c051d056b3ce8ff756f727d259a810d5950a
C28 | sha | T5\cl_mainline_next_after1328_20261218\NEXT_KEYAN10_TO_11_AFTER_CL1328_r2.md | d9ef77ee584ee3a0c49c183542d5f4ab1eae1f1aa698f8f179fc4794ea0c6881
C29 | sha | T5\cl_mainline_fable_2models_20261218\OPINION_CHECK.txt | d13168bdf0df7d7fa55e6a95a229406186240d70bed515ce05289983bbefff30
C31 | value | T5\cl1303_keyan10_mainlines\paper\DISPLACEMENT.tsv | 9 | ^(?:[^\t]*\t){8}([0-9.]+)\t | +1.209 | point | pooled
C32 | value | T5\cl1303_keyan10_mainlines\paper\DISPLACEMENT.tsv | 9 | ^(?:[^\t]*\t){9}([0-9.]+)\t | +1.141 | point | pooled
C33 | value | T5\cl1303_keyan10_mainlines\paper\DISPLACEMENT.tsv | 9 | ^(?:[^\t]*\t){12}([0-9.]+)\t | +0.068 | point | pooled
C34 | value | T5\cl1303_keyan10_mainlines\paper\DISPLACEMENT.tsv | 20 | ^(?:[^\t]*\t){8}([0-9.]+)\t | +3.794 | point | pooled
C35 | value | T5\cl1303_keyan10_mainlines\paper\DISPLACEMENT.tsv | 20 | ^(?:[^\t]*\t){9}([0-9.]+)\t | +3.465 | point | pooled
C36 | value | T5\cl1303_keyan10_mainlines\paper\DISPLACEMENT.tsv | 20 | ^(?:[^\t]*\t){12}([0-9.]+)\t | +0.329 | point | pooled
C37 | value | T5\cl1304_keyan10_execution\paper\CONTROL.tsv | 13 | ^(?:[^\t]*\t){2}([0-9.]+)\t | +7.076 | point | pooled
C38 | value | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1342 | nominal (\d+\.\d+)% | 98.75% | exact | single
C39 | value | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1348 | (\d+\.\d+) m translations | 0.1 | exact | single
C40 | value | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1342 | at least (\d+)% | 80% | exact | single
C41 | line | T5\cl1324_keyan10\paper24.py | 26 | contains "change=x+y"
C42 | line | T5\cl1324_keyan10\paper24.py | 27 | contains "change-d"
C43 | line | T5\cl1324_keyan10\dense\t1_receiver24.py | 49 | contains "receive_supplement_once"
```
