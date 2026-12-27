# 更正件（定稿）：MTR WOMD 首读解除科学锁文件的更正，连同首读批示里要带的话

Tier 3 - 若本件有错，首读会按一份钉错程序或漏了更正的文件起跑，标签读过不能重读；负责人签字之前都能改正 [N01]。
Action: none
写于 2026-12-25 21:46，主线总表（二）（Claude 对话）。依据是 MTR WOMD（241）会话的三份交付 [C01][C84][C85] 和负责人的两次决定 [C02][C03][C86]。**本件是定稿：签字写在另外的文件里，本件定稿后一个字节不再动。本件不是首读批示** [N02]。

## 〇　本件与原件的关系

- 原件是 12 月 24 日签的解除科学锁文件 [C04]。它写明签后不改，要改另出更正件再签 [C05]。
- 本件签后与原件合读：本件写到的地方以本件为准，原件其余各条仍有效 [N02]。
- 容差两格不变，仍是 1e-7 和 1e-10，理由在第二节 [N02]。

## 一　钉的文件换版

原件钉的各件换成下面的新版 [N02]。摘要都由脚本从盘上文件读出，与执行方清单逐个相符（单元 run_f67zgb836fpzv13paareh9mf3r）[N06]。

| 件 | 12 月 24 日原件钉的 | 本件钉的 |
|---|---|---|
| 程序清单 | 80 个文件，6915eaf0…，全长见 [C07] | 81 个文件，`PROGRAMS_MTR_WOMD_20261225_r3.json`，43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533 [C88] |
| `staged_r11.py` | cc565c1d…，全长见 [C08] | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4 [C89] |
| `seed41.py` | 随清单 | 19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76 [C90] |
| `joint41.py` | 随清单 | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92 [C91] |
| `store41.py` | 随清单 | a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669 [C92] |
| `check_records42.py` | 随清单 | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510 [C93] |
| `SHAPES42.txt` | 随清单 | 7e212cb3c93681db6d34e1585382e73c54987c6945177c9d7d2710ed7ed6ba45 [C94] |
| `kept43.py` | 没有 | 新增，f1ac120dd84a2f44752141db7d7b0a8a3c21d1467cd61e85d30512eccec0668f [C95] |
| 放行件候选 | 放行草稿 c652e29d…，全长见 [C11] | `RELEASE_CANDIDATE_MTR_WOMD_20261225_r3.json`，14d7a8a1205fe107f8030ab36d5098f79d81af36c197a8405bc165cdfc316250 [C96] |
| 看守说明 | 第二版 64a58789…，全长见 [C12] | `WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md`，bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952 [C97] |

- 与原件钉的清单相比：改 6 个文件，新增 1 个，其余 74 个逐字节相同 [N06]。`fit29` 整夹 32 个文件、`labels41.py`、`prelabel41.py`、`projection39.py`、`endpoint40.py` 都在不变之列 [N06]。
- 执行方把本件的摘要填进放行件候选后另出一份新候选；首读批示写明新候选的文件名或摘要 [C84][N02]。
- 本件第四、七节里带出处的行号，出自原件钉的那一版程序；新版里这些行的内容没有变，位置后移，对照在执行方的记录里 [C84][N02]。

## 二　这一版程序改了什么

三件事，都不进拟合；登记的终点、容差、随机流、分母都不动 [N02]。容差两格不变的依据是 `fit29` 整夹没有变 [N06]。

1. **存 S_donor 一列。** 负责人已定，原话一个字“存” [C03]。存下的是 S_donor 为本窗选中的替换，按供体那一窗的菜单次序编号，没有记 −1 [C99]。
2. **合并那一处隔开。** 补充表算不出时，主表照写；合并验收点名补充表并拒，回执里写断在哪个文件、哪一行 [C100][C84]。负责人已同意 [C86]。
3. **多留两份私有记录**，负责人已同意 [C86]：
   - `F_gain`：过了可用性检查的每一颗，每个合法替换相对 C-eval 的增量，毫米。算法就是程序算 S 实现收益的那个函数 [C102]。在 S 选中的位置，它与已存的逐窗 W1 相差不超过 1e-7 毫米（执行方的核对）[C84]。
   - `F_pick`：第 12a 项替换菜单配供体伪目标那一格，每窗每抽的赢家编号，没有赢过基线记 −1 [C95]。
   - 两份都在主结果封存以后、标签仍在内存时算，不另开标签；不进主表、补充表和合并；保护级别与标签相同，不出 241 [C84]。
   - 写不成时各试两次，仍不成就记缺，不停、不重读 [C84]。起 06 之前先让这一版程序在真账本配造的真值上把这两份写成，见第七节第 4 条 [N02]。
4. **`seed41.py` 的改动在主结果封存以后。** 判断“重算的那一段能不能顶替先封存的”时，当这两份记录不在 [C103]。主结果封存以前的停止条件没有动；我逐行看过新旧差异 [N06]。

## 三　预跑与干跑的事实

- 原件里量到的两套拟合之差和据此定下的容差，来自 12 月 24 日在真账本上的免标签预跑，跑的是原件钉的那一版 [C06]。
- 12 月 25 日，真账本配造的真值，从正式入口走到合并验收，没有停：三颗都交接，合并的主表和补充表都收下，合并验收退出码 2（全收，有些值按登记的规则留空）[C104][C105]。用的是存 S_donor 的那一版（清单 33a89aaf…），不是本件钉的这一版 [C98]。
- 本件钉的这一版走过的是全规模造数 [C106]；它没有在真账本上走过（执行方所述）[N07]。签字以后，免标签那一遍是它第一次读真账本，那时不碰标签 [N07]。
- 正式读取在开任何一颗的标签之前，程序自己对三颗各跑一遍免标签的全程：真账本，替身真值，两套拟合按容差第一格的十分之一比；过不了就在开标签之前拒绝，不花标签 [C19][C20][C21]。结果写进回执 [C22]。
- **请负责人定的一句。** 12 月 23 日您定的规矩是“不到容差的百分之一就照上面的数写放行件” [C24]。我建议对这一版沿用：新放行件下三份免标签回执里，两套拟合的最大差若超过 1e-9，或两份特征的最大差超过 1e-12，执行会话不起 06，先报主线总表（二）[N02]。原件那一版量到的是 1.5e-11 和 2.8e-14 [N04]。
- 原件“改程序要重做约九小时预跑”那一句作废，见第四节第 3 条 [C25]。

## 四　对原件和我那两份（走查、证据清单）的更正

执行方对着代码找出来的 [C01][C26]。我逐条回代码核过，成立的如下。**没有一处影响已签的容差两格和已填的四格** [C27]。

| # | 原来写的 | 更正为 | 我核到的出处 |
|---|---|---|---|
| 1 | 我的证据清单末节：没有填成“由本次运行留下”的量，写的是“没有” [C28] | 有。S_donor 用的供体场景选中的替换，原程序算出而不存，现已定存；另有读完拿不到的量，见本件第七节第 3 条 | 分段程序只存 S_choice [C23]；拟合里算出了 donor_choice [C17]；登记页要用它 [C18] |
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
| 11 | S_donor 的界读完不用标签就能算 [C18] | 补三处。原文 the donor scene's chosen replacement 指 S_donor 为本窗选中的替换，就是存下的这一列。没有出手的窗相对 C-eval 的增量是零，界里只算 S0 的位移一项。算这个界除两份预测账本外，还要这一列和不带标签的历史文件 | 第一处见 [C99]；后两处是执行方读代码所述 [C85]，算这个界时我再逐行核，不影响首读 [N02] |
| 12 | 放行件里验收退出码“0 是全收” | 0 说的是登记要的各份齐了。`F_gain`、`F_pick`、`F_decision` 缺了或坏了，验收另写一行，退出码不变 | 执行方所述 [C84]；验收程序新版我没有逐行读 [N02] |

## 五　看守说明换成新的一版

- 看守照 `WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md` 办 [C97]。原看守说明的十二处更正和禁挪的文件夹清单已并进这一版（执行方所述）[C84]。
- 我核了其中三条关系到会不会丢一颗的规矩都在这一版里：主结果没封存而程序给了 `stage` 或 `finish` 时谁都不回 `end` [C107]；`stage` 合起来回一次 [C108]；三份补充记录不进主表、补充表和合并 [C109]。这一版的其余各行我没有逐行读 [N02]。

## 六　开标签以后会停的检查（请在批示前知悉）

执行方把程序里会停的位置逐条列了表，共 94 行，连同后果 [C85]。我读了正文各节，附表没有逐行核 [N02]。对首读要紧的是下面七条 [N02]。

1. **停在主结果封存以前，这一颗就没有主结果。** 回 `end` 这一颗花掉，07、08 和合并都等着 [C85]。能停在这里而主结果用不着的检查有 20 行，没有改：除标注一类外，每一行都在真账本上看过或走过；要隔开就得动拟合，两套拟合要整个重验 [C85]。
2. **标注和三十帧两类靠旁证。** Wayformer 的冻结程序读同一份标注、对同一批 5,858 窗同样要求未来三十帧全有效，读法执行方逐行对过；统筹说它三颗都读完了、没有停 [C84]。两边读的场景文件是不是同一个文件夹，执行方没有核 [C84]。
3. **盖不住的在场景扫描那一步**：自车过去状态与免标签输入逐位核对、时刻个数、每条轨迹的帧数这几条，Wayformer 只有较弱的同类检查 [C84]。它们不分颗：06 停在这里，06 就花掉，07、08 也会停在同一处 [C84]。转换程序 12 月 24 日只读看过，没有发现会触发它们的；真文件没有开过 [C84]。这是首读剩下的一处一次性风险，读以前没法再缩小 [N02]。
4. **没有一条规则因为预测相同或收益并列而停。** 停下 NDPNet 的那一条在 MTR 的程序里没有 [C85]。三颗正式账本上，有逐位相同替换预测的窗数都是 0（不碰标签数的）[C85]。
5. **两套拟合逐位比的那几样不相等时**，停在主结果封存以前 [C85]。真标签下离边有多远，读以前量不到；原件已写明 [C85]。
6. **旁支算不成**（投影、12b、终点误差，或第 12a 项没有值）：主结果照样封存、主表照样写出，但合并验收会拒，程序没有放行的词，要负责人另写一句收下 [C85]。合并时补充表算不出，同样处置 [C84]。
7. **三十帧。** 登记写的是筛窗，程序是有一窗不满就停整颗 [C85]。照现在的程序读，等于认定 5,858 窗每窗都满；旁证见上面第 2 条 [N02]。

## 七　首读批示里要带的话（请逐条定；我的判断附后）

### 1　场景文件扫完、主结果还没封存时停下

建议写：**“场景文件已经扫完、主结果还没有封存时停下的，不论是哪一条检查，也不论标注读没读完，谁都不回 end，进程留着。执行会话只报停在哪一步、是哪一类，不报任何由标签算出的数。等我看过再定。”** [N02]
- 比候选稿写宽了：候选稿只举了三种情形，执行方列的表里走这条路的每一条都是同一处境 [C85]。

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

**（2）干跑。** 建议写：**“04 号补充登记要的‘用替身真值从头到尾干跑一次’，按两段认：12 月 25 日真账本配造的真值，从正式入口走到三颗交接和合并验收，用的是存 S_donor 的那一版程序；本件钉的这一版在全规模造数上落盘、验收并合并，签字后由它自己在三颗真账本上跑免标签全程。两版之间改的是合并一处和两份补充记录。”** [N02]
- 判断：可以认 [N02]。第一段是真账本、落盘、验收、合并在同一趟里走完的 [C104][C105]；第二段是这一版自己的 [C106]。
- 04 号那一条的字面是“一次” [C67]，现在是两段，所以要您认 [N02]。
- 登记页那一条要的是造数走到三颗合并完成 [C66]，由第二段满足 [N02]。
- 免标签那一遍不过，程序在开标签之前自己拒绝 [C21]。
**（3）正控。** 建议写：**“MTR WOMD 的正控在它自己的真账本上做：用本件钉的程序，配一份植入了决策时可认信号的造数真值、一份不植入的造数真值，各走一颗。植入的认得出、不植入的认不出，才起 06；结果报我。”** [N02]
- 判断：候选稿写的是引用 12 月 16 日的本机人工正控、并把话写窄 [C69]。那是退让的写法，我撤回 [N02]。真账本配造数真值的全程已经走通 [C104]；再配一份植入信号的造数真值，就是 MTR 自己的正控，不读标签，不改程序 [N02]。
- 要保持的性质：植入了哪一项，那一项的带就在零以上；不植入时带含零 [N02]。两份造数真值怎么造由执行方定，连同造法一起报 [N02]。
- 同一趟里看 `F_gain`、`F_pick` 写成没有，见第 4 条 [N02]。
- 12 月 16 日那一份照旧可以引用，作为共用估计程序的对照 [C69][C70]。
**（4）父进程与 accept。** 建议写：**“放行件条件 1、2 里的‘父进程’，指这一颗自己的进程；我用 accept 放行的缺项，算已经处理，可以交接。”** [N02]

- 判断：同意 [C74]。条件的文字由程序逐字核对，改草稿会被拒 [C75]，所以用批示里的一句话说明，不为此再改程序 [N02]。
- `accept` 由您本人回 [C76]，这句话不放宽任何人的权限 [N02]。

### 3　三样读完就拿不到，请各确认一句

**（1）minFDE@6：确认“不印”。** 判断：同意 [C77]。哪份登记都没有要；我们的 J 是 3 秒 Top-1 ADE；要印就得改 `endpoint40.py`，而登记页绑着它的摘要 [C16][C78]。单给一个模型留这一栏，进不了五个模型的表 [N02]。NDPNet 首读留的也是那五个终点汇总，是我 24 日读它的清单看到的；另外三个模型我没有逐个核 [N02]。

**（2）“进出六个”：确认“只要个数”。** 判断：同意执行方的理解，我已照此回了 MTR 会话 [N02]。登记页写的是个数 [C79][C80]。按进出分组的 L 分不开对论文有用的解释，要它还得改登记页绑定的 `projection39.py` [C15][C81]。代价：读完以后这组 L 拿不到 [C35]。

**（3）C 一侧靠标注的 38 行描述：确认“证书账本一侧不算”。** 判断：同意 [C82]。F 一侧照常算、照常报。论文写“未在证书账本上计算”。登记页清单的遗漏由本件第四节第 10 条更正 [C46]。
### 4　另外四句
**（1）旁支与补充表。** 建议写：**“投影、12b、终点误差里有一项算不成：这一颗先停着，执行会话回 finish 重算，两次仍不成报我。合并时补充表算不出：主表有效，补充表事后从三颗封存的记录补算，不读标签。”** [N02]
- 判断：先补，补不成再由您定，不预先认缺 [N02]。重算的路程序和看守说明里本来就有 [C110]；合并只读三颗封存的记录，不碰标签 [C85]。
**（2）两份补充记录。** 建议写：**“起 06 之前，本件钉的程序先在真账本配造的真值上把 F_gain、F_pick 写成一颗并通过它自己的核对。正式读取时写不成，各试两次后记缺、不停。”** [N02]
- 判断：照现在的程序，不改 [N02]。这两份记录是 MTR 上算同起点上界的依据，不能靠运气 [N02]。真正的风险不是盘偶尔出错，而是新加的这段程序还没有在真账本上走过（执行方所述）[N07]；先走一颗就把这条风险去掉了，与上面第 2 句第（3）点的正控是同一趟 [N02]。
**（3）06 单独起。** 建议写：**“06 单独起，不用 all。06 的可用性检查和验收都过了再起 07、08；有一样没过，或靠 accept 才交接的，先报我。”** [N02]
- 判断：这是您 12 月 23 日定的规矩 [C24]；写进批示，是因为程序自己不拦：用 `all` 起，06 一交接就接着开 07 [C85]。
**（4）三十帧。** 建议写：**“照现在的程序读：有一窗未来三十帧不满，这一颗停在主结果以前，照第 1 句办。”** [N02]
- 判断：不为它改程序 [N02]。Wayformer 对同一批窗有同样的要求并已读完，是统筹所述 [C84]。

## 八　已经定了、本件只作记录的

- 负责人 12 月 24 日晚：MTR WOMD 首读存 S_donor 那一列 [C02][C03]。
- 负责人 12 月 25 日下午：合并那一处改，每颗那一段不改；同一次换版里多留两样 [C86][C87]。
- 统筹已批的工程三样：两样只读查看；全规模造数走查在新程序上跑；24 日的干跑以补跑通过为准 [N05]。

## 九　签字前还差什么

1. 执行方把本件的摘要填进候选，出新候选 [C84]。
2. 您对第三节那一句、第七节各句的决定；首读批示里写明新候选的文件名或摘要、放行期起止 [C84][N02]。
3. 起 06 之前的一趟：本件钉的程序在真账本上配植入与不植入的造数真值各走一颗，报正控结果和两份补充记录写成没有（第七节第 2 句第（3）点、第 4 句第（2）点）[N02]。它可以和签字、免标签那一遍并行 [N02]。
4. 跨家族复核：我的判断是本件不另做 [N02]。理由：摘要由脚本和门检逐个比对，执行方收到后还要再核一遍；程序两次改动都有“有它没它其余记录逐字节相同”的测试 [C106]；第七节各句由您本人逐句看 [N02]。您若要做，做法是请 GPT 一侧窄范围看两件：本件有没有与已签两页和程序相抵的话；`F_gain` 是不是同起点上界要的那个量。多用约一小时 [N02]。

## 十　我没有核的

- 停止清单附表的 94 行，我没有逐行对代码 [N02]。
- 新版的 `check_records42.py`、`SHAPES42.txt`、`store41.py` 和看守说明新一版，我没有逐行读；`staged_r11.py`、`seed41.py`、`joint41.py` 我看的是新旧差异，`kept43.py` 读了全文 [N02]。
- 转换程序，和 241 上的任何东西；我没有连过服务器 [N02]。
- 资格回执里的三个数是执行方所记。剔掉的那几窗的理由，出处还没有找到，论文要用，另找 [C83]。
- Wayformer 三颗读完没有停，是统筹的话，我没有它的落盘文件 [N05]。
- Wayformer、DenseTNT、AutoBot 的首读有没有留 minFDE@6 [N02]。

## 十一　记下的我的错

- 第三节第 1 至 9 条是我 24 日写原件和那两份时出的。原因三条：没有把登记页 C3 要的量逐个对到存盘的栏目；读了种子程序开头却没有读出“程序自己会拦 07、08”和“开标签前自己跑一遍”；把预跑当成一次性的代价写进了原件 [N02]。
- 12 月 24 日原件里我把这些写成了核过的话。更正都在签字之前、标签打开之前 [N02]。
- 候选稿把 `seed41.py` 列在“不变件”里；这一版它改了，改在主结果封存以后 [C90][N06]。
- 我给执行方的说明里“与终点误差那一件同样处置”一句有两种读法，执行方选了不停的那一种并写明了 [C84]。
- 定稿第一版里我把正控写成“引用旧的、把话写窄”，把两份补充记录写成“写不成就认缺”，还在两句话里加了“照此披露”。这三处是退让，已在发出前原处改掉 [N02]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | d690689051cd5f1139a916c408bc0589c7d7685bfc4a4ef6b829d333edefe19b
C02 | sha | T5\cl1344_mtr_womd_s_donor_20261224\OWNER_S_DONOR_STORE_20261224.txt | 6209148d402753af093037bd4db743f203b7b2e489165bda78ed0c6571ac90eb
C03 | line | T5\cl1344_mtr_womd_s_donor_20261224\OWNER_S_DONOR_STORE_20261224.txt | 3 | contains "存"
C04 | sha | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | cc4bfe90daa3f26d1d4c3de72cfb3f1a9ef857b61fbb12710b215a8c89bfc3c9
C05 | line | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | 83 | contains "要改，另出更正件再签"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 70 | contains "24 日的真账本预跑和容差用的是上一版程序"
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json | 6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | cc565c1d65795e313efe926a16b14adbcffbb9172596e04df4f0a099497de91a
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | c652e29d1f930978fa3707bd6bc223b9c3be71cf438b1e2d37ae28866623b208
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md | 64a58789ad535e5573aa91eb15a6c00dd688739442e7c8fea6df9a33d99a3f94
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
C60 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | 79 | contains "谁都不回 `end`，进程留着"
C61 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WALK_MTR_WOMD_FIRST_READ_20261224.md | 147 | contains "真预测只配过方向固定的替身真值"
C62 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 230 | contains "the frame of the forecasts is the ego at frame 20, looking along x"
C63 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 231 | contains "'label_frame'"
C64 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 66 | contains "Each site's release record confirms this"
C65 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md | 102 | contains "放行件没有这一格"
C66 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 62 | contains "run through the formal entry on synthetic data"
C67 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 553 | contains "用替身真值把读取真值的那个入口从头到尾干跑一次"
C69 | line | T5\cl_mainline_mtr_correction_20261225\LEDGER_SNAPSHOT_MTR_CORRECTION_20261225.txt | 2 | contains "批准本机人工正控，按稿执行一次"
C70 | line | T5\cl1314_keyan10\SUMMARY_CL1314.md | 11 | contains "空白与打乱的 W4、W2 均为零"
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
N04 | nocode | 这两个数取自原件所引的预跑记录，本件没有重新读那份记录
N05 | nocode | 统筹的话，由负责人 12 月 25 日转来，本件没有它的落盘文件
C84 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\DELIVERY_JOINT_AND_TWO_RETAINED_MTR_WOMD_20261225.md | 1323d5387058e07b299b503bd25a0b72aecb8cfd7c0c1f1cb0b93cde8da3bdf7
C85 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\DELIVERY_S_DONOR_AND_STOPS_MTR_WOMD_20261225.md | cc32870241fde3fd1d335572523d9714f2f91c73909673330182368425cdad2b
C86 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\RULING_20261225_JOINT_AND_TWO.txt | 2 | contains "合并那一处改，每颗那一段不改。同一次换版里多留两样，我已同意"
C87 | line | T5\cl_mainline_owner_20261225\OWNER_ROUND_APPROVALS_1423_20261225.txt | 11 | contains "同意"
C88 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\PROGRAMS_MTR_WOMD_20261225_r3.json | 43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533
C89 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C90 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76
C91 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C92 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\store41.py | a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669
C93 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C94 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\SHAPES42.txt | 7e212cb3c93681db6d34e1585382e73c54987c6945177c9d7d2710ed7ed6ba45
C95 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | f1ac120dd84a2f44752141db7d7b0a8a3c21d1467cd61e85d30512eccec0668f
C96 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\RELEASE_CANDIDATE_MTR_WOMD_20261225_r3.json | 14d7a8a1205fe107f8030ab36d5098f79d81af36c197a8405bc165cdfc316250
C97 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C98 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\PROGRAMS_OLD_NEW_20261225_r3.txt | 1 | contains "old 80 files, list digest 33a89aafad01e8435ae91177e37cb0511d766ed9995edfe2e9c5d9697ed2f497"
C99 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 198 | contains "Sdonor_choice = index among the replacements of the donor window"
C100 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 535 | contains "a fault of the supplement leaves the main table alone"
C102 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | 66 | contains "parts.append(cl259_core.window_realized("
C103 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 50 | contains "BOTH = ('F_gain', 'F_pick')"
C104 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\z12_2.txt | 70 | contains "JOINT status 0 acceptance 2"
C105 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\z12_2.txt | 71 | contains "exit of the parent 0"
C106 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\final36_tk4\with_without50.txt | 47 | contains "checks=46 failed=0"
C107 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | 124 | contains "谁都不回 `end`"
C108 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | 120 | contains "合起来只能回一次"
C109 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | 98 | contains "另有三份记录不进这四处"
N06 | nocode | 主线总表（二）用脚本比对两份清单与盘上文件、并逐行看过新旧差异得出的结论
N07 | nocode | 执行方在负责人 12 月 25 日晚转来的话里所述，本件没有它的落盘文件
C110 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | 121 | contains "还缺就再回一次"

```
