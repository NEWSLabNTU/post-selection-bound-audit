# 给统筹（转主线总表（二））：做强第二批补充的第 1 项程序已定稿，先报摘要；两份 DenseTNT 账本的权重与输入

Tier 1 - 若这里有错，丢的是第 1 项零模型的一次定义；程序还没在真实记录上跑过，可另出新版，旧版摘要留档 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-26 01:05，台北时间。依据：主线总表（二）的便条 47004812…，经您转来 [C01]；便条第四节要求第 1 项程序一定稿就先报摘要，不等结果 [C02][C03]。本件只读：没读真值、标签、标注，没跑推理；零模型程序还没在任何真实记录上跑过 [N02]。本轮没用工作流和多代理 [N03]。

## 一、第 1 项几何零模型：程序定稿

- 文件 `T5\cl1329_keyan11\b2_1226\null_core.py`，15,013 字节，摘要 0cdba311… [C10]。定稿后没再改；四格与以后别的格都原样用这一份。
- 它只做计算，不打开任何文件，没有要拟合的参数。每窗由读取层传入三样：已存的原生误差 r（mm）；S0 与各替换在 30 个评分帧上的 Top-1 轨迹（米）；各替换已存的误差（算实际上界用）[C11][C12]。
- 照便条写定的：72 个角 [C13]；零模型值的公式 [C14]；三种形状，均值都是 1 [C15][C16]。
- 便条没写死、由我定的四处（第三节请主线总表（二）看一眼）：
  1. 线性形状取 s(t) = t/15.5，t = 1…30，即误差与预测步数成正比 [C15]；平方取 t²/(31·61/6) [C16]。
  2. “位移最大的一步”：替换里 Top-1 离 S0 最远的那个，并列取账本里靠前的 [C17]。
  3. “8 个代表”：沿用做深第一批的贪心法，菜单换成 S0 加全部替换；S0 算第一个代表，所以 8 个代表里是 7 个替换，不足 7 个就取全部 [C18][C19]。这样与第 3 项的 2、4、8 个代表和 m = 1、3、7、15 对得上。
  4. 比 = 零模型均值 / 实际上界均值；秩相关并列取平均秩，一边全相同记 NA [C20]。
- 核对（本机，numpy 2.0.2）：自测 27 项全过 [C21]。
  - 便条的性质：单个动作、常数形状、位移幅度等于 r 时，72 个角上的值随位移方向落在 0.162739·r 到 0.162779·r 之间 [C22][C23]；连续情形的解析值 1/3 − 2(2 − √3)/π = 0.1627516，四舍五入到四位是 0.1628 [C24]。程序核两件：与 72 个角的闭式相等（1e-12），与解析值相差不超过 5e-5 [C25]。
  - 该失败的例子：r 用米、位移用毫米，性质核对不过，值为 0 [C26]。
  - 故意把闭式的角网格挪半格，性质的 12 项都不过 [C27][C28]。
- 披露：第一次本机自测有 8 项不过，都是我自测写错了，在定稿之前改的 [C29]。一是拿 72 个角的值去比四舍五入后的 0.1628、容差 5e-5，两者本来就可差到 6.1e-5；二是零位移要求等于 0，浮点求和会留下约 1e-14 mm。改成上面的比法和 1e-9 mm 后全过 [C21][C30]。
- 把四格的记录与流交给这份程序的读取层还没写：沿用做深第一批的读取（NDPNet、AutoBot、Wayformer）和 B 账本的读取（DenseTNT），都按摘要加载 [N04]。别的格要用这份程序，各自写读取层，传同样的三样东西。

## 二、两份 DenseTNT 账本是不是同一批权重、同一批输入

只读两份的清单文件（CL1156 那份另读了来源收据），只打名字与摘要，数都隐去，241 上 #12359 [C31][C32]。B 账本三颗清单的摘要与 B4 收尾里绑定的相同 [C33][C34][C35]。按摘要的值逐项对（两边的键名不同），结果：

| 项 | CL1156 那份记的 | B 账本记的 | 三颗 |
|---|---|---|---|
| 权重 | checkpoint_sha256 | 同值（weight 与 checkpoint_sha256） | 三颗都相同 [C36] |
| 动作表 | action_table_sha256 7ebad77d… | 同值（native） | 三颗都相同 [C37][C38] |
| 动作代码 | action_code_sha256 36419fc0… | 同值（actions） | 三颗都相同 [C39][C40] |
| 适配器 | adapter_sha256（06、07 是 68cce20c…，08 是 cbe4d07f…） | 清单的 source 部分没有这个值 | 未能判定 [C41] |
| 预测来源 | prediction_sha256，三颗各一份 | 清单的 source 部分没有这个值；B 记的来源是 B1 的三次运行 | 不是同一份来源 [C42][C43][C44][C45] |

结论：按清单记的摘要，两份是同一批权重、同一张动作表、同一份动作代码；CL1156 那份记的来源是另一份预测文件，B 账本记的来源是 B1 的三次运行。适配器 B 账本清单里没有记，是否相同未能判定。两份流内容为什么不同，仍是未查到，第二节交付 dbbda8c3 的那一条不变 [N05]。

## 三、接下来，和要问的一处

- 便条转来时没附排期，我先照便条自己的顺序：第 1 项读取层与四格运行；改的那一项（强基线，先查各格存没存选参数时的内折效用）；再是加的第 2 到 7 项。分批交，不等齐 [C03][N06]。统筹要换顺序，告诉我就换。
- 要问主线总表（二）一处：第一节那四处由我定的读法，特别是线性形状从 t = 1 起算、“位移最大的一步”和“8 个代表”都只在替换里取。若读法不同，请在别的格开标签之前告诉我，我出第二版，第一版的摘要留档 [N07]。

## 四、文件

| 文件（都在 `T5\cl1329_keyan11\b2_1226\` 下） | 摘要 |
|---|---|
| `null_core.py`（第 1 项程序，定稿） | 0cdba311… [C10] |
| `scratch\selftest_local_02.txt`（定稿那一版的自测） | ebb2ea06… [C46] |
| `scratch\selftest_local_break_02.txt`（挪半格，须不过） | 69b764de… [C47] |
| `scratch\selftest_local_01.txt`（第一次自测，8 项不过） | 458963aa… [C48] |
| `ledger_cmp_01.py`、`ledger_cmp_01.sh`（241 只读，两份清单） | 4ca00b98… [C49]、1d4ba4c2… [C50] |
| `ledger_cmp_01_call01.txt`（241 输出） | 见 [C31] |
| `ledger_match_01.py`、`ledger_match_01_run01.txt`（本机按值对） | 见 [C51]、[C52] |

```claims
C01 | sha | T5\cl_mainline_round_20261225_night\NOTE_TO_COORDINATOR_SEC2_AND_BATCH2_SUPP_20261225.md | 470048123279f91fe5fcea023f1cae4c5256fda56c63376ee5f1d12e7c81228d
C02 | line | T5\cl_mainline_round_20261225_night\NOTE_TO_COORDINATOR_SEC2_AND_BATCH2_SUPP_20261225.md | 55 | contains "第 1 项的程序摘要一定稿就先报，不等结果"
C03 | line | T5\cl_mainline_round_20261225_night\NOTE_TO_COORDINATOR_SEC2_AND_BATCH2_SUPP_20261225.md | 54 | contains "分批交，不必等齐"
C10 | sha | T5\cl1329_keyan11\b2_1226\null_core.py | 0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6
C11 | line | T5\cl1329_keyan11\b2_1226\null_core.py | 6 | contains "This file opens nothing and takes no path"
C12 | line | T5\cl1329_keyan11\b2_1226\null_core.py | 8 | contains "optionally the stored Top-1 errors of those actions (mm) for the actual bound"
C13 | line | T5\cl1329_keyan11\b2_1226\null_core.py | 16 | contains "phi_k = 2 pi k / 72, k = 0..71"
C14 | line | T5\cl1329_keyan11\b2_1226\null_core.py | 19 | contains "V(M) = (1/72) sum_k max(0, max_{a in M} [ r - (1/30) sum_t"
C15 | line | T5\cl1329_keyan11\b2_1226\null_core.py | 13 | contains "linear   t / 15.5"
C16 | line | T5\cl1329_keyan11\b2_1226\null_core.py | 15 | contains "square   t^2 / (31 * 61 / 6)"
C17 | line | T5\cl1329_keyan11\b2_1226\null_core.py | 22 | contains "maxdisp  the replacement whose Top-1 is farthest from S0's"
C18 | line | T5\cl1329_keyan11\b2_1226\null_core.py | 24 | contains "rep8     the replacements among the first 8 greedy representatives of the menu S0 + replacements"
C19 | line | T5\cl1329_keyan11\b2_1226\null_core.py | 27 | contains "rep8 holds 7 replacements (all of them if the window has fewer)"
C20 | line | T5\cl1329_keyan11\b2_1226\null_core.py | 33 | contains "average ranks for ties; NA if either side is constant"
C21 | line | T5\cl1329_keyan11\b2_1226\scratch\selftest_local_02.txt | 28 | contains "SELFTEST 27/27 PASS null_core r1 2026-12-26 numpy 2.0.2"
C22 | line | T5\cl1329_keyan11\b2_1226\scratch\selftest_local_02.txt | 3 | contains "SELFTEST PASS property r=1 alpha=0.3 0.16273868"
C23 | line | T5\cl1329_keyan11\b2_1226\scratch\selftest_local_02.txt | 2 | contains "SELFTEST PASS property r=1 alpha=0 0.16277864"
C24 | line | T5\cl1329_keyan11\b2_1226\scratch\selftest_local_02.txt | 15 | contains "SELFTEST PASS continuum rounds to the note value 0.1628 0.16275157944175467"
C25 | line | T5\cl1329_keyan11\b2_1226\null_core.py | 36 | contains "equals the 72-angle closed form"
C26 | line | T5\cl1329_keyan11\b2_1226\scratch\selftest_local_02.txt | 16 | contains "SELFTEST PASS must fail: r in metres against mm displacement 0.0"
C27 | line | T5\cl1329_keyan11\b2_1226\scratch\selftest_local_break_02.txt | 28 | contains "SELFTEST 15/27 PASS"
C28 | output | T5\cl1329_keyan11\b2_1226\scratch\selftest_local_break_02.txt | regex ^SELFTEST FAIL property r= | exactly 12
C29 | line | T5\cl1329_keyan11\b2_1226\scratch\selftest_local_01.txt | 27 | contains "SELFTEST 18/26 PASS"
C30 | line | T5\cl1329_keyan11\b2_1226\scratch\selftest_local_02.txt | 17 | contains "SELFTEST PASS zero displacement gives 0 (1e-9 mm) 1.4210854715202004e-14"
C31 | sha | T5\cl1329_keyan11\b2_1226\ledger_cmp_01_call01.txt | 498d206ff15a34eaf5dafa477ef621da2a4aa467f5184ec790ecea4ab657939c
C32 | line | T5\cl1329_keyan11\b2_1226\ledger_cmp_01_call01.txt | 1392 | contains "[ssh_log] #12359 host=10.4.42.241 rc=0"
C33 | line | T5\cl1329_keyan11\b2_1226\ledger_cmp_01_call01.txt | 5 | contains "densetnt_b_cl1308/densetnt_20261006_manifest.json sha256 c408f56dc20d3732e54bfc0f3f94d2aa794301653476f8e5e48b904765ecafb9"
C34 | line | T5\cl1329_keyan11\b2_1226\ledger_cmp_01_call01.txt | 438 | contains "densetnt_b_cl1308/densetnt_20261007_manifest.json sha256 bfea286d4bdafee0bc90cbb0028662472ad9b6b4499b2050987604e70fda6557"
C35 | line | T5\cl1329_keyan11\b2_1226\ledger_cmp_01_call01.txt | 927 | contains "densetnt_b_cl1308/densetnt_20261008_manifest.json sha256 a1681401fa986f0c4481f13d9758470c899d6e5302ae2fc916896a8ad29573a0"
C36 | output | T5\cl1329_keyan11\b2_1226\ledger_match_01_run01.txt | regex ^MATCH 2026100[678] \$receipt\.checkpoint_sha256 [0-9a-f]{8} \$\.source\.checkpoint_sha256 \$\.source\.lineage\.seeds\.2026100[678]\.weight$ | exactly 3
C37 | output | T5\cl1329_keyan11\b2_1226\ledger_match_01_run01.txt | regex ^MATCH 2026100[678] \$receipt\.action_table_sha256 7ebad77d \$\.source\.lineage\.seeds\.2026100[678]\.native \$\.source\.native$ | exactly 3
C38 | line | T5\cl1329_keyan11\b2_1226\ledger_cmp_01_call01.txt | 238 | contains "K 20261006 B $.source.native hex 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90"
C39 | output | T5\cl1329_keyan11\b2_1226\ledger_match_01_run01.txt | regex ^MATCH 2026100[678] \$receipt\.action_code_sha256 36419fc0 \$\.source\.actions \$\.source\.lineage\.seeds\.2026100[678]\.actions$ | exactly 3
C40 | line | T5\cl1329_keyan11\b2_1226\ledger_cmp_01_call01.txt | 82 | contains "K 20261006 B $.source.actions hex 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a"
C41 | output | T5\cl1329_keyan11\b2_1226\ledger_match_01_run01.txt | regex ^NOMATCH 2026100[678] \$receipt\.adapter_sha256 [0-9a-f]{8} -$ | exactly 3
C42 | output | T5\cl1329_keyan11\b2_1226\ledger_match_01_run01.txt | regex ^NOMATCH 2026100[678] \$receipt\.prediction_sha256 [0-9a-f]{8} -$ | exactly 3
C43 | line | T5\cl1329_keyan11\b2_1226\ledger_cmp_01_call01.txt | 84 | contains "K 20261006 B $.source.attempt str DT-B1-CL1307-a01"
C44 | line | T5\cl1329_keyan11\b2_1226\ledger_cmp_01_call01.txt | 517 | contains "K 20261007 B $.source.attempt str DT-B1-CL1322-07-a01"
C45 | line | T5\cl1329_keyan11\b2_1226\ledger_cmp_01_call01.txt | 1006 | contains "K 20261008 B $.source.attempt str DT-B1-CL1322-08-a01"
C46 | sha | T5\cl1329_keyan11\b2_1226\scratch\selftest_local_02.txt | ebb2ea06db948cb6e4b87e3488f90b978debdae28d4e9c63a366608d793f6582
C47 | sha | T5\cl1329_keyan11\b2_1226\scratch\selftest_local_break_02.txt | 69b764de2424b45897f00d1c5b6a276b713bd7669d28cc4b5dbef26715186b3f
C48 | sha | T5\cl1329_keyan11\b2_1226\scratch\selftest_local_01.txt | 458963aa7d3101f001a3551b5b6e06aeed34086938483ef1ddfce22b88fad411
C49 | sha | T5\cl1329_keyan11\b2_1226\ledger_cmp_01.py | 4ca00b9840d542c3a2d0c48d136ee7368153afdb6aeb8f47ee4c78baf3b944a8
C50 | sha | T5\cl1329_keyan11\b2_1226\ledger_cmp_01.sh | 1d4ba4c2911a55fd9bab7d3d9551d670b476161e4afc46e6077419f57fedab6d
C51 | sha | T5\cl1329_keyan11\b2_1226\ledger_match_01.py | b5691f70ae66f16c8897cf1b495da62892c50b500ceefaa040fc591e877bac61
C52 | sha | T5\cl1329_keyan11\b2_1226\ledger_match_01_run01.txt | a2d596276a33708c0465f4eeca3316eb1e1c78eaf8abe6e0e2195c6ff386da9a
N01 | nocode | 本件的定级
N02 | nocode | 本件的读取范围：241 上两份账本的清单与 CL1156 的来源收据，本机我自己的文件；零模型程序没在真实记录上运行
N03 | nocode | 本轮没用工作流和多代理
N04 | nocode | 读取层的计划，还没写
N05 | nocode | 按清单摘要得出的结论；流内容不同的原因仍未查到，见交付 dbbda8c3 第二节第 5 条
N06 | nocode | 便条转来时没有附统筹的排期；我照便条自己的顺序做
N07 | nocode | 向主线总表（二）的提问
```
