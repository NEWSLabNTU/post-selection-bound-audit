# 解除科学锁：MTR WOMD 首读（交负责人签）

Tier 3 - 若有错，一颗种子的评测标签读取会白白花掉，花掉的不退；签字之前可以改正 [N01]。
Action: none

写于 2026-12-24 13:40，主线总表（二）（Claude 对话）。**本件解除的是科学锁，不是首读批示。** 首读批示和放行期仍由负责人另批；本件不起任何程序 [N02]。实跑走查和证据清单两件在同一目录 [N02]。

## 一　解除的是什么

- MTR WOMD 首读，运行名 mtr_womd_first_read_run1，种子 20261006、20261007、20261008，每颗读一次评测标签 [C01]。
- 先单独读 06。06 的可用性检查和验收都过了，才起 07、08；有一项不过就停下报负责人 [C02]。
- 负责人签了本件，科学这一层就定了：登记页、两处取值、容差、程序包 [N02]。放行草稿里还空着的八格，本件定其中四格（科学锁两格、容差两格）；另四格（首读批示两格、起止时间两格）归负责人的首读批示 [C03]。

## 二　钉住的文件

| 件 | SHA-256 |
|---|---|
| 给主线总表的那一页 | b96f5807…，全长见 [C04] |
| 最终交付 | 5cc83166…，全长见 [C05] |
| 标签源程序 | 6e7cea0f…，全长见 [C06] |
| 看守说明第二版 | 64a58789…，全长见 [C07] |
| 放行草稿 | c652e29d…，全长见 [C01] |
| 程序清单（80 个文件） | 6915eaf0…，全长见 [C08] |
| 分段程序、种子程序、第二套拟合 | cc565c1d…、49a051e2…、df186662…，全长见 [C09][C10][C11] |
| 已签的登记页；签字记录 | 6d87b6c7…、082df4f1…，全长见 [C12][C13] |
| 负责人 12 月 23 日的答复 | bff8a0cd…，全长见 [C14] |

放行件定稿时，执行会话把本件填时后的摘要写进科学锁那两格；程序只核路径和摘要，不核本件写了什么，所以内容以本件为准 [N03]。

## 三　两处取值：照负责人的话，不改

- 匀速对照取最近一对相邻有效帧；没有标注的窗不出标签行 [C15]。放行草稿里写的就是这两个值 [C01]。
- 真账本免标签预跑里，两种匀速取法在三颗的 5,858 窗上一窗都不差 [C16][C17][C18]。

## 四　容差两格：定为 1e-7 和 1e-10

**量到的。** 真账本免标签预跑，两套拟合的最大差（程序里的数）[N03]：

| 颗 | N6 门槛 | S 门槛 | C | W1 | W2 | W4 | 特征 |
|---|---|---|---|---|---|---|---|
| 06 | 7.3e-12 | 1.5e-11 | 3.4e-12 | 1.8e-12 | 2.4e-12 | 1.7e-12 | 2.8e-14 [C19][C20] |
| 07 | 4.7e-12 | 1.2e-11 | 1.1e-12 | 1.8e-12 | 1.8e-12 | 1.0e-12 | 2.8e-14 [C21] |
| 08 | 3.8e-12 | 0 | 2.3e-12 | 1.9e-12 | 2.0e-12 | 8.0e-13 | 2.8e-14 [C22] |

**为什么执行方把两格留空。** 负责人的条件是“不到容差的百分之一就照上面的数写放行件；否则先告诉主线总表，签字前重定” [C23]。毫米各项和特征都不到百分之一 [C24]。N6 的门槛在程序里是三十帧相加、以米计的量，程序用同一个容差比它 [C25]。它的差按程序里的数是 7.3e-12，也不到百分之一；换成毫米是 7.3e-9 毫米，是“1e-7 毫米”的百分之七，字面上不满足 [N04]。

**我的决定。** 两格填 1e-7 和 1e-10，口径写明为“程序里比的数” [N02]：

1. 第一格对每个量按它存的单位生效。S 的门槛和逐窗的 C、W1、W2、W4 是毫米，容差就是 1e-7 毫米。N6 的门槛是米，容差对它等于 1e-4 毫米 [C25][N04]。
2. 第二格 1e-10 管特征 [C26]。

**理由** [N02]

1. 出手标志、所选超参数、S 的选择，两套拟合之间是逐位比的，不走容差 [C27][C28][C29]。容差放不过任何一次“该出手没出手”或“选了另一个对象”；它管的是连续量的末位差 [N03]。
2. 门槛本身不进任何读数。读数由出手标志和各窗的量决定，这两样一个逐位比，一个按 1e-7 毫米比。所以 N6 门槛那一项宽到 1e-4 毫米，不会让哪个读数差出去 [N03]。
3. 收紧没有好处，有代价。比的时候标签已经打开，F 还没有封存；超了容差，那一颗的读取多半就丢了 [C30]。预跑量到的差离 1e-7 有六千倍以上的余量（1e-7 除以 1.5e-11），特征有三千倍以上 [N04]。预跑另按第一格的十分之一试过，也通过 [C24]。

**没有量到的。** 上面是用替身目标量的，不是真标签 [C31]。替身目标由预测造出来，真标签下残差更大，拟合的数值条件可能不同；差会大多少，开标签之前量不了 [N03]。余量是为这个留的。

**什么会让我改主意。** 如果负责人要 N6 门槛也按字面守 1e-7 毫米，就要改程序把两种单位分开比：程序包摘要变，约九小时的预跑要重做 [C32]。它不改变任何读数，我不建议 [N02]。

## 五　起跑前要成立的（科学这一层）

1. **资格回执。** “未来三十帧都有效”的回执本机没找到 [C33]。请执行会话在 241 上只读看一次 Wayformer 首读留下的那一份在不在、窗数是不是 5,858；只报这两项，不开标签。在，说明同一批场景那次读得出来；不在，报负责人定 [N02]。
2. **放行期。** 它只管到 06 开标签 [C34]。建议从签首读批示时起算七十二小时；预跑用的就是七十二小时 [C35][C36][N04]。241 那块盘别人也在用，免标签那一遍可能被拖慢，所以留宽 [N03]。
3. **停住时谁回话。** stage、finish、check 由执行会话回，stage 只回一次；accept 和 end 只由负责人回 [C37]。执行方另加了三处更严的限制：标注文件摘要被拒时它不回 stage；finish 同一处回过两次还缺就先报；剩余空间不到 5 GB 时哪个词都不回 [C38]。三处都是把决定交还负责人，我建议照收 [N02]。

## 六　签字前要知道的两处

这两处在花费之后，没有在真数据上走过，也没法在开标签之前走 [N02]：

1. **真场景文件。** 文件里就是标签，放行之前不能核。有一个摘要不对、连读十次读不出，或有一窗对不上，程序只给 end，那一颗就花掉了 [C39]。
2. **真标签下两套拟合的差。** 见第四节 [C31]。

06 先单独读，正是为了让这两处先在一颗上见分晓 [C02]。

## 七　请负责人签的

1. 容差两格填 1e-7 和 1e-10，口径如第四节 [N02]。
2. 第二节的文件、第三节的两处取值 [N02]。
3. 第五节的三条起跑前条件；第六节两处知情 [N02]。

回“签署解除科学锁（MTR WOMD）”即可。签后本件不改；要改，另出更正件再签。首读批示和放行期另批 [N02]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | c652e29d1f930978fa3707bd6bc223b9c3be71cf438b1e2d37ae28866623b208
C02 | line | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 12 | contains "MTR 先单独读 06"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 14 | contains "放行草稿里只剩这八个空格"
C04 | sha | T5\cl_mainline_mtr_first_read_20261223\FROM_MTR_FINAL_PACKAGE_20261224.md | b96f58076d03073993bb95591dfd46109affe18002c0bc6dc6273dc4c403cd18
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 5cc831664070833b338d417417e09d6577d6d8ba1707e1c0364cce3f581fb621
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 6e7cea0feade8c2a11d8e4adf8f4f11e5c01b3ff9b39df105972c41e376bfbb5
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md | 64a58789ad535e5573aa91eb15a6c00dd688739442e7c8fea6df9a33d99a3f94
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json | 6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | cc565c1d65795e313efe926a16b14adbcffbb9172596e04df4f0a099497de91a
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 49a051e23cbb46e9e275f2202c0893b5720910b1cb1568ab3b29f54c12cc203a
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | df18666243086be57ede90403b0eafd33d3d13ab18609d461173ca523330e2d9
C12 | sha | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 6d87b6c79d0abfd6946aeecab82b5e5f86642babc92edeec12beca97ce697c95
C13 | sha | T5\cl1340_signatures_womd_pages\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md | 082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b
C14 | sha | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | bff8a0cd00785fe6d0088fecf2e2f9d7b60d9d0c09a2ca3dda545b0710079173
C15 | line | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 9 | contains "最近一对相邻有效帧；没有标注的窗不出标签行"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 7 | contains "20261006 windows where the two rules of constant velocity differ: 0, without one: 0"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 14 | contains "20261007 windows where the two rules of constant velocity differ: 0, without one: 0"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 21 | contains "20261008 windows where the two rules of constant velocity differ: 0, without one: 0"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 4 | contains "threshold_N6 7.3e-12 threshold_S 1.5e-11 C 3.4e-12 W1 1.8e-12 W2 2.4e-12 W4 1.7e-12"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 5 | contains "20261006 two copies of the features: 2.8e-14"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 11 | contains "threshold_N6 4.7e-12 threshold_S 1.2e-11 C 1.1e-12 W1 1.8e-12 W2 1.8e-12 W4 1.0e-12"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 18 | contains "threshold_N6 3.8e-12 threshold_S 0.0e+00 C 2.3e-12 W1 1.9e-12 W2 2.0e-12 W4 8.0e-13"
C23 | line | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 14 | contains "不到容差的百分之一就照上面的数写放行件"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 22 | contains "largest of all three: fits 1.5e-11 mm, features 2.8e-14"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 88 | contains "在程序里是三十帧相加、以米为单位的量"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 268 | contains "check(np.max(abs(r.X-x))<=tol_feature and np.array_equal(y,r.y))"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 203 | contains "check(np.array_equal(observed.acted[key],reference['acted'][arm]))"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 210 | contains "abs(h['tau']-v[3])<=eps"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 211 | contains "check(np.array_equal(observed.s_choice,reference['choice']))"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 49 | contains "那一颗的读取多半就丢了"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 48 | contains "这是用替身目标量的，不是真标签"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 24 | contains "= 9.28 h"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 96 | contains "资格回执：没找到"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 63 | contains "'not_valid_now'"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\draft_against_pass.txt | 2 | contains "1798307909026448660"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\draft_against_pass.txt | 17 | contains "1798048709026448660"
C37 | line | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 13 | contains "accept 和 end 只由我本人回"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 186 | contains "剩余空间不到 5 GB 时哪个词都不回"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 98 | contains "那一颗就花掉了"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断、建议与安排
N03 | nocode | 我从所读代码和交付得出的推断，没有另行实测
N04 | nocode | 我的换算与复算：7.3e-12 米乘一千得 7.3e-9 毫米；1e-7 除以 1.5e-11 约六千六百；1e-10 除以 2.8e-14 约三千五百；两个纳秒数相减得 259,200 秒即七十二小时
```
