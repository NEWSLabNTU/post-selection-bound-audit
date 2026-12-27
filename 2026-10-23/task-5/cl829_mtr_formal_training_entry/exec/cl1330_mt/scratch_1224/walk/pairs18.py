A, B, E = 'walk_body_1.md', 'walk_body_2.md', 'evi_body_2.md'
R = {A: [
 # 29
 ('我的会话马上回 `stage`，同一处只回一次；', '我的会话马上回 `stage`；**第 29、30、31 步停下写的都是 `stage_failed`，合起来会话只回一次** {{L ../watch/answer41.py | second_time_at_the_same_place_ask_the_owner}}，第二次不管断在哪一步，都要负责人本人回；'),
 ('第二次停下若写 `label_order`，再回也没有用（只有标注读完那一瞬间内存不够才会这样） {{L', '**有三种等于丢 06**：摘要对而格式读不通；登记时的那个文件找不回来；第二次停下写 `label_order`（只有标注读完那一瞬间内存不够才会这样） {{L'),
 ('another digest once, then ordered again}}。只有摘要对而格式读不通，才等于丢 06 |', 'another digest once, then ordered again}} |'),
 # 31
 ('**看 `fault` 里的 `category` 和 `kind`，不要看 `where` 里有哪个文件名**：`where` 是整条调用链 {{L common41.py | where=where[-12:])}}，读 F 时出的任何事都带着 `main.py`，第二遍还带着 `independent.py`。（1）`file_unreadable`、`OSError`、`MemoryError`：能救，回 `stage` 从内存里的标签整段重来。（2）`file_digest`、`file_changed`：先把原样的分片放回，再回 `stage`，能救。（3）`ResourceStop`：过了 12 GB，可以回一次 `stage`，同一处再停就报。',
  '**先看 `fault` 里的 `category` 和 `kind`。`where` 里只有一个名字要看：有 `labels41.py`，坏的是标注文件，照第 29 步**；没有，就是账本分片或计算。别的文件名不要拿来判断：`where` 是整条调用链 {{L common41.py | where=where[-12:])}}，读 F 时出的任何事都带着 `main.py`，第二遍还带着 `independent.py`。（1）`file_unreadable`：先看分片还在不在、盘在不在，不在就先放回，再回 `stage` 从内存里的标签整段重来；`OSError`、`MemoryError`：等盘或内存好了回 `stage`。都能救。（2）`file_digest`、`file_changed`、`file_link`：先把原样的分片放回，再回 `stage`，能救。（3）`ResourceStop`：过了 12 GB，可以回一次 `stage`，再停就报。'),
 # 32
 ('先看 `HOLD` 的 `unrecorded`：是 `OSError`，就是盘的事，**人回的第一个 `finish` 还写在原来那块盘，第二个才写到备用盘**，第一个又停下不等于没救；是别的名字，就是这份记录算不出来，再回也没有用，报负责人。',
  '先看 `HOLD` 的 `unrecorded` 里 `F_product` 记的词 {{L staged_r11.py | out.unrecorded[name]=type(e).__name__}}。`OSError`、`PermissionError`、`FileNotFoundError`、`TimeoutError`、`Refused` 是盘的事，`MemoryError` 是内存不够，**都能救** {{E scratch_1224/walk/last/steps_to_32/toy_steps_to_32_run01.txt | 1a: no memory while the record is formed, five times, then there is}}：**人回的第一个 `finish` 还写在原来那块盘，第二个才写到备用盘**，第一个又停下不等于没救。`ValueError` 一类，才是这份记录算不出来，再回也没有用，报负责人，定下来以前不要回 `end`。'),
 ('腾出地方约一分钟后才写出 `HOLD`。', '腾出地方约一分钟后才写出 `HOLD`，**这时不能回 `finish`**：过了可用性检查的写 `C_failed`，会话回 `stage`；没过的写 `acceptance_refused`，会话回 `check` {{E scratch_1224/walk/last/steps_to_32/toy_steps_to_32_run01.txt | 5: the main disk refuses all writes from F_product on}}。'),
 ], B: [
 # 38
 ('**先别回**：把 `differs` 点名的那份在两个文件夹里各读一遍，除去记录自己的名字再比摘要，分清是真不同还是读错 |',
  '**先别回**：看 `STORE_<颗>.jsonl` 里 `differs` 点名的那份，两次封存的 `sha256` 一不一样 {{L store41.py | self.log(dict(event=\'sealed\', arm=self.arm, sha256=token, bytes=n))}}。同名而摘要相同，是当时读错；同名而摘要不同，是真不同。两次名字不一样的，要打开封存的记录才能比，和看守说明第七节冲突，要负责人先同意 |'),
 # 五
 ('没开标签时被清掉：没起的那几颗和合并都拒，不花。**正开着标签时 F、O 的分片没了：这一颗就没了**|',
  '没开标签时连清单一起被清掉：没起的那几颗和合并都拒，不花。**只清掉分片、清单还在的：起跑不会发现** {{L release41.py | tables behind the digests (ledger41 checks them) and whether every shard is there;}}**，标签打开以后才停**。停在 `stage_failed`，不要回 `end`；趁进程活着把原样的分片放回去再回 `stage`，还能救；放不回，这一颗才没了|'),
 ('请统筹照这份名单转一句：合并做完以前都不挪、不清**|', '请统筹照这份名单转一句：合并做完以前都不挪、不清**。每颗起跑前，会话另看一眼账本分片的个数和总大小|'),
 # 七
 ('两种都还能保住；只给 `end` 的已经没了。**不要关进程，不要重启机器**|',
  '这两种多半还能保住；核对不过的（第 31 步第 4 种）、标注格式读不通的（第 29 步）、记录算不出来的（第 32 步），再回也一样，报负责人，定下来以前不回 `end`。只给 `end` 的已经没了。**不要关进程，不要重启机器**|'),
 # 八-3
 ('`HOLD` 会写明断在 F 封存以前还是以后 {{L staged_r11.py | private.failed(seed,\'F\' if \'F\' not in receipts else \'fit\',type(e).__name__)}}。',
  '断在 F 封存以前还是以后，看查看脚本 `sealed:` 后面有没有 `F` {{L ../watch/look41.py | sealed: %s%s}}。'),
 ], E: [
 ('是读写盘的错，就回 `finish`，它会跟着再试；', '是读写盘的错或内存不够，就回 `finish`，它会跟着再试；'),
 ('要再用一次标签的是：12a、12b 换水平或换分层，投影换分层，加新的臂。**换水平时投影和五个终点汇总不用**',
  '要再用一次标签的是：12a、12b 换水平或换分层，投影和五个终点汇总换分层，靠标注算的 38 行换水平或换分层，加新的臂。**换水平时投影和五个终点汇总不用**'),
 ('**一颗过没跑过**|', '一颗过今天只在本机用几个函数试过，没有经过正式入口|'),
 ('以最后一份验收是 0、2 或 3 的为准；第一次合并中断时没有 `_01`', '以最后一份为准：出过 0、2 或 3 的，那一份就是最后一份；放行过缺项的，每一份都是 1，也用最后一份。第一次合并中断时没有 `_01`'),
 ('“和冻结版相同”要人把 `F_statistics` 里 `resampling` 的摘要和冻结记录对一次，**首读前就能对**|',
  '“和冻结版相同”要人对。首读前还没有正式的 `F_statistics`：照登记的种子算出前 2,000 行，按 8 字节整数算摘要，今天在本机算过 {{E scratch_1224/walk/judge/out/digest_of_draws.txt | ddae706c7c39acf47e81da9c3f106fd9bc6113f144f8003f7e0a2561cca4937d}}，和冻结版同样格式的摘要比；读完再看 `F_statistics` 里 `resampling` 那个摘要是不是同一个|'),
 ('这次的程序只有 5,858 这个总数|', '这次的程序里有 5,867 个场景和 5,858 窗两个总数 {{L prelabel41.py | SCENES = 5867}}，看得出差 9 个，看不出理由，也没有更前面那道过滤的个数|'),
 ('F 写 ACCEPTED 又没有这一行，就是零；`F_acted` 缺了，F 是 REFUSED，那时不能当作零|',
  '`CHECK` 第一行写着 `gate passed`、F 写 ACCEPTED、又没有这一行，三样都对才是零。写着 `gate failed` 的那一颗没有拟合，写“不适用”；`F_acted` 或 `F_statistics` 缺了，F 是 REFUSED，也不能当作零|'),
 ('NA 的读法缺了几个输入|三颗的 `F` 日志|', 'NA 的读法缺了几个输入|三颗的 `F` 日志；靠标注算的几行，日志里算不出来，从 `F_statistics` 的 `table` 取|'),
 ('没有改代码，也没有再开标签，**但交付里要写一句**（丙10）。', '没有改代码，场景文件也不再打开。停在标注文件那一步时，回 `stage` 会把标注文件再读一遍 {{L labels41.py | if self.asks > 1:}}，算同一次访问，`ACCESS_` 里的次数加一。**交付里照实写**（丙10）。'),
 ]}
