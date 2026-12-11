# 「留出线7b」12/29 前还要在服务器上做的事（只读整理，不占卡、不读真值）[N01]

Tier 0 - 判错的代价是统筹排期少算或多算本线的服务器活；恢复途径：本件只是清单，改正后重发即可。
Action: none
写于 2026-12-11 15:10，会话「留出线7b」，应统筹 科研（6）12-11 15:08 的要求。本件不连服务器；服务器现状都是执行方的读数，本件不另核。[N01]

## 0 本线的范围

- 本线管 AutoBot 三个系统的 nuPlan 留出第二轮（7b）。登记 v1.1 写明不涉及 Wayformer 与 MTR 的留出轮 [C01]。[N01]
- 7b 的登记读取已经完成：唯一一次标签连接已做，22 项登记输出与 3 项补充分析已封存、取回并解读 [C02][C03]。[N01]

## 1 每颗种子的训练状态

- 本线没有训练任务。三个系统（20261006、20261007、20261008）都用已训完的检查点：三份无标签账本建成时，检查点摘要都等于绑定值 [C04][C05][C06][C07]。[N01]
- 状态：三颗都已完成；本线不会再训练，也就没有预计结束时间。[N01]

## 2 清单

### 事项一：多对象补充分析在留出集上的那一次（派发由统筹写）

- 做什么：先在 241 上只读核对三份留出账本与缓存仍在（执行方第 1 步）。再无标签算完决策时臂与随机对照的组合前向，并封存。然后打开一次留出标签，写出逐窗真实误差，完成评分 [C08][C09]。负责人 12-11 13:41 同意的执行修订要求：标签留在进程内存，逐帧误差与 r̂ 不写盘，组合前向由不接标签的子进程做（统筹转达；原话出处我这里没有文件，未核）。[N01]
- 在哪台机、哪张卡：机器是 241，留出账本与缓存都在 241 上 [C10]。卡没有定案，我没找到留出集这一次用哪张卡的记录。参照：建账本时用的是 241 GPU0，规则是负责人的“剩余显存够用就行” [C11]。由统筹排。[N01]
- 前置条件：
  1. 设计页定的次序是开发集、WOMD、留出集 [C08]，所以开发集与 WOMD 的多对象部分要先做完。这两部分不归本线，现状我不知道。[N01]
  2. 统筹的派发，以及设计页要求的 WALK 与 EVIDENCE [C12]。[N01]
  3. 执行方第 1 步核对账本与缓存仍在。不在就停下报告，留出集不做 [C09]。[N01]
- 预计用时：2 到 3 小时（含核对与封存，不含演练）[C13]。这是推断，依据两条实测：
  - 留出账本前向实测每个系统约 1 小时 17 分至 1 小时 30 分 [C14]；按设计页每窗每颗约 18 次组合前向折算，GPU 部分约 7 至 8 分钟 [C15]。[N01]
  - 7b 那次标签连接从开跑到退出 77 分钟（含对 H5 算摘要）[C13]。[N01]
  - 组合输入的构造与载入缓存的时间估不了，缺这部分代码的实测。演练时长也估不了，缺演练方案。[N01]
- 是否读真值：要，读留出标签一次（设计页定的那一次追加访问）[C08]。是否要负责人签字：负责人已同意留出集只再访问一次 [C16]；访问前是否另签放行单，我没有找到定案，不确定，请统筹定。[N01]

### 事项二：7b 第 8 项里逐动作评分这一栏与读后证书（是否要做，未定）

- 做什么：第 8 项把逐动作评分列为保留项目，正式入口没有写出 [C17]。统筹已把它记入台账，等留出证书范围定了再处理 [C18]。若证书要用，最省的办法是在事项一那次访问里一并写出，不另开标签 [C17]。[N01]
- 在哪台机、哪张卡：241；若并入事项一，就和事项一同一张卡。[N01]
- 前置条件：证书范围的定案。[N01]
- 预计用时：估不了，缺证书范围与算法。若只是在事项一那次访问里多写一列，增量估计很小（推断）。[N01]
- 是否读真值：若并入事项一，不另读；若单独做，要再开一次标签，需负责人裁定。[N01]

## 3 不在 12/29 前做的服务器事项

- 删除留出 H5、账本与转换场景：第 8 项规定账本保留到读后证书与论文定稿 [C19]，所以 12/29 前不删。删除不可逆，到时需负责人确认。[N01]

## 4 不确定、未核

- 未核：账本与缓存现在是否仍在 241 上。我不连服务器，留给事项一的第 1 步。[N01]
- 不确定：事项一用哪张卡、访问前是否另签、开发集与 WOMD 多对象部分何时完成。[N01]
- 不确定：MTR nuPlan 是否做留出、由哪条线做，没有分配到本线。[N01]

```claims
C01 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 13 | contains "不涉及 Wayformer 与 MTR 的留出轮"
C02 | sha | T5\cl999_heldout_protected_build_prep\EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md | 13136af33eab9c2005087f5bbcc08b74c91e3bbf7e434b8988e1efd581b828b7
C03 | sha | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048
C04 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 70 | contains "三份的检查点摘要都等于绑定值"
C05 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 64 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
C06 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 65 | contains "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645"
C07 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 66 | contains "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"
C08 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 41 | contains "次序：开发集，再 WOMD，再留出集"
C09 | line | T5\cl999_heldout_protected_build_prep\EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md | 33 | contains "由执行方第 1 步只读核对"
C10 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 13 | contains "241 写入目录 W"
C11 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\owner_message_2026-12-08_0036.txt | 2 | contains "剩余显存够用就行"
C12 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 3 | contains "WALK、EVIDENCE"
C13 | line | T5\cl999_heldout_protected_build_prep\EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md | 35 | contains "合计估计 2 到 3 小时"
C14 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 93 | contains "账本 1 小时 18 分 53 秒、1 小时 16 分 55 秒、1 小时 29 分 33 秒"
C15 | line | T5\cl999_heldout_protected_build_prep\EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md | 35 | contains "约 7 至 8 分钟 GPU"
C16 | line | T5\cl1005_multi_object_design\LEDGER_SNAPSHOT_20261211_1039_1140.txt | 20 | contains "同意只访问一次"
C17 | line | T5\cl999_heldout_protected_build_prep\EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md | 34 | contains "读后证书若要用，需在多对象那次访问里一并写出"
C18 | line | T5\cl999_heldout_protected_build_prep\COORD_RELAY_2026-12-11_1341.txt | 5 | contains "等留出证书范围定了再处理"
C19 | line | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 18 | contains "保留到读后证书与论文定稿"
N01 | nocode | list of this line's remaining server work before 12/29, compiled from existing files; no server contact
```
