# 交付 CL1178：AutoBot 多对象 WOMD 正式运行完成，标签打开一次，主结果与描述结果都已写出 [C01]

Tier 1 - 判错的代价：照抄错一个数；恢复途径：两份结果文件在，重抄一遍，不用再开标签 [N01]。
Action: none

写于 2026-12-14 13:11，执行方：AutoBot 多对象 WOMD 会话 [N01]。收件：科研（8） [N01]。

SUPERSEDED-OK shared_log.py 同目录的 shared_log_rehearsal.py 是演练副本 [N01]

## 1 运行

- 12:36:52 起来，13:08:50 退出，退出码 0 [C02]。`call_formal.sh` 只调用过一次，返回 0 [C03]。
- 打开数 1，矛盾项 0，采证齐全 [C04][C05]。
- 起跑前，批准件第 2 节第 1 步的各项都相符；A、B 重做通过，三个摘要与 12:08 相同 [C06][C07][C08]。
- 标签从 12:38:50 读到 12:42:47 [C09]。读完后的登记值逐位核对，三颗都过，否则程序会停下、没有主结果 [C10]。

## 2 主读数，照抄，不写结论

表里保留四位小数；全部位数在 `launch\records\TABLE.txt` [C11]。A95、AF 是结果文件里的两种区间，名字照抄 [N01]。

**S_k − N6**（mm）

| k | 三颗平均 | A95 | AF | 20261006 | 20261007 | 20261008 |
|---|---|---|---|---|---|---|
| 2 | 1.6708 [C12] | [-0.2004, 3.6178] | [-0.6584, 4.0533] | 2.7454，[0.2407, 5.2716] [C13] | 0.0507，[-2.5124, 2.5900] [C14] | 2.2164，[-1.1466, 5.6806] [C15] |
| 3 | 1.9840 [C16] | [0.0185, 4.0215] | [-0.4392, 4.5124] | 3.0848，[0.3775, 5.7531] [C17] | 0.0211，[-2.7312, 2.7019] [C18] | 2.8461，[-0.6773, 6.4653] [C19] |
| 5 | 1.5595 [C20] | [-0.5748, 3.7072] | [-1.0039, 4.2312] | 2.4255，[-0.5058, 5.2891] [C21] | 0.0792，[-2.7678, 2.8786] [C22] | 2.1740，[-1.6229, 6.0188] [C23] |

**S_k − S(F0)**（mm）

| k | 三颗平均 | A95 | AF | 20261006 | 20261007 | 20261008 |
|---|---|---|---|---|---|---|
| 2 | 0.4622 [C24] | [-0.5211, 1.4271] | [-0.7349, 1.6429] | 0.7769，[-0.6944, 2.2469] [C25] | 0.1203，[-1.5898, 1.7047] [C26] | 0.4893，[-1.2011, 2.1480] [C27] |
| 3 | 0.7754 [C28] | [-0.4794, 2.0197] | [-0.7754, 2.2817] | 1.1164，[-0.7580, 2.9588] [C29] | 0.0908，[-2.0095, 2.0294] [C30] | 1.1190，[-0.9857, 3.2036] [C31] |
| 5 | 0.3509 [C32] | [-1.2303, 1.9164] | [-1.5823, 2.2845] | 0.4570，[-1.7546, 2.7132] [C33] | 0.1489，[-2.1965, 2.3973] [C34] | 0.4469，[-2.2340, 3.1323] [C35] |

结果文件里另有程序自己写的状态字与设计读法字段，我没有转述，请从文件读 [N01]。

## 3 两项登记对比：重算值与登记值并排，不判断

登记值取自登记读取的 `joint/READINGS.json` 的 W2、W1 两项，和各颗的 `SEED_AGGREGATES.json` [C36][C37][C38][C39]。

| 对比 | 哪一项 | 重算值 | 登记值 |
|---|---|---|---|
| S − N6 | 三颗 点值 | 1.20861750134694 [C40] | 1.20861750134694 [C41] |
| S − N6 | 三颗 A95 | [-0.5734251959133233, 3.0702974815678545] [C42] | [-0.5734251959133233, 3.0702974815678545] [C43] |
| S − N6 | 三颗 AF | [-0.9858570625917984, 3.4664660766476056] [C44] | [-0.9858570625917984, 3.4664660766476056] [C45] |
| S − N6 | 20261006 点值 | 1.9684818468219893 [C46] | 1.9684818468219893 [C47] |
| S − N6 | 20261006 A95 | [-0.2551239053884151, 4.228584276755025] [C48] | [-0.2551239053884151, 4.228584276755025] [C49] |
| S − N6 | 20261007 点值 | -0.06966713701596358 [C50] | -0.06966713701596358 [C51] |
| S − N6 | 20261007 A95 | [-2.2525428998159627, 2.1386984344470545] [C52] | [-2.2525428998159627, 2.1386984344470545] [C53] |
| S − N6 | 20261008 点值 | 1.727037794234794 [C54] | 1.727037794234794 [C55] |
| S − N6 | 20261008 A95 | [-1.488970854195257, 5.096389205565129] [C56] | [-1.488970854195257, 5.096389205565129] [C57] |
| S − C_eval | 三颗 点值 | 16.614751666359243 [C58] | 16.614751666359243 [C59] |
| S − C_eval | 三颗 A95 | [14.385435155097298, 18.88857699081466] [C60] | [14.385435155097298, 18.88857699081466] [C61] |
| S − C_eval | 三颗 AF | [13.876035998737105, 19.37581925282488] [C62] | [13.876035998737105, 19.37581925282488] [C63] |
| S − C_eval | 20261006 点值 | 15.557701005212667 [C64] | 15.557701005212667 [C65] |
| S − C_eval | 20261006 A95 | [13.066174608530662, 18.066718164573995] [C66] | [13.066174608530662, 18.066718164573995] [C67] |
| S − C_eval | 20261007 点值 | 14.188779303774538 [C68] | 14.188779303774538 [C69] |
| S − C_eval | 20261007 A95 | [11.82996895682701, 16.57662708956065] [C70] | [11.82996895682701, 16.57662708956065] [C71] |
| S − C_eval | 20261008 点值 | 20.097774690090525 [C72] | 20.097774690090525 [C73] |
| S − C_eval | 20261008 A95 | [16.328714917502296, 23.93540546761755] [C74] | [16.328714917502296, 23.93540546761755] [C75] |

## 4 文件

| 项 | 在哪里 | SHA-256 |
|---|---|---|
| 总日志开始行 | 12:36:22 写入，读回通过 [C76] | `221b68d1…`，全文在 `launch\records\F2_START.txt` [C77] |
| 总日志结束行 | 13:09:27 写入，读回通过 [C78] | `ac06039c…`，全文在 `launch\records\F7_END.txt` [C79] |
| 放行文件 | 241 `/home/thsxw/cl131/cl1005_multiobj/womd/formal_release/RELEASE.json`；接受，5,867 个定位 [C80] | 30315fcdf1a225a037fc803821d66db793a5b1fb2f791e06da6eb74fc2cd1ac7 [C81] |
| 采证目录 | 241 `/home/thsxw/cl131/cl1005_multiobj/womd/formal_launch/20261214T123651`；PC 副本 `launch\fetched\ev` [N01] | 逐文件摘要在 `launch\records\F6.txt` [C82] |
| 退出报告 | 采证目录里的 `POST_EXIT.json` | 32ffb978407fafec1c262a519783125c8c8938e9a471e4612f82b608fe8e976a [C05] |
| 主结果 | 241 `/home/thsxw/cl131/cl1005_multiobj/womd/formal/root/RESULTS_MAIN.json`；PC `launch\fetched\root` | aa00ae4e9c0579b62bd6be6c835ac3f02c3e808ed16592c0bb5b2594b3441b3a [C10] |
| 描述结果 | 同目录 `RESULTS_DESCRIPTIVE.json` | 34450c3bc1297182171054d534580f4e7b9ad65f3e212e9520af8205b448ebbc [C83] |

两份结果的摘要与退出报告、结束行里的相同 [C05]。`SCENE_TOTALS_MAIN.csv` 留在 241，没有取回，没有打印 [N01]。

## 5 GPU0 上有谁；子进程换没换命令

| 时刻 | 空闲 | 卡上的进程 |
|---|---|---|
| 起跑前 12:36:51 | 22,887 MiB [C84] | `waynecheng191` 三个：3,542、3,988、1,688 MiB [C85][C86][C87] |
| 运行中 | 最低 16,881 MiB [C88] | 同上账号的进程，另加本运行的子进程，某次采样 4,420 MiB [C89] |
| 退出后 13:08:51 | 22,287 MiB [C90] | `waynecheng191` 三个：4,298、3,832、1,688 MiB [C91][C92][C93] |

子进程没有换过命令：从头到尾是卡上那一条，失败 0 次 [C94][C83]。运行中没有采样失败 [C95]。本运行的标签进程和子进程都已退出，别人的进程没有碰 [N01]。

## 6 工程记录

- 自己的一处差错：第一份取回脚本把两份结果的目录写成了 `root/run`，所以那次没有取到；改成 `root` 另取一次，摘要相符。只读，不影响运行 [C96]。
- 服务器上的访问记录文件名是 `ACCESS_20261212.jsonl`。这个日期是冻结代码里写死的标签，不是访问日期；访问时间以服务器侧日志为准，是 12-14 12:38:50 [C97][C98]。
- 总日志只经批准的脚本读写，别的内容没有打开、没有打印；前后都没有别人的行插进来 [C99][C100]。
- 本交付的草稿过闸时被拒一次，只涉及标注：第 4 节两行总日志的整串摘要没有绑定。改成前八位加出处，加了这一条，别处没动 [C101]。
- 没有看到与批准理由矛盾的文件 [N01]。

```claims
C01 | sha | T5\cl1178_approval_multiobj_womd_launcher_r4_and_start\APPROVAL_CL1178_MULTIOBJ_WOMD_START_BY_SHA.md | 1fac3aee024c9c2975d4db61680e7b9748abdf40f69313bf6da131127bc58c32
C02 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\EXIT | 1 | contains "rc=0 signal=none"
C03 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F4.txt | 8 | contains "call_formal rc=0"
C04 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\EVIDENCE_CHECK.txt | 16 | contains "EVIDENCE COMPLETE"
C05 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\POST_EXIT.json | 32ffb978407fafec1c262a519783125c8c8938e9a471e4612f82b608fe8e976a
C06 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F1.txt | 85 | contains "STEP 1 ALL AS APPROVED"
C07 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F1.txt | 49 | contains "A PASS"
C08 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F1.txt | 73 | contains "B PASS"
C09 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\run\EVENTS.jsonl | 5a1eb315ea5bb85d8bd017a82ae12738d261f05fa36225538fc99ae3c96acde2
C10 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\root\RESULTS_MAIN.json | aa00ae4e9c0579b62bd6be6c835ac3f02c3e808ed16592c0bb5b2594b3441b3a
C11 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 04f9ac94b5d2473c2eae457cd4f84d68ae81417b210f8635322fb20ee36f5bf5
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 1 | contains "MAIN S_k_minus_N6 k=2 point"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 2 | contains "MAIN S_k_minus_N6 k=2 seed 20261006"
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 3 | contains "MAIN S_k_minus_N6 k=2 seed 20261007"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 4 | contains "MAIN S_k_minus_N6 k=2 seed 20261008"
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 5 | contains "MAIN S_k_minus_N6 k=3 point"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 6 | contains "MAIN S_k_minus_N6 k=3 seed 20261006"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 7 | contains "MAIN S_k_minus_N6 k=3 seed 20261007"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 8 | contains "MAIN S_k_minus_N6 k=3 seed 20261008"
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 9 | contains "MAIN S_k_minus_N6 k=5 point"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 10 | contains "MAIN S_k_minus_N6 k=5 seed 20261006"
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 11 | contains "MAIN S_k_minus_N6 k=5 seed 20261007"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 12 | contains "MAIN S_k_minus_N6 k=5 seed 20261008"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 13 | contains "MAIN S_k_minus_S k=2 point"
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 14 | contains "MAIN S_k_minus_S k=2 seed 20261006"
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 15 | contains "MAIN S_k_minus_S k=2 seed 20261007"
C27 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 16 | contains "MAIN S_k_minus_S k=2 seed 20261008"
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 17 | contains "MAIN S_k_minus_S k=3 point"
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 18 | contains "MAIN S_k_minus_S k=3 seed 20261006"
C30 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 19 | contains "MAIN S_k_minus_S k=3 seed 20261007"
C31 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 20 | contains "MAIN S_k_minus_S k=3 seed 20261008"
C32 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 21 | contains "MAIN S_k_minus_S k=5 point"
C33 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 22 | contains "MAIN S_k_minus_S k=5 seed 20261006"
C34 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 23 | contains "MAIN S_k_minus_S k=5 seed 20261007"
C35 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 24 | contains "MAIN S_k_minus_S k=5 seed 20261008"
C36 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\reg\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C37 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\reg\SEED_AGGREGATES_20261006.json | 4415c31bfcdbef5fcf018d4fdbd22ec5cfc4534dd0fdb354ab9b41eaa0da9546
C38 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\reg\SEED_AGGREGATES_20261007.json | 07fb4f158cfa9744a64649d255251692e8e98855decd8a7637bef4eb67bcd34b
C39 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\reg\SEED_AGGREGATES_20261008.json | 993fce4d63db6e589501a008672a2743295b1d6d6349c05542567f5f46c3a75b
C40 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 25 | contains "S_minus_N6 three seeds point recomputed"
C41 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 26 | contains "S_minus_N6 three seeds point registered"
C42 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 27 | contains "S_minus_N6 three seeds A95 recomputed"
C43 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 28 | contains "S_minus_N6 three seeds A95 registered"
C44 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 29 | contains "S_minus_N6 three seeds AF recomputed"
C45 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 30 | contains "S_minus_N6 three seeds AF registered"
C46 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 31 | contains "S_minus_N6 seed 20261006 point recomputed"
C47 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 32 | contains "S_minus_N6 seed 20261006 point registered"
C48 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 33 | contains "S_minus_N6 seed 20261006 A95 recomputed"
C49 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 34 | contains "S_minus_N6 seed 20261006 A95 registered"
C50 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 35 | contains "S_minus_N6 seed 20261007 point recomputed"
C51 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 36 | contains "S_minus_N6 seed 20261007 point registered"
C52 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 37 | contains "S_minus_N6 seed 20261007 A95 recomputed"
C53 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 38 | contains "S_minus_N6 seed 20261007 A95 registered"
C54 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 39 | contains "S_minus_N6 seed 20261008 point recomputed"
C55 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 40 | contains "S_minus_N6 seed 20261008 point registered"
C56 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 41 | contains "S_minus_N6 seed 20261008 A95 recomputed"
C57 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 42 | contains "S_minus_N6 seed 20261008 A95 registered"
C58 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 43 | contains "S_minus_C_eval three seeds point recomputed"
C59 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 44 | contains "S_minus_C_eval three seeds point registered"
C60 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 45 | contains "S_minus_C_eval three seeds A95 recomputed"
C61 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 46 | contains "S_minus_C_eval three seeds A95 registered"
C62 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 47 | contains "S_minus_C_eval three seeds AF recomputed"
C63 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 48 | contains "S_minus_C_eval three seeds AF registered"
C64 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 49 | contains "S_minus_C_eval seed 20261006 point recomputed"
C65 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 50 | contains "S_minus_C_eval seed 20261006 point registered"
C66 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 51 | contains "S_minus_C_eval seed 20261006 A95 recomputed"
C67 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 52 | contains "S_minus_C_eval seed 20261006 A95 registered"
C68 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 53 | contains "S_minus_C_eval seed 20261007 point recomputed"
C69 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 54 | contains "S_minus_C_eval seed 20261007 point registered"
C70 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 55 | contains "S_minus_C_eval seed 20261007 A95 recomputed"
C71 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 56 | contains "S_minus_C_eval seed 20261007 A95 registered"
C72 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 57 | contains "S_minus_C_eval seed 20261008 point recomputed"
C73 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 58 | contains "S_minus_C_eval seed 20261008 point registered"
C74 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 59 | contains "S_minus_C_eval seed 20261008 A95 recomputed"
C75 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 60 | contains "S_minus_C_eval seed 20261008 A95 registered"
C76 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F2_READBACK.txt | 1 | contains "READBACK OK start"
C77 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F2_START.txt | 2 | contains "LINE_SHA256 221b68d1b1ffe87a0d952096e7148a1981b60695e88a22bb4ce3d5b5e0789376"
C78 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F7_READBACK.txt | 1 | contains "READBACK OK end"
C79 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F7_END.txt | 2 | contains "LINE_SHA256 ac06039cbfaa5e955bb0f46f4213cce7a8fe3d9c7fbd31c61fdafc808802888d"
C80 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F3.txt | 21 | contains "RELEASE ACCEPTED, locators 5867"
C81 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\RELEASE.json | 30315fcdf1a225a037fc803821d66db793a5b1fb2f791e06da6eb74fc2cd1ac7
C82 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F6.txt | 784dca7c905ee427cd5115579af4e1ba044f94ec3b03658295d8b49bc5afb5c8
C83 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\root\RESULTS_DESCRIPTIVE.json | 34450c3bc1297182171054d534580f4e7b9ad65f3e212e9520af8205b448ebbc
C84 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\BEFORE.txt | 2 | contains "free_mib=22887"
C85 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\BEFORE.txt | 3 | contains "pid=2696265"
C86 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\BEFORE.txt | 4 | contains "pid=3192774"
C87 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\BEFORE.txt | 5 | contains "pid=3369244"
C88 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\DURING.txt | 441 | contains "free_mib=16881"
C89 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\W1_01.txt | 41 | contains "pid=3425830"
C90 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\AFTER.txt | 2 | contains "free_mib=22287"
C91 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\AFTER.txt | 3 | contains "pid=3439049"
C92 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\AFTER.txt | 4 | contains "pid=3624106"
C93 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\AFTER.txt | 5 | contains "pid=3692118"
C94 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\run\EVENTS.jsonl | 8 | contains "child_started"
C95 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\EVIDENCE_CHECK.txt | 15 | contains "failed samples recorded: 0"
C96 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F8.txt | dddf702945240308e413d9d38d46a712e02c1f2d90836202614c6f30b48aa259
C97 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | 16 | contains "SCAN_TAG = 20261212"
C98 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\SERVER_LOG_LINES.txt | 172d26bf463598ea33ac6af9380953ddfda85e8bd5498189591eac0773c2b14b
C99 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F2_START.txt | 5 | contains "WRITTEN"
C100 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F7_END.txt | 5 | contains "WRITTEN"
C101 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\GATE_1_refused.txt | 89dacea87c63f84b4455cf60ee19e811abd6234d442eedcb477eb7e21b01ef78
N01 | nocode | 执行方的陈述与阅读说明
```
