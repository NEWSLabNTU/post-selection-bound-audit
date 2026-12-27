# MTR WOMD 首读：看守说明

Tier 1 - 若有错，停住时回错话，或 06 没过就起了 07、08；首读之前都能改正 [N01]。
Action: none

写于 2026-12-25 18:50，MTR WOMD（241）。第四版，代替 12-24 的第二版（第三版没有交付过） [C01]。改了两类：12-24 晚交付第六节乙列过的 12 处 [C02]；12-25 换程序带来的几处（合并那一步、三份另记的记录、程序文件夹）。依据是统筹 12-23 的派发和补充一 [C03][C04]。**首读没有批。** 批了以后，我的会话照这一份看守。

## 一、起跑之前和起跑次序

我的会话先在 241 上摆好这些，除写明路径的以外都在 `/home/thsxw/mtr_womd_first_read_run1/` 下，目录权限 0700 [N01]：

- 签过的放行件 `RELEASE.json`，权限 0600；
- `signed` 文件夹：登记页、签字件、解除科学锁的文件、更正件、首读批示；
- 程序文件夹 `/home/thsxw/mtr_womd_first_read_5/code`；
- `watch` 文件夹：`look41.py` 和 `answer41.py`。**这两个脚本绝不放进程序文件夹。** 那里多一个文件，之后每一次起跑都会被拒，包括 07、08 [C05]。

另外先建好备用目录 `/mnt/evo/thsxw/mtr_womd_first_read_run1_spare`，权限 0700。

第一次不许直接给 `all` [C06]。命令都在 241 的 tmux 里起。`<python>` 是放行件里的 `interpreter`，`<程序目录>` 是 `code_root`，`<运行目录>` 是 `root`，也就是 `/home/thsxw/mtr_womd_first_read_run1/root`；它由 `P prelabel` 建，之前没有。每条后面都接同一段，把父进程说的话留下来：

```
taskset -pc 9,10,12,13,14,19,20,23 $$
P() { <python> -B -s <程序目录>/parent41.py <放行件> <放行件的 SHA-256> "$1" 2>&1 | tee -a /home/thsxw/mtr_womd_first_read_run1/parent.txt; echo "$1 rc ${PIPESTATUS[0]}" | tee -a /home/thsxw/mtr_womd_first_read_run1/parent.txt; }
P check
P prelabel
P 20261006
（看第三节的四处，都过了才往下）
P all
```

第一句把这个 tmux 窗口绑到我这边的八个核，后面从这里起的都跟着它 [N01]。NDPNet 首读固定用 8、11、15、16、17、18、21、22 号核，S5 在 0、1、3 号核，都不去占。查看脚本和回话脚本也一样，命令前面加 `taskset -c 9,10,12,13,14,19,20,23`。起跑以后看一次父进程和这一颗的 `taskset -cp`，不对就报。窗口不在了，就开新窗口，先把上面头两行再给一遍，用 `taskset -cp $$` 读回，对了再给别的命令。

**每给一条，先看 `parent.txt` 的末尾** [C05]。写着这一步 `started`，才算起来了；写着 `refused`，或者 `rc` 不是 0，就是有事，马上报。给了一分钟以后，查看脚本仍说 `no step is running`，也是有事，哪怕它的退出码是 0。

起 `20261006` 之前先看七件事：

- 放行期还没有过，而且离到期还有富余；不够就先问负责人，不起。过了期 06 会被拒，不花标签，但要重签放行件、换运行目录、把免标签那一遍重跑 [C07]。**给 `P prelabel` 之前也先看一次：** 剩下的期限要盖得住这一遍（上次用了 9.28 小时）和起 06 之前的等待，不够就先不起，问负责人。
- 241 上还有没有别人在大量读写 `/mnt/evo` 或 `/home` 那两块盘。场景文件、标注文件和解释器在 `/mnt/evo`，开标签以后先读它；账本在 `/home`，接着读。标签开着的那一段越短越好，读盘慢就会拖长。有别人在大量读写时，先问负责人 [N01]。
- 运行目录和备用目录所在的盘，剩余空间各不少于 20 GB；空着的内存不少于 24 GB。
- 处理器有没有被别人的编译占满（看 `uptime`，241 是 24 核）。占满就先问负责人，不赶着起 [N01]。
- 账本分片还在：看一次各账本分片的个数和总大小，跟上一次记下的比。程序每次起跑只核清单，**不核分片**；分片被清掉，要到标签打开以后才停 release41.py:20 [C08]。给 `P all` 之前再看一次。
- 环境里没有 `FIRST_READ_PACE` 这个名字。它是给免标签预跑用的刹车，正式读取不用 [C09]。
- 共用访问日志里已经写好“开始”那一行，见第六节。

## 二、怎么看

查看脚本只读运行目录的 `admin` 和 `orders`、备用盘上的封存日志、剩余空间和进程表。不开记录、账本、标签，也不写东西 [C10]：

```
<python> -B -s look41.py <运行目录> [<停留秒数> [all] [<负责人已经裁定过的种子> ...]]
```

|退出码|意思|
|---|---|
|0|脚本没有看到要报的事。**不等于程序在往前走**，见下面|
|3|程序停住等人（有 `HOLD`，还没有回话）[C10]|
|8|有一颗还没交接，而盘快满了：`F_product` 封存之前不到 5 GB，封存之后不到 1 GB。这时连 `HOLD` 都可能写不出来|
|5|有一步没有 `EXIT`，进程也不在，那一颗又没有交接 [C10]|
|4|有一步结束了，退出码不是 0|
|7|有一颗交接了，但第三节的四处不全过|
|6|只在给了 `all` 时：整串在两步之间停了，没有步在跑，父进程也不在。原因写在 `parent.txt` 的末尾 [C10]|

同时有几样时，退出码是表里靠前的那一个，其余的印在末行。

**退出码不是 0，或者看到 `HOLD`，都算有事，马上报。** 表里没有的退出码分两种：ssh 自己没连上，照本节末尾办；连上了却是别的码，是查看脚本出错（例如给错了文件夹），也要报，不能当成“下次再看” [C10]。

命令后面的两样东西什么时候加：

- 起的是 `P all`，就加 `all` [C10]。
- 7 会一直在。报过以后，负责人对那一颗说了话，就把它的种子号加在后面，例如 `look41.py <运行目录> 540 all 20261006`。不加的话，脚本每次都立刻带着 7 回来，下一颗就没法连着看。负责人没说话之前不加 [C10]。

**退出码 0 时也要看两样。** 主盘写不进而空间看着够时，`HOLD` 写不出来，脚本照样给 0 [C10]。所以 `sealed:` 里 `F_product` 后面带 3 或更大的号，或者进程还在而一小时没有新封存的，马上报。报了不等于出错，不给任何命令。主盘能写以后约一分钟 `HOLD` 才出来，照它给的词回。

**已经报过、还在的事，不重报。** 7、等负责人的 3、8、结束了的 4，在处理完之前，脚本每次都会立刻带着它们回来。这时把停留秒数改成 0，每分钟看一次，只报新出来的。新的停点（3）排在最前，不会被盖住。这样一直看到正在跑的那一颗 `F_product` 封存，之后每半小时看一次 [C10]。

看多密：

- **从 `P 20261006` 起跑，一直看到 `F_product_20261006` 封存，中间不断。** 07、08 也一样，从那一颗的 `START` 算起。开标签在起跑以后几分钟，脚本不会专门报，所以不能等开了再看 [C07]。
- 停留秒数给 540。脚本每 5 秒看一次，有事、封存、有一步结束或到时间就回来；回来立刻接上下一次。需要连着看的时候，它会印 `WATCH WITHOUT A BREAK`。
- 其余时候，每步开始和结束看一次，中间最多隔半小时。
- **给了 `P all` 以后例外：** 07 的 `F_product` 封存以后也接着连看，不隔半小时，因为 07 一走完，08 自己就起 [C05]。一直看到 08 的 `F_product` 封存。

每颗开过标签以后，脚本多印一行：标签文件读完没有、又要过几次。标注文件没读成时，这一行也写“没有读完”，所以**标签读全没有，看 `HOLD` 给不给 `stage`**。场景文件全部读完，再多印一行：锚点以后时间不在格子上的窗有几个。盘偶然读不出时在同一进程里再读一遍，算同一次访问 [C11]；每再要一次，程序当场记一行，进程中途没了也看得到。场景文件的摘要不对，那一窗不再试，其余各窗看完才拒绝；标注文件的摘要不对，当场拒绝。每个文件最多读 10 次，整颗合起来最多重试 60 次 labels41.py:188 [C12]。

**连不上 241：** 报一次“连不上”，隔 5 分钟再试，不连着试。程序若在算，会自己继续；若停在 `HOLD`，它会一直等着，连不上多久就停多久。**一连上，第一件事就是看一次**，有没回话的 `HOLD` 就照第四节办。

## 三、读完先看这四处

退出码 0 不等于过了可用性检查 [C13]。查看脚本会把四处逐条印出来，每颗都印：

|看哪里|要是|
|---|---|
|`admin` 里这一颗最后一份 `EXIT` 文件|`rc` 是 0|
|这一颗最后一份 `CHECK` 文件，`out` 那一栏的第一行|写着 `gate passed`|
|同一份 `CHECK` 文件，`out` 那一栏的末行|`F ACCEPTED, C accepted`|
|`HANDED_<种子>.json`|`acceptance` 是 0，`judged` 是 `none`，`open` 是空的 [C10]|

**另有三份记录不进这四处：`F_decision`、`F_gain`、`F_pick`。** 它们不进主表、补充表和合并；`F_decision` 供读后按投影分档的那张表用。`F_gain`、`F_pick` 缺了、坏了都不拦这一颗 check_records42.py:745 [C14]；`F_decision` 缺了不拦，在而不对，照别的记录一样拒收。查看脚本印这几种情形：缺了（`is absent`；后面写着 `but it was sealed once` 的，是封存过，在这一颗的别的文件夹里或备用盘上；读取期间只记下，不去翻）、不能用（`is NOT TO BE USED`）；`F_gain`、`F_pick` 还有三种：整段重算以后与先前的不同（`came out otherwise`；同一份又坏了的，只写现在两段的文件不一样）、封存以后坏了或没了（`was damaged or is gone`）、没有日志行（`has no line in the log`）。都带着 `TELL THE OWNER, no reason to stop`；只有一种例外：`F_decision` 封存过又没了，而这一颗还没有交接，写的是 `a closing would wait for his word`，补交接时要负责人说一句。它们不算有事，不停，但在起下一颗之前报给负责人。只印名字，不印原因，因为原因可能说出标签的事；原因写在 `CHECK` 里，三颗都读完以前不去翻 [C10]。

**06 有一处不是，就停下报负责人。** 07、08 不起，也不去翻逐窗记录找原因。

**`P all` 里 07 有一处不是：** 报负责人。只要 07 的退出码是 0，父进程就会自己接着起 08，这时 08 照跑、照看，不去停它 [C05]。

一种例外：父进程中途没了，而那一颗自己走完了，就不会有 `EXIT` 文件。脚本会写明，并按“四处不全过”报出来。其余三处都过的话，算不算过，请负责人说一句 [C10]。

**合并：** 08 之后，`P all` 自己做合并（`joint`）。它不读标签，失败了什么也没有花掉，不照第五节办 [C15]。查看脚本会印出它的验收结果。

- `rc` 是 0：全部走完，看守结束 [C15]。
- `rc` 是 1：合并验收没有收下。先看最后一份 `JOINT_step_` 里的 `status`、`note`、`supplement` 和 `out`，照下面分，都马上报 joint41.py:51 [C16]：
  - 点名的都是负责人放行过的那几份：再给一次也一样，不是新故障。只放行过不带 C 的，合并应该是 0。
  - 写着 `supplement`：补充表没有算成，主表已经写好，`out` 只点名补充表。`supplement` 那一栏写着错在哪个文件、哪一行 joint41.py:42 [C17]。原因是盘或内存的，去掉以后再给一次 `P joint`；由数据引起的，再给也一样，由负责人写一句收下主表。
  - `status` 是 4 或 6：主表没有写出来 [C18]。去掉盘或内存的原因，再给一次 `P joint`。
  - 别的，或者三颗都没有放行过：新故障。
- `rc` 是 10：没有写成。先报，查明以后可以再给 `P joint` [C15]。

## 四、停住时谁回话

|词|谁回|怎么回|
|---|---|---|
|`stage`|我的会话|先看 `fault`，原因去掉了就回，事后报。标注文件、读账本、拟合停下来都叫 `stage_failed`，**合起来只能回一次** answer41.py:55 [C19]，再停就报负责人，不回 `end`。**标签文件的摘要不对而停下的，一次也不回**，等负责人本人定（这一条是我加的，派发和补充一里没有）[C20]|
|`finish`|我的会话|先看 `unrecorded`，盘和内存好了就回，事后报。还缺就再回一次：第一次写原来那块盘，第二次才写备用盘。两次以后还缺，先报负责人（后半句是我加的：有分析要重算时，每回一次要再读一遍账本）|
|`check`|我的会话|立即回，事后报。只回一次。再停时，仍说有东西不对，由负责人回 `accept` 或 `end`；仍没有结论，由负责人说要不要再 `check` [N01]|
|`accept`|负责人本人|包括补交接那一份回话|
|`end`|负责人本人|包括只给 `end` 一个词的那种停法。**`F_product` 没有封存，而 `HOLD` 给了 `stage` 或 `finish` 时，谁都不回 `end`。** 一回，进程就退出，标签只在它的内存里，这一颗就花掉 seed41.py:270 [C21]。我的会话不写请负责人回 `end` 的句子，只报断在哪里、能不能修，进程留着，等负责人定|

**剩余空间不到 5 GB 时，哪个词都不回，先报负责人**（也是我加的）。盘满时回 `stage` 会再停一次，而我的会话同一处只有一次。腾地方由负责人定，我的会话不删任何文件。查看脚本会写明不要回，回话脚本也会拒绝 [C10][C20]。

停在哪里，先看什么。查看脚本把 `HOLD` 里这几栏都印出来：

|`HOLD` 里写的|给哪些词|回话之前先看|
|---|---|---|
|`stage_failed` [C07]|`stage`、`end`；标签没读全时只有 `end`|`fault` 写的是程序断在哪个文件、哪一行，不是哪个标签文件。被拒的窗有几个、是哪一种，写在 `windows`。只给 `end`，说明标签没有读全，**这一颗已经花掉**，直接报负责人。查看脚本在 `stage` 旁边写着 `ONLY THE OWNER`，说明标注文件的字节不对：回 `stage` 等于把它再读一遍，只有负责人能回。<br>其余照 `fault`：<br>`file_unreadable`、`OSError`、`MemoryError`：等盘或内存好了，我的会话回。<br>`file_digest`、`file_changed`，`where` 里没有 `labels41.py`：是账本分片，先报，放回原样的分片再回。<br>`ResourceStop`：拟合超过自己 12 GB 的上限，回一次，再停就报。<br>`annotation_record`、`label_order`，或者 `category` 是 `none` 而 `kind` 是 `ValueError`、`AssertionError`：标注格式读不通，或两套拟合对不上，不回，先报|
|`records_open` [C07]|`finish`、`accept`、`end`|`open` 写着缺哪几份。没有 `accept`，说明缺的是 `F_product`，不能放行。<br>`unrecorded` 记着每次没写成的原因，看缺的那一份号最大的那个词：`OSError`、`PermissionError`、`FileNotFoundError`、`TimeoutError`、`Refused` 是盘，`MemoryError` 是内存，好了以后回 `finish` 有用；`ValueError` 一类，再回也没有用，先报。缺的那一份不在 `unrecorded` 里，是那项分析没有算成，回一次，还缺就报。<br>`F_decision`、`F_gain`、`F_pick` 不在 `open` 里，也不会单独停下来等人。停在这里时顺便看最后一份 `STATE_` 的 `handed.receipts` 里有没有它们，后面带号的也算；没有，原因又是盘或内存，回 `finish` 时程序会跟着再试，这是惟一能补的机会。<br>**负责人回了 `accept`，后面还会再停一次**，停在 `acceptance_refused`，因为验收会点名缺的那份。那一次照 `acceptance_refused` 那一行先回一次 `check`，它一定还会再停；再停时请负责人另说一句|
|`C_failed` [C07]|`stage`、`accept`|写着 `counts` 时，那一句说的是回 `accept` 会放行哪一份 F：`sealed first` 是先封存的，`given again` 是重算的；都不带 C。**到底是哪一段，看查看脚本印的 `accept hands over what lies in:`，报的时候把文件夹名一起报**：整段重算过两次时，`given again` 一句话分不出是哪一次 look41.py:191 [C22] seed41.py:232 [C23]。`fault` 里的 `category`、`kind`、`word`，有哪个看哪个；第二次停时原因也可能写在 `records`。`file_digest` 是账本的字节不对，重算多半没有用，报的时候写明|
|`F_differs` [C07]|`accept`、`end`|重算出来的 F 和先前封存的不同，或者封存的那份当时读不出来，写出来一样。报之前先看 `STORE_` 文件里 `differs` 点名的那一份，比两次封存的摘要，备用盘上另有一份 `STORE_`，一起看：同名而摘要相同，是当时读错；同名而摘要不同，是真的不同；两次名字不一样的比不出来，照实报。只有 `F_gain`、`F_pick` 不同时，程序不停在这里，名字只写进 `differs` seed41.py:410 [C24]；`F_decision` 不同，照登记的各份一样停。停在这里时，我的会话一个字也不回，把 `differs` 写的几份和 `counts` 那一句报给负责人。**`counts` 说的是回 `accept` 会放行哪一份 F**：在 C 停下以后，写着 `without C`，不带 C，是先封存的还是重算的看那一句；在 `stage_failed` 以后，是重算的那份，C 有没有要接着看：C 断了，后面会再停在 `C_failed`；可用性检查没过，本来就不跑 C，不会再停，四处会显示没过。`fault` 写着 `F_not_compared` 时，是盘读不出来、没比成，不是真的不同|
|`acceptance_refused` [C07]|`check`、`accept`、`end`；验收没跑出结论时没有 `accept`|第一次停：先回 `check`，再报。第二次停：把 `CHECK` 文件里是哪一份、哪一条不符报给负责人，等他本人回|
|`receipt_not_written` [C07]|`finish`|剩余空间|
|`unexpected` [C07]|`end`|报负责人，附上查看脚本里 `sealed:` 那一行有没有 `F_product`|

回话用脚本放，不手写。它会拒绝：`HOLD` 没有给的词；我的会话在同一处第二次回 `stage` 或 `check`；标签文件的摘要被拒以后，我的会话回 `stage`；空间不到 5 GB 时，我的会话回任何一个词；没有负责人原话的 `accept` 和 `end`；原话里有“不、别、先”，或者有两个英文词；同一份原话用第二次 [C20]。**放之前先不带秒数看一次，那份 `HOLD` 还印着才放。** 它报 `FileExistsError`，说明那里已经有一份回话，不改它，报负责人。

```
<python> -B -s answer41.py <运行目录> HOLD_<种子>_<序号>.json stage|finish|check session
<python> -B -s answer41.py <运行目录> HOLD_<种子>_<序号>.json <词> owner <存着负责人原话的文件>
<python> -B -s answer41.py <运行目录> STATE_<种子>_<序号>.json accept owner <存着负责人原话的文件>
```

**负责人的话要这样写：** 完整的种子号，加英文词，例如“20261006 accept”。只写“accept”或“06 accept”，脚本都不收。报停的时候，我的会话把要回的那句整句写好，请负责人照发。原话照抄进文件，前面只加一行收到的时间，别的一个字也不添。**每一次停都要负责人另说一句**，上一次的不能接着用。

- C 停下时，`F_product` 和 F 的几份主要记录已经封存，等人不会丢主结果 [C07]。
- 程序停在 `HOLD` 时，标签还在它的内存里。不要结束它，也不要重启机器。
- 回 `stage` 是把整段从头算一遍，不只是重算 C：F 的账本读两遍，C 和两本顺序对照各一遍，合起来每颗约 170 GB。标签从内存里拿，不再打开文件。

## 五、进程死了

查看脚本退出码 5，或者 4 而那一颗没有交接。先报负责人，再看有没有 `ACCESS_<种子>.jsonl`，查看脚本会直接写出是哪一种 [C10]：

- **没有这份文件：** 标签没有开过，什么也没花掉。要不要再起，等负责人说。
- **有这份文件：** 我的会话立即给一次这一颗自己的命令，例如 `P 20261006`，不给 `P all`。这一次不会再开标签，也不重算，只把已封存的收尾 [C05]。结果看 `parent.txt` 和查看脚本里 `it said` 那几行：

|它说|意思|接着做|
|---|---|---|
|`complete`|已经补上交接|看第三节的四处|
|`attempt_consumed` 或 `nothing_to_close`|`F_product` 没有封存，**这一颗花掉了**|只报，不重读；后面的不起，等负责人定 [C05]|
|`a person may let it through`|有东西缺或不符，要负责人放行|按下面的次序|
|`acceptance_gave_no_verdict`|验收没跑出结论|同一条命令再给一次；还是这句就报负责人|
|`seed_is_running`|那个进程其实还在|不动它，接着看|
|`spare_disk_absent`、`folder_absent`，或 `the spare disk is not there`|备用盘不在，封存的几份可能在那块盘上。解释器也在那块盘上，所以更可能是三个脚本都起不来|报负责人，等盘回来再给同一条命令|
|别的任何一句，例如 `records_changed`|没有补上|报负责人，附原句，不再给 [C05]|

负责人放行的次序不能反，因为收尾那一步可能新写一份 `STATE`，而回话只收一次：

1. 先给那一颗的命令，让它问出来；
2. 负责人说“20261006 accept”，用第三种写法放在**最后一份** `STATE` 上；
3. 同一条命令再给一次。

没有先问就放，回话脚本会拒绝 [C20]。

**从第 2 步到补上交接，这一颗的记录文件一份都不动**，也不把别的文件夹里的同名记录拷过来（拷了，收尾会说 `records_changed`，或者换一段交接）。负责人那句话认的是那一份 `STATE` 的摘要；文件一变，程序会另写一份 `STATE`，那句话就作废，要请负责人再说一句。`F_gain`、`F_pick` 平时不拦交接，这里也一样会让那句话作废 seed41.py:28 [C25]。

**父进程没了，而这一颗的进程还在**（查看脚本写 `the parent: not there`，那一步写 `there`）：不给任何命令，接着看，停住照样回话 [C07]。等它自己走完，再看第三节。

**免标签那一遍也一样：** 窗口没了，三个进程自己会走完。查看脚本还写着它们 `there` 时，不再给 `P prelabel`，那会另起三个 [C05]。都走完以后再给一次，它说 `already done`、`rc` 是 0，才往下。

**收尾以后接着起：** 四处都过了，或者负责人已经放行这一颗，而父进程不在，就再给一次 `P all`。做过的会跳过，接着起下一颗和合并 [C05]。查看脚本后面带上 `all` 和已经裁定的种子号。

负责人回过 `end` 的那一颗，`F_product` 已经封存的话，也照这一节收尾。

## 六、共用访问日志

由我的会话写，程序不写 [C26]。文件是 `T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md`，只加行，不改旧行。每行一条 JSON，样子照同一个文件里 AutoBot 多目标读取的那两行，第 77、78 行 [N02]。

- **开始前一条，三颗共用：** 时间、用途、主机、运行目录、窗数、放行件的摘要、程序清单的摘要、负责人批示的摘要、允许开标签的次数；另加主机的换页开没开、负载、剩余空间、空着的内存。
- **每颗结束后一条，花掉或停了的也写：** 时间、种子、退出码、结局、开标签的次数、标签文件又要过几次（`admin\ACCESS_<种子>.jsonl` 最后一行的 `read_again`，回 `stage` 引起的重读也算在内）、锚点以后时间不在格子上的窗数（查看脚本印的那个数，标签没有读全就写没有 [C10]）、这份 `ACCESS` 文件的摘要、`HANDED` 文件的摘要、放行件的摘要。不写任何读数。

结局只有四种写法：交接了；停了，还能收尾；花掉了（`ACCESS` 在，`F_product` 没有封存）；没有开标签 [N01]。

时间从时钟读，摘要从刚返回的输出里抄。`ACCESS` 和 `HANDED` 的摘要没有程序印，进程结束以后自己算一次再抄 [C10]；没有 `HANDED` 就写“没有”。`ACCESS` 最后一行和 `.out` 里的次数对不上，或者盘满过，又要过几次写“至少”。

## 七、不做的事

- 不看、不抄、不外发任何读数。`records`、`joint` 和备用目录都当标签看待，读取期间不打开里面的文件。`CHECK` 说没有 `F_decision`、`F_gain` 或 `F_pick`，是说交接出去的文件夹里没有。先看查看脚本 `sealed:` 那一行有没有这个名字：有，就在先前那一段的文件夹里，只记下，不去翻；没有，就是没有写成，那时已经补不了，照记这一颗缺这一份。`F_gain` 和 `F_pick` 由标签算出来，保护级别与标签相同，不出 241 [N01]。
- 06 开过标签以后，不另发放行件，不换运行目录。
- 不结束正在跑的进程，不重启机器，不删任何文件。放行件里写到的文件夹，合并做完以前都不能挪、不能清，名字像用完了的也在内，一共 12 个 release41.py:20 [C08]。`/home/thsxw` 下九个：`mtr_womd_first_read_5`、`mtr_womd_label_free_4`、`cl1341_mtr_ledgers_from139_20261223`、`cl1284_mtr06_gpu0`、`cl1286_mtr06_gpu0`、`MT_CL1330_ORDER_HIGH_06`、`mtr_formal_241`、`cl436_womd_reader`、`cl131`。`/mnt/evo/thsxw` 下三个：`womd_eval`、`womd_probe`、`unitraj_av2_v1`。
- 哪一颗花掉了，只报，不重读；后面的不起，等负责人定。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md | 64a58789ad535e5573aa91eb15a6c00dd688739442e7c8fea6df9a33d99a3f94
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | d690689051cd5f1139a916c408bc0589c7d7685bfc4a4ef6b829d333edefe19b
C03 | sha | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 8326dc288b175cd50c537676748637dddf7e7d9ce2b2678bb3fa7e0432c9a3ff
C04 | sha | T5\cl1341_mtr_first_read_prep\SUPP01_MTR_FIRST_READ_PREP_20261223.md | 49d8f150877d61a1c0415801ab58e069373f6b827f722f9c187c221a0f147c43
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\parent41.py | 95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1
C06 | line | T5\cl1341_mtr_first_read_prep\SUPP01_MTR_FIRST_READ_PREP_20261223.md | 14 | contains "第一次不许直接给"
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\release41.py | 20 | contains "whether every shard is there"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\ledger41.py | 54 | contains "FIRST_READ_PACE"
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\look41.py | 3f10cc3920c6a44b0ecee43ec3f4d73b1045ae4f52e31da0a6a37efb4c48d4f1
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_0108.txt | 16 | contains "算同一次访问"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\labels41.py | 188 | contains "self.wrong, self.pauses = {}, 60"
C13 | line | T5\cl1341_mtr_first_read_prep\SUPP01_MTR_FIRST_READ_PREP_20261223.md | 16 | contains "退出码 0 不等于过了可用性检查"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 745 | contains "beside everything: they refuse nothing"
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 51 | contains "return 0 if p.returncode in (0, 2, 3) else 1"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 42 | contains "lost = {} if result.supplement_fault is None"
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_sink40.py | 711fcaa7b14664335e8112d39c1885d853643e866ea68ac3fb6309ac5089874b
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\answer41.py | 55 | contains "second_time_at_the_same_place_ask_the_owner"
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\answer41.py | c64d02a4929464b79d094e636ee1d9d5628f8527c9aaca35a7e92687d6796ce6
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 270 | contains "x = self.wait('stage_failed', ('stage', 'end')"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\look41.py | 191 | contains "accept hands over what lies in"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 232 | contains "keeps = 'the F %s, without C'"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 410 | contains "def weighs("
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 28 | contains "hold = the digest of that state"
C26 | line | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 85 | contains "由你的会话写，不由程序写"
N01 | nocode | 分级说明
N02 | nocode | 共用访问日志不经闸打开；行号是 12-24 08:34 在本机看的，那两行的 purpose 是 CL1005-WOMD-multi-object-single-read
```
