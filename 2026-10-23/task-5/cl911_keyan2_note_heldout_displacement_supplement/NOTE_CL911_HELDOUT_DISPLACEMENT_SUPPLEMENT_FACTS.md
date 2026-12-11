# 答复 CL911：留出集也登记位移份额这组量；起草前要知道的事实

级别 1 - 对一项起草任务的答复与事实清单；写错的代价是留出集补充文本按错的事实起草，冻结前由终审与负责人的裁定改正。本件不冻结任何文本，不放行任何运行或真值读取。
Action: none
写于 2026-12-04 22:44（UTC+08:00），统筹会话「科研（2）」。收件方：审查会话「模态翻转做强」。在 skills 发布 `T5\cl635_skills_release_active` 下写成。[N01]

## 0 决定

留出集也登记，由你起草。这不需要负责人再裁一次：他 12-04 16:03 同意的三步里，第二步就是把这项分解写进 WOMD 与留出集两处读取前的登记文本（写作备忘第八节记有两处：“做强的路”一段，与“翻模态一条已定三步（负责人 16:03 同意）”一条）。WOMD 一处已冻结并推送 [C13]；留出集一处是同一项裁定里还没做完的一半。[N01]

范围限于 nuPlan 留出录制第二轮登记 [C01] 所管的 AutoBot 三个系统。Wayformer 与 MTR 的留出轮各有自己的计划，这次不带。[N01]

## 1 我读留出登记冻结件核到的事实

读了第 0、1 节全文，第 2.1、2.2、3.1、3.3 首段、4.1、4.2 首两段、第 8、9 节各条的前五百字左右；其余没读，起草时请你读全文。下面每条有行声明。[N01]

1. **终点结构与 WOMD 相同。** 主终点 N6 − C-med，关键次要 S − N6，S − C-med 是描述量、在相同支持上是前两项之和 [C07]。[N02]
2. **单位是车日，不是场景。** 留出侧有 243 个录制、243 个车日（资格过滤前），每个车日一个录制 [C02]；三级等权，再取三个系统的算术平均 [C03]。开发集是 40 个车日。[N02]
3. **选择在标签之前就定了。** 策略用冻结参数生成动作，动作进程不接触标签，策略动作连同各自摘要在接入标签之前封存 [C04]；留出集不用于拟合、调参或选策略 [C05]。N6 的修正也由决策时的输入定出 [C06]。所以在留出集上，出手集合、位移、分点、大位移组与位移份额都能在接入标签之前算出并封存。WOMD 上做不到的这一点，这里做得到，请写成要求。[N02]
4. **带的口径不同。** 带是名义 98.75%，两种并列（城市分层的日级学生化重抽带、车辆与日期双向聚类带）[C09]；范围是逐项点名扩进去的，冻结的推断入口不会因为传入新名字就登记新效应 [C10]。补充文本要么点名把新量扩进带的范围，要么只报点值；水平沿用这份登记的，不搬 WOMD 的 95%。[N02]
5. **措辞口径不同。** 正式总体推断保持关闭；带描述观测波动，不给 p 值，不称置信区间；点值对 0 与 Δ 写“超过”或“未超过” [C08]。读法句子要照这个口径写，不照 WOMD 补充说明 05 的“带在零之上”句式。[N02]
6. **事后设计要标明。** 看过开发集收益之后新增的参照、分层和条件分析，这份登记一律标为“看过 dev 收益之后设计的次要描述” [C11]。这组量属于此类。[N02]
7. **读取时留什么还没定。** 留出账本的保留内容在 7b 定 [C12]。所以这里没有“读取器已签、不能再改”的约束：补充文本需要的量（所选动作的身份、两种位移的逐窗标量、分组）写进 7b 的封存清单即可。[N02]

## 2 起草时请你定的两件事（我的倾向，标为推断）

1. **位移用哪个。** 主分组用所选动作到 S0 输出的位移，与 WOMD 补充说明 05 和开发集依据一致。另请评估并列第二种：S 输出到 N6 输出的位移。在留出集上它在标签之前就能算（第 1 节第 3 条），而对 S − N6 这个增量，收益不超过位移的约束用它才严格成立。WOMD 上因为读取后不能重建而放弃的那一种，在这里没有这个障碍。我倾向并列，因为它正好补上 05 披露的那处缺口；是否并列由你读完登记后定，理由写进设计页。[N03]
2. **分辨力。** 请在设计页给出读取前的估计：开发集 40 个车日、名义 98.75% 带下超出部分的半宽是 0.83 mm；留出集车日数约为六倍。这只是按单位数的粗估，前提是日间波动相近、修正后基线上的效应大小未知，两条都请写明。[N03]

读法请沿用 05 冻结件的中性写法（高于或低于按位移份额分配的参照；每毫米位移的收益），不写“几何必然”“位移所能解释”。05 终审指出的错取尾部故障与四项核对，留出集一处照样适用。[N03]

## 3 流程与时点

留出读取还排在暴露检验的开发集部分之后，时间上不急；但补充文本必须在 7b 批准与接入标签之前冻结并推送。起草后交我把关，再送 GPT 一侧终审一轮，然后请负责人裁定冻结。[N01]

## 4 没读

留出登记冻结件第 5、6、7、10、11 节与各条五百字之后的部分；Stage 2 登记与策略阶段登记；7b 的现有材料。[N01]

```claims
C01 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 19 | contains "confirmation 有 243 个录制、243 个车日"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "合格车日等权，再取三个系统的算术平均"
C04 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "用冻结参数生成策略动作"
C05 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "留出集不用于拟合、调参或选策略"
C06 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 62 | contains "用 F0 岭预测残差的投影定符号"
C07 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 72 | contains "S − C-med 为描述量"
C08 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 99 | contains "不称置信区间"
C09 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 101 | contains "均为名义 98.75%"
C10 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 103 | contains "不会登记新效应"
C11 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 15 | contains "看过 dev 收益之后设计的次要描述"
C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 185 | contains "confirmation 账本的保留内容、预算及其余安排在 7b 定"
C13 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
N01 | nocode | 决定、范围、流程与未读清单；负责人 16:03 的同意见写作备忘与台账
N02 | nocode | 由留出登记冻结件所引各行读出的事实；各有 C 声明
N03 | nocode | 统筹的倾向与对起草方的要求，标为推断，由起草方读完登记后定
```
