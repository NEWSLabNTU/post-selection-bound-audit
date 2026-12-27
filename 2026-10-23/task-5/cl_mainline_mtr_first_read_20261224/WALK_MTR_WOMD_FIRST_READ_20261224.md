# 真跑走查：MTR WOMD 首读（主线总表）

Tier 3 - 若有错，一颗种子的评测标签读取会白白花掉，花掉的不退；这份走查在签字之前可以改正 [N01]。
Action: none

写于 2026-12-24 13:40，主线总表（二）（Claude 对话）。走的是最终程序包里正式读取会走的那条路，一颗种子一个进程 [C01][C02]。执行方的交付里另有它自己的走查和多轮复核，本件是我照代码读出来的一份，供解除科学锁用 [C03][N02]。

## 一　逐步

| 步 | 在哪里 | 留给下一步的 | 会在哪里出错 | 出错的代价 | 走过没有 |
|---|---|---|---|---|---|
| 1 放行检查与起跑前条件 | 种子进程开头；见程序说明第 3 行和第 140 行 | 已核的放行件；三颗的免标签回执 | 放行件栏目不合、回执缺、盘或内存不够、这一颗已有访问记录 | 不花标签 [C04][C05] | 免标签预跑在真账本上走过，三颗退出码都是 0 [C06]。登记、科学锁、首读批示、访问日志这几栏预跑没有走过 [C07]；它们在花费之前，拒了不花 [N03] |
| 2 标签源就位 | 第 62 行 | 绑定表、解码程序 | 场景文件或标注文件不在、解码程序摘要不对 | 不花标签 [C08] | 真绑定文件上 5,858 窗的绑定和历史核过 [C09]。场景文件在不在，要到正式起跑才第一次问 [C09]；在花费之前 [N03] |
| 3 放行期 | 第 63 行，只管第一颗 | 无 | 过期 | 不花标签，但要重签放行件、重跑免标签那一遍 [C10][N03] | 这一行在打开标签源的函数里，免标签预跑不经过它；它在花费之前 [N03] |
| 4 写访问记录 | 第 68 行，独占新建并落盘 | 这一颗的读取从此算已用 | 文件已存在 | 拒绝，不重复花 [C11] | 自造数据走过 [N03] |
| 5 扫描 5,858 窗的未来真值 | 第 76、77 行；标签源第 284、286 行 | 内存里的真值 | 场景文件摘要不对或连读十次读不出；某一窗的时间、坐标、有效位与模型吃进去的对不上；未来三十帧有无效帧 | 标签没有读全，程序只给 `end`，这一颗花掉 [C12][C13][C14][C15] | **真场景文件没有走过**：它们里面就有标签，放行之前不能核 [C13]。走过的是自造文件；同一批自造文件上，这份标签源与 Wayformer 首读的两个原件逐位相同（执行方自述）[N03] |
| 6 读标注 | 标签源第 289 至 309 行 | 每窗的标注集合；没有标注的窗不出标签行 | 标注文件摘要被拒 | 停住，只有负责人能回 `stage`（执行方加的限制）[C16][N03] | 自造文件走过 [N03] |
| 7 F 走完，拟合，两套拟合比较 | 分段程序第 429 行；第二套拟合第 203、210、211、216、268 行 | 主拟合的结果 | 出手、所选超参数、S 的选择不逐位相同；门槛或逐窗的 C、W4、W1、W2 差超过容差第一格；特征差超过第二格 | 这时标签已开、F 还没有封存；能回的是 `stage` 或 `end`，`stage` 用同一份标签和同一个容差重算，多半还是同一个差，这一颗多半就丢了 [C17][C18][C19][C20][C21][C22][C23] | 真账本上用替身目标走过，按容差的十分之一也通过 [C24][N03]。**真标签下的差没有量过**，也没法在开标签之前量 [N03] |
| 8 封存 F，再做 C 和其余记录 | 分段程序第 441 行 | 已封存的 F | 写盘失败、C 出错 | 停住等回话；重算出的 F 要与已封存的逐字节相同 [C25][N03] | 自造数据走过，含 C 坏一字节和重算 [N03] |
| 9 验收；06 过了才起 07、08 | 看守说明 | 06 的可用性检查和验收结果 | 06 有一项不过 | 07、08 不起，报负责人 [C26] | 这一条靠看守说明，不靠程序 [C27] |
| 10 合并与合并后的验收 | 放行件条件第 4 条 | 合并件 | 验收不过 | 不碰标签，可以重做 [N03] | 自造数据走过 [N03] |

## 二　花费之后、没有在真数据上走过的两处

1. **第 5 步，真场景文件。** 它不能在开标签之前走：文件里就是标签 [C13]。能在开标签之前补的一点见解除科学锁文件的起跑前条件：核对 Wayformer 首读留下的资格回执在不在 [C28][N02]。那次读的是同一个转换目录，回执在，说明这些场景当时读得出来、未来三十帧都有效 [C28][N03]。
2. **第 7 步，真标签下两套拟合的差。** 量到的是替身目标下的差 [C24]。容差怎么定、留了多少余量，写在解除科学锁文件里 [N02]。

这两处都要负责人知情后签字，我不能替他判 [N02]。

## 三　各步之间的等待与共用资源

- 首读估计六个多小时，是执行方的推算，没有试过；读标签文件的时间没有量过 [C29][C30]。
- 241 的那块盘别人也在用。预跑时执行方的读盘被压到很慢过 [N03]。放行期只管到 06 开标签，定期限时要留宽 [C10][N03]。
- 停住等回话时，标签留在进程内存里；进程死了，还缺的记录就没有了 [N03]。谁回哪个词，照负责人 12 月 23 日的话和看守说明 [C26]。

## 四　我读了什么，没读什么

- 整份读了：标签源程序；给主线总表的那一页 [C02][C01]。
- 读了与花费有关的段落：种子程序第 1 至 12、51 至 123、136 至 142、257 至 300 行；分段程序第 404 至 441 行；第二套拟合第 199 至 216、259 至 287 行；最终交付第一、二、四、五、七、八、九节 [C04][C17][C19][N04]。
- 按分工没有读：验收、合并、存盘、账本读取、投影、终点误差这些程序，看守说明的正文，交付的第三、六、十、十一节 [N04]。这些属于工程验收，由统筹收；本件和解除科学锁文件里凡是靠它们的话，都标了“执行方自述” [N02]。

```claims
C01 | sha | T5\cl_mainline_mtr_first_read_20261223\FROM_MTR_FINAL_PACKAGE_20261224.md | b96f58076d03073993bb95591dfd46109affe18002c0bc6dc6273dc4c403cd18
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 6e7cea0feade8c2a11d8e4adf8f4f11e5c01b3ff9b39df105972c41e376bfbb5
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 5cc831664070833b338d417417e09d6577d6d8ba1707e1c0364cce3f581fb621
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 3 | contains "there spends nothing"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 140 | contains "'attempt_consumed'"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 27 | contains "prelabel rc 0"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\draft_against_pass.txt | 15 | contains "/science_lock"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 62 | contains "self.source.ready()"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 97 | contains "5,858 窗的绑定和模型吃进去的历史全部通过"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 63 | contains "'not_valid_now'"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 68 | contains "put(r.path('ACCESS', self.seed)"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 76 | contains "self.source.scan(rows)"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 98 | contains "那一颗就花掉了"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 286 | contains "need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(), 'label_window')"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 266 | contains "('stage', 'end') if self.truth.scanned is not None else ('end',)"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 289 | contains "def annotations(self, ids):"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 429 | contains "formal(),view.independent,view.tolerance)"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 203 | contains "check(np.array_equal(observed.acted[key],reference['acted'][arm]))"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 210 | contains "abs(h['tau']-v[3])<=eps"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 211 | contains "check(np.array_equal(observed.s_choice,reference['choice']))"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 216 | contains "np.isfinite(value).all() and np.all(np.abs(value-"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 268 | contains "check(np.max(abs(r.X-x))<=tol_feature and np.array_equal(y,r.y))"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 49 | contains "那一颗的读取多半就丢了"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 48 | contains "这是用替身目标量的，不是真标签"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 441 | contains "keep(out,private,'F_product'"
C26 | line | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 12 | contains "MTR 先单独读 06"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 160 | contains "靠看守说明，不靠程序"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 96 | contains "资格回执：没找到"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 61 | contains "这是推算，没有试过"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 65 | contains "读标签文件的时间，没有量过"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断与安排
N03 | nocode | 执行方自述或我从所读代码得出的推断，没有另行实测
N04 | nocode | 本轮的阅读范围
```
