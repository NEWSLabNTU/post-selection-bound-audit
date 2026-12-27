# 签字记录：MTR WOMD 首读解除科学锁文件的更正件

Tier 3 - 若这里记错，首读会按一份没有签过的文件、或记错了的决定起跑；首读批示之前都能改正 [N01]。
Action: none
写于 2026-12-26 01:15，主线总表（二）（Claude 对话）。本件记负责人的签字和他同时定下的各句。它不是首读批示，不放行任何读取 [N01]。

## 一　负责人的话

- 原话：“我签 MTR WOMD 更正件，第三节那一句和第七节各句照建议写。”签字的时刻记在原话记录件第 1 行 [C01][C02]。
- 此前他的条件是检查没问题就签 [C03]。签字前的核对六项都相符 [C04]。

## 二　签的是哪一份

- 更正件：盘上的摘要与定稿时相同，也与放行件候选第四版里填的科学锁摘要相同 [C05][C06]。
- 它与 12 月 24 日签的原件合读：更正件写到的地方以更正件为准，原件其余各条仍有效 [C07]。

## 三　他定下的各句

下面 13 句逐句出自更正件，由脚本从更正件读出，行号见各句的出处 [N02]。第 1 句来自第三节，其余来自第七节；它们由首读批示带上 [C05][N02]。

| # | 更正件里的位置 | 定下的话 | 出处 |
|---|---|---|---|
| 1 | 第三节 | 新放行件下三份免标签回执里，两套拟合的最大差若超过 1e-9，或两份特征的最大差超过 1e-12，执行会话不起 06，先报主线总表（二） | [C11] |
| 2 | 第七节第 1 句 | 场景文件已经扫完、主结果还没有封存时停下的，不论是哪一条检查，也不论标注读没读完，谁都不回 end，进程留着。执行会话只报停在哪一步、是哪一类，不报任何由标签算出的数。等我看过再定。 | [C12] |
| 3 | 第七节第 2 句（1）坐标系 | 坐标系：以被预测的那辆车（场景的自车）在预测时刻的位置为原点、朝向为 x 轴；前两维是米。 | [C13] |
| 4 | 第七节第 2 句（2）干跑 | 04 号补充登记要的‘用替身真值从头到尾干跑一次’，按两段认：12 月 25 日真账本配造的真值，从正式入口走到三颗交接和合并验收，用的是存 S_donor 的那一版程序；本件钉的这一版在全规模造数上落盘、验收并合并，签字后由它自己在三颗真账本上跑免标签全程。两版之间改的是合并一处和两份补充记录。 | [C14] |
| 5 | 第七节第 2 句（3）正控 | MTR WOMD 的正控在它自己的真账本上做：用本件钉的程序，配一份植入了决策时可认信号的造数真值、一份不植入的造数真值，各走一颗。植入的认得出、不植入的认不出，才起 06；结果报我。 | [C15] |
| 6 | 第七节第 2 句（4）父进程与 accept | 放行件条件 1、2 里的‘父进程’，指这一颗自己的进程；我用 accept 放行的缺项，算已经处理，可以交接。 | [C16] |
| 7 | 第七节第 3 句（1） | minFDE@6：确认“不印”。 | [C17] |
| 8 | 第七节第 3 句（2） | “进出六个”：确认“只要个数”。 | [C18] |
| 9 | 第七节第 3 句（3） | C 一侧靠标注的 38 行描述：确认“证书账本一侧不算”。 | [C19] |
| 10 | 第七节第 4 句（1）旁支与补充表 | 投影、12b、终点误差里有一项算不成：这一颗先停着，执行会话回 finish 重算，两次仍不成报我。合并时补充表算不出：主表有效，补充表事后从三颗封存的记录补算，不读标签。 | [C20] |
| 11 | 第七节第 4 句（2）两份补充记录 | 起 06 之前，本件钉的程序先在真账本配造的真值上把 F_gain、F_pick 写成一颗并通过它自己的核对。正式读取时写不成，各试两次后记缺、不停。 | [C21] |
| 12 | 第七节第 4 句（3）06 单独起 | 06 单独起，不用 all。06 的可用性检查和验收都过了再起 07、08；有一样没过，或靠 accept 才交接的，先报我。 | [C22] |
| 13 | 第七节第 4 句（4）三十帧 | 照现在的程序读：有一窗未来三十帧不满，这一颗停在主结果以前，照第 1 句办。 | [C23] |

## 四　没有定的

- 首读批示还没有下。它要写明放行件候选的摘要和下批示的时刻 [C05][N03]。
- 我的建议不变：等起 06 之前那一趟交付、我判过以后，再请负责人下批示 [C04][N03]。
- 更正件第九节第 4 条“跨家族复核不另做”是我的判断，负责人签的时候没有另说；照更正件原文办 [C05][N03]。

## 五　首读批示的格式（读执行方现有的填写程序得到）

- 批示文件的正文要有“MTR WOMD”字样 [C08]。
- 正文要有候选的摘要或候选的文件名 [C09]。
- 正文要有下批示的时刻，写成“年-月-日 时:分”的样子；程序拿它算放行期，从那一分钟起 72 小时 [C10][C24]。
- 批示的文件名用英文字母、数字、点、下划线和连字符，并且不能与签字夹里已有的三个件同名 [C25]。
- 执行方若换了新一版填写程序，以新版为准；我读的是这一版 [N03]。

## 六　签字以后

- 更正件按候选写明的路径放进 241 的签字夹，放好后核摘要等于候选里的值；这一步不起任何读取 [C06][N04]。
- 起 06 之前那一趟照常做完并交付；它是上表第 5、11 两句要的那一趟 [C15][C21][N04]。
- 交付到了我判；判过以后我出批示稿，请负责人下批示 [N04]。

```claims
C01 | line | T5\cl_mainline_owner_20261226\OWNER_SIGN_MTR_WOMD_CORRECTION_0112_20261226.txt | 3 | contains "我签 MTR WOMD 更正件，第三节那一句和第七节各句照建议写。"
C02 | line | T5\cl_mainline_owner_20261226\OWNER_SIGN_MTR_WOMD_CORRECTION_0112_20261226.txt | 1 | contains "2026-12-26 01:12"
C03 | line | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | 5 | contains "如果检查没问题的话我就签字"
C04 | sha | T5\cl_mainline_mtr_sign_check_20261226\CHECK_BEFORE_SIGNING_MTR_WOMD_20261226.md | f94924ad6a72414ba4e8d6bd11c78bd1abcaec98a141e153133ad16826f87624
C05 | sha | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json | 73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9
C07 | sha | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | cc4bfe90daa3f26d1d4c3de72cfb3f1a9ef857b61fbb12710b215a8c89bfc3c9
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\fill_ruling44.py | 28 | contains "ruling_does_not_say_MTR_WOMD"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\fill_ruling44.py | 29 | contains "ruling_does_not_name_this_candidate"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\fill_ruling44.py | 31 | contains "time_not_in_the_ruling"
C11 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 53 | contains "新放行件下三份免标签回执里，两套"
C12 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 103 | contains "场景文件已经扫完、主结果还没有封"
C13 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 114 | contains "坐标系：以被预测的那辆车（场景的"
C14 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 120 | contains "04 号补充登记要的‘用替身真值"
C15 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 125 | contains "MTR WOMD 的正控在它自己"
C16 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 130 | contains "放行件条件 1、2 里的‘父进程"
C17 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 137 | contains "minFDE@6：确认“不印”。"
C18 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 139 | contains "“进出六个”：确认“只要个数”。"
C19 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 141 | contains "C 一侧靠标注的 38 行描述："
C20 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 143 | contains "投影、12b、终点误差里有一项算"
C21 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 145 | contains "起 06 之前，本件钉的程序先在"
C22 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 147 | contains "06 单独起，不用 all。06"
C23 | line | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | 149 | contains "照现在的程序读：有一窗未来三十帧"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\fill_ruling44.py | 2 | contains "72 hours from the minute of the ruling"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\fill_ruling44.py | 26 | contains "name_of_another_signed_file"
N01 | nocode | 本件的定级与性质
N02 | nocode | 第三节各句的取法：脚本从更正件的原文读出，没有手抄
N03 | nocode | 没有定的各项与我的建议
N04 | nocode | 签字以后的次序；执行上的安排由统筹定
```
