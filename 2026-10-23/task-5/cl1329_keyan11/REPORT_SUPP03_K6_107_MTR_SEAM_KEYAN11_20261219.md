# 科研（11）补充件 03｜E 与 A 的逐组比对，MTR 主读的收表接缝
Tier 3 - 等价证据会被用于冻结核心文件是否替换的裁定，写错会让裁定或差异复核建立在错的依据上。本件不发令、不改任何冻结件、不安装，118 上是合成数据。
Action: none

科研（11），Claude Code。2026-12-19 06:48，台北时间。CL635，v6。给负责人，由负责人转主线总表。接在补充件 02 之后。[C23]

**没有新的正式数字。计划的 107 组上，E、B 与 A 的结果摘要全部相同，0 组不同；最后 4 组来自补过的驱动。MTR 主读的认证父端我没有写，写的是收表和退出记录的接缝件，合成核对 12 项全过。另有一处读前风险要请 MTR 原执行端核。**[C01][C03][C12]

## 一、逐组比对（118，合成数据，小世界）

| 轮次 | 范围 | E 对 A | B 对 A | 说明 |
|---|---|---|---|---|
| 第一轮，旧驱动 | 索引 0 至 102，共 103 组 | 103 组相同，0 组不同 | 103 组相同，0 组不同 | 零档 20 组，P1 52 组，P2 31 组，其中打断组 57 组 [C01] |
| 第二轮，补过的驱动 | 索引 100 至 106，共 7 组 | 7 组相同，0 组不同 | 7 组相同，0 组不同 | 含定向验收组和 3 个打断组，三棵树的链摘要同为 6993197b…4c8e [C03] |

- **第一轮为什么停在第 104 组。** 三棵树都在索引 103 停下，报错在同一行，`orthogonal19.py` 第 53 行。这一组是定向验收组 (0, P2, 4, 0)，比对器在这里要一个 Coverage 对象。真实入口在 `series19.py` 第 125 行传入它，我的旧驱动 `k6groups_01.py` 第 67 行传的是 None。这是我自己工具的缺口，不是树之间的差异。[C02][C05][C08][C09]
- **怎么补的。** 新驱动 `k6groups_03.py` 照真实入口的写法新建一个 Coverage 传入，其余调用不变。06:17:10 在 118 启动，一次一个进程。[C04][C06][C07]
- **新旧两轮接得上。** 索引 100 至 102 这 3 组两轮都跑了，三棵树里新旧摘要 3 组全同。[C03]
- **定向验收组的内容。** 三棵树都走完：10 类人为植入的故障全部被检出，合并（joint）与只出单颗（seed only）两条分支都走到。[C03]
- **每组秒数（第二轮）。** A 146.3 秒，B 77.9 秒，E 32.9 秒。[C03]

**限度，如实记下。** 索引 103 至 106 这 4 组不是在一次连续的 107 组运行里得到的，而是从该流的零档组（索引 100）起跑得到的。连续 107 组加原诊断 `series19.report` 的完整运行已接着在 118 上跑，先 E 后 A，结束后另报。[C03][C07]

## 二、MTR 正式主读：父端与收表

**认证父端我没有写，今晨 02:21 回报第 61 行“我今天起草”这一句收回。**[C24]

- 原因：Wayformer 的同类父端是一整套经过独立审的链条，分 prelabel、逐颗、pool 三种角色，绑着原执行端自己的签发、保管和预登记代码。我照着另写一份做不到忠实，应由 MTR 原执行端在那套链上改绑。[C21][C22]
- 原接口说明对未来父端的要求没有变：正式批 F 绑到 views，证书批 C 只绑到 certificate。[C19]

**我写的是接缝件 `mtr_sink29.py`，候选，未安装。**[C10]

- 认证父端调一次 `three.collect`，把结果交进来。它先落主表，再落补表，最后落退出记录。[C10][C13]
- 用的是 Wayformer 主读链已有的两个接口名：取已核的私有汇总目录，和把成员按摘要绑定。写入、落盘、回读核对之后才算收到。[C10][C20][C21]
- 退出记录在各种情况下都最后写，出异常也写，并写明没有要求第二次读。同一目录不能写第二次。[C10]
- 合成核对 12 项全过：三颗过门、主表被拒、补表被拒、补表建不出、无颗过门、主表写失败、绑补表时被打断、同一张表交两次、同一目录第二次调用。[C11][C12]

**主线要求核的各项，对到原代码的位置（静态阅读，没有真实流）：**

| 要核的 | 原代码在哪里把关 |
|---|---|
| 菜单 | `native.py` 第 30 至 37 行生成物理菜单，第 40 行要求随流带来的菜单与它逐项相同；`main.py` 第 45 行核换入动作数 [C16][C14] |
| 查询与 NMS 六路 | `native.py` 第 49 至 55 行：64 条查询，留 6 条且互不相同，留下的轨迹与查询逐位相同；第 57 至 58 行：首选等于 64 条里概率最大的一条 [C16] |
| 同支持 | `three.py` 第 54 行，`main.py` 第 42 行逐窗核编号和次序，`joint.py` 第 34 行要求三颗编号序列相同 [C15][C14][C18] |
| 原过门 | `native.py` 第 131 至 133 行，不过门的颗只留存档，不拟合；`three.py` 第 77 至 85 行先记阈值再算合并带 [C16][C15] |
| 双基线八列 | `dual.py` 第 7 行八列，第 19 至 32 行逐窗核八个恒等式并与独算逐列比，第 52 至 78 行用另一种算法复核点值和带 [C17] |
| 配对带 | `joint.py` 第 7 至 10 行，各颗和各端点用同一张重抽索引；第 50 行合并带在逐窗均值上做 [C18] |
| 独算 | `main.py` 第 51 至 53 行 [C14] |
| C 只作对照 | `three.py` 第 69 至 73 行只对过门的颗调用 `frozen_C`，结果单放；主表只取 `result.internal` [C15][C13] |

**一处读前风险，请转 MTR 原执行端核。**

- 可替换窗（有换入对象的窗）若首选轨迹不在留下的 6 条里，`native.py` 第 141 至 142 行会抛错，整颗拟合停下。[C16]
- 抛错发生在该颗的标签流已经读完之后（`main.py` 第 41 至 49 行先读完全部窗，再拟合），那一次读就花掉了。[C14]
- 无标签预检的返回里有这一项的计数，名叫 `S0_replaceable_outside`（`main.py` 第 22 至 25 行）。`three.py` 第 23 至 24 行对 Wayformer 要求场外数为 0，对 MTR 没有对应要求。[C14][C15]
- 我在这几份文件里没有找到 MTR 的读前检查；别处是否已经核过，我不知道。请原执行端报 06、07、08 三颗预检里这一项的值。不是 0 的话，要在读前定处理办法。[C14][C15]

## 三、仍在等的

DenseTNT 新号走甲还是乙、GPU0 上另一账号的队列，这两件没有变化，见补充件 02。[C23]

```claims
C01 | sha | T5\cl1329_keyan11\k6sim\records\waitcmp107_118_01.out | cd14ac441e3744ff8dd508f6f44a015f9d20cacf509ddc5335751a1f17e7b784
C02 | sha | T5\cl1329_keyan11\k6sim\records\diag107_118_01.out | ac7249f014e62f3d11f4b956ba2b5dc3d947ec4b0b9290e6e22c80280adb8f51
C03 | sha | T5\cl1329_keyan11\k6sim\records\waitcmp3_118_01.out | 72453b818c1ef88bc591b879daffa872480813f40bceb5954b25a8f5bf096c76
C04 | sha | T5\cl1329_keyan11\k6sim\records\eq3_118_01.out | 677229bce25a14e3740f4fe40e1d6241f7c44f99dd6c6b215144286efd15dfc4
C05 | sha | T5\cl1329_keyan11\k6sim\equiv\k6groups_01.py | 5c02965d36d2851ab9e559754b3e47a3153325a001fac6b001b9c0e975221d41
C06 | sha | T5\cl1329_keyan11\k6sim\equiv\k6groups_03.py | 55185e373b8e01f99f6eb92dcb7275e3c8e2726ca4484679784d3387c31b80b8
C07 | sha | T5\cl1329_keyan11\k6sim\equiv\runEQ03.sh | 8e73bf6ef6d0b47f42f506a7b7acf2ebc8a28745af379f5a3d1f928506c70927
C08 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\orthogonal19.py | 8a378fce97a758286a3f9bbf9635a975b0114d8d64fa38505623cefbcc643a7d
C09 | sha | T5\cl1327_keyan10\dense\k6r3\series19.py | 2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f
C10 | sha | T5\cl1329_keyan11\da29\r2\mtr_sink29.py | ca16e6a9ea7e2506a272c64840975d28721f5084d78e2409d71d6639cc9026d7
C11 | sha | T5\cl1329_keyan11\da29\r2\run_sink_r1.py | e328f7ce616d452082c9f390eb994a78887113cb178c358a404817f1e211dc95
C12 | sha | T5\cl1329_keyan11\da29\r2\sink_01\SINK_CHECKS.txt | 2e732dcb0dec64a00f2199d086187d5b535c0937e6380eedffe652d75975577f
C13 | sha | T5\cl1329_keyan11\da29\r2\mtr_parent29.py | d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4
C14 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\main.py | a3123cd93e29325d359463056e2b00786f299ff9b43b2b85b518245886dfb609
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\three.py | 3980904011fd071c1afdbbff5d710a01f958a276ccc037749bb7e0817b1a481a
C16 | sha | T5\cl1329_keyan11\da29\r2\parent_02\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C17 | sha | T5\cl1329_keyan11\da29\r2\parent_02\fit29\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C18 | sha | T5\cl1329_keyan11\da29\r2\parent_02\fit29\joint.py | 88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\INTERFACE.md | b002a161101c1182e325a294dfb4234880538eae41f0768a423ff15f5edaac2c
C20 | sha | T5\cl1316_wf_main\INTERFACE.txt | 04417b09c34ee37293b5615e0a819a540abfa379b0a28ffc004242ceb403272b
C21 | sha | T5\cl1316_wf_main\operator_main.py | b56c9e1d3b8c8cf8884a094a17e688fef6f16dadb4681a8fec7f2edb9f0574d8
C22 | sha | T5\cl1315_keyan10\wf2\caller.py | 6b3fc6f6da5ebd804d36b12b4a95cb579656122a0e6c013a2900fc835538e4b4
C23 | sha | T5\cl1329_keyan11\REPORT_SUPP02_K6_TREE_A_OPTION_B_KEYAN11_20261219.md | c55f21ebaee06c7ab0ea51de0e30ac07e4bb4c6ecb4247baffdc258562dfd669
C24 | sha | T5\cl1329_keyan11\REPORT_E_REVIEW_SUCCESSION_KEYAN11_20261219.md | 96757966a029ab9c185d8d1f8afa63c6faf8f18aa6aa97f4e2b10f0f1de041ae
```
