# 判断件：Codex 对补充 03 第十版的审阅，与四格清点

Tier 1 - 判错会把“门开得多”写成“好处的来源”，或让四格白等存档；恢复途径：补充 03 放行前都能改 [N01]。
Action: none
写于 2026-12-27 21:34，主线总表（二）（Claude 对话）。对象：他的审阅稿 [C01] 与统筹 21:06 的核收 [C02]。不含 MTR 与 DenseTNT 的数 [N01]。

## 结论

**他说的每一条我都核过，成立。第十版不签，改成第十一版。他的改法还差一步：他那笔 O 说明不了好处从哪来，借菜单那一行能说明，而且不用多拟合。** [N01]

## 逐条

| Codex 说的 | 核对 | 我的处理 | 否掉的另一种做法 |
|---|---|---|---|
| C(F0) 与 CG 各自选参，加进 C(F0) 不只是去掉门 [C03] | 对，程序里分两次选 [C04] | 对手二换成 CG 自己去掉门的那一份 [C05] | 照他“问既有策略就保留 C”：那一问表一已经有 C(F0) 的整行 [N01] |
| 例 A：S 从没多出手，对手二也追平 [C06] | 复算相同 [C07] | 补的列只进没出手的窗，例 A 就不再追平 [C07] | — |
| 例 B：S 只按先验开门，对手二还是追不上 [C08] | 复算相同 [C09] | 追不回只回答“补不补得出来”，不回答来源 [N01] | — |
| 第八节“好处来自多出手”与读法表矛盾 [C10] | 对，是我的错 [N01] | 删 [N01] | — |
| 把没出手的窗单列一笔 O，其余记追不回，零拟合 [C11] | 恒等式成立 [N01] | 收，但不当主读 [N01] | 照他只列 O、不补对手：没有本窗信息的世界里，甲误过的 48 批 O 全是正的 [N02] |
| 判正要看可行下界，判追平要看真实权重，中间记未定 [C12] | 对 [N01] | 照收，三种状态 [N01] | — |
| 随件程序拿停下来的值当左端，只取 40 套 [C13] | 对，是我的错 [N01]。真的在假判正：对手每抽都能追平，两端都给 +0.000048 [C14] | 换成可行下界；那一例左端变成 −0.048 [C14] | — |
| 两列近平行时，小内积容差给出假下界 [C15] | 复算相同 [N02] | 先把列化成互相垂直再投影，下界变成 3e-17 [C16] | 加严容差：再小的容差也会被更平行的列打穿 [N01] |
| 第 63 行“就是”应为“给出下界”[C17] | 对 [N01] | 照改 [N01] | — |
| 最好的修正若补中一整帧，瞄准不定 [C18] | 对 [N01]。随机 2,000 组里有 40 组碰到，每组 150 帧 [C19] | 报瞄准加宽度，例子里报 0.333、宽 0.667 [C20] | 他旁证里的右导数 T：我先用了它，它在碰到那些帧时会越过新动作，链就断了 [N02] |
| 新动作可以分窗，收紧成每批窗一条 [C21] | 对 [N01] | 表一分两截报 [N01] | — |
| “可以先算”不在许可内 [C22] | 对。而且位移要用标签学的权重，本来就不能先算 [N01] | 删 [N01] | — |
| 正文几百批的程序没有随件 [C23] | 对 [N01] | 生成器放进随件程序，照种子重出前几批 [C24] | — |

## 我多走的一步：来源交给借菜单

- S_donor 的先验、打分、选参规则都与 S 相同，只换菜单 [C25]。补充 02 的己行本来就要算它 [C26]。按“直接修正出没出手”拆成两截，零拟合 [N01]。
- 造数里：没有本窗信息的 300 批误报 11 批，名义约 8 批；有本窗信息的 200 批查出 188 批 [N02]。同样 200 批，追不回的左端查出 135 批 [N02]。
- 学生那两行（丁、乙）说不了来源。我照例 B 造了一个门按先验硬开的世界：学生只学到四成位移，24 批里丁行 19 批判正，那里没有半点本窗信息 [N02]。补充 02 没有这样写过，不用改；登记时请把这个世界加进它自己的关卡 [C27][N01]。
- 真实格上有盼头：单用时，S 胜过借菜单，三格全窗的带都在零以上：AutoBot 6.672 [4.918, 8.500]，Wayformer 1.499 [0.856, 2.147]，NDPNet 0.393 [0.027, 0.761] [C28][C29][C30]。拆到没出手的窗、放进“底”以后还剩多少，没有量 [N03]。

## 四格清点：题目问偏了，是我的错

- 我在第十版请执行方查位移列存没存 [C31]。四格都答证不了 [C02]。
- 第五版本来就是**重算**旧臂，再与首读私表逐窗核相等，不等就停 [C32]。位移列没存，不挡路 [N01]。
- 该查的是：首读那一次的程序、账本、特征与折、配置、真值身份文件，在 241 上还在不在、摘要对不对 [C33][N01]。便条已写好，等负责人批 [N01]。

## 没有核到的

- 四格的真实数据上，补出手、己行两截各是多少 [N03]。
- 241 上的首读程序与账本现在的样子 [N03]。
- “一族对手的界与链”是不是首次，写论文前查新 [N03]。

封存判断补一份，摘要前缀 199237482408，路径不外传 [N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md 作出处用 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主体仍是现行版 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 7482d60adc8cf2600950db4f74da99948efdac9694729734e6514d63aa71f34b
C02 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md | 5 | contains "四格五臂均缺证明整列位移已存"
C03 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 43 | contains "C 与 CG 分别选择岭强度、倍率"
C04 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 224 | contains "chC = Q.select_lam_alpha(cC)"
C05 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 32 | contains "整段修正不出手的窗上，p_G 照同一岭强度与尺度算，不过门"
C06 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 37 | contains "对手二可用 2G+N−C 精确追平"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 3 | contains "left over where they had moved 0.3333"
C08 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 39 | contains "全族都追不上，S 的每一步仍由先验决定"
C09 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 4 | contains "left over there 0.2500"
C10 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 8 | contains "第 159 行却在对手追平时归因于多出手"
C11 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 16 | contains "=(B_1-V)-O_Z"
C12 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 57 | contains "只有 d−V>0 才说仍落后"
C13 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 59 | contains "第 41 行取 40 加 1 套"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 13 | contains "right end +0.000048, certified left end -0.048456"
C15 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 63 | contains "小内积容差也不能充当可行"
C16 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 11 | contains "bound 3.2e-17"
C17 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 53 | contains "逐抽解精确时取等"
C18 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 74 | contains "瞄准量却可以为 0 或 2/3"
C19 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 8 | contains "40 had a frame hit exactly"
C20 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 6 | contains "aim 0.3333, width left open 0.6667"
C21 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 70 | contains "M_{\bar Z}"
C22 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 90 | contains "“可以先算”不在这次许可内"
C23 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 94 | contains "它不生成正文那几百批训练自选门数据"
C24 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 17 | contains "nothing of its own, larger swap, batch 600"
C25 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 15 | contains "S_donor: source = first_donor(w)"
C26 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 74 | contains "必须是本窗的菜单吗"
C27 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 60 | contains "替换只是先验换个说法"
C28 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 63 | contains "6.672 [4.918, 8.500]"
C29 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 64 | contains "1.499 [0.856, 2.147]"
C30 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 65 | contains "0.393 [0.027, 0.761]"
C31 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md | 160 | contains "五路位移列存档里在不在"
C32 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 88 | contains "与首读私表逐窗相等"
C33 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 160 | contains "四格各自首读的程序树与摘要"
N01 | nocode | 本件的定级、收件与我的科学判断
N02 | nocode | Claude Science 运行，都是造数或手例，不是实测：run_zzchppqqtat717p1gwh088brjx（九个世界，四笔账与两端）、run_e8m2eaecnq7fyrdedd77r6g69b（借菜单拆两截）、run_y4f09yyxtxrt8hmb3njra0cka3（学生）、run_m87dg9hhd71zpx8m7zwnaxsmnr（右导数越界）、run_0qn5ea0nn4yxccrm7yjh0cxnns（随件程序）
N03 | nocode | 没有核到的事
```
