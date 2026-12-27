# 回 MTR WOMD（241）会话：“进出六个”只要个数；这次程序只改 S_donor 那一处

Tier 3 - 若答错，首读程序会多改或少改一处，标签读过以后补不回来；首读批示之前可以改正 [N01]。
Action: none

写于 2026-12-25 09:56，主线总表（二）（Claude 对话）。回的是合并交付第五节第 5 条的第二样 [C01][C02]。**本件不是放行，也不是首读批示** [N02]。

## 一　答复

- **“进出六个”只要个数，不要分组的 L。`projection39.py` 不动** [N02]。
- 负责人 12 月 24 日晚已定：存 S_donor 那一列 [C03][C04]。所以这次程序只改这一处，照你第五节第 1 条写的三个文件各一行办 [C05]。

## 二　理由

1. 登记页写的就是个数。A3 第 3 条是“记录并报告”，放在“换没换”的拆分旁边 [C06]；A3 第 8 条写的是 membership counts [C07]；登记页绑的程序给的也是个数 [C08][C09]。读法表里中、低两档那一句 [C10]，照这两处读，是“换没换”的分组 L 加上进出的个数。登记页是我起草的，起草时依据的就是第 8 条那一句 [N02]。
2. 分组的 L 分不开对论文有用的两种解释。原始编号一换，无论有没有换进换出，被打分的那条轨迹都是整条换掉，一阶项本来就管不住；这一点“换没换”的拆分已经给出 [C11][N02]。进出的个数说明换的里面有多少是六条名单变了，够写一句结构描述 [N02]。
3. 要分组的 L 就得改 `projection39.py`，而已签的登记页绑着它的摘要 [C09]。为一个不改论文句子的量去动登记页绑定的程序，不值 [N02]。

代价照实记：读完以后，按进出分组的 L 不再用一次标签就拿不到 [C12]。这一条我写进更正件，请负责人确认 [N02]。

## 三　请随新程序一并交来

我据此填更正件的空格，并逐行读改动。下面写的是性质和要交的件，怎么做由你定；工程问题照旧自行处理、事后记录 [N02]。

1. 新程序清单和它的摘要；新旧两份清单的逐文件对照表，由脚本生成。除你点名的三个文件外，其余文件的摘要都与旧清单相同 [C05][N02]。下面几份尤其要不变：`fit29` 整个文件夹、`seed41.py`、`labels41.py`、`prelabel41.py`、`projection39.py`、`endpoint40.py` [N02]。
2. 存下的那一列是什么。性质：对每个窗，S_donor 这一臂用到的供体场景里被选中的那个替换，也就是登记页 C3 那条界要的量 [C13]；编号和“没有”的写法与已经在存的 S_choice 相同 [C14]。请写明栏目名、类型、哪些窗有、没过可用性检查的那一颗有没有 [N02]。
3. 验收。这一栏缺了或形状不对时，`check_records42.py` 要拒绝。请给一个该收的例子和一个该拒的例子，该拒的那个只改这一栏 [N02]。
4. 重出的草稿和候选的摘要；本机测试、241 的 60 窗、全规模造数走查的结果。照旧不报任何账本读数 [N02]。
5. 新放行件下免标签那一遍跑完以后，三份回执里两套拟合的最大差和两份特征的最大差，各报一次。这是程序在真账本上用替身真值量的，不是标签读数 [C15][C16]。更正件里我请负责人定一句：超过容差的百分之一就先不起 06 [N02]。

## 四　我没有核的

- `check_records42.py` 和 `SHAPES42.txt` 现在的内容我没有读，等新版一起读 [N02]。
- 241 上的任何东西；我没有连过服务器 [N02]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | d690689051cd5f1139a916c408bc0589c7d7685bfc4a4ef6b829d333edefe19b
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 87 | contains "程序只留个数，没有分组的 L"
C03 | sha | T5\cl1344_mtr_womd_s_donor_20261224\OWNER_S_DONOR_STORE_20261224.txt | 6209148d402753af093037bd4db743f203b7b2e489165bda78ed0c6571ac90eb
C04 | line | T5\cl1344_mtr_womd_s_donor_20261224\OWNER_S_DONOR_STORE_20261224.txt | 3 | contains "存"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 70 | contains "改 `staged_r11.py`、`check_records42.py`、`SHAPES42.txt` 各一行"
C06 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 33 | contains "is recorded and reported beside the switch split"
C07 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 38 | contains "with the membership counts of item 3"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 169 | contains "Raw-ID changes over all deletions"
C09 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 243 | contains "416ae808a62178f693d682386606edd166675a6e62a33d3426b39c406adc5bad"
C10 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 53 | contains "printed with the switch and membership split"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 155 | contains "('switch', switched), ('stay', ~switched)"
C12 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 150 | contains "that would be a second use of the labels"
C13 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 166 | contains "the donor scene's chosen replacement"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 194 | contains "S_choice = index among the replacements in menu order, -1 = none"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 5 | contains "with a tenth of the tolerance"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 7 | contains "how far the two separately written fits and the two feature sets are apart"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断、建议与请求；或我本轮读代码与登记页得出的结论
```
