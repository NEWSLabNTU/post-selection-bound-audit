# MTR WOMD 首读走查表

Tier 3 - 若有错，首读可能在标签打开之后才失败，花掉的那一颗拿不回来；首读批准之前都能改正 [N01]。
Action: none

MTR WOMD（241），Claude Code。2026-12-24 14:53，台北时间。照统筹 12-24 13:17 的话写 [C01]，格式照 NDPNet 那两份 [C02]。**这份不是放行，首读没有批。** 写它时没有连服务器，没有打开标签和标注，也没有报账本里的任何读数。

走的是放行草稿写的那一套：程序 80 个文件，主机 241，三颗 20261006、20261007、20261008（下面写 06、07、08），每颗 5,858 窗 [C03]。起跑次序照看守说明：`check`、`prelabel`、`20261006`、看四处、`all` [C04]。

**一颗在哪里算花掉，在哪里算保住：**

- `ACCESS_<颗>.jsonl` 写成，这一颗就花掉了，标签从这里开始读（第 22 步）。
- `F_product` 封存，这一颗的**主结果**就保住了：此后进程死掉，也能从盘上收尾，不用再开标签（第 32 步） seed41.py:520 [C05]。那时还没封存的几份统计和 C，进程没了就没有了。
- **两者之间这样就没了**：进程死掉；或标签没有读全；或同样的失败重来还是一样。这一颗没了，后面两颗也起不来。

**“哪次跑过”一栏用的词**

- **真账本预跑**：12-24 02:23 到 11:39，241，三颗真账本、真输入，正式程序 `prelabel41.py` [C06]。标签源关着，真值是用预测造的替身，毫米容差收紧到十分之一。整段统计都算到底，含第二条独立通道和 C。**但记录不落盘，不验收，不交接，不合并**，而且有意把恒速预测挪远 100 米，让三颗都过可用性检查 prelabel41.py:106 [C07]。
- **241 的 60 窗**：12-24，241，造的数，定稿程序，31 项都走完 [C08]，其中 24 项经过正式入口，其余是准备、比较和单独调标签源。**账本分片是现造在内存里的，从不在盘上** [C09]。其中一套用 60 个造的场景文件和造的标注文件，走的就是正式标签源那个类 [C10]。照看守说明逐条走的那一趟也算在这里 [C11]。
- **只在本机**：本机的 74 个测试，造的数，每套 60 窗以下 [C12]。
- **第一版全规模**：12-23，241，造的数，三颗各 5,858 窗，从免标签那一遍走到合并，记录真的落盘、验收 [C13]。账本分片同样是现造的。用的是第一版交付前的一稿，和第一版交付的差在进程死后接手那一段；**定稿没有做过这一趟**。
- **没跑过**：上面四种都没有走到。上面四种合起来也有一样没盖住：在 241 上，从盘上读账本的同时把记录写下去；那只在本机 25 窗走过。后面的“二-3”指第二节第 3 条。

## 一　走查表

### 甲　标签打开之前：摆放、检查、免标签那一遍

这一段失败，什么也没花掉。只走过 `check` 的，放行件改了重签就行；`prelabel` 已经建了运行目录的，要重签、换运行目录、把免标签那一遍重跑。

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 1 | 会话在 241 上摆好签过的放行件、`signed`、`watch` 两个文件夹和备用目录，权限 0700；放行件 0600 | 签过的五份文件 | 首读目录 | 放行件、运行目录的上一层、备用目录权限不对，第 4 步拒绝；`signed`、`watch` 的权限程序不核，要自己看 release41.py:22 [C14]；打开前 | 无 | 60 窗那次是测试程序自己摆的，没有 `signed`、`watch`；会话亲手摆过的是真账本预跑那份。这一套真名没跑过 |
| 2 | 会话在共用访问日志写“开始”一行。程序不写这份日志，也不核有没有写 release41.py:269 [C15] | 放行件、程序清单、批示的摘要 | 一行 JSON | 忘了写，没有程序会拦；打开前 | 派发和看守说明要的开始记录，事后不能如实补 | 没跑过（二-26） |
| 3 | 开 tmux，绑八个核，定义 `P`。子进程的核靠继承，程序自己不绑 parent41.py:56 [C16] | — | 绑好的窗口 | 换了窗口没有重绑，程序照跑，用到别人的核；打开前 | 无 | 241 的 60 窗，读回八个核都对 |
| 4 | `P check`：父进程核放行件 parent41.py:141 [C17]。摘要、字段、主机、用户、解释器版本 release41.py:256 [C18]；文件在不在、程序文件夹不多不少 release41.py:307 [C19]；放行期 release41.py:312 [C20]；程序、解释器、输入清单、账本清单逐份核摘要 release41.py:314 [C21] | 放行件写到的文件，不含账本分片、各窗输入和标签文件；改正表的三份只看在不在；绑定文件和解码程序这里连在不在都不看，到第 9、10 步才核 | 只印一行 `accepted` | 任何一项不符；打开前 | 无 | 真账本预跑，除登记页、签字、标签那几栏 |
| 5 | 同上，登记页与签字：登记页里要有两个程序的摘要，签字里要有登记页的摘要 release41.py:323 [C22]；标签那几栏必须是认定的四个位置、三个摘要 release41.py:327 [C23] | 登记页、签字、解锁文件、批示 | — | 登记页、签字、标签那几栏对不上就拒。**容差的大小、解锁文件和批示里写了什么、账本的 `receipt` 和 `closed` 是不是验收的那一份，程序都不核，要人逐项对**；打开前 | 无 | 241 上按正式放行件核：没跑过。本机用草稿填假值走通；当时没核的 54 份里，52 份在服务器上，真账本预跑时核过，另两份（批示、解锁文件）还不存在 [C24] |
| 6 | `P prelabel`：再核一遍放行件，建运行目录，先用临时名，建全了才改名 parent41.py:44 [C25]；同一放行件只能建一次 parent41.py:36 [C26] | 放行件 | `root` 及 `admin`、`orders`、`joint` | 盘满；目录是别的放行件的；目录建过又搬走了；放行件在两次读取之间变了；打开前 | 无。盘满腾出地方、放行件放回原样，同一条命令再给；另两种同一条命令永远拒，要放回原处，或换目录重签 | 真账本预跑，目录名不同 |
| 7 | 只许一个父进程 parent41.py:147 [C27] | `LOCK` | 锁，父进程在就一直占着 | 已有父进程；打开前后都可能 | 无 | 定稿只在本机，第一版在 241 上走过 [C28] |
| 8 | 免标签那一遍，三颗一起起：空着的内存不到 22 GB 不起 parent41.py:125 [C29]；三个子进程 parent41.py:126 [C30] | 可用内存 | `START_`、`.out`、`.err` | 内存不够；**父进程死了而三个子进程还在时，同一条命令会再起一套，程序不拦，先看进程**；打开前 | 无 | 真账本预跑 |
| 9 | 子进程先核放行件，再载入正式读取要用的程序 prelabel41.py:63 [C31]；名册必须是 5,858 窗、5,867 个场景 prelabel41.py:69 [C32]；改正表、抽签；各窗历史逐份核摘要 prelabel41.py:74 [C33] | 名册、改正表、5,858 份输入 | 都在内存 | 任一不符、读盘错；打开前 | 这一颗的那一遍 | 真账本预跑 |
| 10 | **第一次问标签源，只看不开** prelabel41.py:76 [C34]：核绑定文件；5,858 个场景文件和标注文件在不在、能不能读 labels41.py:238 [C35]；载入标注的解码程序 labels41.py:239 [C36] | 绑定文件、解码程序；标签文件只看状态 | — | 缺文件、是链接、没有读权限、解码程序载入不了；打开前 | 无 | 绑定文件那一半在 241 上对真文件走过，5,858 窗都过，用的是定稿前一版，这两个函数后来没有改 [C37]。解码程序：241 的 60 窗载入过同样字节的一份。真位置上“在不在、能不能读”：没跑过，要到这里才第一次问 |
| 11 | 四本账本的清单；四本账本从头到尾读一遍；两份特征相差不超过容差 prelabel41.py:101 [C38]；N4 的定义 prelabel41.py:102 [C39]；窗数、动作数、次序行数 prelabel41.py:104 [C40] | 四本账本 | 每窗一份替身真值 | 账本有一个字节不对、容差签得太紧；打开前 | 这一颗的那一遍；容差要改就得重签 | 真账本预跑 |
| 12 | 用替身真值把整段统计算到底，毫米容差收紧到十分之一 prelabel41.py:109 [C41]；C 必须走到，不许剩一份没写成 prelabel41.py:113 [C42] | F 再读两遍，C、O、O_CERT 再读一遍 | 两条通道的差 | 两条通道对不上；打开前 | 同上 | 真账本预跑 |
| 13 | 写 `PRELABEL_<颗>.json` prelabel41.py:120 [C43]；父进程写 `EXIT_` parent41.py:106 [C44]，三份都在才算这一步完成 parent41.py:155 [C45] | — | 三份回执，正式读取要核 | 盘满；打开前 | 这一颗的那一遍 | 真账本预跑 |

### 乙　06 起跑，到花掉那一刻

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 14 | 会话先看六件事：放行期、别人的读盘、空间和内存、处理器、没有刹车、共用访问日志里“开始”那一行已经写好；`P 20261006`，放行件整套再核一遍 | 同第 4、5 步 | `START_20261006_01.json` | 同第 4、5 步，外加放行期已过 parent41.py:141 [C17]；已有父进程；`ACCESS_20261006` 已在时，这条命令只收尾或被拒，不会再读；打开前 | 无；过期要重签、换目录、重跑免标签那一遍 | 命令：241 的 60 窗；六件事没有照着走过 |
| 15 | 起这一颗的进程。父进程没了，它自己接着跑 parent41.py:77 [C46] | — | 独立的进程 | 起不来；打开前 | 无 | 241 的 60 窗；父进程死掉：定稿只在本机，第一版在 241 上走过 |
| 16 | 这一颗再核放行件，占住自己的锁 seed41.py:559 [C47]；`ACCESS` 必须还没有 seed41.py:140 [C48]；三份免标签回执必须是这份放行件的 seed41.py:143 [C49] | 回执 | 锁 | 任一不符；打开前 | 无 | 241 的 60 窗 |
| 17 | 剩余空间至少 5 GB seed41.py:146 [C50]，空着的内存至少 16 GB seed41.py:147 [C51] | — | — | 不够；备用盘的空间程序不问，要会话自己看；打开前 | 无 | 够的那一面：241 的 60 窗；空间不够就拒没跑过。**内存那一条在造数模式里跳过，没有一次真的由它决定过**（二-19） |
| 18 | 名册、历史、账本清单、改正表、抽签，名册要和回执里的一样 seed41.py:150 [C52]；建这一颗的记录目录，备用盘上也建 seed41.py:159 [C53] | 同第 9、11 步 | 都在内存 | 同第 9、11 步；打开前 | 无 | 前半真账本预跑（同样的函数）；整步 241 的 60 窗 |
| 19 | 整段统计开头的检查，建 F 日志并写第一行 staged_r11.py:407 [C54]。**这时还没有问标签源** | 登记的投影文件、放行件里的摘要 | `stage_01/F.unsealed`，只有一行；在第 19 到 22 步被拒后再起，就是 `stage_02`，旧的留着 | 形状不符、盘写不进；打开前 | 无 | 241 的 60 窗；检查那一半真账本预跑 |
| 20 | F 的第一窗来要真值，才去问标签源 common41.py:181 [C55]：绑定、文件在不在、解码程序，整套再问一遍 seed41.py:62 [C56] | 同第 10 步 | 解码程序在内存 | 同第 10 步；打开前 | 无 | 241 的 60 窗，造的文件 |
| 21 | 最后一次看放行期，只对 06 seed41.py:63 [C57]；从这里起不理会挂断、中断、终止三种信号 seed41.py:66 [C58] | 时钟 | — | 过期；打开前 | 无，后果同第 14 步 | 241 的 60 窗；这一处过期就拒的那一支没跑过（不花）；信号没有测试（二-13） |
| 22 | **写 `ACCESS_20261006.jsonl`，06 从这里起算花掉** seed41.py:68 [C59] | — | `ACCESS` | 写成，是指文件和所在的文件夹都已刷到盘上 store41.py:123 [C60]，这以后才开第一个标签文件；以后起跑只认这份文件在不在 seed41.py:140 [C48]，**不能删、不能挪**。写不成，程序把半份改名放到一边 store41.py:125 [C61]，标签没开，不算花掉；若连改名也失败，文件留着，下次起跑会当成花掉了 | 正常：从这里到第 32 步，进程死掉就丢 06 | 241 的 60 窗；写一半断掉、改名放到一边，只在本机单独试过这个函数；断在 `ACCESS` 这一份上、改名也失败，都没跑过（二-25） |

### 丙　标签打开以后，到这一颗保住

这一段最要紧。“要人”指程序停住写 `HOLD`，进程活着，标签还在内存里。

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 23 | 逐个读 5,858 个场景文件，核摘要，按名册次序 labels41.py:255 [C62]。偶然读不出，每窗最多读 10 次，每颗总共最多重试 60 次，场景、标注、内存不够合用这 60 次 labels41.py:208 [C63]，**用完以后任何一个场景文件再读错一次就拒** labels41.py:206 [C64] | 5,858 个场景文件 | 真值只在内存 | 一个文件的字节不对，那一窗不再试，但程序会把其余各窗看完才整个拒绝，`HOLD` 的 `windows` 写明几窗、哪个词、哪一行（第 24 到 27 步同样）；同一个文件约半分钟都读不出，也只算这一窗被拒；内存连着十次不够，当场停下；**打开后** | **06 没了**。标签没有读全，只给 `end` seed41.py:266 [C65] | 241 的 60 窗，造的文件。真文件：没跑过（二-1、二-6、二-7） |
| 24 | 解包一个场景，核它是不是这一窗 labels41.py:269 [C66] | 场景 | — | 解不开、编号不符、本车不在场景里或编号不对；**打开后** | **06 没了** | 同上（二-2） |
| 25 | 每个物体的七栏状态，每个至少 81 步 labels41.py:145 [C67] | 场景里全部物体 | — | 有一个物体短于 81 步，哪怕不是名册里的；**打开后** | **06 没了** | 同上（二-3） |
| 26 | 和模型吃进去的历史逐项比：本车第 20 帧的状态逐位相同 labels41.py:274 [C68]，前 21 帧的时间逐位相同 labels41.py:275 [C69]，有效位相同，过去的坐标相差不超过 0.0001 labels41.py:284 [C70] | 场景、历史 | 坐标系核过 | 有一窗不符；**打开后** | **06 没了** | 同上（二-4） |
| 27 | 本车以后三十帧都有效、都是有限数 labels41.py:286 [C71]；时间不在 0.1 秒格子上的只计数 labels41.py:283 [C72] | 同上 | 每窗 30 个点 | 有一窗有一帧无效，或有效位不是 0 和 1；**打开后** | **06 没了** | 同上（二-5） |
| 28 | 全部读完，窗数对，**在内存里**记下“标签读全了”，`.out` 印一行 `labels scanned` seed41.py:82 [C73]。**从这里起，停住时才给 `stage`** | — | 真值在内存 | 这一行印不出也不停 common41.py:27 [C74]；打开后 | 进程死掉仍丢 06 | 241 的 60 窗；印不出、补记写不进，只在本机用造的文件试过 [C75] |
| 29 | 标注文件：核摘要，拆记录，逐条解码 labels41.py:296 [C76]；编号对不上物体的只计数 labels41.py:307 [C77]；读完在 `ACCESS` 补一行又要过几次 seed41.py:117 [C78] | 标注文件 | 每窗选中的编号 | 摘要不对、读不出、内存不够、格式不对；**打开后** | 要人。这时 `ACCESS` 里会写 `label files not read to the end`，其实场景文件已经读全 seed41.py:111 [C79]，**以 `HOLD` 给不给 `stage` 为准**。5,858 窗的真值还在内存里，**不要回 `end`**。前三种能救：读不出、内存不够，等盘和内存好了，我的会话马上回 `stage`；**第 29、30、31 步停下写的都是 `stage_failed`，合起来会话只回一次** [C80]，第二次不管断在哪一步，都要负责人本人回；摘要不对，先把登记时的那个文件放回，再由负责人本人回 `stage`。程序会从盘上重读标注文件。**有三种等于丢 06**：摘要对而格式读不通；登记时的那个文件找不回来；第二次停下写 `label_order`（只有标注读完那一瞬间内存不够才会这样） labels41.py:290 [C81] [C82] | 241 的 60 窗，造的标注，真的解码程序。真标注：没跑过（二-8） |
| 30 | F 和 O 逐窗读，解码，对真值算误差，写进 F 日志 staged_r11.py:417 [C83]；读完核窗数、动作数，封存 F staged_r11.py:424 [C84] | F、O 两本账本 | `F` 封存；真值在内存 | 账本偶然读不出（这里不自动重试）；盘满，连封存以后往 `STORE_` 记的那一行也写不进，F 就退回 `.unsealed` store41.py:208 [C85]；逐窗统计里的核对不过（有限数，两种平均相差不过 1e-9 毫米 statistics_core.py:54 [C86]），替身真值下三颗全过。**这一处和真误差多大无关**：两种平均用的是同一组 100 个数 statistics_core.py:7 [C87]，只差加法的舍入，造的真值从零到 100 公里都试过，预测相距 100 米时最大才差 5.8e-11 [C88]；**打开后** | 要人，`stage` 从内存里的标签重来；F、O 的分片内容坏了，要趁进程活着把原样的放回去再回 `stage`，放不回就没了；进程死掉丢 06 | 真账本预跑，但不落盘；落盘：241 的 60 窗，第一版全规模，账本都是现造的（二-14） |
| 31 | 可用性检查 native.py:132 [C89]。过了：N6、S 和各臂的拟合；F 再读一遍，由另写的一套重算，**离散的选择必须完全相同，数值在容差以内** independent.py:203 [C90]independent.py:216 [C91]；S0 误差的两份算法逐位相同 staged_r11.py:433 [C92] | F 账本再读一遍 | 拟合结果 | 两套对不上，不只比策略和增益：阈值、训练表 W3 independent.py:274 [C93]、供体抽签 independent.py:277 [C94]、W1 = W4 + W2 等八条恒等式 dual.py:24 [C95] 都在这一段；**拟合程序自己有一条上限：本进程内存超过 12 GB 就停** cl298_core.py:64 [C96]，它看当时占用，不看峰值 cl298_core.py:54 [C97]；实测一套最多 5.8 GB，那是关着标签源量的，机器空着多少管不了它；F 第二遍读不出（不自动重试）；内存不够；**打开后** | 停下都写 `stage_failed`。**先看 `fault` 里的 `category` 和 `kind`。`where` 里只有一个名字要看：有 `labels41.py`，坏的是标注文件，照第 29 步**；没有，就是账本分片或计算。别的文件名不要拿来判断：`where` 是整条调用链 common41.py:40 [C98]，读 F 时出的任何事都带着 `main.py`，第二遍还带着 `independent.py`。（1）`file_unreadable`：先看分片还在不在、盘在不在，不在就先放回，再回 `stage` 从内存里的标签整段重来；`OSError`、`MemoryError`：等盘或内存好了回 `stage`。都能救。（2）`file_digest`、`file_changed`、`file_link`：先把原样的分片放回，再回 `stage`，能救。（3）`ResourceStop`：过了 12 GB，可以回一次 `stage`，再停就报。（4）`category` 是 `none` 而 `kind` 是 `ValueError`、`AssertionError` 一类：核对不过，同样的数再算还是同样的结果，F 已封存也没有程序能从它接着算，**等于丢 06**。分清以前谁都不要回 `end` | 真账本预跑，替身真值；真值：没跑过（二-9、二-10）。没过那一支：241 的 60 窗里 08 就是没过的那颗（二-12） |
| 32 | **写 `F_product` 并封存，06 从这里起算保住** staged_r11.py:441 [C99] | — | 主结果 | 盘写不进：原处试两次 staged_r11.py:158 [C100]；还不成，**程序先照常做完其余记录和整遍 C**（C 和 O_CERT 约 58 GB，盘闲时光读约 10 分钟，屏幕上不会为此停下），然后才在同一块盘换个目录再试两次，再到备用盘试两次 seed41.py:287 [C101]；还不成写 `HOLD records_open`；**打开后** | 这中间 `F_product` 一直没有封存，进程死掉仍丢 06。停住时只能回 `finish` 或 `end`，**回 `finish`**。先看 `HOLD` 的 `unrecorded` 里 `F_product` 记的词 staged_r11.py:165 [C102]。`OSError`、`PermissionError`、`FileNotFoundError`、`TimeoutError`、`Refused` 是盘的事，`MemoryError` 是内存不够，**都能救** [C103]：**人回的第一个 `finish` 还写在原来那块盘，第二个才写到备用盘**，第一个又停下不等于没救。`ValueError` 一类，才是这份记录算不出来，再回也没有用，报负责人，定下来以前不要回 `end`。12a 某一格没有供体、窗太少，都写成空值，不会在这里报错 joint.py:20 [C104]。**整块 `/home` 都拒写时**：C 的日志开头就建不起来，不会去读那 58 GB，程序很快转到备用盘封存 `F_product`；主盘上不会有新的 `STATE_`、`HOLD_`，看备用盘上有没有 `F_product_*`。腾出地方约一分钟后才写出 `HOLD`，**这时不能回 `finish`**：过了可用性检查的写 `C_failed`，会话回 `stage`；没过的写 `acceptance_refused`，会话回 `check` [C105]。连主盘的目录都列不出时到不了备用盘 seed41.py:163 [C106]，进程留着等，不要杀 | 241 的 60 窗，含写失败；整块盘拒写，只在本机用造的数试过 [C107]；全规模：第一版（二-14） |

### 丁　保住以后，到这一颗交接

从这里起，失败不再丢掉这一颗的主结果，只有一种例外：封存的那份 `F_product` 自己坏了或没了（它若只写在备用盘上，就跟着那块盘走）。程序不会再写第二份，收尾会以 `records_changed` 拒绝，没有回话能放行 [C108]。标签还在进程的内存里，进程要一直活到交接。

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 33 | 写 `F_statistics`、`F_acted`、`F_decision` staged_r11.py:444 [C109]；算并写投影、偏差、终点误差三份 staged_r11.py:445 [C110] | 内存 | 六份记录 | 写不进：每份试两次；某一份算不出：记“失败”，别的照走；**打开后** | 先补（第 37 步），补不成要人；**`F_decision` 例外**：程序不为它停，也不专门补，只在补别的记录时顺带再试，缺了在 `STATE_`、`HANDED_` 的 `unrecorded` 和 `CHECK_` 里看得见；**只缺它一份时程序不停，没有 `HOLD`，也就没有回 `finish` 的机会**；S_donor 选中了哪个替换，不在任何一份记录里 staged_r11.py:195 [C111]，见证据清单甲1；进程死掉丢没写成的那几份 | 真账本预跑，不落盘；落盘：241 的 60 窗。真误差下投影那三条不等式：没跑过（二-11） |
| 34 | 可用性检查没过，到这里就回来，不跑 C，没有策略那几样 staged_r11.py:449 [C112]。这是正常的一支 | — | F 的存档 | —；打开后 | 无；但这一颗的策略各臂、C 以后都补不出 | 241 的 60 窗里 08 走的就是这一支；全规模的真账本没走过（二-12） |
| 35 | C 逐窗读，和 F 的菜单、次序逐项核，用 F 已定的选择重算，封存 staged_r11.py:477 [C113] | C、O_CERT 两本账本 | `C` | 账本读不出、摘要不对、盘满；**打开后** | 只丢 C，要人 | 真账本预跑，不落盘；落盘同第 30 步 |
| 36 | 写 `C_product`、`C_profile` staged_r11.py:489 [C114] | 内存 | 两份记录 | 写不进；**打开后** | 先补，补不成要人 | 同上 |
| 37 | 写 `STATE_` seed41.py:188 [C115]；还有没写成的，自己补两次，第二次写到备用盘；补不成就停在 `records_open` seed41.py:293 [C116] | 只是写盘失败：不再读账本。有 F 的分析要重算：F 再读一遍，约 55 GB；`C_profile` 也要重算：再加 C 约 55 GB | 补上的记录 | 第二遍读到的和第一遍不同就拒绝；盘；**打开后** | 要人。负责人回 `accept` 以后，验收会点名缺的那份，**再停一次**在 `acceptance_refused`，要另说一句才交接；合并的验收从此是 1（只缺 `F_acted` 时合并看不到它）。缺 `F_product` 时不给 `accept` | 241 的 60 窗；全规模没跑过（二-16） |
| 38 | 只在前面整段重来过时：和断掉那次封存的 F 逐份比 seed41.py:273 [C117]，不同就停在 `F_differs` seed41.py:299 [C118] | 封存的记录 | — | 不同；**封存的记录当时偶然读不出，也算成“不同”，不重试，`HOLD` 上写的一样** seed41.py:380 [C119]；连文件夹都列不出来，隔 1 秒试三次，才写 `F_not_compared`；**打开后** | 要负责人回话。**先别回**：看 `STORE_<颗>.jsonl` 里 `differs` 点名的那份，两次封存的 `sha256` 一不一样 store41.py:196 [C120]。同名而摘要相同，是当时读错；同名而摘要不同，是真不同。两次名字不一样的，要打开封存的记录才能比，和看守说明第七节冲突，要负责人先同意 | 241 的 60 窗；全规模没跑过（二-15）；读错被当成不同的那一支，哪里都没跑过（二-15） |
| 39 | C 断过：停在 `C_failed`，回 `stage` 就把整段重算一遍，F 必须和先前一样才换过去 seed41.py:247 [C121]；回 `accept` 就不带 C | 整段重来约 170 GB：F 两遍，C、O、O_CERT 各一遍 | 新的一套，或者不带 C | 重算又断、F 不同，或比的时候读错（同第 38 步，这时只剩 `accept` 和 `end`）；**打开后** | 只丢 C | 241 的 60 窗；全规模没跑过（二-15） |
| 40 | 另起一个进程验收 seed41.py:126 [C122]，写 `CHECK_`；不过就停在 `acceptance_refused` seed41.py:321 [C123] | 封存的全部记录 | `CHECK_` | 真有不符；或者验收程序认错；**打开后** | 要人。验收说不符：放行只能由负责人。验收没跑出结论（被杀、起不来，或 `CHECK_` 写不进盘）：只给 `check`、`end`，负责人也放不了行，要等它跑得完 | 收下、不符：241 的 60 窗。没跑出结论：定稿只在本机，第一版在 241 上。全规模只有第一版；**真记录：没跑过**（二-18） |
| 41 | 写 `HANDED_`，写不成就停在 `receipt_not_written`，**等人回 `finish` 才再写一次，自己不会重试** seed41.py:336 [C124]；进程结束，标签随它消失 | — | 交接 | 盘满；**打开后** | 无；进程死掉照第 53 步收尾 | 241 的 60 窗，含造的写失败；一直写不进、腾出地方再写成，只在本机，也是造的错误；真的盘满没跑过 |
| 42 | 父进程写 `EXIT_`，核交接在不在，说 `complete`；只给一颗时到此为止 parent41.py:156 [C125] | `HANDED_` | `EXIT_` | 父进程没了就没有 `EXIT_`；它自己读盘写盘出错也会停，这时照样印 `refused`、退出 10，而这一颗的进程照走；**花没花、成没成只认 `ACCESS_` 和 `HANDED_`，不认父进程的 `refused`**；打开后 | 无，四处里少一处，要负责人说一句 | 241 的 60 窗 |
| 43 | 会话看四处，写这一颗的访问日志。程序不管这一步：直接给 `P all` 也会照跑 parent41.py:148 [C126] | `admin` 里的回执 | 往下走，或报停 | 四处有一处不是；打开后 | 07、08 等负责人 | 脚本：241 的 60 窗；真的回执和日志：没跑过（二-26） |

### 戊　07、08

`P all` 先跳过做过的，再起 07，07 退出码是 0 就接着起 08 parent41.py:148 [C126]。每颗照第 16 到 42 步走，不同的只有下面几处：

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 44 | 起跑时放行件整套再核，**这时 06 已经花掉** parent41.py:141 [C17]；放行期不再看 release41.py:312 [C127] | 同第 4、5 步 | — | 放行件写到的任一文件变了、没了，程序文件夹多了一个文件；**这一颗打开前，06 打开后** | 这一颗不丢；放回原样，同一条命令再给。放不回来，07、08、合并都拒；死在半路、`F_product` 已封的那一颗也收不了尾（二-20） | 不变时：241 的 60 窗；变了再放回：没跑过 |
| 45 | 前面几颗必须已经交接 seed41.py:145 [C128]；空间、内存重新问 | 交接 | — | 前一颗没有交接：**06 没了，07、08 就起不来**，印的是 `file`；打开前 | 后面的两颗要另行裁定 | 交接过的：241 的 60 窗；没交接就不起：定稿只在本机，第一版在 241 上；空间、内存不够就不起：没跑过（二-19） |
| 46 | 标签文件整个再读一遍 | 同第 23 到 29 步 | — | 同第 23 到 29 步。**比的是同一批标签文件和同一份模型输入，06 都收了，07、08 就不会再因为内容被拒**，除非文件变了、盘坏了或内存不够 | 同第 23 到 29 步 | 三颗用同一份输入：真账本预跑 |

### 己　合并，到最后一次写盘

不读标签，不花任何一次访问。

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 47 | 打开三份交接和封存的派生记录 joint41.py:34 [C129] | 封存的记录 | 内存 | 交接的状态不对、`HANDED` 打不开、`F_product` 打不开或不是恰好一份：退出 10，没有表；`C_product` 打不开：主表照出，那一颗记没有 C，验收是 1；其余几份：各记一笔，主表照出，验收是 1；**三颗都花掉之后** | 不丢记录；同样的数再给还是一样，要另行裁定 | 241 的 60 窗；全规模只有第一版；真记录：没跑过（二-21） |
| 48 | 定 Delta，合并，两套分位数互核 joint41.py:35 [C130] | 内存、抽签 | 合并结果 | 两套分位数差过容差，或前后核对不一致（增益拆分 gain20.py:40 [C131]、合并均值 fitted24.py:34 [C132]、Delta staged_r11.py:516 [C133]）：退出 10；打开后 | 同上，**没有哪一句回话能放行** | 同上（二-22） |
| 49 | 三样附加的合并、C 对 F joint41.py:36 [C134] | 内存 | 四份文档 | 哪一份坏了只记“失败”；打开后 | 主表不受影响，验收是 1 | 同上 |
| 50 | 写主表、补充表、C 状态、统计、投影、偏差、终点误差，最后是退出记录 joint41.py:41 [C135] | — | `joint/a01` 下最多 8 份 | 盘；打开后 | 不丢；同一条命令换新文件夹再写 | 同上 |
| 51 | 另起进程把合并从头重做一遍，逐字节比 joint41.py:43 [C136] | `joint/a01`、封存的记录 | 验收结论。0、2、3 都算走完 joint41.py:50 [C137]：2 是有值照规则留空，或过了检查的不足两颗；3 是有一颗过了检查却没有 C | 有一处不同，得 1；打开后 | 不丢，表都在；验收是 1 时没有回话能放行。原因在封存的记录里，再给一次也一样；原因是这一次写盘失败，或验收进程自己被杀，再给一次 `P joint` 可能就过，先看 `JOINT_step_` 里的 `note` 和 `out` | 同上 |
| 52 | 写 `JOINT_step_` joint41.py:45 [C138]，父进程写 `EXIT_joint_01.json`，说 `complete`。**程序的最后一次写盘就是这份 `EXIT`**；再往后，会话写访问日志最后一行 | — | 回执 | 盘；打开后 | 无；`P joint` 再给 | 241 的 60 窗 |

### 庚　进程中途死了

| 步 | 死在哪里 | 盘上有什么 | 怎么办（进程，文件:行） | 丢什么 | 哪次跑过 |
|---|---|---|---|---|---|
| 53a | 第 22 步之前 | 没有 `ACCESS` parent41.py:130 [C139] | 等负责人说，再给同一条命令，从头来 | 无 | 没有专门杀过；起跑被拒以后再给：定稿只在本机，第一版在 241 上走过 |
| 53b | 第 22 步以后，第 32 步封存之前 | 有 `ACCESS`，没有 `F_product` | 再给命令也不开标签：没有 `STATE` 的，父进程拒绝，写 `attempt_consumed` parent41.py:134 [C140]；有 `STATE` 的，收尾程序拒绝，写 `nothing_to_close`。意思一样 | **这一颗**；07、08 也起不来 | 真的死在这一段没有试过；回 `end` 退出、盘上样子相同的，再给就拒：定稿只在本机，第一版在 241 上走过 |
| 53c | 第 32 步以后，第 41 步之前 | 有 `F_product` | **只给这一颗自己的命令，例如 `P 20261007`，不给 `P all`**：`P all` 收完这一颗会接着起下一颗，打开它的标签 parent41.py:148 [C126]。这一颗自己的命令只收尾，不开标签，也不重算。什么都不缺：重核封存的摘要，再验收，写交接。**C 没封完，或有记录缺、坏、对不上：第一次给只写一份 `STATE`，退出 10，要负责人对它说 `accept`，再给同一条命令才写交接，这之前 07、08 不起** seed41.py:527 [C141] | 没写成的那几份；C 没封完就没有 C；第一份 `STATE_` 之前死的，没有标注的窗数和编号对不上的个数写成 `not known`，从另一颗抄（证据清单乙18）。C 重来过、盘上有两套的，收尾自己选定一套，另一套留着不动 seed41.py:465 [C142] | 241 的 60 窗；全规模没跑过（二-23） |
| 53d | 合并中途 | 半个 `joint/a01` parent41.py:129 [C143] | `P joint` 再给，写到 `a02` | 无 | 写到 `a02`：241 的 60 窗；半途死掉没有专门试 |

## 二　标签打开之后才执行、又没跑过的步骤

先说清三点。**第一，三颗里 06 最险，但不是走完 06 就没事**：第 1 到第 5 条和第 8 条看的是同一批标签文件，06 走完，07、08 再遇到就不大可能；第 9、11、12 条看的是每一颗自己的账本和拟合，07、08 各自都是第一次；盘和内存的偶然错误（第 6、7、10 条）每颗都可能遇到。**第二，内存不够分两段**：标签读全以前（第 23 到 27 步）和读不出一样自动再试，一直不够就只给 `end` seed41.py:266 [C65]，这一颗没了；读全以后（第 29 到 31 步）停住等人，回 `stage` 能救。被系统直接结束进程，`F_product` 封存以前都丢。**第三，“没跑过”是说没有用这次要用的东西跑过**；多数在造的数上跑过，最后一栏写明还差什么。

轻重分三档：**花掉**，进程没死也救不回这一颗；**要人**，停住等话，数据不丢；**只耽误**。

### 甲　一切正常也会走到的

| 号 | 没跑过的是什么 | 为什么没盖住 | 真出错会怎样 | 不碰标签能不能先查；我的建议 |
|---|---|---|---|---|
| 1 | 这套程序读 5,858 个**真的**场景文件（第 23 步） | 真标签源一直关着；241 上用的是造的 60 个文件 labels41.py:248 [C144]。**旁证很强：DenseTNT 首读在 241 上用同一份绑定文件** [C145]**、同一个文件夹，把这批文件逐份核摘要、解包，三颗都读到了底** [C146] | 花掉 | 只能分项查，见 2 到 6 |
| 2 | **解包真的场景文件。** 程序把场景本身那个类换成自己写的替身 labels41.py:117 [C147]，别的名字照平常载入（numpy 没有问题）。文件里若还有第二个 MetaDrive 的类，而 MetaDrive 又载入不了，就每一窗都拒绝 | 替身那一支在 241 上用造的文件走过一例；整链的 60 个场景是普通字典。较早读过这些文件的程序，路径里都带着 MetaDrive [N02]。**DenseTNT 首读不同：它用平常的办法解包** [C148]**，而且要求进程是隔离启动，外面加的路径不算** [C149]，照样读完。所以这一条的可能性已经很小；还没核的是它那次用的解释器和程序自己加的路径 | **花掉，而且 5,858 窗一起拒** | **能查，一次只读就够。** 查法一：看写这些文件的转换程序，能定；它在本机，但在我的阅读范围外，要一句话。**查法二不能单独用**：载得入 MetaDrive 的顶层，不等于取得到里面那个类；子模块或类名缺了照样每窗都拒 [C150]。要先从转换程序列出它写进场景的每一个类，再在 241 上照种子进程的样子（`-B -s`，不带 PYTHONPATH）逐个取一次。**建议首读前一定查** |
| 3 | 场景里每个物体都至少有 81 步（第 25 步） | 模型的输入程序会把短的补齐，所以从来没有谁证明过原文件都够长 | 花掉 | 能查：同样看转换程序，它写文件时物体长度是不是统一。同上一条一起 |
| 4 | 真场景和模型输入逐位相同（第 26 步）。坐标允许差 0.0001，但那一支从来没有遇到过不为零的差 | 造的数是先造场景，再用 MTR 原来的程序从场景算出模型输入，同一台机器、同一个环境，前后几分钟，所以差是零。真的输入是早先另外算的 | 花掉 | 能查一部分：历史里最远的点离原点多远，决定了舍入最多差多少；只读模型输入，不碰标签 |
| 5 | 5,858 窗的本车以后三十帧全有效（第 27 步） | 这是标签本身的性质。Wayformer 首读用同一份名单，应该已经核过，但它的回执不在本机 | 花掉 | 能查：看 Wayformer 首读在 241 上留下的退出记录和资格回执里的三个数，不看读数。在我的阅读范围外，要一句话 |
| 6 | 场景文件、标注文件的字节还是当初登记摘要时的那些 | 本任务自己从没核过，起跑前只核在不在。照本机的记录，CL436 正式读取时三颗都逐份核过，Wayformer 首读也照同样的摘要读；后来 DenseTNT 首读三颗又各核过一遍（同第 1 条）；那以后没有人再核 [N03] | 花掉（场景）；要人，放回原文件再回 `stage` 可以救（标注） | 能查：只比大小和修改时间，不打开内容。那个文件夹在禁止之列，要一句话 |
| 7 | 整段读标签时的真实快慢和盘的偶然错误。`ACCESS` 写成到“标签读全了”之间，程序不印进度 seed41.py:84 [C151] | 造的文件小，盘没有出过错 | 标签开着的时间长。两种情形都花掉：同一个文件约半分钟读不出；或者许多文件各自偶然读错，把整颗合用的 60 次用完，再错一次就拒 | 真盘会不会这样，查不了，起跑前看盘闲不闲（看守说明已有）。次数用完以后怎么处理，造的文件上走过 [C152] |
| 8 | 真的标注文件：一窗几条记录、编号对不上物体的有多少 | 造的标注每窗一条 | 个数只计数，不会拒；格式不同则要人而无解 | 格式：CL436 正式读取用同样的规则读通过同一个文件。对不上的个数只有读完才知道，照登记披露 |
| 9 | **另写的那一套重算，对着真值（第 31 步）。** F 已经封存，`F_product` 还没有。两套若对不上，回 `stage` 只会得到同样的结果 | 真账本预跑里走通过，但真值是造的。那次数值上最大的差是 1.5e-11 毫米（06，S 的阈值） [C153]，比派发的 1e-7 小约六千倍；N6 的阈值差 7.3e-12，单位是米，程序按裸数比 [C154]；第一版的长尾造数里到过 4.6e-11。**离散的选择没有容差**，这个余量管不到它们 | **等于花掉**：F 日志还在，但没有程序能从它接着算 | 能再压低：不碰标签，换几份不同的替身真值各跑一次整段。**另外请负责人先定一句**：真遇到时，封存的 F 日志能不能用改正后的程序重算。两点先知道：F 日志里没有标注编号，只靠它补不出按标注算的那几行，那几行要再开一次标注文件；停在 `HOLD` 时标签还在进程内存里，**定下来以前不要回 `end`，也不要结束进程** |
| 10 | F 封存到 `F_product` 封存之间有多长 | 预跑带着刹车，没有单独量 | 这一段进程死掉就花掉 | F 第二遍约 55 GB，盘闲时光读约 10 分钟 [C155]，另加全部拟合、重抽和另写的那一套。第一版全规模整颗 1,550 秒，但那次账本现造在内存里，不含等盘；加上光读的时间，**盘闲时估计约 36 分钟，这是推算，不是上限**；`F_product` 头两次写不进时，还要先读完 C，再加约 10 分钟；盘上有别人，或停在 `HOLD` 等人，就没有上限 |
| 11 | 投影那一份里的三条不等式，对着真误差（第 33 步）projection39.py:147 [C156] | 真预测只配过方向固定的替身真值；随机长尾的真值只配过造的预测（60 窗，和第一版 5,858 窗），三条不等式都过 | 主表不受影响，但这一颗会停住等人：自动再试两次（每次重读 F），写 `HOLD records_open`，要负责人回 `accept`；验收再拒一次，再回一次 `accept`；合并的验收是 1，不是 0 [C157] | 能：多换几份替身真值 |
| 12 | 可用性检查没过的那一支（第 31、34 步），**在全规模的真账本上**；三颗都没过 | 241 的 60 窗整链里 08 故意没过，0 退出、不带 C，合并也收了（两颗过、一颗没过） [C158]。真账本预跑里三颗全过；三颗都没过，和只有 07 没过、08 接着自己起，整链只在本机走过 [C159]；只有 06 没过没有单独跑过 | 正常应当 0 退出、不带 C；要是程序在这里出错，F 已封存、主结果还没有 | **不必另跑** |
| 13 | 标签打开以后不理会挂断、中断、终止 | 没有测试去发信号 | 若没有生效，只有直接向这个进程发信号才会带走它；窗口断开碰不到它，它另起会话、不挂终端 parent41.py:77 [C160] | 能：造的数上发一次信号给自己的进程。最不急的一条 |
| 14 | 定稿程序在全规模下落盘、读回、封存（第 30 到 36 步）；在 241 上从盘上读账本、同时把记录写下去 | 预跑不落盘；全规模落盘的是第一版，账本现造在内存；定稿只有 60 窗；边读边写只在本机 25 窗走过 | 封存 F 时坏了：要人，可重来；其余：先补 | 能：造的数，全规模，定稿跑一颗。读一颗约 26 分钟 [C161]，但起跑要三颗的免标签回执都在，那一遍三颗并排约 41 分钟；合起来约 1 小时 7 分，盘闲时 |
| 18 | **验收程序对着真记录**（第 40 步）。它有一张“允许出现的位置”清单，是从造的种子收来的；`F_decision` 那几项核对从没在全规模做过 | 预跑不验收 | 误拒：要人，负责人看过 `CHECK` 可放行；数据不丢。**也可能误收**：投影的命中数、偏差和 12a 的数值，验收不重算 check_records42.py:36 [C162]，写错而形状和窗数都对，照收，事后不用标签查不出来；主结果不受影响。今天在本机用造的数手算过投影的四组命中数、偏差各时点的均值和 12a 的四个比值，都和记录一致 [C163] | 能：让预跑把记录交给验收程序。现在的程序有意不留替身真值的记录，要改一处、另跑一遍 |
| 21 | 交接打不打得开，正常情况下要到合并才第一次试（第 47 步） | 只有收尾那条路先试 seed41.py:508 [C164] | 三颗都读完才发现；记录不丢，合并要另行裁定 | 同一个函数在造的数上试过多次；06 交接以后可以用只读脚本先试一次，不印读数；这要打开 `F_product`，和看守说明第七节“读取期间不打开”冲突，要负责人先同意 |
| 22 | 合并对着真记录：两套分位数的差不超过容差（第 48 步）；恰好一颗通过；三颗都干净却验收为 1 | 预跑不合并；造的只有三颗、两颗、零颗通过；“一颗通过”今天在本机只用几个函数试过，没有经过正式入口 | 没有表，或验收 1，都没有回话能放行；记录不丢 | 能：造的数补一例“一颗通过”；两套分位数的差没有单独量过，照算法应在 1e-12 上下，容差若签 1e-7 不会碰到。看守说明第三节说 1“不是新故障”，只在负责人放行过缺项时成立；**三颗都没放行过却得 1，要当新事报** joint41.py:43 [C165] |
| 26 | 共用访问日志的几行、四处、负责人原话，都由人写 | 没有真的回执 | 只耽误 | 开始那一行可以先拟好 |

### 乙　出了别的错才会走到的

| 号 | 没跑过的是什么 | 为什么没盖住 | 真出错会怎样 | 不碰标签能不能先查；我的建议 |
|---|---|---|---|---|
| 15 | 整段重来（回 `stage`）在全规模下：断掉的那一套放掉以后，内存退不退得下来；第二遍的 F 是不是逐字节相同 | 只在 60 窗以下走过。一套实测 5.6 到 5.8 GB，拟合自己有 12 GB 的上限 cl298_core.py:36 [C166]。照代码，`stage_failed` 之后旧的一套就放掉；断在给替换打分那一段时，约 1.5 GB 的候选轨迹会留到下一套走到同一处才放 cl298_core.py:247 [C167]，加上它仍在 12 GB 以内。两套都留着只有一种情形：负责人放行过缺项，随后 C 又断 | `F_differs` 有一支从没跑过：封存的记录当时读错，会被当成两套 F 不同（第 38 步）。**内存没退下来而超过上限：回几次 `stage` 都会再停**。`F_product` 已经封存的，可以不带 C 放行；没有封存的，这一颗就没了 | 能：造的数，全规模，在 C 里放一个错。或者靠看守说明的 24 GB 余量 |
| 16 | 补写时把 F、C 再读一遍（第 37 步）在全规模下 | 预跑没有一份要补 | 补不成要人；放行后合并验收是 1 | 能，造的数放一个错 |
| 17 | 真标签源在这一颗的进程里被拒时，`HOLD` 写的那一栏 seed41.py:266 [C168]；标注出错那一支 | 造的来源在进程里被拒、写 `HOLD`：定稿只在本机走过；真标签源的类被拒，在 241 上只单独调过，没有经过进程和 `HOLD` | 恢复本身不重复也不多记：场景不再打开，标注每次从空的计数重来 labels41.py:291 [C169]；没走过的只是 `HOLD` 上那一栏 | 能，造的场景文件里放一个坏的 |
| 19 | 空着的内存不到 16 GB 就不起（第 17、45 步） seed41.py:147 [C51] | 造数模式里跳过；免标签那一遍问的是另一处 | 这一颗打开前拒绝，不花。06 起跑时第一次由它决定，07、08 各再问一次；`P all` 时 07 到 08 之间没有人看 | 起 06、起 07 前各看一眼 |
| 20 | 06 花掉以后，放行件写到的文件变了 | 只试过备用目录不在 | 07、08、合并都拒，放回原样才行。这些文件散在十几个目录里，名单见第五节 | 不必测；靠“都不能挪、不能清”那一条，并留一份摘要清单 |
| 23 | 死后收尾在全规模下；备用盘真的掉了；`unexpected` 停法 seed41.py:567 [C170] | 只在 60 窗以下，或只在本机 | 收尾被拒：等人；备用盘不在：等它回来。**`unexpected` 是在没有接住的地方出错**（例如写 `STATE` 时内存不够），只能回 `end`，内存里的标签不能再用：`F_product` 已封的还能收尾，没封的这一颗就没了 | 能，造的数 |
| 24 | 标签打开以后盘真的坏：F、O、C 账本读不出不自动重试 | 没法真造一块坏盘 | 要人，回 `stage` 整段重来，标签还在内存 | 不能 |
| 27 | 主机自己的设置：会不会自动更新后重启；内存紧张时会不会按整个登录会话结束进程；`/home` 和 `/mnt/evo` 对这个用户有没有配额 common41.py:207 [C171] | 程序看的是整块盘的剩余，看不见配额；另两样程序挡不住，本机的记录里也没有。tmux 里的活在断开登录后照走，这一点免标签那 9 小时已经走过 | 重启或被结束，落在 `F_product` 封存以前：花掉。超了配额：同盘写不进 | **能查**，在 241 上只读看一眼这几处设置，起跑前就够 |
| 25 | 写 `ACCESS` 时盘坏，改名放到一边也失败（第 22 步） store41.py:105 [C172] | 没有把两次失败叠在一起 | 标签没开，却被当成花掉了 | 能，本机；极少见，我不建议为它加东西 |

## 三　06 花掉以后，07、08、合并各自还要再过的检查

|检查|06 之前核过没有|06 以后再不过，会怎样|
|---|---|---|
|放行件整套：字段、文件在不在、权限、程序文件夹、摘要、登记页、签字|每次起跑都核 parent41.py:141 [C17]|07、08、合并都不起；不花；放回原样再给。死在半路、`F_product` 已封的那一颗，这时也收不了尾|
|前面各颗的 `HANDED` seed41.py:145 [C128]|—|没有就不起，不花；**06 没了，07、08 就停在这里**，要另行裁定|
|三份免标签回执、名册；运行目录和备用目录的权限；标签源再问一遍|06 起跑时都过了|不过就不起，不花|
|合并：三份 `HANDED` 都要验收过，或有人放行 joint41.py:24 [C173]|—|不合并，不碰标签|
|放行期|06 开标签之前一直看|不再看 release41.py:311 [C174]|
|三颗各自的账本、改正表、历史|免标签那一遍三颗都从头读过，不是只看清单|改正表、历史：打开前就整份重读，坏了只是拒，不花。**F、O 的分片：标签打开以后才读到**；内容坏了停在 `stage_failed`，必须趁进程活着把原样的分片放回去再回 `stage`，放不回、回了 `end` 或进程没了，这一颗就没了；只是一时读不出，直接回 `stage`。C、O_CERT 的分片坏了：只丢 C|
|标签文件和标注|06 自己读过一遍|同一批文件，再被拒只可能是盘、内存不够，或文件变了；这时标签已开。场景文件被拒：**这一颗花掉**。标注文件被拒：停在 `stage_failed`，修好后回 `stage` 还能救，不要回 `end` seed41.py:266 [C65]|
|运行目录那块盘 5 GB、内存 16 GB|起 06 时问过|不够就不起，不花；备用盘的空间程序不问，要会话自己看|
|合并要用的程序和模块|除 `paper_routes23.py` 以外，免标签那一遍都载入过一次 prelabel41.py:63 [C31]；那一个在合并写补充表时才载入，摘要每次起跑都核，造的数上走过|不该再有载入失败|

会让整串停下的规矩在程序里：**哪一步没有正常结束，后面的就不起**。一颗花掉了会停；一颗在打开标签以前被拒，也会停，这种没有花掉，修好再起。停了先看有没有这一颗的 `ACCESS`。可用性检查没过不停程序。06 没过，看守停下来报，不起 07；`P all` 里 07 没过，看守只报，08 会接着自己起 parent41.py:148 [C126]。

## 四　每一处等待

|等什么|多久|到时怎样|等的时候花掉没有|
|---|---|---|---|
|父进程等子进程|没有上限，每 5 秒看一次|—|看哪一步|
|免标签那一遍|上次带刹车 9.28 小时；没有刹车、盘闲时，光读盘约 2.6 小时，是推算 [C155]|放行期 72 小时，从放行件里 `valid_from_ns` 那一刻算起（签字时填），要盖住这一遍和起 06 之前的等待|没有|
|同一个场景文件或标注文件读不出|隔 3 秒再读，最多 10 次，约 27 秒；整颗最多重试 60 次 labels41.py:183 [C175]|场景文件：拒绝，**花掉**。标注文件：停在 `stage_failed`，回 `stage` 会再读，还能救|**花掉了**|
|`HOLD` 等人|没有上限 seed41.py:218 [C176]|—|**花掉了**，标签在内存；机器不能重启|
|`HOLD` 自己写不出（盘满）|每 60 秒再试一次|—|花掉了；查看脚本用 8 报|
|盘不报错、只是一直不回来|没有上限，也不印东西；约 27 秒那一条只管报错的读|—|在读标签就**花掉了**，三种信号又都不理会，只能等|
|刹车文件在的时候|每读一个文件最多睡 60 秒，标签文件也算 ledger41.py:59 [C177]|接着读|看哪一步；所以起 06 前先看没有刹车|
|验收进程（每颗一次，合并一次）|没有上限，期间不印进度|没有结论：每颗停在 `acceptance_refused` seed41.py:321 [C123]；合并退出 1，可以再给|花掉了，主结果已封存|
|死后收尾要人时|不等，退出 10|回话放好后再给同一条命令|花掉了，主结果已封存|
|06 走完到 07 起跑|等会话看四处|—|06 已经花掉，这时没有标签开着|

## 五　和别人共用的东西

|东西|谁也在用|这次会怎样|靠什么挡|
|---|---|---|---|
|241 `/home` 那块盘|NDPNet；S5 在 12-24 11:37 以后已经不在 [C178]|读得慢，标签开着的时间变长；别人写满它，记录写不进|起跑前看读盘和空间；备用盘；不到 1 GB 时父进程自己说一句 parent41.py:98 [C179]，不到 5 GB 的提醒只在查看脚本里，会话在看的时候才有。空间没有人替我留|
|`/mnt/evo`：解释器、标签文件、备用目录都在上面 [C180]|别的任务|掉了：正在读标签就花掉；读完以后也不安全：解释器和 numpy 的库都在这块盘上，没装进内存的部分要用时读不到，进程可能当场结束，`F_product` 封存以前就丢这一颗；验收要起新进程，也会失败，要人|没有办法挡，看见就报|
|处理器|NDPNet 在 8、11、15、16、17、18、21、22|慢；子进程的优先级是最低一档 parent41.py:65 [C181]，同一个核上有别人的活就更慢|各用各的核；起跑前再看一眼有没有别人的编译或大活|
|内存|同上|不够就不起；开着标签时被系统结束就花掉|24 GB 余量；但它管不到拟合自己那条 12 GB 的上限（第 31 步）|
|别的目录里的输入。`/home/thsxw` 下九个：`mtr_womd_first_read_4`、`mtr_womd_label_free_4`、`cl1341_mtr_ledgers_from139_20261223`、06 的三处旧账本 `cl1284_mtr06_gpu0`、`cl1286_mtr06_gpu0`、`MT_CL1330_ORDER_HIGH_06` [C182]、`mtr_formal_241`、`cl436_womd_reader`、`cl131`。`/mnt/evo/thsxw` 下三个：`womd_eval`、`womd_probe`、`unitraj_av2_v1`|没有人在用，但有几个名字像用完了的|没开标签时连清单一起被清掉：没起的那几颗和合并都拒，不花。**只清掉分片、清单还在的：起跑不会发现** release41.py:20 [C183]**，标签打开以后才停**。停在 `stage_failed`，不要回 `end`；趁进程活着把原样的分片放回去再回 `stage`，还能救；放不回，这一颗才没了|看守说明第七节写了不能清；**别的会话不一定知道，请统筹照这份名单转一句：合并做完以前都不挪、不清**。每颗起跑前，会话另看一眼账本分片的个数和总大小|
|共用访问日志|所有会话|只加行，不冲突；程序不读它，别人加行不影响|—|

## 六　造的数和真配置不一样的地方

|真的|造的|后果落在|
|---|---|---|
|场景文件由转换程序写出|自己造的场景，模型输入由它用 MTR 原来的输入程序算出；整链的 60 个是普通字典，另有一个带 `ScenarioDescription` 类的单独试过|二-2、二-3、二-4|
|标签文件在 `/mnt/evo`，那块盘的快慢没有量过 [C184]|几十个小文件|二-7|
|三颗的可用性检查不知道过不过|241 的 60 窗里 06、07 过，08 没过；真账本预跑里三颗全过|二-12|
|账本在盘上，每颗连重读约 170 GB|241 上都是现造在内存里；真账本预跑读盘但不落盘|二-14、二-24|
|误差有长尾，小格子由标签决定|真账本预跑：固定的比例；60 窗和第一版全规模：随机的长尾误差，但预测也是造的|二-9、二-11、二-18|
|容差两格还没签|预跑用 1e-8 和 1e-10|毫米那一格：第 12 步按签的十分之一先试，太紧就在那里被拒，不花，要重签；第 31 步才拒，只有真值下的差比替身真值下大十倍以上时才会；合并时还要再用一次，免标签那一遍走不到。特征那一格：第 11 步按签的原值核，不花|
|登记页、签字、批示是真文件|造的文件，或本机用真登记页加假批示|第 5 步，不花|

## 七　一颗在哪里算用过

|停在哪里|盘上有什么|哪几颗算用过|还能不能再跑|
|---|---|---|---|
|`check`、`prelabel`，或 06 起跑被拒|没有 `ACCESS_20261006` parent41.py:130 [C139]|没有|能；放行件不变就用同一条命令；放行件要改或过了期，就重签；运行目录已经建了的，还要换目录、重跑免标签那一遍|
|写 `ACCESS` 时盘坏|改名成 `.unfinished_1` 的半份 store41.py:110 [C185]，`ACCESS` 本名不在|没有|能。若连改名也失败，或刚建好文件机器就断了，本名还在：标签没开，但程序当成花掉了，要负责人裁定|
|06 停在 `HOLD`，进程活着，`F_product` 没封|有 `ACCESS`|06|先看停在哪里。`stage_failed` 而且给了 `stage` 的：修好原因回 `stage`。`records_open` 的：腾出盘回 `finish`。这两种多半还能保住；核对不过的（第 31 步第 4 种）、标注格式读不通的（第 29 步）、记录算不出来的（第 32 步），再回也一样，报负责人，定下来以前不回 `end`。只给 `end` 的已经没了。**不要关进程，不要重启机器**|
|06 没封 `F_product` 就回了 `end`，或进程死在这之前|有 `ACCESS`，没有 `F_product` parent41.py:134 [C140]|06|06 不能；07、08 在这份放行件下起不来，要负责人另行裁定|
|06 已封存 `F_product`，还没交接|有 `F_product`|06，主结果在|进程没了以后，只给这一颗自己的命令，它只收尾 parent41.py:130 [C139]；不给 `P all`。有没封存、缺或变了的，还要负责人的 `accept`。进程还在时这条命令会被拒，等它自己走|
|06 交接，07 起跑被拒|没有 `ACCESS_20261007` parent41.py:130 [C139]|06|07、08 能，原因去掉以后同一条命令|
|07 花掉没保住|同 06|06、07|08 起不来；06 的记录在，合并要三份交接，合不成，要另行裁定|
|三颗都交接，合并退出 10 或 1|三份 `HANDED`|三颗|合并能反复给，不碰标签；原因在封存的记录里的，再给还是一样|

## 八　放行前仍开着的

1. **放行草稿空着八格**：放行期两格、科学锁两格、负责人批示两格、容差两格 [C186]。放行期 72 小时已定 [C187]；容差等主线总表 [C188]。
2. **要一句话我才能查的四件**，都不碰标签内容，都在第二节：转换程序怎么写的场景文件（2、3）；241 上解释器取不取得到转换程序写进场景的那几个类（2）；Wayformer 首读的退出记录和资格回执里的三个数（5）；标签文件的大小和修改时间还是不是当初的（6）。241 的三处设置（27）可以在同一次只读里看完。
3. **要负责人先定的一句**：标签读全了、`F_product` 还没有，而第 31 步里任何一处核对反复不过时，怎么办（9）。第 30 步那一处碰不到。断在 F 封存以前还是以后，看查看脚本 `sealed:` 后面有没有 `F` [C189]。
4. **可以先补跑的**，都是造的数，都不碰标签：定稿程序全规模落盘、验收一颗（14）；三颗里只过一颗的合并（22）。要不要跑，由统筹定 [N04]。
5. 首读没有批。上面没有一条是在催放行。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_1317.txt | 7 | contains "从生产入口到最后一次写盘，每步一行"
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL01_20261224.md | 5d7e621925e712416f9a8272fc2a7273cc55c43284631725d59f3794d004dc5d
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | c652e29d1f930978fa3707bd6bc223b9c3be71cf438b1e2d37ae28866623b208
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md | 64a58789ad535e5573aa91eb15a6c00dd688739442e7c8fea6df9a33d99a3f94
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 520 | contains """"The process of the read is gone and its records are there. Nothing is computed;"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 27 | contains "prelabel rc 0"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 106 | contains "far.cv = [None if x is None else x + 100. for x in src.cv]"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\w19.txt | 18 | contains "60 windows: 31 cases with rc 0, none without"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\rehearsal\run41.py | 3 | contains "its shards are never on disk and all seeds pass"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b07_b08_look1.txt | 38 | contains "same rc 0 \| files=38 failed=0"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b12_watch.txt | 9 | contains "watch rc 0 \| checks=26 failed=0"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\programs.txt | 11 | contains "code/store41.py"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 1 | contains "a03 first step started"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 22 | contains "rights of files other than the release;"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 269 | contains "it lies on the PC; no program opens it"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 56 | contains "def environment():"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 141 | contains "rel = c.release(path, expected)"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 256 | contains "need([d['interpreter'][k] for k in ('path', 'python', 'numpy')]"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 307 | contains "need(tree(base) == set(d['code']), 'code_files')"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 312 | contains "'not_valid_now')"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 314 | contains "need(all(hashed(base / k) == pin for k, pin in d['code'].items()), 'code_digest')"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 323 | contains "'registration_page')"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 327 | contains "ATTACHED[d['labels']['kind']](d['labels'])"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\draft_check42.txt | 5 | contains "filled with dummies -> ACCEPTED mode real free False"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 44 | contains "os.rename(new, r.root)"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 36 | contains "'root_was_made_before')"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 147 | contains "'another_parent_is_running')"
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\run41_gen60_parents.txt | 06fe417ffa801da7d41e51e4de2c7cfb02ccc62432d8816cc3d886fd4eb8050d
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 125 | contains "c.available_gb() >= 6 * len(todo) + 4, 'memory')"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 126 | contains "codes = [finish(r, x) for x in"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 63 | contains "for name in ('seed41', 'joint41', 'check_records42', 'check_extra42'):"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 69 | contains "src.scenes == SCENES), 'roster')"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 74 | contains "src.histories()"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 76 | contains "labels41.attach(rel, src.files, seed, labels41.rows(src)).ready()"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 238 | contains "'label_source_absent')"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 239 | contains "with closed('label_proto'):"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b04.txt | 42 | contains "bindings and past accepted for windows 5858 of 5858"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 101 | contains "need(worst <= tol[1] and unequal == 0, 'second_context')"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 102 | contains "'N4_definition')"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 104 | contains "== doc['counts'][1], 'counts')"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 109 | contains "Nowhere(), (tol[0] / 10, tol[1]))"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 113 | contains "'stage_on_the_stand_in')"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\prelabel41.py | 120 | contains "c.whole(r.path('PRELABEL', seed), wire(out))"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 106 | contains "put(r.admin / ('EXIT_%s.json' % name)"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 155 | contains "'step_left_no_receipt')"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 77 | contains "start_new_session=True"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 559 | contains "alive = c.lock(c.Run(rel).admin / ('ALIVE_%d' % seed), 'seed_is_running')"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 140 | contains "need(not r.path('ACCESS', seed).exists(), 'attempt_consumed')"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 143 | contains "'prelabel_receipt')"
C50 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 146 | contains "need(c.free_gb(r.root) >= ROOM_GB, 'room_on_disk')"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 147 | contains "need(c.available_gb() >= MEMORY_GB or rel.mode == 'made-up', 'memory')"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 150 | contains "'roster_changed')"
C53 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 159 | contains "r.records(seed, spare).mkdir(mode=0o700, exist_ok=True)"
C54 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 407 | contains "jf=Journal(private,seed,'F',binding.F,binding.O,binding.index)"
C55 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\common41.py | 181 | contains "held[:] = truth()"
C56 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 62 | contains "self.source.ready()"
C57 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 63 | contains "need(self.seed != c.SEEDS[0] or time.time_ns() < doc['expires_ns'], 'not_valid_now')"
C58 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 66 | contains "signal.signal(getattr(signal, s), signal.SIG_IGN)"
C59 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 68 | contains "put(r.path('ACCESS', self.seed), wire(dict("
C60 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\store41.py | 123 | contains "sync(p.parent)"
C61 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\store41.py | 125 | contains "aside(p)"
C62 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 255 | contains "valid, y = self.again(self.window, r)"
C63 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 208 | contains "self.pauses -= 1"
C64 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 206 | contains "if k == self.TRIES or not self.pauses or isinstance(e, Refused) and str(e) != 'file_unreadable':"
C65 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 266 | contains "('stage', 'end') if self.truth.scanned is not None else ('end',)"
C66 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 269 | contains "need(scene['id'] == meta['scenario_id'] == sid"
C67 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 145 | contains "need(len(a) >= STEPS, 'label_time')"
C68 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 274 | contains "need(np.array_equal(c[0].astype(np.float32), r['center']), 'label_frame')"
C69 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 275 | contains "np.array_equal(ts[:21][seen[0]], h[0, seen[0], 32]), 'label_time')"
C70 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 284 | contains "need(off <= NEAR, 'label_frame')"
C71 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 286 | contains "need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(), 'label_window')"
C72 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 283 | contains "future_off_the_grid=self.fit['future_off_the_grid']"
C73 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 82 | contains "self.scanned = y"
C74 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\common41.py | 27 | contains "A line that cannot be written ends nothing."
C75 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\walk\judge\out\toy_labels_02.txt | 17 | contains "4b the note behind ACCESS cannot be begun"
C76 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 296 | contains "for data in framed(self.again(self.files.get, a['path'], a['sha256'])):"
C77 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 307 | contains "unresolved=len(good) - len(chosen) + len(bad))"
C78 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 117 | contains "f.write(b'\n' * torn + wire(dict(at=c.clock(), **n)))"
C79 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 111 | contains "label files not read to the end"
C80 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\answer41.py | 55 | contains "second_time_at_the_same_place_ask_the_owner"
C81 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 290 | contains "need(self.used == ['scan'], 'label_order')"
C82 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\labels_try42.txt | 126 | contains "the annotation file, asked for and noted: another digest once, then ordered again"
C83 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 417 | contains "fbase.append(jf.row(m,a,y,o,v))"
C84 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 424 | contains "receipts['F']=jf.close(binding.counts)"
C85 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\store41.py | 208 | contains "A record that is sealed stays. One whose log line failed goes back under the other name."
C86 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\statistics_core.py | 54 | contains "assert abs(vals[2]-float(np.maximum(maxima,0).mean()))<=1e-9"
C87 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\statistics_core.py | 7 | contains "C155.SEED_HEAD=(20261114,155)"
C88 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\walk\judge\out\toy01.txt | 28 | contains "largest gain 2.35e+05 mm, difference 5.82e-11 mm"
C89 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\native.py | 132 | contains "gate=lib.items.usability_gate(stats)"
C90 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 203 | contains "check(np.array_equal(observed.acted[key],reference['acted'][arm]))"
C91 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 216 | contains "np.all(np.abs(value-expected)<=eps))"
C92 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 433 | contains "need('F' in receipts and np.array_equal(np.asarray(fbase)[:,0],err))"
C93 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 274 | contains "ref['W3']=check_train("
C94 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\independent.py | 277 | contains "check(list(donor_draws(keys,lex,j0,speeds,seed))==result.placebo[1])"
C95 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\dual.py | 24 | contains "for x,y in ((w3,t),(w4,n6-b),(w2,s-n6),(w1,s-b),(w1,w4+w2),(b+w4,n6),"
C96 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\cl298_core.py | 64 | contains "if g is not None and g > RSS_LIMIT_GB:"
C97 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\cl298_core.py | 54 | contains "if line.startswith('VmRSS:'):"
C98 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\common41.py | 40 | contains "where=where[-12:])"
C99 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 441 | contains "keep(out,private,'F_product',lambda:product_record(out,draws))"
C100 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 158 | contains """"Two tries, each under a name not used before in this process. True: it is sealed.""""
C101 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 287 | contains "self.finish(out, spare=bool(self.r.spare) and tries % 2 == 1)"
C102 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 165 | contains "out.unrecorded[name]=type(e).__name__"
C103 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\walk\last\steps_to_32\toy_steps_to_32_run01.txt | 1 | contains "1a: no memory while the record is formed, five times, then there is"
C104 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\joint.py | 20 | contains "if not m or not den:return out"
C105 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\walk\last\steps_to_32\toy_steps_to_32_run01.txt | 23 | contains "5: the main disk refuses all writes from F_product on"
C106 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 163 | contains "k = 1 + sum(p.name.startswith(kind + '_')"
C107 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\walk\judge\records\toy09_run01.txt | 4 | contains "F_product is sealed as F_product_3 \| open [] \|"
C108 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\state25_damaged.txt | 4 | contains "F_product damaged: refused, no state is made"
C109 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 444 | contains "keep(out,private,'F_decision',lambda:decision42.record(out,z,scored))"
C110 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 445 | contains "analyses(out,held,draws,THREE)"
C111 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 195 | contains "S_choice=z.fit.s_choice)"
C112 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 449 | contains "if not passed or cert is None:"
C113 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 477 | contains "receipts['C']=jc.close(binding.counts)"
C114 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 489 | contains "keep(out,private,'C_product',lambda:certificate_record(out))"
C115 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 188 | contains "c.whole(self.r.path('STATE', self.seed, self.notes), wire(self.state(out)))"
C116 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 293 | contains "x = self.wait('records_open'"
C117 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 273 | contains "self.told_apart(a for f in broken for a in unlike(sealed([f]), sealed(self.folders)))"
C118 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 299 | contains "x = self.wait('F_differs', ('accept', 'end'), fault=dict(cause, category=apart)"
C119 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 380 | contains "return None, None, None"
C120 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\store41.py | 196 | contains "self.log(dict(event='sealed', arm=self.arm, sha256=token, bytes=n))"
C121 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 247 | contains "if gives_back(was, now) and not new.failure:"
C122 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 126 | contains "p = subprocess.run([sys.executable, '-B', '-s', str(c.HERE / 'check_records42.py'), *map(str, folders)], capture_output=True)"
C123 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 321 | contains "x = self.wait('acceptance_refused'"
C124 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 336 | contains "self.wait('receipt_not_written', ('finish',), fault=c.fault(e))"
C125 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 156 | contains "c.say(step=what, state='complete')"
C126 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 148 | contains "for name in STEPS if what == 'all' else (what,):"
C127 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 312 | contains "need(begun or type(now_ns) is int and d['valid_from_ns'] <= now_ns < d['expires_ns'], 'not_valid_now')"
C128 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 145 | contains "need(read_json(r.path('HANDED', s))['release'] == rel.sha, 'order_of_seeds')"
C129 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 34 | contains "parts = {s: staged.restore(x['handed']"
C130 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 35 | contains "result = staged.combined(parts, src.ids, draws, src.index)"
C131 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\gain20.py | 40 | contains "same(x-y,d,eps)"
C132 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\fitted24.py | 34 | contains "g.same(d,fsum(points.values())/len(passed),max(products[s].duals[2] for s in passed))"
C133 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\staged_r11.py | 516 | contains "need(report['passers']==ok and report['Delta']==d"
C134 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 36 | contains "staged.beside(result, parts, src.ids)"
C135 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 41 | contains "rc, note, pins = sink.finish("
C136 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 43 | contains "p = subprocess.run([sys.executable, '-B', '-s', str(c.HERE / 'check_extra42.py'), str(folder)] + ["
C137 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 50 | contains "return 0 if p.returncode in (0, 2, 3) else 1"
C138 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 45 | contains "c.whole(r.path('JOINT', 'step', k), wire(dict(release=rel.sha"
C139 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 130 | contains "begun = r.path('ACCESS', int(name)).exists()"
C140 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 134 | contains "'spare_disk_absent' if r.spare and not r.records(int(name), True).is_dir() else 'attempt_consumed')"
C141 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 527 | contains "rc, judged = acceptance(r, seed, x['folders']), 'none'"
C142 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 465 | contains "# given again for C, whole, and gone before its first STATE"
C143 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 129 | contains "return finish(r, start(r, 'joint', 'joint41.py', *args))"
C144 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 248 | contains "def scan(self"
C145 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 25 | contains "RELEASE = '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'"
C146 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL01_20261224.md | 32 | contains "DenseTNT 首读在 241 上用同一解释器读过同一批场景，跑完"
C147 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 117 | contains "class Scene(pickle.Unpickler):"
C148 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 120 | contains "scene = pickle.loads(bound_bytes(p,h))"
C149 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 168 | contains "need(sys.flags.isolated and sys.dont_write_bytecode and __debug__)"
C150 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\walk\judge\out\toy_labels_02.txt | 9 | contains "3a top of the package loads (True), the submodule of a second class does not"
C151 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 84 | contains "labels scanned"
C152 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\labels_try42.txt | 76 | contains "unreadable, no pause left"
C153 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\dress_numbers.txt | 22 | contains "largest of all three: fits 1.5e-11 mm"
C154 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\unit_numbers.txt | 6 | contains "1e-7 over the largest bare number of the N6 threshold: 13634"
C155 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\time_numbers.txt | 17 | contains "EXTRAPOLATED at 94 MB/s with nobody else on the disk"
C156 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\projection39.py | 147 | contains "raise ArithmeticError('remainder bound failure')"
C157 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\run41_lasting.txt | 45 | contains "acceptance of the records"
C158 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\dress42_same.txt | 1 | contains "the same names of records, each seed with these"
C159 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\run41_no_C.txt | 106 | contains "checks=25 failed=0"
C160 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 77 | contains "start_new_session=True, **(dict(preexec_fn=limits) if POSIX else {}))"
C161 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\time_numbers.txt | 13 | contains "a03 20261006_01 seconds 1550 peak_mb 5615"
C162 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\check_records42.py | 36 | contains "Tied to the seed by the header alone, not by value:"
C163 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\walk\judge\out\toy15c.txt | 5 | contains "raw IDs by hand"
C164 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 508 | contains """"What the joint step will do with this hand-over, tried before it is final: it opens no journal and no label.""""
C165 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 43 | contains "p = subprocess.run([sys.executable, '-B', '-s', str(c.HERE / 'check_extra42.py'), str(folder)]"
C166 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\cl298_core.py | 36 | contains "RSS_LIMIT_GB = 12.0"
C167 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\fit29\cl298_core.py | 247 | contains "_G = {'acts': acts, 'donor': donor,"
C168 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 266 | contains "windows=getattr(self.truth.source, 'wrong', {}))"
C169 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 291 | contains "a, keep, found, out = self.entry["
C170 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 567 | contains "s.wait('unexpected', ('end',), fault=c.fault(e))"
C171 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\common41.py | 207 | contains "def free_gb("
C172 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\store41.py | 105 | contains "def aside(p):"
C173 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\joint41.py | 24 | contains "(x['acceptance'] in (0, 3) or x['judged'] != 'none')"
C174 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 311 | contains "begun = os.path.lexists(root / 'admin' / ('ACCESS_%d.jsonl' % SEEDS[0]))"
C175 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 183 | contains "TRIES, PAUSE_S = 10, 3."
C176 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 218 | contains "time.sleep(self.r.doc['poll_seconds'])"
C177 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\ledger41.py | 59 | contains "sleep(min(60., max(0., n / 1e6 / rate - spent)))"
C178 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\time_numbers.txt | 8 | contains "no S5 was there from 2026-12-24 11:37:40 on"
C179 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 98 | contains "if not full and c.free_gb(r.root) < 1:"
C180 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | 1 | contains ""converted_root":"/mnt/evo/thsxw/womd_eval/formal_v1/converted""
C181 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 65 | contains "os.nice(19)"
C182 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | 1 | contains ""root":"/home/thsxw/cl1284_mtr06_gpu0/formal""
C183 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\release41.py | 20 | contains "tables behind the digests (ledger41 checks them) and whether every shard is there;"
C184 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | 1 | contains ""path":"/mnt/evo/thsxw/womd_probe/raw/causal_labels.tfrecord""
C185 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\store41.py | 110 | contains "os.rename(p, p.with_name('%s.unfinished_%d' % (p.name, k)))"
C186 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_OPEN_FIELDS_20261224.txt | 7 | contains "science/tolerance/0"
C187 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_1317.txt | 4 | contains "放行期 72 小时"
C188 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_1317.txt | 5 | contains "容差两格等主线总表定"
C189 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\look41.py | 145 | contains "sealed: %s%s"
N01 | nocode | 分级与范围说明
N02 | nocode | 三位读者核过的是本机上 MTR 输入构建、CL436 正式读取、Wayformer 首读三处的程序
N03 | nocode | 出自读稿代理对 CL436 与 Wayformer 两份记录的摘录，本人没有另开原件
N04 | nocode | 建议补跑的清单，不是对程序的断言
```
