# 验收计划：NDPNet WOMD T1 登记主表各行的只读补导出

科研（11），2026-12-25 14:59 写，第一次运行任何检查之前记下本件摘要。
依据：主线总表（二）便条 d814078a…（第二节第 1 项、第三节），负责人与统筹两句原话 `T5\cl1329_keyan11\ORDER_OWNER_TONGCHOU_PRIMARY_ROWS_20261225.md`。
便条第二节第 2 项（20261008 的 609 个非有限 N6_threshold 按种类、按折计数）不在本计划内：这些值只在该颗的私表 `restricted/20261008/actions.jsonl` 里，统筹和便条都写了不开三颗私表，本轮不开，只在交付件里报缺。

| 行 | 性质（来源） | 检查程序（路径，SHA-256） | 期望值与来源 | 该通过的例子 | 该失败的例子（只改一处） |
|---|---|---|---|---|---|
| A1 | 交出的主表与补做目录的 journal/primary 逐值相同（便条第三节第 1 条） | `prow_1225\prow_compare_01.py` d87c736c0e54953ce65978f7026c6941fe2490ab6da17c4a8cde460a226d222d，跑在定稿后的交付件上 | 差异 0；格数 = 行数 × 9；来源：便条第三节 | 交付件本身 | `--inject` 把第一行点值末位加一：须报 1 处差异；测试 T6 改一格：须报 1 处并退出 1 |
| A2 | B、N6_S0、S_S0、W1、W2、W4 的点值与 restricted_summary.json、joint.json 的 F0-29 点值逐位相等（便条第三节第 2 条，复用 ndpx3.views） | `prow_1225\l241\prow_fetch_01.sh` 154cd4a33378c56de90e1188e82206a23327d407a4464683ca847b714e3f7ff3，内调 241 上补做目录 x4 里的 ndpx3.py 0a90b843… / ndpx4.py 9fa2ec64…（导入前核摘要） | 两个文件各 `VIEWS … PASS`；来源：ndpx3.py 第 203 行的逐位比较 | 正式补做目录与 r08 造数补做目录 | 把排序第一的点移一个最小单位：两个文件都须 `MUSTFAIL … HOLD <该键> EXPECTED` |
| A3 | 输出里没有逐窗、逐动作、逐抽样的值（便条第三节第 3 条） | `prow_1225\prow_unpack_01.py` 704541727f7e106cf56e8c3a5c833eb8f6c2604de0e4234867ccf7089e6b1c54（shape） | 记录只有 attempt/session/previous/stage/body，每组 8 行、每行 13 格，任何格不长于 3 | 正式与造数两份记录 | 测试 T3：一格放 3,247 个数，须拒 |
| X1（未列性质） | 本机解出的字节就是被接受的那份记录，防取错或传坏 | `prow_unpack_01.py` 同上（fetched） | SHA-256 = 863dcf6c8c686c47a78c6c29a4e3b9e9d376cb095a39f8f2bf665831a2539955（来源：stage2_01_call02.txt 第 61、90 行） | 正式记录 | 测试 T2：改一个字节，须拒 |
| X2（未列性质） | 本机读行的方式与登记的接收检查一致，防列错位 | `prow_unpack_01.py` 同上，调 kit05 的 accept30.py dceb6085…（核摘要后载入） | accept30.primary 不报错；来源：accept30.py 第 14–50 行 | 正式与造数两份记录 | 测试 T4：一组 W4 加 1e-6，须拒 |
| X3（未列性质） | 整条路径先在造数补做目录上走通，正式目录才打开 | `prow_fetch_01.sh` 同上 | r08 段 `RESULT PASS` 后才有正式段；否则打印 STOP | r08 段 | 测试 T5：远端结果不是 PASS，本机须拒 |

本机测试：`prow_1225\test_prow_01.py` 6de056fd60b43b268417791ab9b3df85dc9b79922cb1963a3558ae34b502f200，造数记录，六例（T1a–d、T2–T6）。
241 上只读、不写任何文件；用我的八个核、nice 19；不碰 MTR 的进程。
