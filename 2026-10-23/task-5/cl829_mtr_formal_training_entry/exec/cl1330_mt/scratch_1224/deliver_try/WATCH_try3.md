# MTR WOMD 首读：看守说明

Tier 1 - 若有错，停住时回错话，或 06 没过就起了 07、08；首读之前都能改正 [N01]。
Action: none

写于 2026-12-24 08:34，MTR WOMD（241）。依据是统筹 12-23 的派发和补充一 [C01][C02]。**首读没有批。** 批了以后，我的会话照这一份看守。

## 一、起跑之前和起跑次序

我的会话先在 241 上摆好这些，都在 `/home/thsxw/mtr_womd_first_read_1/` 下，目录只有本用户能进：

- 签过的放行件，权限 0600；
- `signed` 文件夹：登记页、签字件、解除科学锁的文件、首读批示；
- `watch` 文件夹：`look41.py` 和 `answer41.py`。**这两个脚本绝不放进程序文件夹。** 那里多一个文件，之后每一次起跑都会被拒，包括 07、08 [C11]。

另外先建好备用目录 `/mnt/evo/thsxw/mtr_womd_first_read_1_spare`，权限 0700。

第一次不许直接给 `all` [C03]。命令都在 241 的 tmux 里起，解释器用放行件写明的那一个。每条后面都接同一段，把父进程说的话留下来：

```
P() { <python> -B -s <程序目录>/parent41.py <放行件> <放行件的 SHA-256> "$1" 2>&1 | tee -a /home/thsxw/mtr_womd_first_read_1/parent.txt; echo "$1 rc ${PIPESTATUS[0]}" | tee -a /home/thsxw/mtr_womd_first_read_1/parent.txt; }
P check
P prelabel
P 20261006
（看第三节的四处，都过了才往下）
P all
```

起 `20261006` 之前先看五件事：

- 241 上还有没有别人在大量读 `/home` 那块盘。标签开着的那一段越短越好，读盘慢就会拖长。那块盘上有 S5 这类任务时，先问负责人。
- 运行目录和备用目录所在的盘，剩余空间各不少于 20 GB；空着的内存不少于 24 GB。
- 处理器有没有被别人的编译占满（看 `uptime`，241 是 24 核）。占满就先问负责人，不赶着起。
- 环境里没有 `FIRST_READ_PACE` 这个名字。它是给免标签预跑用的刹车，正式读取不用 [C04]。
- 共用访问日志里已经写好“开始”那一行，见第六节。

## 二、怎么看

查看脚本只读运行目录的 `admin` 和 `orders`、备用盘上的封存日志、剩余空间和进程表。不开记录、账本、标签，也不写东西 [C05]：

```
<python> -B -s look41.py <运行目录> [<停留秒数> [all] [<负责人已经裁定过的种子> ...]]
```

|退出码|意思|
|---|---|
|0|没有要报的事|
|3|程序停住等人（有 `HOLD`，还没有回话）|
|8|有一颗还没交接，而盘快满了：`F_product` 封存之前不到 5 GB，封存之后不到 1 GB。这时连 `HOLD` 都可能写不出来|
|5|有一步没有 `EXIT`，进程也不在，那一颗又没有交接|
|4|有一步结束了，退出码不是 0|
|7|有一颗交接了，但第三节的四处不全过|
|6|只在给了 `all` 时：整串在两步之间停了，没有步在跑，父进程也不在。原因写在 `parent.txt` 的末尾|

同时有几样时，退出码是表里靠前的那一个，其余的印在末行。

**退出码不是 0，或者看到 `HOLD`，都算有事，马上报。** 表里没有的退出码分两种：ssh 自己没连上，照本节末尾办；连上了却是别的码，是查看脚本出错（例如给错了文件夹），也要报，不能当成“下次再看”。

命令后面的两样东西什么时候加：

- 起的是 `P all`，就加 `all`。
- 7 会一直在。报过以后，负责人对那一颗说了话，就把它的种子号加在后面，例如 `look41.py <运行目录> 540 all 20261006`。不加的话，脚本每次都立刻带着 7 回来，下一颗就没法连着看。负责人没说话之前不加。

看多密：

- **从 `P 20261006` 起跑，一直看到 `F_product_20261006` 封存，中间不断。** 07、08 也一样，从那一颗的 `START` 算起。开标签在起跑以后几分钟，脚本不会专门报，所以不能等开了再看。
- 停留秒数给 540。脚本每 5 秒看一次，有事、封存、有一步结束或到时间就回来；回来立刻接上下一次。需要连着看的时候，它会印 `WATCH WITHOUT A BREAK`。
- 其余时候，每步开始和结束看一次，中间最多隔半小时。

每颗开过标签以后，脚本多印两行：标签文件读完没有、又要过几次；锚点以后时间不在格子上的窗有几个。盘偶然读不出时在同一进程里再读一遍，算同一次访问 [C09]；每再要一次，程序当场记一行，进程中途没了也看得到。文件的摘要不对，程序当场拒绝，不重试。

**连不上 241：** 报一次“连不上”，隔 5 分钟再试，不连着试。程序若在算，会自己继续；若停在 `HOLD`，它会一直等着，连不上多久就停多久。**一连上，第一件事就是看一次**，有没回话的 `HOLD` 就照第四节办。

## 三、读完先看这四处

退出码 0 不等于过了可用性检查 [C06]。查看脚本会把四处逐条印出来，每颗都印：

|看哪里|要是|
|---|---|
|`admin` 里这一颗最后一份 `EXIT` 文件|`rc` 是 0|
|这一颗最后一份 `CHECK` 文件，`out` 那一栏的第一行|写着 `gate passed`|
|同一份 `CHECK` 文件，`out` 那一栏的末行|`F ACCEPTED, C accepted`|
|`HANDED_<种子>.json`|`acceptance` 是 0，`judged` 是 `none`，`open` 是空的|

**06 有一处不是，就停下报负责人。** 07、08 不起，也不去翻逐窗记录找原因。

**`P all` 里 07 有一处不是：** 报负责人。只要 07 的退出码是 0，父进程就会自己接着起 08，这时 08 照跑、照看，不去停它 [C11]。

一种例外：父进程中途没了，而那一颗自己走完了，就不会有 `EXIT` 文件。脚本会写明，并按“四处不全过”报出来。其余三处都过的话，算不算过，请负责人说一句。

## 四、停住时谁回话

|词|谁回|怎么回|
|---|---|---|
|`stage`|我的会话|立即回，事后报。**同一处只回一次**，再停就报负责人，不回 `end`。**标签文件的摘要不对而停下的，一次也不回**，等负责人本人定|
|`finish`|我的会话|立即回，事后报。同一处回过两次还缺，就先报负责人，不再接着回（后半句是我加的，每回一次都要再读一遍账本）|
|`check`|我的会话|立即回，事后报。只回一次。再停时，仍说有东西不对，由负责人回 `accept` 或 `end`；仍没有结论，由负责人说要不要再 `check`|
|`accept`|负责人本人|包括补交接那一份回话|
|`end`|负责人本人|包括只给 `end` 一个词的那种停法|

**剩余空间不到 5 GB 时，哪个词都不回，先报负责人。** 盘满时回 `stage` 会再停一次，而我的会话同一处只有一次。腾地方由负责人定，我的会话不删任何文件。查看脚本会写明不要回，回话脚本也会拒绝。

停在哪里，先看什么。查看脚本把 `HOLD` 里这几栏都印出来：

|`HOLD` 里写的|给哪些词|回话之前先看|
|---|---|---|
|`stage_failed` [C10]|`stage`、`end`；标签没读全时只有 `end`|`fault` 写的是程序断在哪个文件、哪一行，不是哪个标签文件。被拒的窗有几个、是哪一种，写在 `windows`。只给 `end`，说明标签没有读全，**这一颗已经花掉**，直接报负责人。查看脚本在 `stage` 旁边写着 `ONLY THE OWNER`，说明标注文件的字节不对：回 `stage` 等于把它再读一遍，只有负责人能回|
|`records_open` [C10]|`finish`、`accept`、`end`|`open` 写着缺哪几份。没有 `accept`，说明缺的是 `F_product`，不能放行。**负责人回了 `accept`，后面还会再停一次**，停在 `acceptance_refused`，因为验收会点名缺的那份；那一次要负责人另说一句|
|`C_failed` [C10]|`stage`、`accept`|`fault` 里的 `category`、`kind`、`word`，有哪个看哪个；第二次停时原因也可能写在 `records`。`file_digest` 是账本的字节不对，重算多半没有用，报的时候写明|
|`F_differs` [C10]|`accept`、`end`|重算出来的 F 和先前封存的不同。这一种我的会话一个字也不回，把 `differs` 写的几份和 `counts` 那一句报给负责人。**`counts` 说的是回 `accept` 会放行哪一份 F**：在 C 停下以后，是先封存的那份，不带 C；在 `stage_failed` 以后，是重算的那份，C 有没有要接着看，没有的话后面会再停在 `C_failed`。`fault` 写着 `F_not_compared` 时，是盘读不出来、没比成，不是真的不同|
|`acceptance_refused` [C10]|`check`、`accept`、`end`；验收没跑出结论时没有 `accept`|第一次停：先回 `check`，再报。第二次停：把 `CHECK` 文件里是哪一份、哪一条不符报给负责人，等他本人回|
|`receipt_not_written` [C10]|`finish`|剩余空间|
|`unexpected` [C10]|`end`|报负责人，附上查看脚本里 `sealed:` 那一行有没有 `F_product`|

回话用脚本放，不手写。它会拒绝：`HOLD` 没有给的词；我的会话在同一处第二次回 `stage` 或 `check`；标签文件的摘要被拒以后，我的会话回 `stage`；空间不到 5 GB 时，我的会话回 `stage` 或 `finish`；没有负责人原话的 `accept` 和 `end`；同一份原话用第二次 [C07]：

```
<python> -B -s answer41.py <运行目录> HOLD_<种子>_<序号>.json stage|finish|check session
<python> -B -s answer41.py <运行目录> HOLD_<种子>_<序号>.json <词> owner <存着负责人原话的文件>
<python> -B -s answer41.py <运行目录> STATE_<种子>_<序号>.json accept owner <存着负责人原话的文件>
```

**负责人的话要这样写：** 完整的种子号，加英文词，例如“20261006 accept”。只写“accept”或“06 accept”，脚本都不收。报停的时候，我的会话把要回的那句整句写好，请负责人照发。原话照抄进文件，前面只加一行收到的时间，别的一个字也不添。**每一次停都要负责人另说一句**，上一次的不能接着用。

- C 停下时，`F_product` 和 F 的几份主要记录已经封存，等人不会丢主结果 [C10]。
- 程序停在 `HOLD` 时，标签还在它的内存里。不要结束它，也不要重启机器。
- 重算 C 的那一遍要把 F 和 C 的账本再读一次，每颗约 170 GB。

## 五、进程死了

查看脚本退出码 5，或者 4 而那一颗没有交接。先报负责人，再看有没有 `ACCESS_<种子>.jsonl`，查看脚本会直接写出是哪一种 [C05]：

- **没有这份文件：** 标签没有开过，什么也没花掉。要不要再起，等负责人说。
- **有这份文件：** 我的会话立即给一次这一颗自己的命令，例如 `P 20261006`，不给 `P all`。这一次不会再开标签，也不重算，只把已封存的收尾 [C11]。结果看 `parent.txt` 和查看脚本里 `it said` 那几行：

|它说|意思|接着做|
|---|---|---|
|`complete`|已经补上交接|看第三节的四处|
|`attempt_consumed`|`F_product` 没有封存，**这一颗花掉了**|只报，不重读；后面的不起，等负责人定|
|`a person may let it through`|有东西缺或不符，要负责人放行|按下面的次序|
|`acceptance_gave_no_verdict`|验收没跑出结论|同一条命令再给一次；还是这句就报负责人|
|`seed_is_running`|那个进程其实还在|不动它，接着看|
|备用盘不在|封存的几份可能在那块盘上|报负责人，等盘回来再给同一条命令|

负责人放行的次序不能反，因为收尾那一步可能新写一份 `STATE`，而回话只收一次：

1. 先给那一颗的命令，让它问出来；
2. 负责人说“20261006 accept”，用第三种写法放在**最后一份** `STATE` 上；
3. 同一条命令再给一次。

没有先问就放，回话脚本会拒绝 [C07]。

负责人回过 `end` 的那一颗，`F_product` 已经封存的话，也照这一节收尾。

## 六、共用访问日志

由我的会话写，程序不写 [C08]。文件是 `T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md`，只加行，不改旧行。每行一条 JSON，样子照同一个文件里 AutoBot 多目标读取的那两行 [C12][C13]。

- **开始前一条，三颗共用：** 时间、用途、主机、运行目录、窗数、放行件的摘要、程序清单的摘要、负责人批示的摘要、允许开标签的次数。
- **每颗结束后一条：** 时间、种子、退出码、结局、开标签的次数、标签文件又要过几次（`admin\ACCESS_<种子>.jsonl` 最后一行的 `read_again`，回 `stage` 引起的重读也算在内）、这份 `ACCESS` 文件的摘要、`HANDED` 文件的摘要、放行件的摘要。不写任何读数。

结局只有四种写法：交接了；停了，还能收尾；花掉了（`ACCESS` 在，`F_product` 没有封存）；没有开标签。

时间从时钟读，摘要从刚返回的输出里抄。

## 七、不做的事

- 不看、不抄、不外发任何读数。`records`、`joint` 和备用目录都当标签看待，读取期间不打开里面的文件。`CHECK` 说没有 `F_decision` 时也一样：它只影响读后那张按投影分档的表，等三颗都读完再找。
- 06 开过标签以后，不另发放行件，不换运行目录。
- 不结束正在跑的进程，不重启机器，不删任何文件。
- 哪一颗花掉了，只报，不重读；后面的不起，等负责人定。

```claims
C01 | sha | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 8326dc288b175cd50c537676748637dddf7e7d9ce2b2678bb3fa7e0432c9a3ff
C02 | sha | T5\cl1341_mtr_first_read_prep\SUPP01_MTR_FIRST_READ_PREP_20261223.md | 49d8f150877d61a1c0415801ab58e069373f6b827f722f9c187c221a0f147c43
C03 | line | T5\cl1341_mtr_first_read_prep\SUPP01_MTR_FIRST_READ_PREP_20261223.md | 14 | contains "第一次不许直接给"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\ledger41.py | 54 | contains "FIRST_READ_PACE"
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\look41.py | c388eda0fe5445223b7d0f0094d4481795d724d742d2f476fb8af96035c582d4
C06 | line | T5\cl1341_mtr_first_read_prep\SUPP01_MTR_FIRST_READ_PREP_20261223.md | 16 | contains "退出码 0 不等于过了可用性检查"
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\answer41.py | 9ccdc65e23521bbefcbd8219724b986bdd24d64fab64bf667dec3d9f824b5ff3
C08 | line | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 85 | contains "由你的会话写，不由程序写"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_0108.txt | 16 | contains "算同一次访问"
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\seed41.py | 49a051e23cbb46e9e275f2202c0893b5720910b1cb1568ab3b29f54c12cc203a
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\parent41.py | 95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1
C12 | line | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md | 77 | contains "CL1005-WOMD-multi-object-single-read", "mode": "real""
C13 | line | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md | 78 | contains "CL1005-WOMD-multi-object-single-read", "start_line_sha256""
N01 | nocode | 分级说明
```
