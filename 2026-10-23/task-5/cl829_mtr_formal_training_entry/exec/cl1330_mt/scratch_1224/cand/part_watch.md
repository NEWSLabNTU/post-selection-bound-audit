### 乙、看守说明第二版的更正

看守说明 {{S WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md}} 也钉在解锁文件里，所以不换版，先列在这里，请统筹核。第五节第 1 条定了存，就并进更正件，一起签、一起出新版；定了不存，请负责人在首读批示里带一句“看守照合并交付第六节乙办”。

**前三条照原文做，可能丢一颗；第四、五条会白回话，或少留一份记录；第六到第九条会报错情况。**

|行|错在哪|改成|
|---|---|---|
|114、138、141|没说什么时候不该回 `end`|**`F_product` 没封存，而 `HOLD` 给了 `stage` 或 `finish` 时，谁都不回 `end`。** 一回，进程就退出，标签只在它的内存里，这一颗就花掉 {{L seed41.py | x = self.wait('stage_failed'}}。该我的会话回的 `stage`、`finish` 照下面两行回；回了也没有用的，我的会话只报断在哪里、能不能修，不写请负责人回 `end` 的句子，进程留着，等负责人定|
|34、192|文件夹只列了三个；说“每次起跑都要重核”|一共 12 个，见走查表第五节。每次起跑只核清单，**不核账本分片**，分片被清掉要到标签打开以后才停 {{L release41.py | files.folders.append(root)}}。所以起 06 以前、给 `P all` 以前，各看一次分片的个数和总大小|
|110、122|“立即回”；没说几处合用一次|标注文件、读账本、拟合，停下来都叫 `stage_failed`，**合起来我的会话只能回一次 `stage`**，第二次脚本就拒 {{L watch/answer41.py | second_time_at_the_same_place_ask_the_owner}}。所以先看 `fault`，原因去掉了再回：<br>`file_unreadable`、`OSError`、`MemoryError`：等盘或内存好了，我的会话回。<br>`file_digest`、`file_changed`，`where` 里没有 `labels41.py`：是账本分片，先报，放回原样的分片再回。<br>同样两个词，`where` 里有 `labels41.py`：是标注文件，放回原文件，由负责人回。<br>`ResourceStop`：拟合超过自己 12 GB 的上限，回一次，再停就报。<br>`annotation_record`、`label_order`，或者 `category` 是 `none` 而 `kind` 是 `ValueError`、`AssertionError`：格式读不通，或两套拟合对不上，不回，先报|
|111、123|没叫人看 `unrecorded`；说回两次还缺就先报|`unrecorded` 记着每次没写成的原因，看缺的那一份号最大的那个词。`OSError`、`PermissionError`、`FileNotFoundError`、`TimeoutError`、`Refused` 是盘的事，`MemoryError` 是内存：等好了回 `finish`，**还缺就再回一次：第一次写原来那块盘，第二次才写备用盘** {{L seed41.py | self.finish(out, spare=bool(self.r.spare) and tries % 2 == 1)}}。写着 `ValueError` 一类的，再回也没有用，先报。缺的那一份不在 `unrecorded` 里，是那项分析没有算成，回一次，还缺就报。剩余空间不到 5 GB 时，仍然哪个词都不回|
|190|`CHECK` 说没有 `F_decision`，“等三颗都读完再找”|没有就是没写成，读完也找不回来。能专门补的机会，是停在 `records_open` 的时候：看最后一份 `STATE_` 的 `handed.receipts` 里有没有它，后面带号的也算；没有，原因又是盘或内存，就回 `finish`，程序会跟着再试 {{L staged_r11.py | if kept(out.receipts,'F_decision') is None}}|
|125|重算的 F“和先前封存的不同”|不一定真的不同：封存的那份当时读不出，也写成这样 {{L seed41.py | return [a for a in one if a in two and (one[a] is None or one[a] != two[a])]}}。报之前先看 `STORE_` 文件里 `differs` 点名的那一份，比两次封存的摘要，备用盘上另有一份 `STORE_`，一起看。同名而摘要相同，是当时读错；同名而摘要不同，是真的不同；两次名字不一样的比不出来，照实报|
|53、55|退出码 0 是“没有要报的事”|0 只说明脚本没看到，不说明程序在走。主盘写不进而空间看着够时，`HOLD` 写不出来，脚本照样给 0 {{L watch/look41.py | (free < 1 or not safe and free < 5)}}。已封存的名单里 `F_product` 后面带 3 或更大的号，或者进程在，而一小时没有新封存的，马上报。报了不等于出错，不给任何命令|
|79|多印两行；摘要不对“当场拒绝”|场景文件全部读完才有第二行。标注文件没读成时，第一行也写“没有读完”，**标签读全没有，看 `HOLD` 给不给 `stage`**。场景文件摘要不对，那一窗不再试，其余各窗看完才拒绝 {{L labels41.py | self.wrong[at] = self.wrong.get(at, 0) + 1}}|
|103|合并的 `rc` 是 1，“不是新故障”|先看最后一份 `JOINT_step_` 的 `status`、`note` 和 `out`。点名的都是负责人放行过的那几份，才不是新故障。还有别的，或者三颗都没有放行过，就是新故障，主表可能没有写出来，马上报 {{L joint41.py | return 0 if p.returncode in (0, 2, 3) else 1}}。只放行过不带 C 的，合并应该是 0|
|37|只说看 `/home` 那块盘|`/mnt/evo` 也要看：标签文件和解释器在上面，开标签以后先读它|
|142|“重算 C”要把 F 和 C 再读一次|回 `stage` 是整段从头算：F 读两遍，C 和两本 O 各一遍，合起来约 170 GB {{E scratch_1224/cand/watch/toy_watch_page_run01.txt | 'F': 2, 'C': 1, 'O': 1, 'O_CERT': 1}}。数没有错，说法错了|
|181、182、186|记录少几样|开始那一行加记换页开没开、负载、空间、内存；花掉或停了的那一颗也写一行；`ACCESS` 和 `HANDED` 的摘要没有程序印，进程结束以后自己算 {{N 记录的要求，不是代码断言；出处是证据清单丙2、丙4、丙11}}|
