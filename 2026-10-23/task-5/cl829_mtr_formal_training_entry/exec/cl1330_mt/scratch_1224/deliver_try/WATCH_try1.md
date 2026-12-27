# MTR WOMD 首读：看守说明

Tier 1 - 若有错，停住时回错话，或 06 没过就起了 07、08；首读之前都能改正 [N01]。
Action: none

写于 2026-12-24 02:13，MTR WOMD（241）。依据是统筹 12-23 的派发和补充一 [C01][C02]。**首读没有批。** 批了以后，我的会话照这一份看守。

## 一、起跑次序

第一次不许直接给 `all` [C03]。命令都在 241 的 tmux 里起，解释器用放行件写明的那一个：

```
<python> -B -s parent41.py <放行件> <放行件的 SHA-256> check
<python> -B -s parent41.py <放行件> <放行件的 SHA-256> prelabel
<python> -B -s parent41.py <放行件> <放行件的 SHA-256> 20261006
（看第三节的四处，都过了才往下）
<python> -B -s parent41.py <放行件> <放行件的 SHA-256> all
```

起 `20261006` 之前先看五件事：

- 241 上还有没有别人在大量读 `/home` 那块盘。标签开着的那一段越短越好，读盘慢就会拖长。那块盘上有 S5 这类任务时，先问负责人。
- 运行目录和备用目录所在的盘，剩余空间各不少于 20 GB；空着的内存不少于 24 GB。
- 处理器有没有被别人的编译占满（看 `uptime`，241 是 24 核）。12-24 凌晨占满时，60 窗里读自造标签那一步从 25 秒变成 59 秒。占满就先问负责人，不赶着起。
- 环境里没有 `FIRST_READ_PACE` 这个名字。它是给免标签预跑用的刹车，正式读取不用 [C04]。
- 共用访问日志里已经写好“开始”那一行，见第五节。

## 二、怎么看

查看脚本只读运行目录的 `admin` 一层和进程表，不开记录、账本、标签，也不写东西 [C05]：

```
<python> -B -s look41.py <运行目录> [<停留秒数>]
```

|退出码|意思|
|---|---|
|0|没事：有一步在跑，或已起的都好好结束了|
|3|程序停住等人（有 `HOLD`，还没有回话）|
|4|有一步结束了，退出码不是 0|
|5|有一步没有 `EXIT`，进程也不在，那一颗又没有交接|
|7|有一颗交接了，但第三节的四处不全过|
|8|有一颗还没交接，而盘快满了：`F_product` 封存之前不到 5 GB，封存之后不到 1 GB。后一种要紧，是因为程序可能正等人回话，而 `HOLD` 写不出来|

**退出码不是 0，或者看到 `HOLD`，都算有事，马上报。** 表里没有的退出码也一样，那是查看脚本自己出错（例如给错了文件夹），不能当成“读不到，下次再看”。

看多密：

- **从开标签到 `F_product` 封存，不间断地看。** 给停留秒数，脚本每 5 秒看一次，有事、封存或到时间就回来；回来立刻接上下一次。
- 其余时候，每步开始和结束看一次，中间最多隔半小时。

每颗开过标签以后，脚本多印一行：标签文件读完没有，又要过几次。盘偶然读不出时在同一进程里再读一遍，算同一次访问 [C09]；每再要一次，程序当场记一行，进程中途没了也看得到。文件的摘要不对，程序当场拒绝，不重试。

连不上 241 时，只报一次“连不上”，程序自己会继续；不能因此当作没事。

## 三、06 读完先看这四处

退出码 0 不等于过了可用性检查 [C06]。查看脚本会把四处逐条印出来：

|看哪里|要是|
|---|---|
|`admin` 里 06 最后一份 `EXIT` 文件|`rc` 是 0|
|06 最后一份 `CHECK` 文件，`out` 那一栏的第一行|写着 `gate passed`|
|同一份 `CHECK` 文件，`out` 那一栏的末行|`F ACCEPTED, C accepted`|
|`HANDED_20261006.json`|`acceptance` 是 0，`judged` 是 `none`，`open` 是空的|

有一处不是，就停下报负责人。07、08 不起，也不去翻逐窗记录找原因。

一种例外要说清楚：父进程中途没了，而 06 自己走完了，就不会有 `EXIT` 文件。脚本会写明“没有 EXIT，父进程没了”，并按“四处不全过”报出来。其余三处都过的话，算不算过，请负责人说一句。

## 四、停住时谁回话

|词|谁回|怎么回|
|---|---|---|
|`stage`|我的会话|立即回，事后报。**同一处只回一次**，再停就报负责人，不回 `end`。**标签文件的摘要不对而停下的，一次也不回**，等负责人本人定|
|`finish`|我的会话|立即回，事后报|
|`check`|我的会话|立即回，事后报。回过一次仍说有东西不对，就是该由负责人回 `accept` 的情形，不反复 `check`|
|`accept`|负责人本人|包括补交接那一份回话|
|`end`|负责人本人|包括只给 `end` 一个词的那种停法|

停在哪里，先看什么：

|`HOLD` 里写的|给哪些词|回话之前先看|
|---|---|---|
|`stage_failed`|`stage`、`end`|剩余空间；`fault` 写着哪个文件、哪一行；`windows` 写着有几个窗被拒。只给 `end` 时，标签没有读全，直接报负责人。`category` 是 `file_digest` 或 `file_changed`、而且断在 `labels41.py`，就是标签文件的字节不对：回 `stage` 等于把那个文件再读一遍，只有负责人能回。查看脚本会在 `stage` 旁边写明“只有负责人”|
|`records_open`|`finish`、`accept`、`end`|剩余空间；`open` 写着缺哪几份。没有 `accept` 时，缺的是 `F_product`，不能放行|
|`C_failed`|`stage`、`accept`|剩余空间；`fault` 里的 `kind` 和 `word`。`file_digest` 是账本的字节不对，重算多半没有用，报的时候写明|
|`F_differs`|`accept`、`end`|重算出来的 F 和先前封存的不同。这一种我的会话一个字也不回，把 `differs` 写的几份和 `counts` 那一句报给负责人。**`counts` 说的是回 `accept` 会放行哪一份 F**：在 C 停下以后，是先封存的那份，不带 C；在 `stage_failed` 以后，是重算的那份，带 C。`fault` 写着 `F_not_compared` 时，是盘读不出来、没比成，不是真的不同|
|`acceptance_refused`|`check`、`accept`、`end`；验收没跑出结论时没有 `accept`|`CHECK` 文件里是哪一份、哪一条不符，先报这个|
|`receipt_not_written`|`finish`|剩余空间|
|`unexpected`|`end`|`records_<种子>` 和备用目录里有没有 `F_product`，报给负责人|

回话用脚本放，不手写。它会拒绝：`HOLD` 没有给的词；我的会话在同一处第二次回 `stage` 或 `check`；标签文件的摘要被拒以后，我的会话回 `stage`；没有负责人原话的 `accept` 和 `end` [C07]：

```
<python> -B -s answer41.py <运行目录> HOLD_<种子>_<序号>.json stage|finish|check session
<python> -B -s answer41.py <运行目录> HOLD_<种子>_<序号>.json <词> owner <存着负责人原话的文件>
<python> -B -s answer41.py <运行目录> STATE_<种子>_<序号>.json accept owner <存着负责人原话的文件>
```

第三种是进程死后的补交接。负责人的原话要写明是哪一颗、哪个词。

还有几句，停住的时候用得上：

- C 停下时，`F_product` 和 F 的几份主要记录已经封存，等人不会丢主结果。
- 进程死后补交接，末行写 `acceptance_gave_no_verdict`，意思是验收没跑出结论。再给一次同一条命令就行，不用回话。
- `CHECK` 说没有 `F_decision` 时，先到同一颗较早的 `stage` 文件夹里找。那里的一份只要 `source` 等于交接里 F 的摘要，就能用。它缺了只影响读后那张按投影分档的表，不影响登记的读数。
- 程序停在 `HOLD` 时，标签还在它的内存里。不要结束它，也不要重启机器。
- 重算 C 的那一遍要把 F 和 C 的账本再读一次，每颗约 170 GB。

## 五、共用访问日志

由我的会话写，程序不写 [C08]。文件是 `T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md`，只加行，不改旧行。每行一条 JSON，样子照 AutoBot 那次的两行。

- **开始前一条，三颗共用：** 时间、用途、主机、运行目录、窗数、放行件的摘要、程序清单的摘要、负责人批示的摘要、允许开标签的次数。
- **每颗结束后一条：** 时间、种子、退出码、结局（交接了、停了、花掉了）、开标签的次数、标签文件又要过几次（`admin\ACCESS_<种子>.jsonl` 最后一行的 `read_again`，回 `stage` 引起的重读也算在内）、这份 `ACCESS` 文件的摘要、`HANDED` 文件的摘要、放行件的摘要。不写任何读数。

时间从时钟读，摘要从刚返回的输出里抄。

## 六、不做的事

- 不看、不抄、不外发任何读数。`records`、`joint` 和备用目录都当标签看待。
- 06 开过标签以后，不另发放行件，不换运行目录。
- 不结束、不重启任何进程，不删任何文件。
- 哪一颗花掉了，只报，不重读；后两颗不起，等负责人定。

```claims
C01 | sha | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 8326dc288b175cd50c537676748637dddf7e7d9ce2b2678bb3fa7e0432c9a3ff
C02 | sha | T5\cl1341_mtr_first_read_prep\SUPP01_MTR_FIRST_READ_PREP_20261223.md | 49d8f150877d61a1c0415801ab58e069373f6b827f722f9c187c221a0f147c43
C03 | line | T5\cl1341_mtr_first_read_prep\SUPP01_MTR_FIRST_READ_PREP_20261223.md | 14 | contains "第一次不许直接给"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\ledger41.py | 54 | contains "FIRST_READ_PACE"
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\look41.py | b664c2b8267b986afa8286bc561db771c7c97e1ecc996290f86283a11d92c90d
C06 | line | T5\cl1341_mtr_first_read_prep\SUPP01_MTR_FIRST_READ_PREP_20261223.md | 16 | contains "退出码 0 不等于过了可用性检查"
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\watch\answer41.py | ac816ead05f70d1977aac6e1661f24b6e8124705cdd23c7832447faf9254ee45
C08 | line | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 85 | contains "由你的会话写，不由程序写"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_0108.txt | 16 | contains "算同一次访问"
N01 | nocode | 分级说明
```
