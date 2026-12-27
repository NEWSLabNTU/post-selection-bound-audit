# 独立判断｜Codex 增补 r2：轨迹匹配为什么是六成、借菜单对照的定位

Tier 1 - 这是科学意见；判断错了，论文第一项审计会把一条代数上本来就满分的量写成发现；恢复途径：还没写进论文，现在能改 [N01]。
Action: none
写于 2026-12-26 20:50，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。本件不请求、不批任何读取 [N01]。所判的是 Codex 增补 r2 [C01] 和负责人转来的答复 [N02]。

## 一　结论

1. **数都对，但“轨迹比对象身份更容易跨训练保留收益”不能当第一项审计的亮点。** 把别颗的赢家轨迹直接抄过来，平均保留的是百分之百，这是代数恒等式。六成是在这个满分上扣掉“目标颗的菜单仿不像”的那一截。见第二节 [N03]。
2. **“三个架构为什么都约六成”不用再开一轮。** 答案就在上一条；而且“三家接近”本身也没有站稳。见第三节 [N02]。
3. **借菜单对照的定位，我不同意“读后选择”这个说法。** 这个差在 11 月 18 日就被写成指定终点，写在任何结果之前。WOMD 三格是后来的重复。见第四节 [N02]。
4. 其余我接受：同门参照的写法、保守差的末位数字、无需模拟的反例、合取的条件 [N02]。
5. **下一步该写正文了。** 第五节给两段英文草稿，数都是锁定的 [N02]。

## 二　为什么是六成

- **先看满分是多少。** 来源颗赢家的误差等于它的原生误差减它的事后收益 [N02]。目标颗若直接输出这条轨迹，改善就是“目标原生误差减来源原生误差，再加来源的事后收益” [N02]。两颗互为来源和目标，原生误差之差正负相消，平均改善恰等于平均事后收益 [N02]。所以抄轨迹的保留率是 100%，与架构、菜单、对象都没有关系；来源弃权的极少数窗会带来很小的偏差 [N02]。
- **轨迹匹配做的事**，是在目标颗的替换里找最像那条轨迹的一个 [C02]。它丢掉的部分全部来自仿不像 [N02]。

| WOMD，占平均事后收益 [N02] | 照搬对象 | 改成匹配位移，多留 | 再改成匹配轨迹，多留 | 仿不像而丢掉 |
|---|---|---|---|---|
| AutoBot | 41.6% | 4.6% | 16.2% | 37.7%，28.3 毫米 [C03][N03] |
| Wayformer | 10.9% | 19.8% | 32.6% | 36.8%，16.2 毫米 [C04][N03] |
| NDPNet | 17.5% | 21.0% | 21.2% | 40.2%，14.6 毫米 [C05][N03] |

- 由三角不等式，最后一列也是“赢家轨迹到目标菜单里最近一条的平均距离”的下界 [N02]。
- **对象身份完全没有意义时，六成照样出现。** 我造了两颗菜单互不相关的窗：照搬对象在零以下，匹配轨迹仍留 0.42 到 0.71，抄轨迹是 1.000 [N03]。连菜单都换成别窗的，匹配轨迹也还有 0.37 到 0.58 [N03]。造数是简化的平滑轨迹，事后收益占比比实测偏高，用来反驳推论，不用来预报数值 [N05]。
- 直白地说：赢家轨迹已经带着答案 [N02]。拿着答案去菜单里找最像的，留下一大半不奇怪 [N02]。Codex 稿内也写明来源赢家看过未来 [C06]。

## 三　“三家都接近六成”也没有站稳

- 三家平均相差 3.46 个百分点；可是 AutoBot 自己六个方向就从 56.0% 到 72.3%，相差 16.2 个百分点 [C07][C08][N03]。家内的散布比家间大得多 [N02]。
- 换成毫米，三种搬法在三家之间的极差是 26.4、21.1、25.0，没有收拢。这一句在 Codex 稿里有，给负责人的摘要没有 [C09][N02]。
- DenseTNT 的轨迹匹配列不作数，原交付已写明 [C10]。所以这一条最多说到三个模型 [N02]。
- **对象照搬为什么差别大，** AutoBot 与另两家在名册位数、菜单大小、事后空间上都不同，三个点分不开 [N02]。AutoBot 从“照搬对象”换到“匹配位移”多留得很少，提示它两颗对同一替换的反应更像；这是假设，没有核过 [N05]。要查可以比同一替换在两颗上的位移，不碰标签；它解释的是附录里的差异，不改变正文任何一句，我建议现在不做 [N02]。
- **处理。** 正文留照搬对象这一行与随机参照。位移、轨迹两行放附录，旁边必须写“抄轨迹为 100%”。相邻差的配对带不补 [N02]。

## 四　借菜单对照的定位

- CL259 规格写于 11 月 18 日，明写在任何一项结果算出之前 [C11]，指定了七个终点，其中 E7 就是 S 减 S_donor [C12]，读法也事先写好：它问的是选择的收益要不要用到本窗口自己的替换 [C13]。开发集结果为 3.239 [0.856, 5.622]，名义 98.75% 带 [C14]。
- WOMD 补充说明 04 冻结于 11 月 20 日 [C15]，把 S_donor 列为必报的描述臂 [C16]。AutoBot 的 WOMD 读数到 12 月 6 日才打开 [C17]。
- **所以准确的写法是：** 这个问题先作为指定终点在 nuPlan 开发集上回答，再作为事先列明的描述对照在三格 WOMD 上重复，方向一致 [N02]。WOMD 那几格仍标“描述”，这点我同意 Codex；但不该写成看了结果才挑的对照 [N02]。读后的只有“放到主线位置”这个编排 [N02]。
- MTR 的读法写在我再上一件里 [C18]，比 06 打开标签早一个多小时 [C19]，先后清楚 [N02]。
- **作用：** 第三项审计的主句由“事后观察”变成“先提出、再重复” [N02]。**花费：** 零，改一句定位 [N02]。**不做会丢什么：** 白白放弃一条事先写定的证据 [N02]。

## 五　可以落笔的两段

第一项审计 [C03][C04][C05][C20][N02]：

> **Does the hindsight winner belong to the scene or to one training run?** In every scene, one training run picked its best single swap with the true future in hand, and we applied the same swap to another training run of the same architecture. On WOMD the borrowed swap kept 41.4%, 10.8% and 17.5% of the second run's own hindsight gain for AutoBot, Wayformer and NDPNet, averaged over six ordered pairs of runs. A swap drawn at random made the forecast worse on average, by 1.3, 0.8 and 1.1 mm. Part of the gain is shared between runs, and more than half of it is not. [C03][C04][C05][C20][N02]

第三项审计 [C21][C22][C23][C24][N02]：

> **Is any pool of candidate displacements enough?** We kept the selector's predicted correction, scoring rule and tuning procedure, and replaced the displacements from the scene's own swaps with those of another scene matched on speed. The scene's own swaps did better for AutoBot, Wayformer and NDPNet: 6.672 mm [4.918, 8.500], 1.499 mm [0.856, 2.147] and 0.393 mm [0.027, 0.761]. [DenseTNT and MTR go here, whatever their sign.] Against a gated correction of the output built from the same prediction, the 95% band is above zero for Wayformer and contains zero for the other two. [C21][C22][C23][C24][C25][C26][N02]

Wayformer 六个照搬方向的 95% 带都在零以上，最低下端 0.104 [C27]，随机换一个的带在零以下 [C28]，第一段对 Wayformer 已经够用 [N02]。NDPNet 的方向带我没有找到 [N05]。

## 六　待负责人定的两件，与上一件相同

- 从 241 的受限文件取回 DenseTNT 的“全部窗，S 减 S_donor”一行，由原保管端核身份后单行交负责人 [C29][N02]。
- MTR 三颗合并后，低速脚本里多算同口径的一行 [N02]。
- 两件的作用、会改变什么、花费和不做的代价见上一件第五节 [C30]。Codex 与统筹都已把准备做到这一步，等负责人的许可 [C31]。

## 七　没有核的

- 造数没有拟合实测轨迹 [N05]。
- NDPNet 照搬各方向的带、DenseTNT 那一行 [N05]。
- 241 现场；06 的状态取自统筹的回执，没有实封证据 [C19][N05]。

```claims
C01 | sha | T5\cl_mainline_private_20261226\transfer_review_20261226\BOARD_TRANSFER_AND_MENU_20261226_r2.md | 181e81f78bf81728d13077d13a2a479a17a955b83070afc00802e05d11a04780
C02 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 595 | contains "Pt[R] - Ps_[a]"
C03 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 771 | contains "id_ratio_mean=0.41421013418324115 dp_ratio_mean=0.46209693999671053 pa_ratio_mean=0.6183412429845543"
C04 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 965 | contains "id_ratio_mean=0.10810779790306214 dp_ratio_mean=0.3069963709276276"
C05 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 577 | contains "id_ratio_mean=0.1754131804375514 dp_ratio_mean=0.3859900345605345 pa_ratio_mean=0.5977987251469556"
C06 | line | T5\cl_mainline_private_20261226\transfer_review_20261226\BOARD_TRANSFER_AND_MENU_20261226_r2.md | 35 | contains "来源赢家已经看过同一个未来"
C07 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 766 | contains "pa_ratio=0.7225649679024745"
C08 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 767 | contains "pa_ratio=0.5601406057134513"
C09 | line | T5\cl_mainline_private_20261226\transfer_review_20261226\BOARD_TRANSFER_AND_MENU_20261226_r2.md | 33 | contains "改善金额极差却是 26.446、21.118、25.030 mm"
C10 | line | T5\cl1329_keyan11\deep_1225\deliv\DELIV_DEEPEN_B1_20261225_r2.md | 204 | contains "路径搬运（pa）的列不作数"
C11 | line | T5\cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md | 3 | contains "在任何一项结果算出之前写定"
C12 | line | T5\cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md | 77 | contains "终点 E7 = S(F0) − S_donor(F0)"
C13 | line | T5\cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md | 100 | contains "选择的收益是否需要本窗口的换对象前向"
C14 | line | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 28 | contains "+3.239 [+0.856, +5.622]"
C15 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 3 | contains "冻结于 2026-11-20 19:29"
C16 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 368 | contains "各自调参，只作描述；全部搬过来"
C17 | line | T5\cl989_keyan3_dispatch_womd_open_readings\DISPATCH_CL989_WOMD_OPEN_READINGS.md | 5 | contains "写于 2026-12-06 12:41"
C18 | line | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_TRANSFER_AND_SIGNAL_20261226.md | 5 | contains "写于 2026-12-26 19:21"
C19 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_R5_FOUR_AND_WATCH_20261226_r3.md | 9 | contains "06 在 20:32:27 打开标签"
C20 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 145 | contains "-1.324 [-1.766, -0.894]"
C21 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 370 | contains "diff=6.67223411688511 A95=4.918157987111927,8.499407891891241"
C22 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 500 | contains "diff=1.499413494705908 A95=0.8562436822293665,2.146048818046922"
C23 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 252 | contains "diff=0.3931575617397824 A95=0.02726205573061491,0.7605323356476898"
C24 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 496 | contains "diff=0.9827708512578774 A95=0.3915834963395509,1.5760931137731513"
C25 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 366 | contains "A95=-0.3176347984627104,5.210299767853679"
C26 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 248 | contains "A95=-0.06444244826370321,0.6464916186759546"
C27 | line | T5\cl_mainline_meeting_20261223\SUPPLEMENT.txt | 36 | contains "[0.104, 5.496]"
C28 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 147 | contains "-0.752 [-1.112, -0.393]"
C29 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 13 | contains "DenseTNT 的数只在 241 的受限文件里"
C30 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_TRANSFER_SCALES_20261226.md | 1965b59bbbd5c16a27c8a8ee4b96896e3f3786af9b00877c21b9c062884f278f
C31 | line | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_ROLES_20261226_2030.md | 22 | contains "只在本人另准后由原保管端核身份、唯一行和支持，单行交本人"
N01 | nocode | 本件的定级、收件、不授权任何动作
N02 | nocode | 我的科学判断、代数推导、建议和英文草稿
N03 | nocode | 本轮一次 Claude Science 运行的复算与造数：run_1mj8tpzs4fpw3gpz949cz7q0ks
N05 | nocode | 没有核到的事、假设
```
