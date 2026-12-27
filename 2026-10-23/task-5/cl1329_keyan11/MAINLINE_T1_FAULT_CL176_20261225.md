# 给主线总表（经统筹）：NDPNet T1 首读停在 CL176 正向并列——停报、无标签重复计数、另三条线的查法

Tier 3 - 规则处置若判错，会在看过真值之后改登记规则，或白费这一次三颗读取；本件只报事实和意见，原目录只读，处置由主线总表判、负责人定 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-25 10:23，台北时间。统筹 12-25 的四点原话存在 `T5\cl1329_keyan11\ORDER_TONGCHOU_T1_FAULT_FOLLOWUP_20261225.md` [C01]。停报是 `T5\cl1329_keyan11\REPORT_T1_FAULT_CL176_20261225.md` [C02]，本件把它和统筹要的两件结果合成一份。这一轮没有用 workflow，也没有用多代理。

## 一、新的正式结果

没有。T1 没写出主表 joint.json，判读程序只出“no joint.json”[C03]。

## 二、起止（实测）

- **T1**：12-24 16:29:43 起跑，12-25 08:32:39 停下，result 记 fault [C04]。外层退出码 1，历时 57,777 秒，约 16.05 小时 [C05]。三颗都已读、已登记关闭 [C06][C07]。
- **今天的无标签计数**：241 记录 #11509，10:13:22 到 10:17:17，退出码 0 [C08][C09][C10][C11]。

## 三、实际卡点

### 1. 停在哪

- wrappers.py 422 行的 cl176_run 抛出 cl176_positive_tie [C12][C13]。
- 调用链：main.py 309 行的扩展部分 [C14] → projected.py 226 行 [C15]。
- 主表在 joint() 返回之后才写盘（main.py 416 行）[C16]，所以没写出。

### 2. 照 wrappers.py 356–362 行，重复会不会必然造成正向并列 [C17][C21]

**规则怎么算**
- 356 行把这一窗、这一颗的 n×L 个交换增益摊平 [C17]。
- 360 行交给 oracle176 [C18]：最大值不大于 0 不算 [C19]；否则数有几个位置等于最大值 [C20]。
- 361–362 行：个数大于 1，就记一个正向并列 [C21]。
- 422 行：只要记到一个，整步停 [C13]。

**增益从哪来**
- 每个交换的增益是 J(S0) − J(该交换)（projected.py 201–202 行）[C22][C23]。
- J 是存储的最高分轨迹对真值的 ADE（reader_r2.py 146 行）[C24]。
- 有窗外候选的窗，n 固定为 31（primitives.py 36 行）[C25]。

**结论：不必然。**
- 两个交换的最高分轨迹逐位相同，它们的增益就逐位相同，与真值无关。
- 但要记成正向并列，这个共同的增益还得正是全窗最大，而且大于 0。是不是最大、是不是正，要看真值。
- 与 S0 逐位相同的交换，增益等于 0，永远不算。
- 反过来，没有重复也可能并列：两条不同轨迹的 ADE 逐位相等。这种情况无标签查不了；代码不排除，下面的计数也数不到。

### 3. 计数（只读无标签输入，不开 restricted，只报个数）

“重复”指同一窗里，两个以上交换存的最高分轨迹逐位相同。

| 颗 | 有窗外候选的窗 | 交换位置 | 有重复的窗 | 重复组 | 涉及位置 | 最大的组 | 一窗最多涉及 | 同槽位、不同候选 | 同候选、不同槽位 | 其他 |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261006 | 3,247 | 2,996,460 | 87 | 254 | 534 | 5 | 101 | 254 | 0 | 0 |
| 20261007 | 3,247 | 2,996,460 | 201 | 1,089 | 2,324 | 5 | 159 | 1,088 | 1 | 0 |
| 20261008 | 3,247 | 2,996,460 | 171 | 811 | 1,731 | 5 | 205 | 808 | 1 | 2 |

来源：20261006 [C26][C27][C28]，20261007 [C29][C30][C31]，20261008 [C32][C33][C34]。

- **三颗合起来**：至少一颗有重复的窗共 299 个 [C35]。
- **每窗涉及几个位置**（分 2、3–5、6–10、11–31、32–100、101 以上六档）：
  - 20261006：44、17、15、9、1、1 [C36]；
  - 20261007：83、32、33、31、21、1 [C37]；
  - 20261008：82、25、31、23、7、3 [C38]。
- **L=1 的窗**：三颗都没有重复 [C28][C31][C34]。
- **与 S0 相同的**：没有一个重复组与 S0 相同（“有重复”和“与 S0 不同的重复”两行窗数相同 [C39][C28]）。单个交换与 S0 相同的，三颗各 1、2、2 个位置 [C40][C41][C42]。
- **组的类型**：同一槽位换进不同候选、最高分轨迹逐位相同的占绝大多数。也就是说，在这些槽位上，换进几个不同的候选，NDPNet 存的最高分轨迹完全一样。原因我没有查。
- **读了什么**：
  - 三份账本、各自清单、LANDED_CL1169.json 和三份窗口输入，共 10 个文件 [C43]。
  - 守卫拒开 T1 原目录（代码目录除外）、restricted 和标签文件；这次没有拒绝记录，也没有报错 [C44][C11]。
  - 代码与 T1 跑的是同一份：r9_input.py 421a4f0a…，primitives.py dc1d4e3e… [C45]。账本的身份和摘要逐项核过，窗数、动作数都对 [C46]。
- **脚本**：`T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01.sh` [C47]，自带 9 项合成自检，241 上全过 [C48]；本机故意改错一项时报 FAIL [C49][C50]。

### 4. 登记定义里本来有并列规则（供判时参考）

- CL176 补充说明 5 的定义：最优替换“并列取账本顺序最前者”（REPORT_CL176.md 84 行）[C51]。
- CL176 当时发现两种顺序不同 [C52]：
  - CL168 的顺序：先槽位，再按对象 ID 的字节；
  - 账本顺序：先槽位，再按原生候选顺序。
- nuPlan 两颗都是 0 窗并列，两种顺序结果一样 [C52]。WOMD 的包装把这一条写成了遇到并列就整步停（wrappers.py 421–422 行）[C53][C13]。
- T1 种子这一步已经照 CL168 的顺序选赢家（reader_r2.py 159 行；step1a.py 30 行）[C54][C55]。
- 这次的重复几乎都在同一槽位里。两种顺序在槽位上一致，差在同一槽位里候选的先后。

## 四、第 2 件：DenseTNT、Wayformer、AutoBot 首读前怎么查的

| 线 | 这条停止在代码哪里 | 首读前的无标签查验 | 首读访问记录 |
|---|---|---|---|
| AutoBot（CL436 正式首读） | joint_main.py 257 行调 cl176_run [C56]；正式代码清单绑定的 wrappers.py 与本次同一份，摘要 04d531e3… [C57] | 没找到；窗数无记录 | 241 `/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/run/ACCESS_2026100{6,7,8}.jsonl`；本机终态回执 `cl436_formal_presign\FORMAL_TERMINAL_241.json` [C58][C59] |
| Wayformer（WF-MAIN-CL1313-a01） | wf16/item7.py 75 行把“正的最大交换不止一处”记成 ties，154 行遇到就停 [C60][C61] | 没找到；首读总结把“正式环境的……并列……”列为仍需核实，指的是数值环境，没有窗数 [C62] | 241 `/home/thsxw/WF-MAIN-CL1313-a01/` 下每颗一个目录 [C63] |
| DenseTNT（DenseTNT_CL1330_T1） | 与本次同一份 projected.py（226 行）和 wrappers.py；本机副本的版本表记的两份摘要与本次相同 [C64][C65] | 没找到；这条线的读前件在分出来的会话那边，我的目录里没有 | 241 `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/` [C66] |

**结论**
- 三条线都只在读后由 joint 代码查这条规则。读前的无标签查验和窗数，我都没找到记录。
- 这三条线读后有没有走到这一步，取决于各颗的过门情况，本件不复述。

**“没找到”的范围**（这一项不等于“没做过”）
- **AutoBot**：
  - 正式首读记录文件夹 `cl436_formal_presign` 里的 .md 和 .json 逐个搜过；举四份为证，都是 0 处 [C67][C68][C69][C70]。
  - 另看了正式代码清单和 joint_main.py。
- **Wayformer**：首读申请和总结，除上面那一处外，没有这条规则 [C62]。
- **NDPNet**：我自己的 WALK、EVIDENCE、RELEASE 三份定稿都是 0 处 [C71][C72][C73]。
- **没有做内容搜索的**：
  - cl436 的 records 文件夹，共 441 项，只列了名字；
  - 科研（10）目录，只列了一层；
  - 241 上各线的目录。
- 若要彻底查，请点名目录。

**检索范围**：为第 2 件，我做了以下几件，输出里只有文件名和“0 处”：
- 对 `cl436_formal_presign` 一个文件夹做了内容搜索；
- 列了 cl436 records 和科研（10）目录各一层的名字；
- 逐个打开了上面点名的文件。

## 五、剩余时间

T1 已结束，241 上没有在跑的 T1 进程 [C74]。今天的计数也已结束 [C11]。

## 六、下一步

照统筹第 3 点执行：
- 定之前不补算、不导出、不删，原目录只读。
- 访问日志等措辞，定了再补。
- 无标签检查已做完，不再追加。

## 七、要定的（主线总表判、负责人定）

### 1. CL176 这条停止在 T1 扩展部分怎么处置

**我的意见和做法**
- 照登记定义里原有的并列规则（账本顺序最前者）补算 joint。
- 同时照 CL176 当时的做法，再按 CL168 顺序算一遍，报两种顺序差不差。
- 在新的旁目录、从盘上三颗私表算，原目录只读，不再读真值，披露为事后补做。

**理由**
- 重复是候选构造带来的、读前就在的：三颗 299 窗，几乎全是同一槽位里不同候选的最高分轨迹逐位相同。
- 登记定义本来给了并列怎么取；“要求为零”是 nuPlan 上两种顺序无差时留下的检查。
- 三颗的读取已经花掉，joint 是确定的计算，重算不花新的读取。

**风险，和会改变我看法的**
- 这是规则触发之后才处置，必须披露。
- 两种顺序若给出不同的跨颗值，就要两种都报，不能挑。
- 若主线总表认为这条停止是冻结的失败判据，我改为支持下面的做法。

**另一种做法**
- 照原规则把 T1 记为“三颗已读、joint 未出”，到此为止。

### 2. 访问日志措辞

三颗都读了，joint 没出。等定了措辞再补。

```claims
C01 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_T1_FAULT_FOLLOWUP_20261225.md | 3 | contains "给科研（11），统筹：停报 8d507fbd… 收到。停下不补救是对的。"
C02 | sha | T5\cl1329_keyan11\REPORT_T1_FAULT_CL176_20261225.md | 8d507fbde6939c3b3bf3d4ac0cdeb9adebafa359b597db01063c54aead878f5a
C03 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_fault_look_01_call01.txt | 77 | contains "judge ok False lines 1 ['no joint.json']"
C04 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1225084605.txt | 81 | contains "2026-12-25 08:32:39 result seed=- fit=- seconds=- policy=- steps=- status=fault"
C05 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1225084605.txt | 114 | contains ""elapsed_ns": 57777145608163"
C06 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_fault_look_01_call01.txt | 55 | contains "'reserve-20261008', 'accepted-20261008', 'closed-20261008']"
C07 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_fault_look_01_call01.txt | 56 | contains "spent [20261006, 20261007, 20261008]"
C08 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 1 | contains "2026-12-25 10:13:22 DUP start"
C09 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 63 | contains "2026-12-25 10:17:17 DUP end"
C10 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 65 | contains "[ssh_log] #11509"
C11 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 62 | contains "rc=0"
C12 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_fault_look_01_call01.txt | 52 | contains "womdr/wrappers.py", line 422, in cl176_run"
C13 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 422 | contains "raise Stop('cl176_positive_tie', 'positive tied swap maximum (CL176 requires zero, even at L=1)')"
C14 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 309 | contains "out["extension"]=projected.joint(name,products,matrix=M)"
C15 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 226 | contains "r176 = WR.cl176_run(A172,a,b,"
C16 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 416 | contains "(out/"joint.json").write_bytes(encode(j))"
C17 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 356 | contains "flat = D[s].ravel()"
C18 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 360 | contains "a[s], t = oracle176(flat) if L else (None, 0)"
C19 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 329 | contains "if flat.size == 0 or float(flat.max()) <= 0:"
C20 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 331 | contains "hit = np.flatnonzero(flat == flat.max())"
C21 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 362 | contains "chk['positive_ties'] += 1"
C22 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 201 | contains "d = ade[0]-ade[1:]"
C23 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 202 | contains "return {"top1":d[n:].reshape(n,L)}"
C24 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 146 | contains "J = J28[pos28] if J28 is not None else float(1000 * np.linalg.norm(xy[top] - gt, axis=1).mean())"
C25 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\primitives.py | 36 | contains "need(K==31 and 0<=n<=K and (not L or n==K)"
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 25 | contains "SEED 20261006 windows_with_L 3247 swap_positions 2996460"
C27 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 28 | contains "SEED 20261006 group_kinds_not_S0 column 0 row 254 mixed 0"
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 27 | contains "SEED 20261006 windows_duplicate_not_S0 87 L1 0 L2plus 87 groups 254 positions 534 largest_group 5 most_positions_in_a_window 101"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 39 | contains "SEED 20261007 windows_with_L 3247 swap_positions 2996460"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 42 | contains "SEED 20261007 group_kinds_not_S0 column 1 row 1088 mixed 0"
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 41 | contains "SEED 20261007 windows_duplicate_not_S0 201 L1 0 L2plus 201 groups 1089 positions 2324 largest_group 5 most_positions_in_a_window 159"
C32 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 53 | contains "SEED 20261008 windows_with_L 3247 swap_positions 2996460"
C33 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 56 | contains "SEED 20261008 group_kinds_not_S0 column 1 row 808 mixed 2"
C34 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 55 | contains "SEED 20261008 windows_duplicate_not_S0 171 L1 0 L2plus 171 groups 811 positions 1731 largest_group 5 most_positions_in_a_window 205"
C35 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 60 | contains "UNION windows_duplicate_not_S0_in_any_seed 299"
C36 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 29 | contains "2-2:44 3-5:17 6-10:15 11-31:9 32-100:1 101-up:1"
C37 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 43 | contains "2-2:83 3-5:32 6-10:33 11-31:31 32-100:21 101-up:1"
C38 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 57 | contains "2-2:82 3-5:25 6-10:31 11-31:23 32-100:7 101-up:3"
C39 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 26 | contains "SEED 20261006 windows_any_duplicate 87 groups 254 positions 534"
C40 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 30 | contains "SEED 20261006 windows_with_a_swap_equal_to_S0 1 positions 1"
C41 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 44 | contains "SEED 20261007 windows_with_a_swap_equal_to_S0 2 positions 2"
C42 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 58 | contains "SEED 20261008 windows_with_a_swap_equal_to_S0 2 positions 2"
C43 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 61 | contains "'/mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl']"
C44 | output | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | regex ^ERROR\|guard refused | exactly 0
C45 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 15 | contains "CODE r9_input 421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb primitives dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb numpy 2.2.6"
C46 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 16 | contains "windows eligible actions folds observed [5858, 3247, 3299254, 5] expected [5858, 3247, 3299254, 5]"
C47 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01.sh | 470bc82f798a2ba3f9829def6d481ae1c3d14caa7dbd8386a9140f60aaeadbf2
C48 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_call01.txt | 14 | contains "SELFTEST_RESULT PASS"
C49 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_selftest_break_run01.txt | 2 | contains "SELFTEST column FAIL"
C50 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1_dup_count_01_selftest_break_run01.txt | 10 | contains "SELFTEST_RESULT FAIL"
C51 | line | T5\cl176_cross_seed_additivity\REPORT_CL176.md | 84 | contains "并列取账本顺序最前者"
C52 | line | T5\cl176_cross_seed_additivity\REPORT_CL176.md | 154 | contains "两颗种子都没有并列的最大值（0 个窗口）；CL168 也已记录两种顺序在全部窗口相同"
C53 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 421 | contains "if chk['positive_ties']:"
C54 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 159 | contains "i, j = min(np.argwhere(D == best), key=lambda ij: (ij[0], str(outside[ij[1]]).encode()))"
C55 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\step1a.py | 30 | contains "CL168 tie rule: smallest outgoing slot, then incoming ID bytes"
C56 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\joint_main.py | 257 | contains "r176 = WR.cl176_run(A172, a, b, st[a], st[b]"
C57 | output | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CODE_MANIFEST.json | regex "womdr/wrappers.py": "04d531e3a355d53c6ecfadad2eb30b43ee927c420c34db949b7f5cfcc15b1783" | exactly 1
C58 | line | T5\cl1329_keyan11\access_log_supp\append_first_read_pointers.py | 21 | contains "/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/run/ACCESS_20261006.jsonl"
C59 | line | T5\cl1329_keyan11\access_log_supp\append_first_read_pointers.py | 25 | contains "cl436_formal_presign\\FORMAL_TERMINAL_241.json"
C60 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\item7.py | 75 | contains "ties=bool(a and (sw==d[a]).sum()>1),sw=sw)"
C61 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\item7.py | 154 | contains "need(x.sid==sid and not x.ties)"
C62 | line | T5\cl1328_keyan10\SUMMARY_CL1328_r2.md | 56 | contains "正式环境的极值、并列、缺供体、浮点归约版本、CPU 指令集及峰值仍需核实"
C63 | line | T5\cl1329_keyan11\access_log_supp\append_first_read_pointers.py | 27 | contains "241 上每颗的目录是 `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-0{{6,7,8}}-a01/`"
C64 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\LAYOUT.tsv | 24 | contains "5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1"
C65 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\LAYOUT.tsv | 70 | contains "04d531e3a355d53c6ecfadad2eb30b43ee927c420c34db949b7f5cfcc15b1783"
C66 | line | T5\cl1329_keyan11\access_log_supp\append_first_read_pointers.py | 35 | contains "/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/"
C67 | output | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_FORMAL_PRESIGN_R2.md | regex (?i)positive.tie\|tied swap\|并列\|cl176 | exactly 0
C68 | output | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_PRELAUNCH_241.json | regex (?i)positive.tie\|tied swap\|并列\|cl176 | exactly 0
C69 | output | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_PRESIGN_REVIEW.json | regex (?i)positive.tie\|tied swap\|并列\|cl176 | exactly 0
C70 | output | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_FORMAL_TERMINAL_241.md | regex (?i)positive.tie\|tied swap\|并列\|cl176 | exactly 0
C71 | output | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL03_20261224.md | regex (?i)positive.tie\|tied swap\|并列\|cl176 | exactly 0
C72 | output | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_FINAL03_20261224.md | regex (?i)positive.tie\|tied swap\|并列\|cl176 | exactly 0
C73 | output | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL03_20261224.md | regex (?i)positive.tie\|tied swap\|并列\|cl176 | exactly 0
C74 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1w\look_t1_1225084605.txt | 2 | contains "CHILD none"
N01 | nocode | 分级说明，不断言代码
```
