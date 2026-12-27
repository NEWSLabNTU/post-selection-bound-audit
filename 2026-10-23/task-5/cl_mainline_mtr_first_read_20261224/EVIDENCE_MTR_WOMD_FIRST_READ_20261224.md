# 证据清单：MTR WOMD 首读（主线总表）

Tier 3 - 若有错，读完才发现缺一个量，而这个量读过就没有了；签字之前可以改正 [N01]。
Action: none

写于 2026-12-24 13:40，主线总表（二）（Claude 对话）。每行是登记、负责人的话或读后分析要从这一次读取里拿的东西，和它在正式会走的那条路上由哪一行写下 [N02]。

| 谁要 | 证据 | 哪一行写 | 过了什么时候就没有 | 谁核 | 状态 |
|---|---|---|---|---|---|
| 负责人 12 月 23 日：两套拟合按容差比 [C01] | 第二套拟合与主拟合比过并通过 | 分段程序第 429 行调用 [C02]；比什么见走查第 7 步 [N02] | 标签在内存里的时候 | 程序自己；不过就停住等回话 [N03] | 由本次运行留下。真读时两套拟合实际差多少，我没有找到哪一行把它写下来；登记和负责人的话都没有要这个数，不挡 [N02] |
| 主表 W4、W2、W1 和出手标志 | F_product、F_statistics、F_acted | 分段程序第 310、441 行 [C03][C04] | F 走完之后封存，之后不能再算 | 验收程序 [N03] | 由本次运行留下 |
| 负责人 12 月 23 日：每颗多存三个逐窗的量 [C05] | 私有记录 F_decision | 分段程序第 315 行 [C06]；交付第 80 行 [C07] | 拟合对象在内存里的时候 | 本机专门测试把关正负号；真读时的验收核它与出手标志、门槛一致 [C08] | 由本次运行留下 |
| 登记页：S7 投影与符号各行；不算的四项写成缺 [C09] | F_projection | 分段程序第 219 行列名 [C10]；投影程序第 208 行把两列写成缺 [C11] | 同上 | 验收程序第 279 行起 [C12] | 由本次运行留下 |
| 负责人 12 月 22 日：终点误差五项 [N04] | F_endpoint | 终点程序第 7 行起的定义 [C13] | 同上 | 验收程序第 404 行起 [C14] | 由本次运行留下。算式我没有逐行对登记页；执行方交付写了对照，统筹已验收 [N03] |
| 访问记录 | 每颗一份 ACCESS 文件，开标签之前写下 | 种子程序第 68 行 [C15] | 开标签之前 | 再起同一颗会被拒 [N02] | 由本次运行留下。共用访问日志那两条由执行会话手写，不是程序写 [C16] |
| 标签与模型输入对得上、时间不在 0.1 秒格上的窗数、重读次数 | 扫描完打印的一行 | 种子程序第 84 行 [C17] | 扫描结束时 | 执行会话抄进共用访问日志和首读交付 [C18] | 由本次运行打印；这一行落在哪个文件我没有核 [N02] |
| 没有标注的窗数、认不出的标注个数 | 交接记录里的两个数 | 种子程序第 103 行 [C19] | 读标注时 | 验收 [N03] | 由本次运行留下 |
| “三十个未来帧都有效” | 5,858 窗扫描全部通过本身 | 标签源第 286 行，有一帧无效就拒 [C20] | 扫描时 | 程序 | 由本次运行留下。读之前的资格回执本机没找到 [C21]；起跑前在 241 上只读核一次，见解除科学锁文件 [N02] |

## 没有填成“由本次运行留下”的

没有。标了“我没有核”的三处（真读时两套拟合的实际差、扫描那一行落在哪个文件、终点误差算式与登记页的逐行对照）都不是登记要的新量，或已由执行方交付和统筹验收覆盖；我不把它们写成我核过 [N02]。

```claims
C01 | line | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 9 | contains "容差 0.0000001 毫米和 1e-10"
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 429 | contains "formal(),view.independent,view.tolerance)"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 310 | contains "('F_product',lambda:product_record(out,draws)),('F_statistics',lambda:statistics_record(out,h.z)),"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 441 | contains "keep(out,private,'F_product'"
C05 | line | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 4 | contains "首读每颗多存三个逐窗的量：要"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 315 | contains "keep(out,private,'F_decision',lambda:decision42.record(out,h.z,h.scored))"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 80 | contains "一份新的私有记录 `F_decision`"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 89 | contains "正式读取时的验收只核它与出手标志、门槛一致"
C09 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 38 | contains "Not computed at S7, and written as absent in the output"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 219 | contains "THREE=('F_projection','F_profile','F_endpoint')"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 208 | contains "t.update(magnitude_motion=None, sign_motion=None)"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 279 | contains "def projection(d, ids, f, seed, bad, held):"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\endpoint40.py | 7 | contains "E_FDE     FDE of S0, every final window, L = 0 included"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 404 | contains "def endpoint(d, ids, seed, passed, native, bad, held):"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 68 | contains "put(r.path('ACCESS', self.seed)"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 200 | contains "真读时由我的会话写"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 84 | contains "state='labels scanned'"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 112 | contains "读的时候程序会数出来"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 103 | contains "self.unannotated, self.unresolved"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 286 | contains "need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(), 'label_window')"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 96 | contains "资格回执：没找到"
N01 | nocode | 分级说明
N02 | nocode | 主线总表从所读代码得出的判断，或说明没有核
N03 | nocode | 执行方自述或统筹的验收，没有由我另行实测
N04 | nocode | 负责人的话见 T5\cl1334_first_read_fields\OWNER_FDE_AGGREGATES_20261222.txt，本件没有逐字引用
```
