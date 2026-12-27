# MTR WOMD 首读走查表

Tier 3 - 若有错，首读可能在标签打开之后才失败，花掉的那一颗拿不回来；首读批准之前都能改正 [N01]。
Action: none

MTR WOMD（241），Claude Code。{{NOW}}，台北时间。照统筹 12-24 13:17 的话写 [C01]，格式照 NDPNet 那两份 [C02]。**这份不是放行，首读没有批。** 写它时没有连服务器，没有打开标签和标注，也没有报账本里的任何读数。

走的是放行草稿写的那一套：程序 80 个文件，主机 241，三颗 20261006、20261007、20261008（下面写 06、07、08），每颗 5,858 窗 [C03]。起跑次序照看守说明：`check`、`prelabel`、`20261006`、看四处、`all` [C04]。

**一颗在哪里算花掉，在哪里算保住：**

- `ACCESS_<颗>.jsonl` 写成，这一颗就花掉了，标签从这里开始读（第 22 步）。
- `F_product` 封存，这一颗就保住了：此后进程死掉，也能从盘上收尾，不用再开标签（第 32 步）。
- **两者之间进程死掉，这一颗就没了**，后面两颗也起不来。

**“哪次跑过”一栏用的词**

- **真账本预跑**：12-24 02:23 到 11:39，241，三颗真账本、真输入，正式程序 `prelabel41.py` [C05]。标签源关着，真值是用预测造的替身，毫米容差收紧到十分之一。整段统计都算到底，含第二条独立通道和 C。**但记录不落盘，不验收，不交接，不合并** prelabel41.py:39 [C06]。
- **241 的 60 窗**：12-24，241，造的数，正式入口，定稿程序，31 项都走完 [C07]。其中一套用 60 个造的场景文件和造的标注文件，走的就是正式标签源那个类 [C08]。照看守说明逐条走的那一趟也算在这里 [C09]。
- **只在本机**：本机的 74 个测试，造的数，每套 60 窗以下 [C10]。
- **第一版全规模**：12-23，241，造的数，三颗各 5,858 窗，从免标签那一遍走到合并，记录真的落盘、验收 [C11]。用的是**第一版**程序；定稿没有做过这一趟。
- **没跑过**：上面四种都没有走到。后面的“二-3”指第二节第 3 条。

## 一　走查表

### 甲　标签打开之前：摆放、检查、免标签那一遍

这一段失败，什么也没花掉。放行件的内容要改，就得重签、换运行目录、把免标签那一遍重跑。

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 1 | 会话在 241 上摆好签过的放行件、`signed`、`watch` 两个文件夹和备用目录，权限 0700；放行件 0600 | 签过的五份文件 | 首读目录 | 权限不对，第 4 步拒绝；打开前 | 无 | 241 的 60 窗，目录名不同；真名没跑过 |
| 2 | 会话在共用访问日志写“开始”一行。程序不写这份日志，也不核有没有写 release41.py:269 [C12] | 放行件、程序清单、批示的摘要 | 一行 JSON | 忘了写，没有程序会拦；打开前 | 登记要的开始记录，事后不能如实补 | 没跑过（二-26） |
| 3 | 开 tmux，绑八个核，定义 `P`。子进程的核靠继承，程序自己不绑 parent41.py:56 [C13] | — | 绑好的窗口 | 换了窗口没有重绑，程序照跑，用到别人的核；打开前 | 无 | 241 的 60 窗，读回八个核都对 |
| 4 | `P check`：父进程核放行件 parent41.py:141 [C14]。摘要、字段、主机、用户、解释器版本 release41.py:256 [C15]；文件在不在、程序文件夹不多不少 release41.py:307 [C16]；放行期 release41.py:312 [C17]；程序、解释器、输入清单、账本清单逐份核摘要 release41.py:314 [C18] | 放行件写到的文件，不含账本分片、各窗输入和标签文件 | 只印一行 `accepted` | 任何一项不符；打开前 | 无 | 真账本预跑，除登记页、签字、标签那几栏 |
| 5 | 同上，登记页与签字：登记页里要有两个程序的摘要，签字里要有登记页的摘要 release41.py:323 [C19]；标签那几栏必须是认定的四个位置、三个摘要 release41.py:327 [C20] | 登记页、签字、解锁文件、批示 | — | 填错一处就拒；打开前 | 无 | 241 上按正式放行件核：没跑过。本机用草稿填假值走通，服务器上的 54 份摘要当时没法核 [C21] |
| 6 | `P prelabel`：再核一遍放行件，建运行目录，先用临时名，建全了才改名 parent41.py:44 [C22]；同一放行件只能建一次 parent41.py:36 [C23] | 放行件 | `root` 及 `admin`、`orders`、`joint` | 盘满、目录已在、放行件在两次读取之间变了；打开前 | 无；同一条命令再给 | 真账本预跑，目录名不同 |
| 7 | 只许一个父进程 parent41.py:147 [C24] | `LOCK` | 锁，父进程在就一直占着 | 已有父进程；打开前后都可能 | 无 | 只在本机 [C25] |
| 8 | 免标签那一遍，三颗一起起：空着的内存不到 22 GB 不起 parent41.py:125 [C26]；三个子进程 parent41.py:126 [C27] | 可用内存 | `START_`、`.out`、`.err` | 内存不够；打开前 | 无 | 真账本预跑 |
| 9 | 子进程先核放行件，再载入正式读取要用的程序 prelabel41.py:63 [C28]；名册必须是 5,858 窗、5,867 个场景 prelabel41.py:69 [C29]；改正表、抽签；各窗历史逐份核摘要 prelabel41.py:74 [C30] | 名册、改正表、5,858 份输入 | 都在内存 | 任一不符、读盘错；打开前 | 这一颗的那一遍 | 真账本预跑 |
| 10 | **第一次问标签源，只看不开** prelabel41.py:76 [C31]：核绑定文件；5,858 个场景文件和标注文件在不在、能不能读 labels41.py:238 [C32]；载入标注的解码程序 labels41.py:239 [C33] | 绑定文件、解码程序；标签文件只看状态 | — | 缺文件、是链接、没有读权限、解码程序载入不了；打开前 | 无 | 绑定文件那一半在 241 上对真文件走过，5,858 窗都过 [C34]。真位置上“在不在”和真解码程序那一半：没跑过，要到这里才第一次问 |
| 11 | 四本账本的清单；四本账本从头到尾读一遍；两份特征相差不超过容差 prelabel41.py:101 [C35]；N4 的定义 prelabel41.py:102 [C36]；窗数、动作数、次序行数 prelabel41.py:104 [C37] | 四本账本 | 每窗一份替身真值 | 账本有一个字节不对、容差签得太紧；打开前 | 这一颗的那一遍；容差要改就得重签 | 真账本预跑 |
| 12 | 用替身真值把整段统计算到底，毫米容差收紧到十分之一 prelabel41.py:109 [C38]；C 必须走到，不许剩一份没写成 prelabel41.py:113 [C39] | F 再读两遍，C、O、O_CERT 再读一遍 | 两条通道的差 | 两条通道对不上；打开前 | 同上 | 真账本预跑 |
| 13 | 写 `PRELABEL_<颗>.json` prelabel41.py:120 [C40]；父进程写 `EXIT_` parent41.py:106 [C41]，三份都在才算这一步完成 parent41.py:155 [C42] | — | 三份回执，正式读取要核 | 盘满；打开前 | 这一颗的那一遍 | 真账本预跑 |

### 乙　06 起跑，到花掉那一刻

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 14 | 会话先看六件事：放行期、别人的读盘、空间、内存、处理器、没有刹车；`P 20261006`，放行件整套再核一遍 | 同第 4、5 步 | `START_20261006_01.json` | 同第 4、5 步，外加放行期已过 parent41.py:141 [C14]；打开前 | 无；过期要重签、换目录、重跑免标签那一遍 | 241 的 60 窗 |
| 15 | 起这一颗的进程。父进程没了，它自己接着跑 parent41.py:77 [C43] | — | 独立的进程 | 起不来；打开前 | 无 | 241 的 60 窗；父进程死掉只在本机 |
| 16 | 这一颗再核放行件，占住自己的锁 seed41.py:559 [C44]；`ACCESS` 必须还没有 seed41.py:140 [C45]；三份免标签回执必须是这份放行件的 seed41.py:143 [C46] | 回执 | 锁 | 任一不符；打开前 | 无 | 241 的 60 窗 |
| 17 | 剩余空间至少 5 GB seed41.py:146 [C47]，空着的内存至少 16 GB seed41.py:147 [C48] | — | — | 不够；打开前 | 无 | 空间：241 的 60 窗。**内存那一条在造数模式里跳过，没有一次真的由它决定过**（二-19） |
| 18 | 名册、历史、账本清单、改正表、抽签，名册要和回执里的一样 seed41.py:150 [C49]；建这一颗的记录目录，备用盘上也建 seed41.py:159 [C50] | 同第 9、11 步 | 都在内存 | 同第 9、11 步；打开前 | 无 | 前半真账本预跑（同样的函数）；整步 241 的 60 窗 |
| 19 | 整段统计开头的检查，建 F 日志并写第一行 staged_r11.py:407 [C51]。**这时还没有问标签源** | 放行件里的摘要 | `stage_01/F.unsealed`，只有一行 | 形状不符、盘写不进；打开前 | 无 | 241 的 60 窗；检查那一半真账本预跑 |
| 20 | F 的第一窗来要真值，才去问标签源 common41.py:181 [C52]：绑定、文件在不在、解码程序，整套再问一遍 seed41.py:62 [C53] | 同第 10 步 | 解码程序在内存 | 同第 10 步；打开前 | 无 | 241 的 60 窗，造的文件 |
| 21 | 最后一次看放行期，只对 06 seed41.py:63 [C54]；从这里起不理会挂断、中断、终止三种信号 seed41.py:66 [C55] | 时钟 | — | 过期；打开前 | 无，后果同第 14 步 | 241 的 60 窗；过期那一支只在本机；信号没有测试（二-13） |
| 22 | **写 `ACCESS_20261006.jsonl`，06 从这里起算花掉** seed41.py:68 [C56] | — | `ACCESS` | 写不成，程序把半份改名放到一边 store41.py:125 [C57]，标签没开，不算花掉；若连改名也失败，文件留着，下次起跑会当成花掉了 | 正常：从这里到第 32 步，进程死掉就丢 06 | 241 的 60 窗；写不成那一支没跑过（二-25） |

### 丙　标签打开以后，到这一颗保住

这一段最要紧。“要人”指程序停住写 `HOLD`，进程活着，标签还在内存里。

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 23 | 逐个读 5,858 个场景文件，核摘要，按名册次序 labels41.py:255 [C58]。偶然读不出，每窗最多读 10 次，每颗最多重试 60 次 labels41.py:206 [C59] | 5,858 个场景文件 | 真值只在内存 | 一个文件的字节不对，那一窗不再试，但程序会把其余各窗看完才整个拒绝，`HOLD` 的 `windows` 写明几窗、哪个词、哪一行（第 24 到 27 步同样）；同一个文件约半分钟都读不出；**打开后** | **06 没了**。标签没有读全，只给 `end` seed41.py:266 [C60] | 241 的 60 窗，造的文件。真文件：没跑过（二-1、二-6、二-7） |
| 24 | 解包一个场景，核它是不是这一窗 labels41.py:269 [C61] | 场景 | — | 解不开、编号不符；**打开后** | **06 没了** | 同上（二-2） |
| 25 | 每个物体的七栏状态，每个至少 81 步 labels41.py:145 [C62] | 场景里全部物体 | — | 有一个物体短于 81 步，哪怕不是名册里的；**打开后** | **06 没了** | 同上（二-3） |
| 26 | 和模型吃进去的历史逐项比：本车第 20 帧的状态逐位相同 labels41.py:274 [C63]，前 21 帧的时间逐位相同 labels41.py:275 [C64]，有效位相同，过去的坐标相差不超过 0.0001 labels41.py:284 [C65] | 场景、历史 | 坐标系核过 | 有一窗不符；**打开后** | **06 没了** | 同上（二-4） |
| 27 | 本车以后三十帧都有效、都是有限数 labels41.py:286 [C66]；时间不在 0.1 秒格子上的只计数 labels41.py:283 [C67] | 同上 | 每窗 30 个点 | 有一窗有一帧无效；**打开后** | **06 没了** | 同上（二-5） |
| 28 | 全部读完，窗数对，记下“标签读全了” seed41.py:82 [C68]。**从这里起，停住时才给 `stage`** | — | 真值在内存 | —；打开后 | 进程死掉仍丢 06 | 241 的 60 窗 |
| 29 | 标注文件：核摘要，拆记录，逐条解码 labels41.py:296 [C69]；编号对不上物体的只计数 labels41.py:307 [C70]；读完在 `ACCESS` 补一行又要过几次 seed41.py:117 [C71] | 标注文件 | 每窗选中的编号 | 摘要不对、读不出、内存不够、格式不对；**打开后** | 要人。5,858 窗的真值还在内存里，**不要回 `end`**。前三种能救：先把登记时的那个文件放回、摘要对上，或等盘和内存好了，再由负责人回 `stage`，程序会从盘上重读标注文件 [C72]。只有摘要对而格式读不通，才等于丢 06 | 241 的 60 窗，造的标注，真的解码程序。真标注：没跑过（二-8） |
| 30 | F 和 O 逐窗读，解码，对真值算误差，写进 F 日志 staged_r11.py:417 [C73]；读完核窗数、动作数，封存 F staged_r11.py:424 [C74] | F、O 两本账本 | `F` 封存；真值在内存 | 账本偶然读不出（这里不自动重试）、盘满；**打开后** | 要人，`stage` 从内存里的标签重来；进程死掉丢 06 | 真账本预跑，但不落盘；落盘：241 的 60 窗，第一版全规模（二-14） |
| 31 | 可用性检查 native.py:132 [C75]。过了：N6、S 和各臂的拟合；F 再读一遍，由另写的一套重算，**离散的选择必须完全相同，数值在容差以内** independent.py:203 [C76]independent.py:216 [C77]；S0 误差的两份算法逐位相同 staged_r11.py:433 [C78] | F 账本再读一遍 | 拟合结果 | 两套对不上；拟合时进程内存超过 12 GB 会自己停 cl298_core.py:64 [C79]（实测最多 5.8 GB）；F 第二遍读不出（不自动重试）；内存不够；**打开后** | 停下都写 `stage_failed`，看 `fault` 分两种。**两套对不上**（位置在 `independent.py`、`main.py`、`dual.py`，或 `staged_r11.py` 比 S0 的那一行）：等于丢 06，回 `stage` 同样的数再算还是同样的结果，F 已封存也没有程序能从它接着算。**读不出、内存不够**（`file_unreadable`、`OSError`、`MemoryError`）：回 `stage` 从内存里的标签整段重来，能救 | 真账本预跑，替身真值；真值：没跑过（二-9、二-10）。没过那一支：241 的 60 窗里 08 就是没过的那颗（二-12） |
| 32 | **写 `F_product` 并封存，06 从这里起算保住** staged_r11.py:441 [C80] | — | 主结果 | 盘写不进：原处试两次；同一块盘换个目录补一轮；再到备用盘补一轮 seed41.py:287 [C81]；还不成写 `HOLD records_open`；**打开后** | 这时只能回 `finish` 或 `end`，**回 `finish`**。封存之前进程死掉或回 `end`，都丢 06 | 241 的 60 窗，含写失败；全规模：第一版（二-14） |

### 丁　保住以后，到这一颗交接

从这里起，失败不再丢掉这一颗的主结果。标签还在进程的内存里，进程要一直活到交接。

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 33 | 写 `F_statistics`、`F_acted`、`F_decision` staged_r11.py:444 [C82]；算并写投影、偏差、终点误差三份 staged_r11.py:445 [C83] | 内存 | 六份记录 | 写不进：每份试两次；某一份算不出：记“失败”，别的照走；**打开后** | 先补（第 37 步），补不成要人；进程死掉丢没写成的那几份 | 真账本预跑，不落盘；落盘：241 的 60 窗。真误差下投影那三条不等式：没跑过（二-11） |
| 34 | 可用性检查没过，到这里就回来，不跑 C，没有策略那几样 staged_r11.py:449 [C84]。这是正常的一支 | — | F 的存档 | —；打开后 | 无；但这一颗的策略各臂、C 以后都补不出 | 只在本机，全链；241 上只有两个小片段（二-12） |
| 35 | C 逐窗读，和 F 的菜单、次序逐项核，用 F 已定的选择重算，封存 staged_r11.py:477 [C85] | C、O_CERT 两本账本 | `C` | 账本读不出、摘要不对、盘满；**打开后** | 只丢 C，要人 | 真账本预跑，不落盘；落盘同第 30 步 |
| 36 | 写 `C_product`、`C_profile` staged_r11.py:489 [C86] | 内存 | 两份记录 | 写不进；**打开后** | 先补，补不成要人 | 同上 |
| 37 | 写 `STATE_` seed41.py:188 [C87]；还有没写成的，自己补两次，第二次写到备用盘；补不成就停在 `records_open` seed41.py:293 [C88] | 要重算的那一份，把 F、C 再读一遍，约 170 GB | 补上的记录 | 第二遍读到的和第一遍不同就拒绝；盘；**打开后** | 要人；负责人放行后，合并的验收从此是 1 | 241 的 60 窗；全规模没跑过（二-16） |
| 38 | 只在前面整段重来过时：和断掉那次封存的 F 逐份比 seed41.py:273 [C89]，不同就停在 `F_differs` seed41.py:299 [C90] | 封存的记录 | — | 不同；**打开后** | 要负责人回话 | 241 的 60 窗；全规模没跑过（二-15） |
| 39 | C 断过：停在 `C_failed`，回 `stage` 就把整段重算一遍，F 必须和先前一样才换过去 seed41.py:247 [C91]；回 `accept` 就不带 C | F、C 再读一遍 | 新的一套，或者不带 C | 重算又断、F 不同；**打开后** | 只丢 C | 241 的 60 窗；全规模没跑过（二-15） |
| 40 | 另起一个进程验收 seed41.py:126 [C92]，写 `CHECK_`；不过就停在 `acceptance_refused` seed41.py:321 [C93] | 封存的全部记录 | `CHECK_` | 真有不符；或者验收程序认错；**打开后** | 要人；放行只能由负责人 | 241 的 60 窗；全规模只有第一版；**真记录：没跑过**（二-18） |
| 41 | 写 `HANDED_`，写不成就停在 `receipt_not_written` 一直等 seed41.py:336 [C94]；进程结束，标签随它消失 | — | 交接 | 盘满；**打开后** | 无；进程死掉照第 53 步收尾 | 241 的 60 窗，含造的写失败；真的盘满只在本机 |
| 42 | 父进程写 `EXIT_`，核交接在不在，说 `complete`；只给一颗时到此为止 parent41.py:156 [C95] | `HANDED_` | `EXIT_` | 父进程没了就没有 `EXIT_`；打开后 | 无，四处里少一处，要负责人说一句 | 241 的 60 窗 |
| 43 | 会话看四处，写这一颗的访问日志。程序不管这一步：直接给 `P all` 也会照跑 parent41.py:148 [C96] | `admin` 里的回执 | 往下走，或报停 | 四处有一处不是；打开后 | 07、08 等负责人 | 脚本：241 的 60 窗；真的回执和日志：没跑过（二-26） |

### 戊　07、08

`P all` 先跳过做过的，再起 07，07 退出码是 0 就接着起 08 parent41.py:148 [C96]。每颗照第 16 到 42 步走，不同的只有下面几处：

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 44 | 起跑时放行件整套再核，**这时 06 已经花掉** parent41.py:141 [C14]；放行期不再看 release41.py:312 [C97] | 同第 4、5 步 | — | 放行件写到的任一文件变了、没了，程序文件夹多了一个文件；**这一颗打开前，06 打开后** | 这一颗不丢；放回原样，同一条命令再给。放不回来，07、08 和合并都走不下去（二-20） | 不变时：241 的 60 窗；变了再放回：没跑过 |
| 45 | 前面几颗必须已经交接 seed41.py:145 [C98]；空间、内存重新问 | 交接 | — | 前一颗没有交接：**06 没了，07、08 就起不来**；打开前 | 后面的两颗要另行裁定 | 241 的 60 窗；内存那一条没跑过（二-19） |
| 46 | 标签文件整个再读一遍 | 同第 23 到 29 步 | — | 同第 23 到 29 步。**比的是同一批标签文件和同一份模型输入，06 都收了，07、08 就不会再因为内容被拒**，除非文件变了或盘坏了 | 同第 23 到 29 步 | 三颗用同一份输入：真账本预跑 |

### 己　合并，到最后一次写盘

不读标签，不花任何一次访问。

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 47 | 打开三份交接和封存的 `F_product`、`C_product` joint41.py:34 [C99] | 封存的记录 | 内存 | 有一份打不开：退出 10，没有表；**三颗都花掉之后** | 不丢记录；同样的数再给还是一样，要另行裁定 | 241 的 60 窗；全规模只有第一版；真记录：没跑过（二-21） |
| 48 | 定 Delta，合并，两套分位数互核 joint41.py:35 [C100] | 内存、抽签 | 合并结果 | 两套差过容差：退出 10；打开后 | 同上，**没有哪一句回话能放行** | 同上（二-22） |
| 49 | 三样附加的合并、C 对 F joint41.py:36 [C101] | 内存 | 四份文档 | 哪一份坏了只记“失败”；打开后 | 主表不受影响，验收是 1 | 同上 |
| 50 | 写主表、补充表、C 状态、统计、投影、偏差、终点误差，最后是退出记录 joint41.py:41 [C102] | — | `joint/a01` 下最多 8 份 | 盘；打开后 | 不丢；同一条命令换新文件夹再写 | 同上 |
| 51 | 另起进程把合并从头重做一遍，逐字节比 joint41.py:43 [C103] | `joint/a01`、封存的记录 | 验收结论 | 有一处不同；打开后 | 不丢，表都在；验收是 1 时没有回话能放行，再给一次也一样 | 同上 |
| 52 | 写 `JOINT_step_` joint41.py:45 [C104]，父进程写 `EXIT_joint_01.json`，说 `complete`。**程序的最后一次写盘就是这份 `EXIT`**；再往后，会话写访问日志最后一行 | — | 回执 | 盘；打开后 | 无；`P joint` 再给 | 241 的 60 窗 |

### 庚　进程中途死了

| 步 | 死在哪里 | 盘上有什么 | 怎么办（进程，文件:行） | 丢什么 | 哪次跑过 |
|---|---|---|---|---|---|
| 53a | 第 22 步之前 | 没有 `ACCESS` parent41.py:130 [C105] | 等负责人说，再给同一条命令，从头来 | 无 | 没有专门杀过；起跑被拒以后再给：241 的 60 窗 |
| 53b | 第 22 步以后，第 32 步封存之前 | 有 `ACCESS`，没有 `F_product` | 父进程拒绝再起 parent41.py:134 [C106] | **这一颗**；07、08 也起不来 | 只在本机；第一版在 241 上走过 |
| 53c | 第 32 步以后，第 41 步之前 | 有 `F_product` | 同一条命令只收尾：重核封存的摘要，再验收，写交接，不开标签 seed41.py:527 [C107] | 没写成的那几份；C 没封完就没有 C | 241 的 60 窗；全规模没跑过（二-23） |
| 53d | 合并中途 | 半个 `joint/a01` parent41.py:129 [C108] | `P joint` 再给，写到 `a02` | 无 | 写到 `a02`：241 的 60 窗；半途死掉没有专门试 |

## 二　标签打开之后才执行、又没跑过的步骤

先说清三点。**第一，三颗里 06 最险，但不是走完 06 就没事**：第 1 到第 5 条和第 8 条看的是同一批标签文件，06 走完，07、08 再遇到就不大可能；第 9、11、12 条看的是每一颗自己的账本和拟合，07、08 各自都是第一次；盘和内存的偶然错误（第 6、7、10 条）每颗都可能遇到。**第二，内存不够分两段**：标签读全以前（第 23 到 27 步）和读不出一样自动再试，一直不够就只给 `end`，这一颗没了；读全以后（第 29 到 31 步）停住等人，回 `stage` 能救。被系统直接结束进程，`F_product` 封存以前都丢。**第三，“没跑过”是说没有用这次要用的东西跑过**；多数在造的数上跑过，最后一栏写明还差什么。

轻重分三档：**花掉**，进程没死也救不回这一颗；**要人**，停住等话，数据不丢；**只耽误**。

### 甲　一切正常也会走到的

| 号 | 没跑过的是什么 | 为什么没盖住 | 真出错会怎样 | 不碰标签能不能先查；我的建议 |
|---|---|---|---|---|
| 1 | 这套程序读 5,858 个**真的**场景文件（第 23 步） | 真标签源一直关着；241 上用的是造的 60 个文件 labels41.py:248 [C109] | 花掉 | 只能分项查，见 2 到 6 |
| 2 | **解包真的场景文件。** 程序把场景本身那个类换成自己写的替身 labels41.py:117 [C110]，别的名字照平常载入（numpy 没有问题）。文件里若还有第二个 MetaDrive 的类，而 MetaDrive 又载入不了，就每一窗都拒绝 | 替身那一支在 241 上用造的文件走过一例；整链的 60 个场景是普通字典。以前读过这些文件的程序，路径里都带着 MetaDrive [N02] | **花掉，而且 5,858 窗一起拒** | **能查。** 查法一：看写这些文件的转换程序，能定；它在本机，但在我的阅读范围外，要一句话。查法二：在 241 上照种子进程的样子（`-B -s`，不带 PYTHONPATH）试载入 MetaDrive；载得入就没有这个风险，载不入还不能断定会拒，仍要看转换程序。**建议首读前一定查** |
| 3 | 场景里每个物体都至少有 81 步（第 25 步） | 模型的输入程序会把短的补齐，所以从来没有谁证明过原文件都够长 | 花掉 | 能查：同样看转换程序，它写文件时物体长度是不是统一。同上一条一起 |
| 4 | 真场景和模型输入逐位相同（第 26 步）。坐标允许差 0.0001，但那一支从来没有遇到过不为零的差 | 造的数是先造场景，再用 MTR 原来的程序从场景算出模型输入，同一台机器、同一个环境，前后几分钟，所以差是零。真的输入是早先另外算的 | 花掉 | 能查一部分：历史里最远的点离原点多远，决定了舍入最多差多少；只读模型输入，不碰标签 |
| 5 | 5,858 窗的本车以后三十帧全有效（第 27 步） | 这是标签本身的性质。Wayformer 首读用同一份名单，应该已经核过，但它的回执不在本机 | 花掉 | 能查：看 Wayformer 首读在 241 上留下的退出记录和资格回执里的三个数，不看读数。在我的阅读范围外，要一句话 |
| 6 | 场景文件、标注文件的字节还是当初登记摘要时的那些 | 本任务自己从没核过，起跑前只核在不在。照本机的记录，CL436 正式读取时三颗都逐份核过，Wayformer 首读也照同样的摘要读；那以后没有人再核 [N03] | 花掉（场景）；要人，放回原文件再回 `stage` 可以救（标注） | 能查：只比大小和修改时间，不打开内容。那个文件夹在禁止之列，要一句话 |
| 7 | 整段读标签时的真实快慢和盘的偶然错误。`ACCESS` 写成到“标签读全了”之间，程序不印进度 seed41.py:84 [C111] | 造的文件小，盘没有出过错 | 标签开着的时间长；同一个文件约半分钟读不出就花掉 | 不能。起跑前看盘闲不闲（看守说明已有） |
| 8 | 真的标注文件：一窗几条记录、编号对不上物体的有多少 | 造的标注每窗一条 | 个数只计数，不会拒；格式不同则要人而无解 | 格式：CL436 正式读取用同样的规则读通过同一个文件。对不上的个数只有读完才知道，照登记披露 |
| 9 | **另写的那一套重算，对着真值（第 31 步）。** F 已经封存，`F_product` 还没有。两套若对不上，回 `stage` 只会得到同样的结果 | 真账本预跑里走通过，但真值是造的。那次数值上最大的差是 1.5e-11 毫米（06，S 的阈值） [C112]，比派发的 1e-7 小约六千倍；N6 的阈值差 7.3e-12，单位是米，程序按裸数比 [C113]；第一版的长尾造数里到过 4.6e-11。**离散的选择没有容差**，这个余量管不到它们 | **等于花掉**：F 日志还在，但没有程序能从它接着算 | 能再压低：不碰标签，换几份不同的替身真值各跑一次整段。**另外请负责人先定一句**：真遇到时，封存的 F 日志能不能用改正后的程序重算。两点先知道：F 日志里没有标注编号，只靠它补不出按标注算的那几行，那几行要再开一次标注文件；停在 `HOLD` 时标签还在进程内存里，**定下来以前不要回 `end`，也不要结束进程** |
| 10 | F 封存到 `F_product` 封存之间有多长 | 预跑带着刹车，没有单独量 | 这一段进程死掉就花掉 | F 第二遍约 55 GB，盘闲时光读约 10 分钟 [C114]，另加全部拟合、重抽和另写的那一套，所以不止 10 分钟；第一版全规模整颗 1,550 秒，可当上限看 |
| 11 | 投影那一份里的三条不等式，对着真误差（第 33 步）projection39.py:147 [C115] | 替身真值的误差方向是固定的 | 主表不受影响，但这一颗会停住等人：自动再试两次（每次重读 F），写 `HOLD records_open`，要负责人回 `accept`；验收再拒一次，再回一次 `accept`；合并的验收是 1，不是 0 [C116] | 能：多换几份替身真值 |
| 12 | 可用性检查没过的那一支（第 31、34 步），**在全规模的真账本上**；三颗都没过 | 241 的 60 窗整链里 08 故意没过，0 退出、不带 C，合并也收了（两颗过、一颗没过） [C117]。真账本预跑里三颗全过；三颗都没过只在本机 | 正常应当 0 退出、不带 C；要是程序在这里出错，F 已封存、主结果还没有 | **不必另跑** |
| 13 | 标签打开以后不理会挂断、中断、终止 | 没有测试去发信号 | 若没有生效，只有直接向这个进程发信号才会带走它；窗口断开碰不到它，它另起会话、不挂终端 parent41.py:77 [C118] | 能：造的数上发一次信号给自己的进程。最不急的一条 |
| 14 | 定稿程序在全规模下落盘、读回、封存（第 30 到 36 步）。 | 预跑不落盘；全规模落盘的是第一版；定稿只有 60 窗 | 封存 F 时坏了：要人，可重来；其余：先补 | 能：造的数，全规模，定稿跑一颗。读一颗约 26 分钟 [C119]，但起跑要三颗的免标签回执都在，那一遍三颗并排约 41 分钟；合起来约 1 小时 7 分，盘闲时 |
| 18 | **验收程序对着真记录**（第 40 步）。它有一张“允许出现的位置”清单，是从造的种子收来的；`F_decision` 那几项核对从没在全规模做过 | 预跑不验收 | 误拒：要人，负责人看过 `CHECK` 可放行；数据不丢 | 能：让预跑把记录交给验收程序。现在的程序有意不留替身真值的记录，要改一处、另跑一遍 |
| 21 | 交接打不打得开，正常情况下要到合并才第一次试（第 47 步） | 只有收尾那条路先试 seed41.py:508 [C120] | 三颗都读完才发现；记录不丢，合并要另行裁定 | 同一个函数在造的数上试过多次；06 交接以后可以用只读脚本先试一次，不印读数 |
| 22 | 合并对着真记录：两套分位数的差不超过容差（第 48 步）；恰好一颗通过；三颗都干净却验收为 1 | 预跑不合并；造的只有三颗、两颗、零颗通过 | 没有表，或验收 1，都没有回话能放行；记录不丢 | 能：造的数补一例“一颗通过”；两套分位数的差约 1e-12，容差签 1e-7 不会碰到。看守说明第三节说 1“不是新故障”，只在负责人放行过缺项时成立；**三颗都没放行过却得 1，要当新事报** joint41.py:43 [C121] |
| 26 | 共用访问日志的几行、四处、负责人原话，都由人写 | 没有真的回执 | 只耽误 | 开始那一行可以先拟好 |

### 乙　出了别的错才会走到的

| 号 | 没跑过的是什么 | 为什么没盖住 | 真出错会怎样 | 不碰标签能不能先查；我的建议 |
|---|---|---|---|---|
| 15 | 整段重来（回 `stage`）在全规模下：两套并在一个进程里要多少内存；第二遍的 F 是不是逐字节相同 | 只在 60 窗以下走过；一套实测 5.3 到 5.8 GB，两套没有量过，而拟合自己有 12 GB 的上限 cl298_core.py:36 [C122] | 超过上限：再停一次；`F_product` 已经封存的，还可以不带 C 放行，没有封存的就再没有能往下走的话；被系统结束而 `F_product` 没封：花掉 | 能：造的数，全规模，在 C 里放一个错。或者靠看守说明的 24 GB 余量 |
| 16 | 补写时把 F、C 再读一遍（第 37 步）在全规模下 | 预跑没有一份要补 | 补不成要人；放行后合并验收是 1 | 能，造的数放一个错 |
| 17 | 真标签源在这一颗的进程里被拒时，`HOLD` 写的那一栏；标注出错那一支 | 241 上走的是造的来源的另一种写法 | 只影响看得清不清楚 | 能，造的场景文件里放一个坏的 |
| 19 | 空着的内存不到 16 GB 就不起（第 17、45 步） | 造数模式里跳过；免标签那一遍问的是另一处 | 这一颗打开前拒绝，不花；**06 花掉以后，07 第一次由它决定** | 起 07 前看一眼 |
| 20 | 06 花掉以后，放行件写到的文件变了 | 只试过备用目录不在 | 07、08、合并都拒，放回原样才行。这些文件散在四个别的目录里 | 不必测；靠“都不能挪、不能清”那一条，并留一份摘要清单 |
| 23 | 死后收尾在全规模下；备用盘真的掉了；`unexpected` 停法 seed41.py:567 [C123] | 只在 60 窗以下，或只在本机 | 收尾被拒：等人；备用盘不在：等它回来 | 能，造的数 |
| 24 | 标签打开以后盘真的坏：F、O、C 账本读不出不自动重试 | 没法真造一块坏盘 | 要人，回 `stage` 整段重来，标签还在内存 | 不能 |
| 25 | 写 `ACCESS` 时盘坏，改名放到一边也失败（第 22 步） store41.py:105 [C124] | 没有把两次失败叠在一起 | 标签没开，却被当成花掉了 | 能，本机；极少见，我不建议为它加东西 |

## 三　06 花掉以后，07、08、合并各自还要再过的检查

|检查|06 之前核过没有|06 以后再不过，会怎样|
|---|---|---|
|放行件整套：字段、文件在不在、权限、程序文件夹、摘要、登记页、签字|每次起跑都核|07、08、合并都不起；不花；放回原样再给|
|放行期|06 开标签之前一直看|不再看 release41.py:311 [C125]|
|三颗各自的账本、改正表、历史|免标签那一遍三颗都从头读过，不是只看清单|账本坏了：打开前核清单，**分片的内容要到标签打开以后读到才知道**，要人|
|标签文件和标注|06 自己读过一遍|同一批文件，再被拒只可能是盘或文件变了|
|空间 5 GB、内存 16 GB|起 06 时问过|不够就不起，不花|
|合并要用的程序和模块|免标签那一遍都载入过一次 prelabel41.py:63 [C28]|不该再有载入失败|

登记里会让整串停下的规矩只有一条：一颗没了，后面的不起，等负责人定。可用性检查没过不停程序，但看守会停下来报。

## 四　每一处等待

|等什么|多久|到时怎样|等的时候花掉没有|
|---|---|---|---|
|父进程等子进程|没有上限，每 5 秒看一次|—|看哪一步|
|免标签那一遍|上次带刹车 9.28 小时；没有刹车、盘闲时，光读盘约 2.6 小时，是推算 [C114]|放行期 72 小时从签字算起，要盖住这一遍和起 06 之前的等待|没有|
|同一个标签文件读不出|隔 3 秒再读，最多 10 次，约 27 秒；整颗最多重试 60 次 labels41.py:183 [C126]|拒绝，**花掉**|**花掉了**|
|`HOLD` 等人|没有上限 seed41.py:218 [C127]|—|**花掉了**，标签在内存；机器不能重启|
|`HOLD` 自己写不出（盘满）|每 60 秒再试一次|—|花掉了；查看脚本用 8 报|
|06 走完到 07 起跑|等会话看四处|—|06 已经花掉，这时没有标签开着|

## 五　和别人共用的东西

|东西|谁也在用|这次会怎样|靠什么挡|
|---|---|---|---|
|241 `/home` 那块盘|S5、NDPNet|读得慢，标签开着的时间变长；别人写满它，记录写不进|起跑前看读盘和空间；备用盘；5 GB 和 1 GB 两条提醒 parent41.py:98 [C128]。空间没有人替我留|
|`/mnt/evo`：解释器、标签文件、备用目录都在上面 [C129]|别的任务|掉了：正在读标签就花掉；读完以后，进程的程序已在内存，验收要起新进程会失败，要人|没有办法挡，看见就报|
|处理器|S5 在 0、1、3；NDPNet 在 8、11、15、16、17、18、21、22|慢|各用各的核；S5 的编译会占满全机，起跑前看|
|内存|同上|不够就不起；开着标签时被系统结束就花掉|24 GB 余量|
|别的目录里的输入：`mtr_womd_label_free_4`、`mtr_womd_first_read_4`、`cl1341_mtr_ledgers_from139_20261223`、06 的两处旧目录 [C130]|没有人在用，但名字像用完了的|被清掉：没起的那几颗和合并都拒|看守说明第七节写了不能清；**别的会话不一定知道，请统筹转一句**|
|共用访问日志|所有会话|只加行，不冲突；程序不读它，别人加行不影响|—|

## 六　造的数和真配置不一样的地方

|真的|造的|后果落在|
|---|---|---|
|场景文件由转换程序写出|造的场景（普通字典），模型输入由它算出|二-2、二-3、二-4|
|标签文件在 `/mnt/evo`，那块盘的快慢没有量过 [C131]|几十个小文件|二-7|
|三颗的可用性检查不知道过不过|241 的 60 窗里 06、07 过，08 没过；真账本预跑里三颗全过|二-12|
|误差有长尾，小格子由标签决定|固定的比例|二-9、二-11、二-18|
|容差两格还没签|预跑用 1e-8 和 1e-10|容差签得比 1e-9 还紧，第 31 步就可能拒|
|登记页、签字、批示是真文件|造的文件，或本机用真登记页加假批示|第 5 步，不花|

## 七　一颗在哪里算用过

|停在哪里|盘上有什么|哪几颗算用过|还能不能再跑|
|---|---|---|---|
|`check`、`prelabel`，或 06 起跑被拒|没有 `ACCESS_20261006` parent41.py:130 [C105]|没有|能；放行件不变就用同一条命令；放行件要改或过了期，就重签、换目录、重跑免标签那一遍|
|写 `ACCESS` 时盘坏|改名成 `.unfinished_1` 的半份 store41.py:110 [C132]，`ACCESS` 不在|没有|能|
|06 标签没读全，回了 `end`，或进程死在 `F_product` 之前|有 `ACCESS`，没有 `F_product` parent41.py:134 [C106]|06|06 不能；07、08 在这份放行件下起不来，要负责人另行裁定|
|06 已封存 `F_product`，还没交接|有 `F_product`|06，主结果在|同一条命令只收尾，不开标签|
|06 交接，07 起跑被拒|没有 `ACCESS_20261007` parent41.py:130 [C105]|06|07、08 能，原因去掉以后同一条命令|
|07 花掉没保住|同 06|06、07|08 起不来；06 的记录在，合并要三份交接，合不成，要另行裁定|
|三颗都交接，合并退出 10 或 1|三份 `HANDED`|三颗|合并能反复给，不碰标签；同样的数会得到同样的结果|

## 八　放行前仍开着的

1. **放行草稿空着八格**：放行期两格、科学锁两格、负责人批示两格、容差两格 [C133]。放行期 72 小时已定 [C134]；容差等主线总表 [C135]。
2. **要一句话我才能查的四件**，都不碰标签内容，都在第二节：转换程序怎么写的场景文件（2、3）；241 上解释器找不找得到 MetaDrive（2）；Wayformer 首读的退出记录和资格回执里的三个数（5）；标签文件的大小和修改时间还是不是当初的（6）。
3. **要负责人先定的一句**：F 已封存而两套统计对不上时怎么办（9）。
4. **可以先补跑的**，都是造的数，都不碰标签：定稿程序全规模落盘、验收一颗（14）；恰好一颗通过的合并（22）。要不要跑，由统筹定 [N04]。
5. 首读没有批。上面没有一条是在催放行。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_1317.txt | 7 | contains "从生产入口到最后一次写盘，每步一行"
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_DRAFT02_20261223.md | 365fbc60c4ad59f18e19328dd8e35dcc4d08a09d5a186a8186aab29d67899280
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | c652e29d1f930978fa3707bd6bc223b9c3be71cf438b1e2d37ae28866623b208
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md | 64a58789ad535e5573aa91eb15a6c00dd688739442e7c8fea6df9a33d99a3f94
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 27 | contains "prelabel rc 0"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 39 | contains "nothing made with the stand-in truth can be mistaken for a reading"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\w19.txt | 18 | contains "60 windows: 31 cases with rc 0, none without"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b07_b08_look1.txt | 38 | contains "same rc 0 \| files=38 failed=0"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b12_watch.txt | 9 | contains "watch rc 0 \| checks=26 failed=0"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\programs.txt | 11 | contains "code/store41.py"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 1 | contains "a03 first step started"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 269 | contains "it lies on the PC; no program opens it"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 56 | contains "def environment():"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 141 | contains "rel = c.release(path, expected)"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 256 | contains "need([d['interpreter'][k] for k in ('path', 'python', 'numpy')]"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 307 | contains "need(tree(base) == set(d['code']), 'code_files')"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 312 | contains "'not_valid_now')"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 314 | contains "need(all(hashed(base / k) == pin for k, pin in d['code'].items()), 'code_digest')"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 323 | contains "'registration_page')"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 327 | contains "ATTACHED[d['labels']['kind']](d['labels'])"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\draft_check42.txt | 5 | contains "filled with dummies -> ACCEPTED mode real free False"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 44 | contains "os.rename(new, r.root)"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 36 | contains "'root_was_made_before')"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 147 | contains "'another_parent_is_running')"
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\run41_gen60_parents.txt | 06fe417ffa801da7d41e51e4de2c7cfb02ccc62432d8816cc3d886fd4eb8050d
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 125 | contains "c.available_gb() >= 6 * len(todo) + 4, 'memory')"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 126 | contains "codes = [finish(r, x) for x in"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 63 | contains "for name in ('seed41', 'joint41', 'check_records42', 'check_extra42'):"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 69 | contains "src.scenes == SCENES), 'roster')"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 74 | contains "src.histories()"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 76 | contains "labels41.attach(rel, src.files, seed, labels41.rows(src)).ready()"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 238 | contains "'label_source_absent')"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 239 | contains "with closed('label_proto'):"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b04.txt | 42 | contains "bindings and past accepted for windows 5858 of 5858"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 101 | contains "need(worst <= tol[1] and unequal == 0, 'second_context')"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 102 | contains "'N4_definition')"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 104 | contains "== doc['counts'][1], 'counts')"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 109 | contains "Nowhere(), (tol[0] / 10, tol[1]))"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 113 | contains "'stage_on_the_stand_in')"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 120 | contains "c.whole(r.path('PRELABEL', seed), wire(out))"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 106 | contains "put(r.admin / ('EXIT_%s.json' % name)"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 155 | contains "'step_left_no_receipt')"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 77 | contains "start_new_session=True"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 559 | contains "alive = c.lock(c.Run(rel).admin / ('ALIVE_%d' % seed), 'seed_is_running')"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 140 | contains "need(not r.path('ACCESS', seed).exists(), 'attempt_consumed')"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 143 | contains "'prelabel_receipt')"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 146 | contains "need(c.free_gb(r.root) >= ROOM_GB, 'room_on_disk')"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 147 | contains "need(c.available_gb() >= MEMORY_GB or rel.mode == 'made-up', 'memory')"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 150 | contains "'roster_changed')"
C50 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 159 | contains "r.records(seed, spare).mkdir(mode=0o700, exist_ok=True)"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 407 | contains "jf=Journal(private,seed,'F',binding.F,binding.O,binding.index)"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\common41.py | 181 | contains "held[:] = truth()"
C53 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 62 | contains "self.source.ready()"
C54 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 63 | contains "need(self.seed != c.SEEDS[0] or time.time_ns() < doc['expires_ns'], 'not_valid_now')"
C55 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 66 | contains "signal.signal(getattr(signal, s), signal.SIG_IGN)"
C56 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 68 | contains "put(r.path('ACCESS', self.seed), wire(dict("
C57 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\store41.py | 125 | contains "aside(p)"
C58 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 255 | contains "valid, y = self.again(self.window, r)"
C59 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 206 | contains "if k == self.TRIES or not self.pauses or isinstance(e, Refused) and str(e) != 'file_unreadable':"
C60 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 266 | contains "('stage', 'end') if self.truth.scanned is not None else ('end',)"
C61 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 269 | contains "need(scene['id'] == meta['scenario_id'] == sid"
C62 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 145 | contains "need(len(a) >= STEPS, 'label_time')"
C63 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 274 | contains "need(np.array_equal(c[0].astype(np.float32), r['center']), 'label_frame')"
C64 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 275 | contains "np.array_equal(ts[:21][seen[0]], h[0, seen[0], 32]), 'label_time')"
C65 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 284 | contains "need(off <= NEAR, 'label_frame')"
C66 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 286 | contains "need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(), 'label_window')"
C67 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 283 | contains "future_off_the_grid=self.fit['future_off_the_grid']"
C68 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 82 | contains "self.scanned = y"
C69 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 296 | contains "for data in framed(self.again(self.files.get, a['path'], a['sha256'])):"
C70 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 307 | contains "unresolved=len(good) - len(chosen) + len(bad))"
C71 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 117 | contains "f.write(b'\n' * torn + wire(dict(at=c.clock(), **n)))"
C72 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\labels_try42.txt | 126 | contains "the annotation file, asked for and noted: another digest once, then ordered again"
C73 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 417 | contains "fbase.append(jf.row(m,a,y,o,v))"
C74 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 424 | contains "receipts['F']=jf.close(binding.counts)"
C75 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\native.py | 132 | contains "gate=lib.items.usability_gate(stats)"
C76 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 203 | contains "check(np.array_equal(observed.acted[key],reference['acted'][arm]))"
C77 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 216 | contains "np.all(np.abs(value-expected)<=eps))"
C78 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 433 | contains "need('F' in receipts and np.array_equal(np.asarray(fbase)[:,0],err))"
C79 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\cl298_core.py | 64 | contains "if g is not None and g > RSS_LIMIT_GB:"
C80 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 441 | contains "keep(out,private,'F_product',lambda:product_record(out,draws))"
C81 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 287 | contains "self.finish(out, spare=bool(self.r.spare) and tries % 2 == 1)"
C82 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 444 | contains "keep(out,private,'F_decision',lambda:decision42.record(out,z,scored))"
C83 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 445 | contains "analyses(out,held,draws,THREE)"
C84 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 449 | contains "if not passed or cert is None:"
C85 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 477 | contains "receipts['C']=jc.close(binding.counts)"
C86 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 489 | contains "keep(out,private,'C_product',lambda:certificate_record(out))"
C87 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 188 | contains "c.whole(self.r.path('STATE', self.seed, self.notes), wire(self.state(out)))"
C88 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 293 | contains "x = self.wait('records_open'"
C89 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 273 | contains "self.told_apart(a for f in broken for a in unlike(sealed([f]), sealed(self.folders)))"
C90 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 299 | contains "x = self.wait('F_differs', ('accept', 'end'), fault=dict(cause, category=apart)"
C91 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 247 | contains "if gives_back(was, now) and not new.failure:"
C92 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 126 | contains "p = subprocess.run([sys.executable, '-B', '-s', str(c.HERE / 'check_records42.py'), *map(str, folders)], capture_output=True)"
C93 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 321 | contains "x = self.wait('acceptance_refused'"
C94 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 336 | contains "self.wait('receipt_not_written', ('finish',), fault=c.fault(e))"
C95 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 156 | contains "c.say(step=what, state='complete')"
C96 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 148 | contains "for name in STEPS if what == 'all' else (what,):"
C97 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 312 | contains "need(begun or type(now_ns) is int and d['valid_from_ns'] <= now_ns < d['expires_ns'], 'not_valid_now')"
C98 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 145 | contains "need(read_json(r.path('HANDED', s))['release'] == rel.sha, 'order_of_seeds')"
C99 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 34 | contains "parts = {s: staged.restore(x['handed']"
C100 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 35 | contains "result = staged.combined(parts, src.ids, draws, src.index)"
C101 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 36 | contains "staged.beside(result, parts, src.ids)"
C102 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 41 | contains "rc, note, pins = sink.finish("
C103 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 43 | contains "p = subprocess.run([sys.executable, '-B', '-s', str(c.HERE / 'check_extra42.py'), str(folder)] + ["
C104 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 45 | contains "c.whole(r.path('JOINT', 'step', k), wire(dict(release=rel.sha"
C105 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 130 | contains "begun = r.path('ACCESS', int(name)).exists()"
C106 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 134 | contains "'spare_disk_absent' if r.spare and not r.records(int(name), True).is_dir() else 'attempt_consumed')"
C107 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 527 | contains "rc, judged = acceptance(r, seed, x['folders']), 'none'"
C108 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 129 | contains "return finish(r, start(r, 'joint', 'joint41.py', *args))"
C109 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 248 | contains "def scan(self"
C110 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 117 | contains "class Scene(pickle.Unpickler):"
C111 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 84 | contains "labels scanned"
C112 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 22 | contains "largest of all three: fits 1.5e-11 mm"
C113 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\unit_numbers.txt | 6 | contains "1e-7 over the largest bare number of the N6 threshold: 13634"
C114 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\time_numbers.txt | 17 | contains "EXTRAPOLATED at 94 MB/s with nobody else on the disk"
C115 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 147 | contains "raise ArithmeticError('remainder bound failure')"
C116 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\run41_lasting.txt | 45 | contains "acceptance of the records"
C117 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\dress42_same.txt | 1 | contains "the same names of records, each seed with these"
C118 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 77 | contains "start_new_session=True, **(dict(preexec_fn=limits) if POSIX else {}))"
C119 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\time_numbers.txt | 13 | contains "a03 20261006_01 seconds 1550 peak_mb 5615"
C120 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 508 | contains """"What the joint step will do with this hand-over, tried before it is final: it opens no journal and no label.""""
C121 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 43 | contains "p = subprocess.run([sys.executable, '-B', '-s', str(c.HERE / 'check_extra42.py'), str(folder)]"
C122 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\cl298_core.py | 36 | contains "RSS_LIMIT_GB = 12.0"
C123 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 567 | contains "s.wait('unexpected', ('end',), fault=c.fault(e))"
C124 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\store41.py | 105 | contains "def aside(p):"
C125 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 311 | contains "begun = os.path.lexists(root / 'admin' / ('ACCESS_%d.jsonl' % SEEDS[0]))"
C126 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 183 | contains "TRIES, PAUSE_S = 10, 3."
C127 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 218 | contains "time.sleep(self.r.doc['poll_seconds'])"
C128 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 98 | contains "if not full and c.free_gb(r.root) < 1:"
C129 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | 1 | contains ""converted_root":"/mnt/evo/thsxw/womd_eval/formal_v1/converted""
C130 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | 1 | contains ""root":"/home/thsxw/cl1284_mtr06_gpu0/formal""
C131 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | 1 | contains ""path":"/mnt/evo/thsxw/womd_probe/raw/causal_labels.tfrecord""
C132 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\store41.py | 110 | contains "os.rename(p, p.with_name('%s.unfinished_%d' % (p.name, k)))"
C133 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_OPEN_FIELDS_20261224.txt | 7 | contains "science/tolerance/0"
C134 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_1317.txt | 4 | contains "放行期 72 小时"
C135 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_1317.txt | 5 | contains "容差两格等主线总表定"
N01 | nocode | 分级与范围说明
N02 | nocode | 三位读者核过的是本机上 MTR 输入构建、CL436 正式读取、Wayformer 首读三处的程序
N03 | nocode | 出自读稿代理对 CL436 与 Wayformer 两份记录的摘录，本人没有另开原件
N04 | nocode | 建议补跑的清单，不是对程序的断言
```
