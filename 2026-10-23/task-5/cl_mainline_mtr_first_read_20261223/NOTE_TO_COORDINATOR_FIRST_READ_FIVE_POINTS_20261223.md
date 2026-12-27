# 给统筹：对 MTR 首读收尾派发与 NDPNet 补充一的五条补充意见

Tier 1 - 若有错，首读前多做或少做一步；首读之前都能改正 [N01]。
Action: none

写于 2026-12-23 20:43，主线总表（二）（Claude 对话）。收件：统筹。下面五条是我给负责人的意见，负责人转发时写明同意的才生效；主机、路径、做法由您和执行方定 [N02]。派发 [C01] 与补充一 [C02] 的其余内容我没有异议 [N02]。

## 一　MTR：先单独读 06，过了再接着读 07、08

- 父进程本来就能一颗一颗起 [C03]。06 读完只看 `admin` 一层：可用性检查过、验收过，执行会话就接着给 `all`；有一项不过，停下报负责人，07、08 不起 [N02]。
- 理由：标签源是新写的，读真标签之前只能用自造文件测；坐标或对齐若错，表现为过不了可用性检查，三颗会接连花掉 [N03]。两颗可用仍可合并出 W1 到 W4 的状态 [C04]。
- 这与“06 开过标签后放行期不管 07、08”配套 [C05]，不需要第二份放行件 [C06]，也不用改程序 [N03]。

## 二　MTR：HOLD 的回话分工

- `stage`、`finish`、`check` 不含取舍，由执行会话立即回、事后报；`accept` 与 `end` 只由负责人回 [N02]。
- 理由：开标签到 `F_product` 封存这一段，进程一断这一颗就没了 [C07]，这时等人越久越险 [N03]。`end` 回错同样花掉一颗 [C08]。程序不核回话人 [C09]，这条分工请写进看守说明 [N02]。

## 三　MTR：容差照您定的，预跑要报最大差

- 两套拟合超出容差，是在标签读完之后才拒 [C10]。真账本上的免标签预跑 [C11] 请报出两套拟合的最大差和两份特征的最大差；这两个数是数值核对，不是读数 [N02]。
- 最大差不到容差的百分之一，就照您定的两个数写放行件；否则先告诉我，签字之前重定 [N02]。

## 四　MTR：最终包上做一次空白、打乱、植入

- 您引用 Wayformer 的正控而不重跑 [C12]。我逐字节比过：两边 23 个文件相同，4 个不同，另有 5 个只在 MTR 包里 [C13]；按交付第六节，`main.py` 这次还要再改一行 [N03]。
- 请在 60 窗自造数据那一遍 [C14] 加三份：空白、打乱、植入已知幅度。要成立的：空白与打乱的 W4、W2 为零，植入的 W1 认得出来，正负号不反 [N02]。不进放行件，结果写进交付，我写进解除科学锁的证据清单 [N02]。
- 执行方若能说明第二套拟合不经过这 9 个文件，这一条可以免 [N02]。

## 五　NDPNet：内存上限按带增补那一份、按整预算的峰值定

- 现在写的上限低于 DenseTNT T1 的实测峰值，而超限是在花费之后才停 [C15][C16]。
- 三个逐窗的量靠保留引用取数，可能抬高峰值 [N03]。请以带增补那一份的峰值与 DenseTNT 实测峰值中较大者为底，留出余量再定，并写进放行件 [N02]。
- 未核：NDPNet T1 里主表是否在策略训练之前封存。若不是，开标签后的十几个小时都在险段；请执行方在回报里写明次序 [N03]。

```claims
C01 | sha | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 8326dc288b175cd50c537676748637dddf7e7d9ce2b2678bb3fa7e0432c9a3ff
C02 | sha | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | b26f3df4752b300329d3b2853d709765dfd2319fcd4723559bc126192f38d626
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\parent41.py | 5 | contains "one seed; needs the three prelabel receipts and the seeds before it"
C04 | line | T5\cl141_timestamp_repo\repo\push_cl858_2026-12-06_mtr_nuplan_v2\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 310 | contains "two of three registered seeds passed"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\DELIVERY_FIRST_READ_PARENT_MTR_20261223.md | 69 | contains "期限只管到第一次开标签"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\DELIVERY_FIRST_READ_PARENT_MTR_20261223.md | 174 | contains "程序只防同一份放行件重复读"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\DELIVERY_FIRST_READ_PARENT_MTR_20261223.md | 172 | contains "封存，断电、重启或进程被系统结束，这一颗都救不回来"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\DELIVERY_FIRST_READ_PARENT_MTR_20261223.md | 77 | contains "这一颗就花掉了，不要拿它来"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\DELIVERY_FIRST_READ_PARENT_MTR_20261223.md | 135 | contains "写的是谁，这一条靠约定"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\DELIVERY_FIRST_READ_PARENT_MTR_20261223.md | 129 | contains "取得太严，会在标签读完之后才拒绝"
C11 | line | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 71 | contains "读真的十二本账本"
C12 | line | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 87 | contains "交付里引用它，不重跑"
C13 | line | T5\cl_mainline_mtr_first_read_20261223\COMPARE_FIT29_READERS39_20261223.txt | 3 | contains "same 23 differ"
C14 | line | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 95 | contains "用 60 窗自造数据在 241 上走一遍新写法"
C15 | line | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | 30 | contains "超了就在花费之后停下"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains "22372084"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的意见、条件和次序
N03 | nocode | 推断或未核，原因写在句内
```
