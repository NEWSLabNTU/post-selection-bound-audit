# 更正件（候选稿 01）：MTR WOMD 首读解除科学锁文件的更正，连同首读批示里要带的话

Tier 3 - 若本件有错，首读会按一份钉错程序或漏了更正的文件起跑，标签读过不能重读；负责人签字之前都能改正 [N01]。
Action: none

写于 2026-12-25 09:56，主线总表（二）（Claude 对话）。依据是 MTR WOMD（241）会话的合并交付 [C01] 和负责人存 S_donor 的决定 [C02][C03]。**这是候选稿：第一节有空格，要等 MTR 会话交来新程序才能填；填好另出定稿，定稿才请签。本件不是首读批示** [N02]。

## 〇　本件与原件的关系

- 原件是 12 月 24 日签的解除科学锁文件 [C04]。它写明签后不改，要改另出更正件再签 [C05]。
- 本件签后与原件合读：本件写到的地方以本件为准，原件其余各条仍有效 [N02]。
- 容差两格不变，仍是 1e-7 和 1e-10，理由在第二节 [N02]。

## 一　钉的文件换版（空格待填）

负责人已定存 S_donor 那一列，原话一个字“存” [C03]。执行方照此改三个文件各一行 [C06]，所以原件钉的下列各件换成新版 [N02]。

| 件 | 原件钉的或现在的摘要 | 新版摘要 |
|---|---|---|
| 程序清单（原 80 个文件） | 6915eaf0…，全长见 [C07] | 〔待填〕 [N03] |
| `staged_r11.py` | cc565c1d…，全长见 [C08] | 〔待填〕 [N03] |
| `check_records42.py` | 1dd0ed89…，全长见 [C09]；原件没有单独钉，随清单 | 〔待填〕 [N03] |
| `SHAPES42.txt` | c361bd2b…，全长见 [C10]；同上 | 〔待填〕 [N03] |
| 放行草稿 | c652e29d…，全长见 [C11] | 〔待填〕 [N03] |
| 看守说明第二版 | 64a58789…，全长见 [C12] | 不换版，照第四节合读 [N02] |

定稿时由脚本逐个比对、写进定稿的不变件：`seed41.py`、`labels41.py` [C13]、`prelabel41.py` [C14]、`projection39.py` [C15]、`endpoint40.py` [C16]、`fit29` 整个文件夹（其中 `cl298_core.py` 见 [C17]）[N02]。

定稿前我要做三件：逐行读三处改动；核存下的量就是登记页 C3 那条界要的那一个 [C18]；用脚本比对新旧清单，确认别的文件没有变 [N02]。

## 二　24 日的真账本预跑和容差，用的是上一版程序

- 事实：原件里量到的两套拟合之差，和据此定下的容差，来自 12 月 24 日在真账本上的免标签预跑，跑的是换版以前的程序 [C06]。
- 这不要求把那一遍单独重做。正式读取在开任何一颗的标签之前，程序自己要对三颗各跑一遍免标签的全程：真账本，替身真值，两套拟合按容差第一格的十分之一比；过不了就在开标签之前拒绝，不花标签 [C19][C20][C21]。所以新版程序在真账本上的两套拟合之差，会在新放行件下、开标签之前由程序自己再量一次，写进回执 [C22]。
- 容差不变的理由：三处改动只是把已经算出来的一列存下来，不进拟合 [C17][C23]。定稿时以 `fit29` 整个文件夹的摘要不变为准 [N02]。
- **请负责人定的一句。** 12 月 23 日您定的规矩是“不到容差的百分之一就照上面的数写放行件” [C24]。我建议对新版程序沿用：新放行件下三份免标签回执里，两套拟合的最大差若超过 1e-9，或两份特征的最大差超过 1e-12，执行会话不起 06，先报主线总表（二）[N02]。上一版量到的是 1.5e-11 和 2.8e-14，离这两条线都远 [N04]。
- 原件“改程序要重做约九小时预跑”那一句作废，见第三节第 3 条 [C25]。

## 三　对原件和我那两份（走查、证据清单）的更正

执行方对着代码找出来的 [C01][C26]。我逐条回代码核过，成立的如下。**没有一处影响已签的容差两格和已填的四格** [C27]。

| # | 原来写的 | 更正为 | 我核到的出处 |
|---|---|---|---|
| 1 | 我的证据清单末节：没有填成“由本次运行留下”的量，写的是“没有” [C28] | 有。S_donor 用的供体场景选中的替换，原程序算出而不存，现已定存；另有读完拿不到的量，见本件第五节第 3 条 | 分段程序只存 S_choice [C23]；拟合里算出了 donor_choice [C17]；登记页要用它 [C18] |
| 2 | 原件“06 先单独读”那一句 [C29]、我的走查第 9 步“靠看守说明，不靠程序” [C30] | 分两种。06 已交接而检查没过，靠看守说明。06 花掉而没有交接，程序自己不起 07、08，这份放行件下两颗都读不了，要另行裁定 | 每颗开始前要读到前面各颗在同一份放行件下的交接回执 [C31] |
| 3 | 原件：改程序“约九小时的预跑要重做” [C25] | 这不是多出来的代价，正式读取开标签前本来就自己跑那一遍。多出来的是重跑测试、换草稿、出更正件再签 | [C19][C21] |
| 4 | 原件第四节第 3 条：两套拟合比较时“F 还没有封存” [C32]；我的走查第 7、8 步同 | 比的时候 F 日志已经封存，没封存的是主结果 `F_product`。结论不变：超了容差，没有程序能从 F 日志接着算；要接着算等于第二次使用标签，须负责人另批 | 封存 F 日志在前 [C33]，写主结果在后 [C34]；登记页的话 [C35] |
| 5 | 原件：花掉的情形写了三种 [C36] | 加一种：整颗合用 60 次重试，用完以后任何一个场景文件再读不出一次，也花掉 | [C37] |
| 6 | 原件：真场景文件“放行之前不能核” [C36] | 不开标签也能先核一部分；统筹已批这两样只读查看 [N05]。真标签下两套拟合的差仍然没法先量 | 执行方交付里请的两样 [C38]；转换程序我没有读 [N02] |
| 7 | 我的走查第 6 步：标注文件只写了“摘要被拒” [C39] | 读不出、内存不够、格式不合也会停。格式不合时再回 `stage` 结果相同，这一颗等于花掉 | 停住时程序给的词 [C40]；标签源里标注那一段是我 24 日读过的，本轮没有重读 [N02] |
| 8 | 我的走查第 10 步：合并验收不过“可以重做” [C41] | 可以再跑一次。原因在封存的记录里时，再跑还是一样；程序没有放行的词，要另行裁定 | [C42] |
| 9 | 我给统筹的说明：资格回执是“那一个” [C43] | 是三颗各一份 [C44]。06 那一份执行方已看过，在，窗数相符 [C45]；07、08 两份没有看 | 回执里的三个数是执行方所记，我没有打开回执 [N02] |

另有 8 处关系到记录或用词，在执行方清单第 13 至 20 条 [C26]。我读过，都成立，不改任何要定的事 [N02]。其中两处关系到读后去哪里取数：重读次数看这一颗 `ACCESS` 文件的最后一行；`F_decision` 两次都写不进时程序不停，要看守在交接前看 [N02]。

登记页已签，下面两处一并更正 [N02]：

| # | 登记页原文 | 更正为 | 我核到的出处 |
|---|---|---|---|
| 10 | “C 一侧不算”的清单 [C46] | 补上：靠标注算的 38 行描述在 C 一侧也不算，因为 C 那一遍不带标注 | 再开 C 时不带标签 [C47]；C 的记录里没有这些行 [C48] |
| 11 | S_donor 的界读完不用标签就能算 [C18] | 前提是程序存下供体场景选中的替换。现已定存，登记页这一句照原文有效 | [C03][C23] |

## 四　看守说明第二版的更正

- 看守说明不换版 [C12]。执行方合并交付第六节乙那张表全表采纳，看守照那张表办 [C49][N02]。
- 我对过代码的各行如下 [N02]。

| 看守说明的行 | 更正的要点 | 我核到的 |
|---|---|---|
| 114、138、141 | `F_product` 没封存而停下时给的是 `stage` 和 `end`；这时谁都不回 `end` | [C40][C50] |
| 34、192 | 每次起跑核的是清单；清单里是三个账本文件名和回读件 | [C51]；分片是不是都在这一步之外，我照执行方所述，没有另核 [N02] |
| 110、122 | 同一处 `stage` 执行会话只能回一次，第二次脚本拒 | [C52] |
| 111、123 | 补写第一次写原来那块盘，第二次才写备用盘 | [C53] |
| 190 | `F_decision` 能专门补的机会在停住的时候 | [C54] |
| 125 | 封存的那份当时读不出，也会写成“不同” | [C55] |
| 53、55 | 看守脚本的退出码按剩余空间给，0 不说明程序在走 | [C56] |
| 79 | 场景文件摘要不对，记一笔，其余各窗看完才拒绝 | [C57] |
| 103 | 合并的退出码是 1 时先看验收点名的是什么 | [C42] |
| 37、142、181 至 186 | 另一块盘、读盘总量、记录要加的几样 | 我没有核，照执行方所述 [N02] |

- 其中三条关系到会不会丢一颗，请留意 [N02]：主结果没封存时谁都不回 `end` [C50]；`stage` 合起来只回一次，先看原因再回 [C58]；起 06 以前、给整套命令以前各看一次分片的个数和总大小 [C59]。

## 五　首读批示里要带的话（请逐条定；我的判断附后）

### 1　标签读全而主结果没封存时

建议写：**“标签已经读全、主结果还没有封存，而再回话也无用时（两套拟合对不上；标注文件格式读不通；主结果这份记录算不出来），谁都不回 end，进程留着。执行会话只报停在哪一步、是哪一类，不报任何由标签算出的数。等我看过再定。”** [N02]

- 判断：同意执行方的建议 [C60]。
- 依据：这时程序只给 `stage` 和 `end` [C40]。回 `end`，这一颗就花掉；06 若因此没有交接，07、08 在这份放行件下也读不了 [C31]。
- 留着进程本身救不回这一颗：同一个进程再回 `stage`，用的是同样的程序，结果相同（推断）[N02]。它保住的是由您来决定下一步，而不是由程序或执行方 [N02]。
- 到时能选的只有两条：回 `end`；或另批一个从已封存的 F 日志接着算的程序，那等于第二次使用标签 [C35]。
- 这是首读剩下的最大一处一次性风险：真标签下两套拟合有一项离散量不一致。已经走过的是真预测配替身真值，和造的预测配随机长尾真值 [C61]；真预测配真标签没法先走。我的估计是可能性小但不是零，这是推断，没有数据 [N02]。

### 2　四句话

**（1）坐标系。** 建议写：**“坐标系：以被预测的那辆车（场景的自车）在预测时刻的位置为原点、朝向为 x 轴；前两维是米。”** [N02]

- 判断：同意，比执行方的写法多了“自车”和“x 轴”两处，使它和程序逐窗核对的内容一致 [C62][C63]。
- 投影附加登记要求每处的放行记录确认坐标系 [C64]；放行件没有这一格，所以写进批示 [C65]。
- “前两维是米”是我按程序把距离乘 1000 记成毫米推的，没有另找一行写明单位的代码 [N02]。

**（2）干跑。** 建议写：**“04 号补充登记要的‘用替身真值从头到尾干跑一次’，按三段合起来认：新放行件下程序自己在三颗真账本上跑的免标签全程（替身真值，不落盘、不验收、不合并）；新版程序在 241 上 60 窗造数走到三颗合并完成；新版程序全规模造数落盘、验收一颗并合并。真账本、落盘、验收、合并这四样没有在同一趟里走过，照此披露。”** [N02]

- 判断：可以认，条件是后两段用新版程序跑过并通过。统筹已批补跑，并定以补跑通过为准 [N05]。
- 登记页那一条要的是造数走到三颗合并完成 [C66]，由 60 窗那一段满足，换版后用新版重跑 [C06]。
- 04 号那一条的字面是“一次” [C67]，现在是拼的，所以要您认，并照实披露。我不建议为凑“一次”再造一个真账本落盘的全程：真账本那一段的记录按设计不落盘 [C20]，要它落盘就是再改程序 [N02]。
- 24 日那一趟是上一版程序，不再作为这一条的依据；依据换成新放行件下程序自己跑的那一遍。那一遍不过，程序在开标签之前自己拒绝 [C21]。

**（3）正控。** 建议写：**“MTR WOMD 不另做模型专属的正控，引用 12 月 16 日我批准执行的本机人工正控（Wayformer 首读用的那一份），由我在本批示认定适用于 MTR。它证明的是拟合与评分程序认得出植入的信号，不证明在 MTR 自己的输出上的灵敏度。分析合同 R3 的正控条款写的是 NDPNet 和 DenseTNT，对 MTR 不另设门。”** [N02]

- 判断：同意引用，但范围要写窄，所以比执行方多了后两句 [C68]。
- 那次对照是纯合成的，三臂各 1,000 条虚构场景；空白与打乱两臂的 W4、W2 为零，植入的认得出 [C69][C70]。您当时的原话是“批准本机人工正控，按稿执行一次” [C69]。
- MTR 的拟合评分文件与 Wayformer 那边 23 个逐字节相同，4 个不同，另有 5 个是 MTR 独有 [C71]。主拟合 `main.py` 在不同之列。它由首读里两套拟合逐项比对这一关间接管住：第二套 `independent.py` 与 Wayformer 那份逐字节相同，这是执行方所述 [C72]。
- 合同 R3 写的是 NDPNet 和 DenseTNT，管不管 MTR 没有写 [C73]，所以要您定一句。
- 论文因此能写和不能写的：不能写“MTR 的正控通过”。可以写“共用的估计程序通过了人工植入对照，MTR 与 Wayformer 没有做模型专属的对照”。MTR 的 W4、W2 若小或跨零，不写“没有增益” [N02]。
- 若读出来确实小，可以在读后补做一份 MTR 账本上的植入对照。它不用标签，不占首读，到时再定 [N02]。

**（4）父进程与 accept。** 建议写：**“放行件条件 1、2 里的‘父进程’，指这一颗自己的进程；我用 accept 放行的缺项，算已经处理，可以交接。”** [N02]

- 判断：同意 [C74]。条件的文字由程序逐字核对，改草稿会被拒 [C75]，所以用批示里的一句话说明，不为此再改程序 [N02]。
- `accept` 由您本人回 [C76]，这句话不放宽任何人的权限 [N02]。

### 3　三样读完就拿不到，请各确认一句

**（1）minFDE@6：确认“不印”。** 判断：同意 [C77]。哪份登记都没有要；我们的 J 是 3 秒 Top-1 ADE；要印就得改 `endpoint40.py`，而登记页绑着它的摘要 [C16][C78]。单给一个模型留这一栏，进不了五个模型的表 [N02]。NDPNet 首读留的也是那五个终点汇总，是我 24 日读它的清单看到的；另外三个模型我没有逐个核 [N02]。

**（2）“进出六个”：确认“只要个数”。** 判断：同意执行方的理解，我已照此回了 MTR 会话 [N02]。登记页写的是个数 [C79][C80]。按进出分组的 L 分不开对论文有用的解释，要它还得改登记页绑定的 `projection39.py` [C15][C81]。代价：读完以后这组 L 拿不到 [C35]。

**（3）C 一侧靠标注的 38 行描述：确认“证书账本一侧不算”。** 判断：同意 [C82]。F 一侧照常算、照常报。论文写“未在证书账本上计算”。登记页清单的遗漏由本件第三节第 10 条更正 [C46]。

## 六　已经定了、本件只作记录的

- 负责人 12 月 24 日晚：MTR WOMD 首读存 S_donor 那一列 [C02][C03]。
- 统筹已批的工程三样：两样只读查看；全规模造数走查在新程序上跑；24 日的干跑以补跑通过为准 [N05]。

## 七　签字前还差什么

1. MTR 会话交来新程序、清单、草稿和候选；我读三处改动，脚本比对新旧清单，填第一节 [N02]。
2. 补跑（60 窗、全规模造数）通过 [N05]。
3. 建议：定稿连同三处改动的差异，请 GPT 一侧做一次窄范围复核，问两件：改动是不是就这三处；存下的是不是登记页那条界要的量。由 Claude Code 会话发 OpenAI 接口，复核回来再请您签 [N02]。
4. 您对第二节那一句、第五节各句的决定 [N02]。

## 八　我没有核的

- 新程序还没有；`check_records42.py`、`SHAPES42.txt` 现在的内容我没有读 [N02]。
- 转换程序，和 241 上的任何东西；我没有连过服务器 [N02]。
- 资格回执里的三个数是执行方所记。剔掉的那几窗的理由，出处还没有找到，论文要用，另找 [C83]。
- 看守说明更正表里第 37、142、181 至 186 行对应的事实 [C49][N02]。
- Wayformer、DenseTNT、AutoBot 的首读有没有留 minFDE@6 [N02]。

## 九　本轮记下的我的错

- 第三节第 1 至 9 条是我 24 日写原件和那两份时出的。原因三条：没有把登记页 C3 要的量逐个对到存盘的栏目；读了种子程序开头却没有读出“程序自己会拦 07、08”和“开标签前自己跑一遍”；把预跑当成一次性的代价写进了原件 [N02]。
- 12 月 24 日原件里我把这些写成了核过的话。更正都在签字之前、标签打开之前 [N02]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | d690689051cd5f1139a916c408bc0589c7d7685bfc4a4ef6b829d333edefe19b
C02 | sha | T5\cl1344_mtr_womd_s_donor_20261224\OWNER_S_DONOR_STORE_20261224.txt | 6209148d402753af093037bd4db743f203b7b2e489165bda78ed0c6571ac90eb
C03 | line | T5\cl1344_mtr_womd_s_donor_20261224\OWNER_S_DONOR_STORE_20261224.txt | 3 | contains "存"
C04 | sha | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | cc4bfe90daa3f26d1d4c3de72cfb3f1a9ef857b61fbb12710b215a8c89bfc3c9
C05 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 83 | contains "要改，另出更正件再签"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 70 | contains "24 日的真账本预跑和容差用的是上一版程序"
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json | 6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | cc565c1d65795e313efe926a16b14adbcffbb9172596e04df4f0a099497de91a
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 1dd0ed89ffe8ac47e575a64b8d4f23270fcdfbc1423c037951784e11bfb98b42
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\SHAPES42.txt | c361bd2b30109801dfc10762d4029066a7fa60e9eb84dc13c4a74721678315c6
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | c652e29d1f930978fa3707bd6bc223b9c3be71cf438b1e2d37ae28866623b208
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md | 64a58789ad535e5573aa91eb15a6c00dd688739442e7c8fea6df9a33d99a3f94
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 6e7cea0feade8c2a11d8e4adf8f4f11e5c01b3ff9b39df105972c41e376bfbb5
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 416ae808a62178f693d682386606edd166675a6e62a33d3426b39c406adc5bad
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\endpoint40.py | 9d1a7dc59b501e2f78f28a10b7267332e30d3ef4f1d96e9e0f001b5ddd617e73
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\cl298_core.py | 443 | contains "donor_choice=jD"
C18 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 166 | contains "the donor scene's chosen replacement"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 5 | contains "with a tenth of the tolerance"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 6 | contains "Its records are counted and hashed and kept nowhere"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 143 | contains "'prelabel_receipt'"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 7 | contains "how far the two separately written fits and the two feature sets are apart"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 195 | contains "S_choice=z.fit.s_choice)"
C24 | line | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 14 | contains "不到容差的百分之一就照上面的数写放行件"
C25 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 60 | contains "约九小时的预跑要重做"
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\cand\found\signed.txt | 555d035a8a2145c97984ff91d2ec6f73643e1a8d26aa75fe4bbfd04d47684982
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 99 | contains "没有一处影响已经填的四格"
C28 | line | T5\cl_mainline_mtr_first_read_20261224\EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md | 22 | contains "都不是登记要的新量"
C29 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 75 | contains "06 先单独读"
C30 | line | T5\cl_mainline_mtr_first_read_20261224\WALK_MTR_WOMD_FIRST_READ_20261224.md | 20 | contains "这一条靠看守说明，不靠程序"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 145 | contains "'order_of_seeds'"
C32 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 56 | contains "F 还没有封存"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 424 | contains "receipts['F']=jf.close(binding.counts)"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 441 | contains "keep(out,private,'F_product'"
C35 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 150 | contains "that would be a second use of the labels"
C36 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 72 | contains "放行之前不能核"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 188 | contains "self.wrong, self.pauses = {}, 60"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 74 | contains "convert_shards_cl250.py"
C39 | line | T5\cl_mainline_mtr_first_read_20261224\WALK_MTR_WOMD_FIRST_READ_20261224.md | 17 | contains "标注文件摘要被拒"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 266 | contains "('stage', 'end') if self.truth.scanned is not None else ('end',)"
C41 | line | T5\cl_mainline_mtr_first_read_20261224\WALK_MTR_WOMD_FIRST_READ_20261224.md | 21 | contains "不碰标签，可以重做"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 50 | contains "return 0 if p.returncode in (0, 2, 3) else 1"
C43 | line | T5\cl_mainline_signatures_20261224\NOTE_TO_COORDINATOR_LOCKS_SIGNED_20261224.md | 12 | contains "路径是最终交付第 96 行点名的那一个"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 41 | contains "三颗各一份"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 11 | contains "资格回执在，窗数是 5,858，相符"
C46 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 149 | contains "It computes no certificate-side value for the arms"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\common41.py | 144 | contains "no label, no order ledger"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 214 | contains "dict(locked=out.C.locked,transfer=out.C.transfer))"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 118 | contains "前三条照原文做，可能丢一颗"
C50 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 122 | contains "谁都不回 `end`"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 44 | contains "LEDGER = {'HEADER.json', 'RUN_IDENTITY.json', 'LEDGER.jsonl'}"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\answer41.py | 55 | contains "second_time_at_the_same_place_ask_the_owner"
C53 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 287 | contains "self.finish(out, spare=bool(self.r.spare) and tries % 2 == 1)"
C54 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 314 | contains "if kept(out.receipts,'F_decision') is None"
C55 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 403 | contains "one[a] is None or one[a] != two[a]"
C56 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\look41.py | 154 | contains "codes += [8]"
C57 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 258 | contains "self.wrong[at] = self.wrong.get(at, 0) + 1"
C58 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 124 | contains "合起来我的会话只能回一次"
C59 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 123 | contains "不核账本分片"
C60 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 79 | contains "谁都不回 `end`，进程留着"
C61 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WALK_MTR_WOMD_FIRST_READ_20261224.md | 147 | contains "真预测只配过方向固定的替身真值"
C62 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 230 | contains "the frame of the forecasts is the ego at frame 20, looking along x"
C63 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 231 | contains "'label_frame'"
C64 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 66 | contains "Each site's release record confirms this"
C65 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md | 102 | contains "放行件没有这一格"
C66 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 62 | contains "run through the formal entry on synthetic data"
C67 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 553 | contains "用替身真值把读取真值的那个入口从头到尾干跑一次"
C68 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 83 | contains "正控引用 Wayformer 首读那一份"
C69 | line | T5\cl_mainline_mtr_correction_20261225\LEDGER_SNAPSHOT_MTR_CORRECTION_20261225.txt | 2 | contains "批准本机人工正控，按稿执行一次"
C70 | line | T5\cl1314_keyan10\SUMMARY_CL1314.md | 11 | contains "空白与打乱的 W4、W2 均为零"
C71 | line | T5\cl_mainline_mtr_first_read_20261223\COMPARE_FIT29_READERS39_20261223.txt | 3 | contains "same 23 differ ['analysis_core.py', 'items18_k31.py', 'main.py', 'three.py']"
C72 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 188 | contains "空白、打乱、植入那三份免做"
C73 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md | 107 | contains "分析合同 R3 写的是 NDPNet 和 DenseTNT"
C74 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md | 108 | contains "现在的程序里做这两件事的是这一颗自己的进程"
C75 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 258 | contains "need(same(d['conditions'], CONDITIONS), 'conditions')"
C76 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\answer41.py | 56 | contains "who == 'owner'"
C77 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 86 | contains "minFDE@6：哪份登记都没有要"
C78 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 268 | contains "9d1a7dc59b501e2f78f28a10b7267332e30d3ef4f1d96e9e0f001b5ddd617e73"
C79 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 38 | contains "with the membership counts of item 3"
C80 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 33 | contains "is recorded and reported beside the switch split"
C81 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 243 | contains "416ae808a62178f693d682386606edd166675a6e62a33d3426b39c406adc5bad"
C82 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 88 | contains "C 一侧靠标注的 38 行描述"
C83 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 61 | contains "理由要另找出处"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断、建议与请求；或我本轮读代码、登记页与交付得出的结论
N03 | nocode | 空格，等 MTR 会话交来新程序后由脚本读出再填；本稿不填
N04 | nocode | 这两个数取自原件所引的预跑记录，本件没有重新读那份记录
N05 | nocode | 统筹的话，由负责人 12 月 25 日转来，本件没有它的落盘文件
```
