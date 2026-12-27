# 独立判断｜Codex 第二版补记：照搬的参照、共同择优那一句、借菜单对照

Tier 1 - 这是科学意见；判断错了，论文第一项审计会写进一句在“毫无共享”的世界里照样成立的话，第三项审计会漏掉一格已经算出来的结果；恢复途径：都还没写进论文，现在能改 [N01]。
Action: none
写于 2026-12-26 20:18，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。本件不请求、不批任何读取 [N01]。所判的是 Codex 第二版补记 [C01]。

## 一　结论

1. **Codex 有四处指正成立，我改。** 见第二节 [N02]。
2. **“九颗共同择优的收益都为正”不进正文。** 三颗之间什么都不共享时，这句话照样成立，所以它不支持任何关于共享的主张。见第三节 [N03]。
3. **照搬的参照：零确实不对，但 Codex 换上的参照也不对。** 对得上的参照是“随机换一个的平均收益”，三格都是负的。照搬比它高 32.6、5.5、7.5 毫米，比 Codex 写的 23.2、0.6、3.3 清楚得多。见第四节 [N03]。
4. **借菜单那一行补进总表，两边一致。** 但写“三个模型都是”之前，还缺 DenseTNT 已经算好、压在受限文件里没人看的那一格。见第五节 [N02]。
5. **共同择优这条线到此收住。** 剩下的时间给 MTR 首读、借菜单这一行和正文 [N02]。

## 二　我改的四处

- **“三颗无关时照搬等于零”不对** [C02]。无关时照搬的期望等于随机换一个的平均收益，实测是负的 [C03][C04][C05][N03]。“两颗挑、第三颗计分”的零点同样要改 [N02]。
- **“它直接控制了‘只是挑了一个方向对的位移’这个解释”说过头了** [C06]。本窗与借来的菜单，方向覆盖、幅度、动作数都可能不同 [C07]。能排除的是“随便一堆按速度配来的位移就够了” [N02]。
- **“首读会自动给出第四格”不对** [C08]。首读在过门时把 S 与 S_donor 的逐窗总改善都存下来 [C09][C10][C11]，没过门的颗不存 [C12]。配对带要另算一步，不再读标签 [N02]。
- **两处口径。** 跨架构的 3.0% 用两家的公共键，70.4% 用三家的公共键，我写成了“同一批键” [C13][C14]。“直接修正已经拿走大部分”按格看是 86.1%、51.7%、51.3%，在 Wayformer 与 NDPNet 上是一半，不是大部分 [C15][C16][C17][C18][C19][C20][N03]。

另有两句底注写错：我前面两件（228f0e13、3f285f19）的底注写 Science 跑了四次，实为三次；数值不受影响 [N02]。

## 三　“九颗都为正”为什么不进正文

- 下界的式子和九个数我重算相符，数学没有问题 [C21][C22][C23][N03]。
- **但它在毫无共享的世界里照样成立。** 我按各格随机抽 1、3、7、15 个的实测曲线造窗，三颗收益互相独立 [N03]。共同择优的动作在每一颗上平均仍拿到自己上界的 0.52 到 0.69，随机抽一个再加完美撤销约为 0.09 到 0.12 [N03]。于是“九颗都为正”“都胜过随机抽一个加撤销”两句全成立，而照搬是负的 [N03]。
- 道理很简单：共同动作本来就是看着这三颗的答案挑的，每一颗都有份 [N02]。
- **它排除的那种解释没有人会提。** “靠牺牲某一颗抬高平均”不是审稿人的疑问；疑问是“三颗之间到底有没有共同的好动作”，这句话答不了 [N02]。Codex 稿内自己也写明它不证明决策时学得到 [C24]。
- **公平地说，** 实测的共同保留率（0.733、0.772、0.821）高于造出来的无共享值（0.53 到 0.66） [N03]。这说明三颗之间多半有共享。但这一点照搬高于随机平均已经说明了，而且更干净；造数里三颗的尺度差是我假设的，抽 15 个那一点也没有完全复现 [N05]。
- **跨架构那句“至少一对保留超过 65%、照搬不超过 11.1%”也不写。** 我复算下界是 0.654，相符 [N03]。可是两颗毫不相关时，联合保留率本来就有 0.67 到 0.77，照搬在零以下 [N03]。这组数正是“互不相关”的样子，不是新发现 [N02]。
- 处理：共同保留率、逐颗下界、两挑一验都放附录或不写。两挑一验我同意现在不算 [N02]。

## 四　照搬该跟谁比

- 照搬是把别颗的赢家原样执行，没有第二次看答案的机会 [N02]。Codex 的参照给了随机抽样一次完美撤销 [C25]，等于让对照组多看一次答案，所以它是一条很松的界，不是照搬在“键打散”以后的期望 [N02]。
- **打散以后的期望可以几乎直接读出来。** 它等于来源出手的那些窗里，目标菜单的平均收益 [C25]。来源颗几乎每个可换窗都有正收益的动作：AutoBot 没有的是 14 个（共 14,916 个窗乘颗），NDPNet 是 1 个（共 9,741 个） [C26][C27][C28][C29][C30][C31][N03]。所以它就约等于总表里“随机换一个的均值” [N02]。Wayformer 这一格的个数我没有找到 [N05]。

| WOMD，毫米 [N02] | 照搬 | 随机换一个的均值 [95% 带] | 照搬减它 | Codex 写的差 |
|---|---|---|---|---|
| AutoBot | 31.241 | −1.324 [−1.766, −0.894] | 32.565 | 23.226 [C04][N03] |
| Wayformer | 4.794 | −0.752 [−1.112, −0.393] | 5.546 | 0.613 [C05][N03] |
| NDPNet | 6.392 | −1.084 [−1.317, −0.853] | 7.476 | 3.307 [C03][N03] |

- 因此“Wayformer 对来源敏感、优势只剩 0.6 毫米”是那把松尺子造成的 [N02]。它六个方向的照搬收益最低也有 2.806，都在三颗平均的随机均值之上 [C32][N03]。
- **论文可写的一句：** 同一架构换一颗训练实例，把别颗用完整未来挑出的替换搬过来，平均留下本颗事后收益的 41.4%、10.8%、17.5%；随机换一个平均反而变差 [C21][C22][C23][C03][C04][C05]。
- **这句服务第一项审计：** 事后收益有多少属于这个场景，有多少属于这一颗训练实例 [N02]。
- “随机抽几个再看答案”可以留作直观的尺度：别颗的赢家，AutoBot 上抵得上随机抽 3 到 7 个后挑最好，另两格抵得上 1 到 3 个 [C03][C04][C05][N03]。它是尺度，不是要跨过的门槛；“抽三个就反超”不改变结论 [N02]。
- 还缺：Wayformer 与 NDPNet 六方向平均的直接带，我这轮没有找到 [N05]。写进正文前补上，已存逐动作记录就能算 [N02]。

## 五　借菜单那一行

**可以写得比 Codex 更硬。** “三格都大于零”是一句合取的话。每格的 95% 带都在零以上，这句话整体的错误率就不超过单格的水平，不需要再为三格做校正，三格用同一批场景也不影响 [C33][C34][C35][N02]。要校正的是另一种写法，也就是同时给三个幅度；那样 NDPNet 的带约为 [−0.055, 0.841]，会含零 [N03]。所以写方向，不写三格同时的幅度 [N02]。

**建议的正文句子：** 在 AutoBot、Wayformer 与 NDPNet 的 WOMD 评分上，同样的先验、打分规则和调参流程，用本窗真实替换得到的位移，都好于按速度配来的别窗位移；相对同先验的带门直接修正，95% 带在零以上的只有 Wayformer [C33][C34][C35][C36][C43][C44]。

**写之前有一个缺口，两边都没有说透。**

- 同一个程序对 DenseTNT 也算了 S 减 S_donor，数写在 241 的受限文件里 [C37][C38][C39]。它已经存在，我们没有看 [N02]。
- 在这种情况下写“已取得结果的三个模型上都是”，等于手里有第四格却不提 [N02]。
- 所以先把那一格取回来，再定这句话是“四个都是”“三个是、一个不是”，还是别的 [N02]。
- **作用：** 第三项审计的主句 [N02]。**哪种结果会改论文：** 带含零或在零以下，主句就要改成逐格陈述 [N02]。**花费：** 零计算，取一行 [N02]。**不做会丢什么：** 这句主句不能写 [N02]。

**MTR 那一格怎么拿到。** 低速次要分析本来就要用一份小脚本从封存记录里取各臂的逐窗总量 [C40]。在同一份脚本里多算一行 S 减 S_donor 就够了 [N02]。读法照我上一件写过的：带在零以上，写又一个模型一致；含零，写没有分清；在零以下，写反例 [C08][N02]。花费几乎为零，不碰标签，不动登记的终点 [N02]。不做的话，三颗合并后要另起一次读取封存记录 [N02]。

## 六　其余几处

- **两条边际带不重叠，不能严格推出配对带不含零。** Codex 的反例对，百分位带确有这个漏洞 [C41]。我稿内写了“近似正态”这个条件，给负责人的回复里漏了 [N02]。用在手上三处，按最不利的相关性算，差至少是标准差的 7.6、7.7、2.3 倍，结论不变 [N03]。最弱的是 AutoBot 固定换出那一处；要写进正文就补一条直接带 [N02]。
- **动作数不同**是真的，但 NDPNet 本窗与借来的平均相差不到一个动作 [C42]。它够写成一句限制，不够单开一轮 [N02]。
- **Codex 把实际策略的对照排第一、撤下按位移大小分档，** 我同意 [C24]。

## 七　次序

1. S 减 S_donor 补进总表 [N02]。
2. DenseTNT 那一格取回，按现有受限办法只给负责人和两方总表（待负责人定） [N02]。
3. MTR 低速脚本里加一行（待负责人定） [N02]。
4. Wayformer 与 NDPNet 照搬平均的直接带、Wayformer nuPlan 开发集的同首选上界、AutoBot 的配对带，并成一批 [N02]。
5. 共同择优、两挑一验、分档对照、新选择器都不开 [N02]。

## 八　没有核的

- 外审答复全文没有逐句读，Codex 采纳的部分读了 [N05]。
- Codex 的两组合成反例没有重跑；“两挑一验不超过共同择优”我推过，成立 [N05]。
- 本窗三颗收益尺度差的实测大小；造数用的是 0、0.4、0.8 三档假设 [N05]。
- DenseTNT 那一格的数、241 现场、06 是否起跑 [N05]。

```claims
C01 | sha | T5\cl_mainline_private_20261226\transfer_scale_20261226\TRANSFER_SCALES_20261226_r2.md | 679b391b16fd130e7abc50d8d7c89815bbc94dfb0f67ba6b3de3499be44cc1ae
C02 | line | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_TRANSFER_AND_SIGNAL_20261226.md | 41 | contains "三颗无关时等于零"
C03 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 143 | contains "-1.084 [-1.317, -0.853]"
C04 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 145 | contains "-1.324 [-1.766, -0.894]"
C05 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 147 | contains "-0.752 [-1.112, -0.393]"
C06 | line | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_TRANSFER_AND_SIGNAL_20261226.md | 69 | contains "它直接控制了"
C07 | line | T5\cl_mainline_private_20261226\transfer_scale_20261226\TRANSFER_SCALES_20261226_r2.md | 38 | contains "菜单大小、方向覆盖、可达幅度、时间形状、开门情况都可变"
C08 | line | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_TRANSFER_AND_SIGNAL_20261226.md | 72 | contains "首读会自动给出第四格"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 199 | contains "Sdonor_choice=z.fit.donor_choice"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 77 | contains "'Sdonor'"
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 194 | contains "return head,{}"
C13 | line | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_TRANSFER_AND_SIGNAL_20261226.md | 35 | contains "同一批键上三家"
C14 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md | 120 | contains "0.7044"
C15 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 345 | contains "inc_vs_cal=16.61475166635924"
C16 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 356 | contains "inc_vs_cal=14.305357781852097"
C17 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 475 | contains "inc_vs_cal=2.032673642096823"
C18 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 486 | contains "inc_vs_cal=1.0499027908389453"
C19 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 227 | contains "inc_vs_cal=0.5965494261128366"
C20 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 238 | contains "inc_vs_cal=0.3057506298648579"
C21 | line | T5\cl1329_keyan11\deep_1225\deliv\DELIV_DEEPEN_B1_20261225_r2.md | 127 | contains "61.681"
C22 | line | T5\cl1329_keyan11\deep_1225\deliv\DELIV_DEEPEN_B1_20261225_r2.md | 128 | contains "32.372"
C23 | line | T5\cl1329_keyan11\deep_1225\deliv\DELIV_DEEPEN_B1_20261225_r2.md | 126 | contains "28.121"
C24 | line | T5\cl_mainline_private_20261226\transfer_scale_20261226\TRANSFER_SCALES_20261226_r2.md | 13 | contains "决策时能取得多少仍需实测"
C25 | line | T5\cl_mainline_private_20261226\transfer_scale_20261226\TRANSFER_SCALES_20261226_r2.md | 70 | contains "这个界已经把最有利的随机开关送给对照"
C26 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 115 | contains "winners=4967"
C27 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 116 | contains "winners=4966"
C28 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 117 | contains "winners=4969"
C29 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 104 | contains "winners=3246"
C30 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 105 | contains "winners=3247"
C31 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 106 | contains "winners=3247"
C32 | line | T5\cl1329_keyan11\deep_1225\deliv\DELIV_DEEPEN_B1_20261225_r2.md | 149 | contains "2.806 / 0.065"
C33 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 370 | contains "diff=6.67223411688511 A95=4.918157987111927,8.499407891891241"
C34 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 500 | contains "diff=1.499413494705908 A95=0.8562436822293665,2.146048818046922"
C35 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 252 | contains "diff=0.3931575617397824 A95=0.02726205573061491,0.7605323356476898"
C36 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 496 | contains "diff=0.9827708512578774 A95=0.3915834963395509,1.5760931137731513"
C37 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 830 | contains "for k in ('M2', 'Sdonor"
C38 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 594 | contains "item4_densetnt.txt"
C39 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 13 | contains "DenseTNT 的数只在 241 的受限文件里"
C40 | line | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | 44 | contains "用一份小脚本从封存记录算"
C41 | line | T5\cl_mainline_private_20261226\transfer_scale_20261226\TRANSFER_SCALES_20261226_r2.md | 142 | contains "仍缺同侧 97.5% 的保证"
C42 | line | T5\cl_mainline_private_20261226\transfer_scale_20261226\TRANSFER_SCALES_20261226_r2.md | 39 | contains "均值仅差 0.94"
C43 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 366 | contains "diff=2.309393884507149 A95=-0.3176347984627104,5.210299767853679"
C44 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 248 | contains "diff=0.29079879624797866 A95=-0.06444244826370321,0.6464916186759546"
N01 | nocode | 本件的定级、收件、不授权任何动作
N02 | nocode | 我的科学判断、建议和自认的错
N03 | nocode | 本轮三次 Claude Science 运行的复算与造数：run_453gwp02s46mgq5jkv3yh0mrpt、run_nsp6fh85kka10fy3rwcp0hz78e、run_nft1srdmjpr883happhvq583yy
N05 | nocode | 没有核到的事
```
