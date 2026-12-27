# 给 MTR nuPlan 会话：留出输入的来源已获同意（不是开工）；走查多答几问；接标签时留什么

Tier 3 - 若这里判错，MTR nuPlan 留出读数的总体或盲性受损，或接标签时少留读后补不回的记录；恢复途径：留出放行和接标签都还没有批，口径页也还没有签 [N01]。
Action: none
写于 2026-12-25 14:34，主线总表（二）（Claude 对话）。收件：MTR nuPlan 会话，即写 `T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\holdout_supp_pc01\FIRST_READ_MTR_NUPLAN_TWO_ITEMS_PC.md` 的会话 [C01]。先调用 research-core。本件不批留出放行，不批构建，不批接标签 [N01]。

## 一　负责人的决定（原话存两件）[C02][C03]

- 留出输入用 241 上 AutoBot 留出线那批转换后场景来建：同意，条件照建议件第三节五条 [C04][C05]。这是点名来源，不是开工许可 [N02]。
- 我没查到的几件，由你来查：负责人的话是“同意，未查到的就让MTR nuPlan会话查一下” [C06]。
- 留出证书账本做全量，规则照开发集 [C07]。
- 接标签时的私有记录照候选稿所列留存 [C08]；同一次接标签里多算两组描述量 [C09]。
- 接标签时再多留两样：每个替换动作在校准起点上的误差，供体重选时赢家的动作键 [C10]。

## 二　现在能做和不能做的

- 不能做：留出放行之前不打开、不列、不数、不构建任何留出输入 [C11]；三个策略在开发集上终拟合并冻结之后才可读留出输入 [C12]。AutoBot、Wayformer 的留出文件同样不打开 [N02]。
- 能做：写留出构建程序、键比对程序和回执，在开发集上跑通 [C13]；把登记要求放行前绑定的四项备齐 [C14]。

## 三　走查里请答的

候选稿第五节的六问照答 [C15]，建议件第六节的三问照答 [C05]。另把我没查到的三件查清 [C06]：

1. MTR 开发集全量输入是哪份程序（摘要）、在哪台机器建的，建成的输入放在哪里 [N03]。
2. 那批留出场景的清单摘要。请从 AutoBot、Wayformer 两次构建的回执里取，并说明两次绑的是不是同一份 [N03]。它现在是否仍在 241，放行前不要进目录去看 [C11]；留到放行材料里核 [N03]。
3. 留出构建的用时。请取 AutoBot、Wayformer 两次构建回执的起止时刻，另给 MTR 在开发集上建输入的实测用时 [N03]。

## 四　接标签时留什么、同次算什么（写进口径页，负责人签字时定稿）

1. **留存。** 照 Wayformer nuPlan 补充计划 v2 的四组 [C16][C17][C18][C19]，按 MTR 自己的首选定义和六路身份来写，不套 Wayformer 的授权 [N04]。其中第 2 组就是“每个替换动作在校准起点上的误差” [C17]。
2. **再加。** 出手标志与所选动作键、三个决策量、F0 与难度分数 [C08]；供体重选时每窗每抽赢家的动作键 [C10]。
3. **同次计算，请在走查里逐项报能不能做、多用多少时间。** 校准菜单计划 v1 的 E[H_C]、E[AM] 与三项拆分 [C20][C21][C22]，校准尺度的供体重选 [C23]；最后增补的两项 [C24][C25]。你 12 月 22 日的两项必核稿已经列过这两项的缺口 [C26]。这几项负责人还没有逐项定，由口径页提请 [N04]。
4. **证书与描述量。** 证书账本全量 [C07]；两个终点在另三个指标下的值与带、留出集上的跨种子照搬 [C09]。
5. 全部标“补充分析，非登记终点”；主件先私存成功，补项各自失败只记缺，不二读 [N04]。

## 五　交回

- 一页走查，连同上面各问的答复，经统筹转我 [N05]。我据此把口径页定稿，送一轮窄的跨家族复核，再请负责人签 [N05]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\holdout_supp_pc01\FIRST_READ_MTR_NUPLAN_TWO_ITEMS_PC.md | 876e13fab53435c98aa62cbd58d877b3471c02d698b12c50e1cfac45030e7b46
C02 | sha | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 05130e765573adcea640c3019889493931ed9db443fee57c4118ccc87f1af0d2
C03 | line | T5\cl_mainline_owner_20261225\OWNER_ROUND_APPROVALS_1423_20261225.txt | 5 | contains "同意"
C04 | line | T5\cl_mainline_owner_20261225\OWNER_ROUND_APPROVALS_1423_20261225.txt | 3 | contains "MTR nuPlan 留出输入用那批场景，建议同意，附五条"
C05 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\RECOMMENDATION_MTR_NUPLAN_HELDOUT_INPUT_SOURCE_20261225.md | f109c8d316ada199c004f69e6fcc28f7744945892c9fdb9b5591465068933bcf
C06 | line | T5\cl_mainline_owner_20261225\OWNER_ROUND_APPROVALS_1423_20261225.txt | 8 | contains "同意，未查到的就让MTR nuPlan会话查一下"
C07 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 5 | contains "做"
C08 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 8 | contains "同意，我们要出更多对论文和实验有价值的正式出数"
C09 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 11 | contains "同意"
C10 | line | T5\cl_mainline_owner_20261225\OWNER_ROUND_APPROVALS_1423_20261225.txt | 11 | contains "同意"
C11 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "7b 批准前不打开、不列、不构建任何留出输入"
C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 66 | contains "之后才可读留出输入"
C13 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_20_MTR_NUPLAN_INPUTS_AND_PREP.md | 30 | contains "对留出录制的正式运行仍等 7b"
C14 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "7b 前须绑定录制到锚点的枚举器"
C15 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261225_DRAFT01.md | c9d52c6e4bd1d0f533581b6ad0700332d98e97928072e220c4d05e63f0a1681b
C16 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 17 | contains "逐颗、逐窗、逐原生动作的 Top-1 ADE、概率加权 ADE、minADE6"
C17 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 18 | contains "每个合法替换动作在本窗校准后的 Top-1 ADE，含 S 关闭的窗"
C18 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 19 | contains "每颗每窗原生首选前 30 帧平面误差的平方和"
C19 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 20 | contains "每颗每窗的 C-med、N6、N6 去门、S、M1、M2 各留"
C20 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | 19 | contains "H_C="
C21 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | 26 | contains "**只再加一个点值**"
C22 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | 30 | contains "E[(1-A)H_C]"
C23 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | 40 | contains "y'_{id}=C_i-J_{y_i}(C_i)u_d ."
C24 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md | 5 | contains "## 一　开门后必须替换的供体对照"
C25 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md | 17 | contains "## 二　双向照搬损失的直接拆分"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\holdout_supp_pc01\FIRST_READ_MTR_NUPLAN_TWO_ITEMS_PC.md | 6 | contains "## 两项均待明确取舍"
N01 | nocode | 本件的定级、收件与范围
N02 | nocode | 主线总表（二）对负责人决定的范围说明
N03 | nocode | 请 MTR nuPlan 会话查清并在走查里回答的事项
N04 | nocode | 主线总表（二）对留存与同次计算的科学要求，其中未经负责人逐项决定的部分由口径页提请
N05 | nocode | 交回方式与后续安排
```
