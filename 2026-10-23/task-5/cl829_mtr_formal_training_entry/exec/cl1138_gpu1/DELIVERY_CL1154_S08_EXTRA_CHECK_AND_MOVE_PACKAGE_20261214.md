# CL1154 交付：139 再核已挂上；08 零幅段移到 241 的包与 NAS 拷贝程序已备好，请批准

Tier 2 - 若写错，会占走 133、139 的段却算不完，或 08 的跨机核对被读错；恢复途径：前向不读标签、可重算，占走的段能退回 [N01]。
Action: none

写于 2026-12-14 01:30，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：裁定 CL1154 [C01]，摘要先核过，相符 [N01]。验收计划 [C02] 写在服务器上任何计算之前；PC 演练先于计划做过 [N01]。

## 1 在 139 上再核 08 的 32 窗：已挂上，等 08 被领走

| 你的条件 | 做法 |
|---|---|
| 133 领走 08 才做 | 等待程序看占段表里 `order 08` 是谁的；是 139 自己就退出，什么都不算 [C03] |
| 同一程序 | 139 包里的 `cert_check.py`，字节没有改 [C04] |
| 同一道显存门 | 直接调用队列的同一段代码：连续两次读数都 ≥ 12,288 MiB [C05] |
| 新子目录，不碰队列和占段表 | 写在 08 孪生目录下的新子目录 `extra_cert32_139_cl1154` [C06]；演练里队列目录前后逐文件相同 [C07] |
| 133 不等它 | 两边互不相干；有一窗不同就写 `EXTRA_FAILED`，我停报 [C08] |

- 139 时钟 01:07:31 挂上，进程号 2361436，当时 08 还没有人领 [C09][C10]。
- **我多加了一条起跑条件：139 的队列已经结束，或正在一步里且开始满 120 秒** [C05]。队列的一步若拿不到显存，139 整台会停，所以不能和它抢起跑那一刻 [N01]。代价：139 的卡上若一直有别人，要等 139 的队列跑完才核 [N01]。
- 上限 48 小时 [C10]。PC 演练 10 例全过 [C11]。
- 连 139 的工具：`C:\Program Files\Git\usr\bin\ssh.exe` [C12]，摘要 53fac984 开头 [C13]。调用方式是 `ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.139 'bash -s' < 脚本` [C14]。

## 2 08 的零幅段移到 241 GPU1：只备好，没有搬

### 2.1 批准后的步骤

1. PC 从 139 取 32 个正式参考分片，按 08 正式账本核摘要，再送 241 [C15]。
2. 241 上用 CPU 建 08 的运行目录、装一次模型、演练一次等待程序 [C16]。通过后挂等待程序 [C17]。
3. 06 的日志写出 `RUN_241_END rc 0`，显存和空间连续两次够，等待程序才起跑 [C18]。06 以别的码结束，就不起跑 [C19]。
4. **先在本卡核 08 的 32 窗。不过就结束，不看段表，也不占段** [C20]。
5. 核过之后它等段表，最多 3 小时 [C21]。我在 PC 上运行一次 `move_s08.py`：读三台、按算式定段数、在 139 占段、把占到的段送 241 [C22]。
6. 241 只算占到的段；每段开算前再核一次本卡回执 [C23]。

### 2.2 段数的算式

N 取满足下式的最大段数（从 08 的最后一段往前数）；没有满足的就是 0 [C24]：

```
900 + Z(N) / u  ≤  ( W − Z(N) ) / ( v133 + v139 ) + O × k / 2
```

| 记号 | 含义 |
|---|---|
| Z(N) | 最后 N 段的前向条数 |
| u | 06 在 241 上八段实测里**最慢**一段的速度，含核对和等待 |
| v133、v139 | 两台最近八段里**最快**一段的速度 |
| W | 两张表里还没有人领的活，共多少条前向；正在算的当作 0 |
| k、O | 还没领的顺序行数；一行用时，取 5,400 秒和 06 实测中较小的 |
| 900 | 占段、送表、开算前核对的秒数 |

- 左边是 241 算完的时刻，右边是 133、139 最早能算完的时刻 [N01]。搬走的是表尾的段，前面的段不受影响，所以按这些速度，搬了不会比不搬更晚 [C24]。20,000 个随机状态里没有一个更晚 [C25]。
- 241 慢、剩余活又少时，输出 0 [C26]。06 没跑完、某台没有实测速度、139 上写了停止标记，也输出 0 [C27]。
- 按现有估计试算三种情形 [N01]：

| 情形（推算，不是实测） | 段数 |
|---|---|
| 各卡都没有别人：06 11:18 完，80 行 14:31 完 | 8 [C28] |
| 各卡都有别人：06 15:51 完，80 行 17:36 完 | 7 [C29] |
| 241 有别人，133、139 已经跑完 80 行 | 2 [C30] |

### 2.3 你点名的演练

- **一段已被别的机器领走时：** 在计数和占段之间，让 133 领走一段，241 占不到它，只拿别的空段 [C31]。让 133 领走全部空段，241 一段不占，运行程序写 `S08_NO_ROWS` 退出，不起跑 [C32]。
- 133、139、241 同时抢同一张表，做了 20 次，18 行每行一个主人 [C33]。
- 占段的回答丢了：用同一记号再问，得到同样的段，不会多占 [C34]。占到段之后连不上 241：不退段，网络通了再跑一次，还是原来那几段 [C35]。
- 等段表到时限才结束的，占着的段可以退回表里；只改名，不删 [C36]。

| 演练 | 结果 |
|---|---|
| 算式、占段、PC 程序 | 24 例全过 [C37] |
| 241 上的运行程序（合成数据、替身模型，走真实的核对、计算、验证程序） | 9 例全过 [C38] |
| 等待程序 | 9 例全过 [C39] |
| 取参考分片 | 6 例全过 [C40] |
| 三台真实服务器上的只读读数 | 能解析；06 还没跑，算式输出 0 [C41] |

**还没有验过的：** 08 的运行目录、CPU 装模型、等待程序在 241 上的真实演练。这三项要先有参考分片，批准后才能做 [N01]。已查明 241 上的入口文件、解释器、源码目录、锚点与 08 的配置绑定一致 [C42][C43]。

### 2.4 要读 139 的哪里，用什么连

- 路径：`/var/tmp/thsxw_mtr_womd08_139_20261212/production/formal`，只读账本和 32 个分片 [C44]。
- 工具：第 1 节那个 `ssh.exe` [C12]。送 241 用 `ssh_log.py`，摘要 a921bbcc 开头 [C45]。

## 3 06 的产物拷到 NAS：程序已备，没有运行

1. 241 在 tmux 里逐文件读本地盘，先对 `SHA256SUMS.txt`，再写到 `<名字>.copying` [C46]。中断后接着写，不重来 [C47]。
2. **133 用自己的挂载整份读回，逐文件核摘要。** 清单和回执的摘要还要与 241 发出的相同，之后才改成正式名 [C46]。241 自己读回不算数，因为可能读到的是自己内存里的内容 [N01]。
3. 三处目标就是上一份列过的三条路径；清单共 10 个文件夹 [C48]。
4. NAS 剩余空间要多出 500 GB 才开始 [C49]。241 写 NAS 的速度没有测过，程序会记下每个文件夹的字节数和秒数 [N01]。
5. PC 演练 11 例全过，含变一位、缺一截、少文件、多文件、清单被一起改过 [C50]。

## 4 过程里出过的工程问题

- 算式演练第一次 23 例过了 22 例。没过的那例是我设的情形不对：剩余活很多时，241 再慢也来得及算一段，程序输出 1 是对的 [C51]。改成“剩余活少”，原情形留作对照，重跑全过 [C37]。
- 运行程序的演练第一次中途报错：我把放段表的时刻写死了，段表比“等段表”先到 [N01]。改成看到那行日志再放，重跑全过 [C38]。被测的程序两次都没有改 [N01]。
- 没有占段，没有取参考分片，没有写 NAS，没有读标签或真值，没有给任何进程发信号 [N01]。

## 5 请你批准的两件

**甲 搬段。** 按摘要批准下面这些；`send_2_1.sh` 到 `send_2_4.sh` 由取分片的程序生成，内容是 32 个分片，生成后我把摘要记进回执 [N01]。

| 文件 | SHA-256 |
|---|---|
| 08 的包清单 `PACKAGE_SHA256.txt`（23 个文件） | 0ed171e9acfba9cf93902f12fd58c0aa1a2d9cd8181bd8093404ba81625ef7a6 [C61] |
| `send_1_package.sh` | a23fdca3d13ea444c43ae49ede5555c66a9b295a5cb89ebfe331a7ead90e165b [C62] |
| `send_3_prepare.sh` | f535cffbf5ed21569cf1718060c71f03a5e92a88754623467391ee5c39f548bf [C63] |
| `arm_241_s08.sh` | 086e2cf6df26c6c7a2891547ccb2da6f41bce77a07eca92755178589e63930fe [C64] |
| `MOVE_CONF.json` | 74ce803f0fef00d78a873a8b6f5fcec8fcc5759389dde46c4bce837d0df331d9 [C65] |
| `fetch_refs.py` | dd2e8d73e6b685727303ddd5221f208b441e7ad771cc8002fda131d731216738 [C66] |
| `pick_refs_139.py` | cb8de7ec8946b1a2dfa9949ead46472eff43ee17bfb6ce5fdb7e7ae30aad60b6 [C67] |
| `move_s08.py` | b3eafad5e5536c3d34f29ffc8edcb6db736a746a7d94f2c82748b5d2c0bf9051 [C68] |
| `move_count.py` | ed0d77d458036b4ed130d18b129bdbceb9455f2e767c89f4576849ddcd3c79ba [C69] |
| `reserve_rows.py` | 3a89a63f07deb5493865140c888651fac97fb7457ae04e5b94f2bec16e2b2017 [C70] |
| `read_move_133.sh` | bed076f1c36a0e208dbc5143f500fd3eb82394d6172474aee980051e6e5117a1 [C71] |
| `read_move_139.sh` | e7531b72561345fb08b59297fa1700afc23313ee644744a62ad1c2534f51bb3d [C72] |
| `read_move_241.sh` | 75d7587a29e71f507d3b37aa5797edec8d303c063123c13dae616c1c47f45675 [C73] |

批准里请写明：139 上 32 个分片可读；`reserve_rows.py` 可在 139 的占段表里占 08 的零幅段，241 没起跑时可退回 [N01]。

**乙 NAS。** 放开 241 写那三个目录，133 读回并改名；08 搬过来的段另写 `s08_noise_zero_20261214/zero` [N01]。

| 文件 | SHA-256 |
|---|---|
| `nas_copy.py` | e609c25a5097d77afeea98c412a03c04c69c4f386bf3477ab6d49cdca7d4e9a8 [C74] |
| `pull_139.py`（已在 133 上运行的那一份，借用它的核对函数） | c2e55bca39429d8b5fd6e47ed9f00de6bd5647d5b5f773baa94e187dd812e34d [C75] |
| `NAS_LIST_S06.json` | 436b545c34b67cb4bd852d6158340c23482bb9c5791dfe9faeb63b88b0f4f894 [C76] |
| `NAS_LIST_S08.json` | 7bf5e6f2b801f17432247cb26d4bcf45c5fe0454a18a214567e7647da09f6a19 [C77] |

**时间：** 06 最早 12-14 11:18 跑完 [C52]。批准后的准备约半小时（我的估计）；11:00 前批准，就不会让 241 的卡空等 [N01]。

```claims
C01 | sha | T5\cl1154_ruling_mtr_womd_s08_extra_check_and_move_plan\RULING_CL1154_MTR_WOMD_S08_EXTRA_CHECK_AND_MOVE_PLAN.md | 4c5dbd22db9b0ffc3866ca201f28cfc409132661e0921285d93634411b744f43
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\ACCEPTANCE_PLAN_CL1154_20261214.md | ea4392cc27aa75e74f0d1bf22c740b0a138e52e87546f11c79ce1aae83752053
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_extra139\extra_cert32.py | 3 | contains "waits until the claim table shows who owns"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_06_extra_install.txt | 3 | contains "099ad915d0c06f06f05d7da0b75d0482a80077852492ac1f8c1d7aa8047a6300  cert_check.py"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_extra139\extra_cert32.py | 5 | contains "the card: Queue.card() of zero_queue.py unchanged (two readings 5 s apart with >= 12288 MiB, the same space floor), and then the queue of 139 must be"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_extra139\arm_extra_139.sh | 4 | contains "D=$W/thsxw_mtr_womd08_139_ordercert_20261214/extra_cert32_139_cl1154"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_EXTRA_PC_01.txt | 8 | contains "computes, 32 of 32 bitwise, the queue's folder is unchanged"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_EXTRA_PC_01.txt | 10 | contains "CASE PASS one bit of one action differs: EXTRA_FAILED, exit 4"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_06_extra_install.txt | 7 | contains "EXTRA_WAIT nobody has claimed order__08"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_06_extra_install.txt | 6 | contains "EXTRA_START pid 2361436 limit_s 172800"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_EXTRA_PC_01.txt | 11 | contains "TEST_EXTRA_PC ALL_PASS 10 of 10"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SSH_TOOL_139.txt | 1 | contains "SSH_TOOL C:"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SSH_TOOL_139.txt | 2 | contains "SSH_SHA256 53fac9844bd491c05c5c9e118e0b9744f3478bf0b0c05af5a59eb388f5fe5c4d"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SSH_TOOL_139.txt | 4 | contains "SSH_CALL ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.139"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\fetch_refs.py | 3 | contains "every shard compared with the PC's own formal ledger of seed 08"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\send_3_prepare.sh | 2 | contains "one detached CPU job at nice 19: rehearsal of the waiter with a stand-in program, links"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\arm_241_s08.sh | 6 | contains "grep -q '^PREFLIGHT_OK seed 20261008'"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\wait_241_s08.py | 5 | contains "the run of seed 06 is over: run_s06/queue.log has the line"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\REHEARSE_WAIT_S08_PC_01.txt | 3 | contains "WCASE PASS seed 06 ended with rc 4: refused at once"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_S08_RUN_PC_02.txt | 2 | contains "the run ends before it looks at any row list, nothing is computed"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\build_s08_r2.py | 15 | contains "10_800"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_s08.py | 1 | contains "reads, counts with the formula, reserves on 139, sends the rows to 241"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\s08_run.py | 7 | contains "before every segment the receipt of step 1 is held against this card and the environment again"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_count.py | 3 | contains "N = the largest n in 1..f with   A + Z(n)/u  <=  (W - Z(n))/(v133 + v139) + O*k/2"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_MOVE_PC_02.txt | 3 | contains "CASE PASS 20000 random states: the end with the formula's number is never later than without moving"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_MOVE_PC_02.txt | 4 | contains "CASE PASS count is 0 (slow241)"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_count.py | 13 | contains "gives 0 too, with the reason"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\EXAMPLE_COUNT_01.txt | 1 | contains "EXAMPLE all cards alone: 06 ends 11:18, the 80 rows 14:31 ; v 670 + 624, u 557 passes/s -> N = 8"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\EXAMPLE_COUNT_01.txt | 3 | contains "EXAMPLE others on the cards: 06 ends 15:51, the 80 rows 17:36 ; v 535 + 300, u 301 passes/s -> N = 7"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\EXAMPLE_COUNT_01.txt | 6 | contains "both order rows taken ; v 670 + 624, u 301 passes/s -> N = 2"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_MOVE_PC_02.txt | 12 | contains "CASE PASS 133 takes the last row between the count and the reservation: passed over, 241 gets other free rows only"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_MOVE_PC_02.txt | 13 | contains "CASE PASS 133 takes every free row of 08 first: 241 obtains none, the run on 241 ends and starts nothing"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_MOVE_PC_02.txt | 14 | contains "CASE PASS 20 times: 133, 139 and 241 at the same table at the same moment"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_MOVE_PC_02.txt | 15 | contains "asked again with the same token, the same rows, no row too many"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_MOVE_PC_02.txt | 16 | contains "CASE PASS 241 cannot be reached after the reservation: exit 6, nothing is given back; called again: the same rows"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_MOVE_PC_02.txt | 23 | contains "CASE PASS the wait on 241 ran out: the reserved row is given back (renamed, kept)"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_MOVE_PC_02.txt | 25 | contains "TEST_MOVE_PC ALL_PASS 24 of 24"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_S08_RUN_PC_02.txt | 10 | contains "TEST_S08_RUN_PC ALL_PASS 9 of 9"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\REHEARSE_WAIT_S08_PC_01.txt | 10 | contains "REHEARSE_WAIT_S08 ALL_PASS 9 of 9"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_FETCH_PC_01.txt | 7 | contains "TEST_FETCH_PC ALL_PASS 6 of 6"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\READ_ONCE_01.txt | 4 | contains "seed 06 on 241 has no end mark with rc 0"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_10_s08_entry.txt | 11 | contains "ENTRY evo_nas_s08_a0004 holds the files bound for 08 True"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_10_s08_entry.txt | 5 | contains "SAME_AS_06 08"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\MOVE_CONF.json | 24 | contains "/var/tmp/thsxw_mtr_womd08_139_20261212/production/formal"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SSH_TOOL_139.txt | 5 | contains "SSH_LOG_PY_SHA256 a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\nas_copy.py | 8 | contains "on a host that never held these bytes: every file of <name>.copying is read whole and compared"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_NAS_COPY_PC_01.txt | 9 | contains "called again it keeps the three complete files, writes the rest, the read-back passes"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\make_lists.py | 1 | contains "NAS_LIST_S06.json: 8 zero segments, order ledger, twin"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\nas_copy.py | 22 | contains "FLOOR = 500_000_000_000"
C50 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_NAS_COPY_PC_01.txt | 12 | contains "TEST_NAS_COPY_PC ALL_PASS 11 of 11"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\edit_test_move_r2.py | 1 | contains "had so much work left that one row does fit by hand"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_01.txt | 16 | contains "zero arms V and R, 8 segments ; 241 ; GPU1 GPU-3eb3c46a ; 12-14 08:14 - 12-14 10:11 ; 12-14 11:18 - 12-14 15:51"
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\PACKAGE_SHA256.txt | 0ed171e9acfba9cf93902f12fd58c0aa1a2d9cd8181bd8093404ba81625ef7a6
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\send_1_package.sh | a23fdca3d13ea444c43ae49ede5555c66a9b295a5cb89ebfe331a7ead90e165b
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\send_3_prepare.sh | f535cffbf5ed21569cf1718060c71f03a5e92a88754623467391ee5c39f548bf
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\arm_241_s08.sh | 086e2cf6df26c6c7a2891547ccb2da6f41bce77a07eca92755178589e63930fe
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\MOVE_CONF.json | 74ce803f0fef00d78a873a8b6f5fcec8fcc5759389dde46c4bce837d0df331d9
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\fetch_refs.py | dd2e8d73e6b685727303ddd5221f208b441e7ad771cc8002fda131d731216738
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\pick_refs_139.py | cb8de7ec8946b1a2dfa9949ead46472eff43ee17bfb6ce5fdb7e7ae30aad60b6
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_s08.py | b3eafad5e5536c3d34f29ffc8edcb6db736a746a7d94f2c82748b5d2c0bf9051
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_count.py | ed0d77d458036b4ed130d18b129bdbceb9455f2e767c89f4576849ddcd3c79ba
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\reserve_rows.py | 3a89a63f07deb5493865140c888651fac97fb7457ae04e5b94f2bec16e2b2017
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\read_move_133.sh | bed076f1c36a0e208dbc5143f500fd3eb82394d6172474aee980051e6e5117a1
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\read_move_139.sh | e7531b72561345fb08b59297fa1700afc23313ee644744a62ad1c2534f51bb3d
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\read_move_241.sh | 75d7587a29e71f507d3b37aa5797edec8d303c063123c13dae616c1c47f45675
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\nas_copy.py | e609c25a5097d77afeea98c412a03c04c69c4f386bf3477ab6d49cdca7d4e9a8
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_133\pull_139.py | c2e55bca39429d8b5fd6e47ed9f00de6bd5647d5b5f773baa94e187dd812e34d
C76 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\NAS_LIST_S06.json | 436b545c34b67cb4bd852d6158340c23482bb9c5791dfe9faeb63b88b0f4f894
C77 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\NAS_LIST_S08.json | 7bf5e6f2b801f17432247cb26d4bcf45c5fe0454a18a214567e7647da09f6a19
N01 | nocode | 执行方的建议、安排、做法说明、请求、没有做的事，以及由表中数得到的推断
```
