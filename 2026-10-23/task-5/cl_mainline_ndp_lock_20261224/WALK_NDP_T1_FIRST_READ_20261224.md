# 真跑走查：NDPNet WOMD 首读（主线总表的复核）

Tier 3 - 若有错，第一颗的评测标签读取会在记为用过之后失败；首读批示之前可以改正 [N01]。
Action: none

写于 2026-12-24 13:53，主线总表（二）（Claude 对话）。逐步的表用科研（11）的走查草稿 02 和 03，我读了两稿的全文 [C01][C02]。本件只写我另外核的和我的判断，不重抄那两张表 [N02]。

## 一　花费点在哪里

第一颗的花费从写下日志 reserve 记录开始，真值来源在它之后才建 [C03]。在它之前的任何一步停下，三颗都没动；但这一个尝试号和目录作废，换新号要负责人定 [C04]。

## 二　花费之后、演练没有走过的一步

正式真值来源第一次取数（草稿 02 第 10a 步）没有在任何演练里走过 [C05][C06]。它有两半：

| 哪一半 | 做什么 | 我核到的 | 还开着的 |
|---|---|---|---|
| 定位与排窗 | 打开定位文件，按名册和缓存重算窗次序和折号，与配置比对。不开场景文件 [C07] | 定位文件的路径和摘要，与 DenseTNT 正式首读用的那一份相同，也与 MTR 放行草稿绑的绑定文件相同 [C08][C09][C10][C11][C12]。MTR 的免标签预跑已在 241 上把这份真绑定文件的 5,858 窗核过一遍 [C13]。草稿 02 写的“是否同一份，未核”由此关上 [C05] | NDPNet 自己的这段程序没有在真文件上跑过。它不碰标签，可以在起跑前单独走一遍，见第三节 [N02] |
| 读场景文件 | 按摘要读转换好的场景，取未来真值 | 场景根目录与 DenseTNT 正式首读、MTR 放行草稿的相同 [C14][C15][C16]。DenseTNT 的正式首读已经从这个目录读过 [N03] | 文件里就是标签，读之前没法走。失败时第一颗记为用过而没有读到真值 [C05] |

## 三　起跑前建议补的两步（都不碰标签）

1. **把“定位与排窗”那一半单独走一遍。** 用包外的小程序在 241 上调用同一个函数，读真实的定位文件、名册和缓存，不开任何场景文件；通过了，这一半就算走过 [N02]。
2. **三个逐窗的量有没有真的写出来。** 这几个量对不上时程序不报错，只把那一颗的四栏全写成空，原因记进日志 [C17][C18]。请科研（11）从 r08 演练的受限件里只数一下：每颗这四栏各有多少行非空、多少行为空。只报个数 [N02]。演练用的是自造真值，这一步不碰标签 [C02]。

## 四　其余

- 正式模式的几项检查（放行件摘要、外部字段、内存上限、步数）演练没走过，都在花费之前；放行草稿安排的那一次空跑会先走到它们 [C02][N03]。
- 三颗在一个进程里依次读，不重试。第二、三颗失败时，已读的各颗保留 [C19]。
- 跨颗迁移那一项的计算程序还没写；它要的输入本次运行会留下，241 受限目录里的逐动作文件在算完之前不能删 [C20]。

## 五　判断

第二节“读场景文件”那一半按性质走不到，与 MTR 相同，负责人知情即可。第三节两步做完，我对这份走查没有别的保留 [N02]。

```claims
C01 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_DRAFT02_20261223.md | 365fbc60c4ad59f18e19328dd8e35dcc4d08a09d5a186a8186aab29d67899280
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_DRAFT03_20261224.md | deb4db1b75b1132e893d2243231ab2f834e8068ff666611203dd59cd7ba377d8
C03 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 300 | contains "self.journal.commit('reserve-' + str(seed)"
C04 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_DRAFT02_20261223.md | 43 | contains "这一号和目录作废"
C05 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_DRAFT02_20261223.md | 26 | contains "**未跑过**"
C06 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 150 | contains "Not exercised by any rehearsal"
C07 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 165 | contains "need(type(loc) is dict and len(loc) == 5867)"
C08 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 37 | contains "LOCATOR_FILE = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json'"
C09 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 38 | contains "RELEASE = '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'"
C10 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 22 | contains "LOCATOR_FILE = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json'"
C11 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 25 | contains "RELEASE = '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\draft_against_pass.txt | 5 | contains "6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 97 | contains "5,858 窗的绑定和模型吃进去的历史全部通过"
C14 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 36 | contains "TRUTH_ROOT = '/mnt/evo/thsxw/womd_eval/formal_v1/converted'"
C15 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 21 | contains "ROOT = '/mnt/evo/thsxw/womd_eval/formal_v1/converted'"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\draft_against_pass.txt | 7 | contains "/mnt/evo/thsxw/womd_eval/formal_v1/converted"
C17 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 29 | contains "On any exception or mismatch all four fields are None"
C18 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 143 | contains "win35.attached(main)"
C19 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_DRAFT02_20261223.md | 46 | contains "不重试"
C20 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT02_20261223.md | 34 | contains "**计算程序还没写**"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断与建议
N03 | nocode | 执行方自述或我的推断，没有另行实测
```
