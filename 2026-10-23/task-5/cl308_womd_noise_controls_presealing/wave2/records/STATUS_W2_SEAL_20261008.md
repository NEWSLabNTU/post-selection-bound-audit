# CL477 第二波：种子 20261008 的封存与验收核对

写前读钟：2026-11-23 23:16（+08:00）。照 CL557 的读取程序（`records/STATUS_W2_SEAL_CHECK_PREP.md`（`572697ae168a41e019a01b6cd1548fca87c303247313b7ab6863b01ff7cbfa92`） 第 5 节，`records/STATUS_W2_CL557_RECEIVED.md`（`ea34e16fbf6c66c790202e022598fd2705979ebb0b373e8291c40ed8b15fdea0`） 第 2 节）执行。本文件不批准、不启动任何东西。

## 1 程序与结果

1. 链结束：看门读数 `records/watch_w2b/W2B_WATCH_20261123_230014.txt`（`a474c2d8afece167c22f44283e0197dd46b8b536f12fc0549cc87ff9deb5a16c`；请求 2026-11-23T15:00:14.455655+00:00 至 2026-11-23T15:00:15.850764+00:00）：

```
STAGE 2026-11-23T22:08:38,551913316+08:00 seal_20261008 start mode=cpu
STAGE 2026-11-23T22:35:40,403863621+08:00 seal_20261008 end rc=0
STAGE 2026-11-23T22:35:40,546908389+08:00 accept_20261008 start mode=cpu
STAGE 2026-11-23T22:59:42,176765791+08:00 accept_20261008 end rc=0
CHAIN_W2B 1 1 0
chain_ended {"time": "2026-11-23T23:00:08.156+0800", "rc": 0, "stops": []}
EVENT chain_ended launcher_not_running
```

2. 两份冻结清单 `records/SEAL_CHECK_PRE_RUN.sha256`（`e3331458ba24f49b45db5cbaf6b7cf1fb408165e5609099ef9fac2d8a4131636`）、`records/SEAL_VALUES_PRE_RUN.sha256`（`533b6ed6512ef6efdda069a8f33612c6e7df483294d4dc6523806336b6a43410`） 共 22 项，本脚本现在重算全部相同；下面四次运行的脚本与运行器摘要（运行前、运行后）都等于清单里的条目，退出码都是 0：

| 输出 | 脚本 | 摘要 | 开始 | rc |
|---|---|---|---|---|
| `records/SEAL_20261008_FETCH_OUTPUT.txt`（`46001a9c1a55004d75e183fb9201c2a6a05fc93b9d6927cbf05badb95bf3f4e1`） | `fetch_seal_02.py` | `09e8fe9afaf4a3561ae67efce21f40e90cf0be35d3f387c37e0e4aab14ba1c5e` | 2026-11-23 23:00:34 +0800 | 0 |
| `records/SEAL_20261008_CHECK_03_OUTPUT.txt`（`91568f8e2603ca2f0a3d67ec2f93e0add6e51bd9121ec49ff57c6a83500edaf3`） | `check_seal_03.py` | `b5bf69c1ed19c35decc92132728352937ce053cc0c9e5eb5f8a662934396ccb5` | 2026-11-23 23:00:55 +0800 | 0 |
| `records/SEAL_20261008_VALUES_OUTPUT.txt`（`712e7e7c8ad31c26986a083857357cdb153a1096b9a4f5e81fdb2ae69e0d02ff`） | `seal_branch_values.py` | `1af7e11ff1c7015c703be1552b67d8916c078ce31c503057c4e7334c72f6703a` | 2026-11-23 23:01:11 +0800 | 0 |
| `records/SEAL_20261008_VALUES_COMPARE_OUTPUT.txt`（`e5d95b852d1c2f6d85082ff2c7cc9fc3e9418f3f869fa93f33b019f9e7221ead`） | `compare_check_lines.py` | `783c18da229a8465157de99bd880d844e6c57829285ca22900d1d2a8f68828d1` | 2026-11-23 23:01:16 +0800 | 0 |

3. 取回只一次：`[ssh_log] #2518 host=10.4.42.241 rc=0`；目录 `records/review_seal_20261008_20261123_230034`；`RAW.txt`（`9e844a159ee89408c5273d3f25cdd8ac165139fe3efd7952642f284d08f79ce4`），`REQUEST.sh`（`e335b0b6176dcee8cea054ddd6d511112247821b5f6e6c58e36ae61e58e86d65`）；RAW 的 `NOW 2026-11-23T23:00:35,795125127+08:00`，晚于 `chain_ended`。
4. 核对（带自检）：正式部分 PASS 67 行、DIFFERENT 0 行、NOT IN REHEARSAL 0 行，`checks 67, different 0`；自检 `self-test mutations 24, missed 0 []`（`SELF-TEST CAUGHT` 24 行）。
5. 逐项值：`checks 67, different 0`；与核对输出逐行比较：`compared lines 68 68`；`summary lines ['checks 67, different 0'] ['checks 67, different 0']`；`SAME`。07 演练比较的是 69 行，多的一行是 07 正式部分的 NOT IN REHEARSAL（1 行）；08 上为 0，相应分支照常执行。
6. 核对输出里的三行原样：

```
values: seal 2026-11-23T22:08:39+0800 to 2026-11-23T22:35:11+0800, 1592.4 s; files 51532, bytes 34709167550
seal receipt sha256 (the binding the acceptance lacks): c77eac614fa07e3ed6f09f73b346fbae798df1b2252b70de3742506b76375395
not compared: shard bytes and content (the seal and the acceptance each recomputed them; about 35 GB); identity-map rows; the CL250 ledger files and the checkpoint (copied constants; the acceptance hashed the ledger itself); code bytes at seal time (only now); STOP / YIELD between readings; monitor reasons text
```

## 2 只在 08 上才走的分支（CL557 第 2 节；这些分支第一次在真实输出上执行）

观察值与预期值取自 `records/SEAL_20261008_VALUES_OUTPUT.txt`（`712e7e7c8ad31c26986a083857357cdb153a1096b9a4f5e81fdb2ae69e0d02ff`），逐项相同。“本波”三项（S6、S7、S8）在 08 上预期为 False，观察值也是 False。过长的值只列开头，全文见所注行号。

| 核对 | 标记 | 观察值 | 预期值 |
|---|---|---|---|
| PASS S6 ROSTER, K, PSEUDOTRUTH are this wave's: 3 items compared | expected value differs from the rehearsal (seed 08: False) | [false, false, false]（第 230 行） | [false, false, false]（第 231 行） |
| PASS S7 pin binds this seed: 1 items compared | first run of this branch on real output (CL557 section 2) | true（第 238 行） | true（第 239 行） |
| PASS S7 pin is this wave's: 1 items compared | expected value differs from the rehearsal (seed 08: False) | false（第 242 行） | false（第 243 行） |
| PASS S8 identity map is this wave's: 1 items compared | expected value differs from the rehearsal (seed 08: False) | false（第 249 行） | false（第 250 行） |
| PASS A2 seal started <= seal written (<= file time) <= acceptance start <= checked <= written: 1 items compared | first run of this branch on real output (CL557 section 2) | true（第 289 行） | true（第 290 行） |
| PASS A2 identity map, pin, R, V last written before the seal started: 4 items compared | first run of this branch on real output (CL557 section 2) | {"CODE_PIN.json": true, "GATE_R_20261008.json": true, "GATE_V_20261008.json": true, "IDENTITY_MAP.jsonl": true}（第 294 行） | {"CODE_PIN.json": true, "GATE_R_20261008.json": true, "GATE_V_20261008.json": true, "IDENTITY_MAP.jsonl": true}（第 295 行） |
| PASS A4 manifest metadata = partition reviews: 80 items compared | first run of this branch on real output (CL557 section 2) | {"N1/a0": {"HEADER.json": ["2d6104e4044f5eec9bb6aa7587ac017a1729f287c1f3c56406bd6441a38ceca6", 2157], "INDEX.jsonl": ["3f0e23735e2872bf082aec4697f8afeadec1335f8…（第 313 行） | {"N1/a0": {"HEADER.json": ["2d6104e4044f5eec9bb6aa7587ac017a1729f287c1f3c56406bd6441a38ceca6", 2157], "INDEX.jsonl": ["3f0e23735e2872bf082aec4697f8afeadec1335f8…（第 314 行） |
| PASS V2 reference review N1_0 = its delivered digest: 1 items compared | first run of this branch on real output (CL557 section 2) | "80f06454e097c95bed13fd7ba31e9a8ad6a113179a4c1f8b06c674e5166d0d40"（第 317 行） | "80f06454e097c95bed13fd7ba31e9a8ad6a113179a4c1f8b06c674e5166d0d40"（第 318 行） |
| PASS V2 all ten partition reviews: as many checks as N1_0, 0 different, frozen checker, unchanged, rc 0: 80 items compared | first run of this branch on real output (CL557 section 2) | {"N1/a0": {"after": ["c7ce4800de75331461a52280dd301e261277bdf802b0f76dc783f2255f6f3e48"], "end": ["0"], "meta": {"HEADER.json": ["2d6104e4044f5eec9bb6aa7587ac01…（第 321 行） | {"N1/a0": {"after": ["c7ce4800de75331461a52280dd301e261277bdf802b0f76dc783f2255f6f3e48"], "end": ["0"], "meta": {"HEADER.json": ["2d6104e4044f5eec9bb6aa7587ac01…（第 322 行） |
| PASS G2 guard: ticks in the interval, all clean: 2 items compared | first run of this branch on real output (CL557 section 2) | [true, 0]（第 331 行） | [true, 0]（第 332 行） |
| PASS G2 guard: largest gap at most 120 s: 1 items compared | first run of this branch on real output (CL557 section 2) | true（第 336 行） | true（第 337 行） |
| PASS G2 chain W2B: one start, done once, never halted: 1 items compared | first run of this branch on real output (CL557 section 2) | "1 1 0"（第 343 行） | "1 1 0"（第 344 行） |
| PASS G2 launcher CHAIN_ENDED: rc 0, no stops, after the acceptance: 3 items compared | first run of this branch on real output (CL557 section 2) | {"after_accept": true, "rc": 0, "stops": []}（第 348 行） | {"after_accept": true, "rc": 0, "stops": []}（第 349 行） |

- 标为“第一次在真实输出上执行”的 10 项，标为“预期与演练不同”的 3 项。
- DETAIL 行原样：

```
S7 seeds the pin binds ['20261006', '20261007', '20261008']（第 235 行）
A2 times ['2026-11-23T22:08:39+08:00', '2026-11-23T22:35:11+08:00', '2026-11-23T22:35:11+08:00', '2026-11-23T22:35:40+08:00', '2026-11-23T22:59:10+08:00', '2026-11-23T22:59:10+08:00']（第 284 行）
A2 seal file mtime 1795444511 seal end epoch 1795444540.399829（第 285 行）
A2 acceptance file mtime 1795445950 acceptance end epoch 1795445982.1708682（第 286 行）
A2 file mtimes {"CODE_PIN.json": 1795361100, "GATE_R_20261008.json": 1795356479, "GATE_V_20261008.json": 1795361050, "IDENTITY_MAP.jsonl": 1795315101} seal started epoch 1795442919.0（第 291 行）
G2 interval 2026-11-23T22:08:38.554874+08:00 to 2026-11-23T22:59:42.170868+08:00 ticks 102 largest gap s 31.0（第 333 行）
G2 CHAIN_ENDED raw {"time": "2026-11-23T23:00:08.156+0800", "rc": 0, "stops": []} acceptance end epoch 1795445982.1708682（第 345 行）
```

## 3 20261008 的门与封存（RAW 里 241 上的文件：名称、摘要、字节、修改时刻）

| 文件 | 摘要 | 字节 | 修改时刻（+08:00） |
|---|---|---|---|
| `SEED_SEAL_20261008.json` | `c77eac614fa07e3ed6f09f73b346fbae798df1b2252b70de3742506b76375395` | 3468 | 2026-11-23 22:35:11 |
| `ACCEPT_20261008.json` | `6d8cda09e2001d018e62f923325bc172e3e1d4fadcb609faa30c708b77a0b988` | 1712 | 2026-11-23 22:59:10 |
| `SEED_MANIFEST_20261008.jsonl` | `c2bb284b9b8b030148f6e09854872dd2933d26d7add8aa5ed92742b8adb91203` | 21149302 | 2026-11-23 22:35:10 |
| `CODE_PIN.json` | `137e83277299a7f16192dc265b8d0ce06c7ff7856a11e6b716dc6d93c1448aab` | 16718 | 2026-11-22 23:25:00 |
| `IDENTITY_MAP.jsonl` | `baa343d75363b1fb73bfaea5689fb87072812776ef8d93ab3024d423c565487a` | 7897602 | 2026-11-22 10:38:21 |
| `GATE_ROSTER.json` | `c299571173e3869b6da6bcbb7a288e129249458f0c0d6c4c845a598ba145f996` | 6078 | 2026-11-22 10:38:21 |
| `GATE_P.json` | `1756636cd3ec506af6a83e27d8c62613b81b484781ea9c254957ca80ab3c74c3` | 6147 | 2026-11-19 12:51:03 |
| `GATE_T.json` | `166b758b2f358db19c37c9049298551f3d9cd81e988227d6b6c0a211e4588623` | 6147 | 2026-11-19 12:51:03 |
| `GATE_U.json` | `0d2361457eedee52d757ce74baf70b22a8dd0d9cf563ba99802d4a0bf300207b` | 6147 | 2026-11-19 12:51:03 |
| `GATE_K.json` | `d9d071f0b9b0c6f09b18d42ccdc09c6c63687ee74b6293764b3756b9dd284906` | 18614 | 2026-11-22 20:58:15 |
| `GATE_PSEUDOTRUTH.json` | `86649a855091c889b32a37d8da36d20192e51f27fad65dcdbcfea02ef4d0375b` | 7864 | 2026-11-22 21:15:11 |
| `GATE_R_20261008.json` | `cef43b2885fafcfc15f5f7a28316934663c1617a6b8cbc16d25cd0fd073a85dc` | 10759 | 2026-11-22 22:07:59 |
| `GATE_V_20261008.json` | `5a34bbfd52b3366824dfc6127d79e306dea1482dd139fa92ed88f688ea7321c7` | 5468 | 2026-11-22 23:24:10 |

```
SEAL_LOG_RESULT {"seal": "20261008", "passed": true, "files": 51532, "manifest_sha256": "c2bb284b9b8b030148f6e09854872dd2933d26d7add8aa5ed92742b8adb91203"}
ACCEPT_LOG_RESULT {"accept": "20261008", "passed": true}
```

- 三份封存文件读取前后各读一次，摘要与字节相同（`REC_AGAIN` 行）。

## 4 只读交叉核对（工作流 `wf_19ed8101-d3b`：6 个视角各重算一部分，每条不符或疑点由 1 个反驳者复查）

- 原始结果 `records/SEAL_20261008_CROSSCHECK_WORKFLOW_RESULT.json`（`f85aa5ded8153b03c87e2346049922bc7d40fc82875c5a56ee005e0dbb6200ea`）；逐代理结果 `records/SEAL_20261008_CROSSCHECK_WORKFLOW_JOURNAL.jsonl`（`be42e95eea5762a98e7440e534eb80569c853d00e6f042d4704b0e5089c805a3`）；工作流脚本 `records/SEAL_20261008_CROSSCHECK_WORKFLOW_SCRIPT.js`（`df65e554a5b914e8418ac179700e175c2dd781822dd72cb3bcf3cfc4a0c56455`）（每个提示原样带纪律第 13 条，并写明只准用 Read 读提示末尾点名的文件）。
- 代理调用扫描 `records/AGENT_SCAN_SEAL_20261008_CROSSCHECK_OUTPUT.txt`（`4ff941a45462df24503bb6665064764910a023b8ac276618beefd5ae0b505a70`）：`transcripts 9 calls {"Read": 258, "StructuredOutput": 9} outside 0`。
- 代理的结论不作证据；本文件里的处理都由本脚本从保存的文件重新算出。核对输出与 VALUES 输出本身没有因此改动。

| 视角 | 比较项：相符 / 不符 / 无法核 | 发现：不符 / 疑点 / 备注 | 代理自报无法核的项 |
|---|---|---|---|
| seal-side | 38 / 0 / 3 | 0 / 0 / 3 | 8 |
| accept-guard-side | 24 / 0 / 1 | 0 / 0 / 1 | 5 |
| branches-08 | 19 / 1 / 2 | 1 / 0 / 4 | 8 |
| manifest-vs-partitions | 12 / 0 / 0 | 0 / 0 / 2 | 7 |
| run-integrity | 18 / 0 / 0 | 0 / 1 / 1 | 9 |
| stop-conditions | 15 / 0 / 0 | 0 / 1 / 2 | 11 |

不符与疑点，逐条（“内容”是代理原话）：

| 编号 | 类别 | 内容 | 反驳者 | 处理 |
|---|---|---|---|---|
| branches-08-1 | mismatch | STATUS_W2_CL557_RECEIVED.md section 2: "07 上 TAG 不打印（只在 08）；DETAIL 只走到 A2 时刻与 G2 区间两处。" | 成立 | 成立，是 `records/STATUS_W2_CL557_RECEIVED.md`（`ea34e16fbf6c66c790202e022598fd2705979ebb0b373e8291c40ed8b15fdea0`） 里一句话写错，不影响任何 PASS / DIFFERENT 行。原句：“07 上 TAG 不打印（只在 08）；DETAIL 只走到 A2 时刻与 G2 区间两处。07 存档的封存文件时间 ≤ 封存结束刻、验收文件时间 ≤ 验收结束刻，在 DETAIL 里可见（07 上这条上界不参与判定）。”。07 演练的 VALUES 输出 `records/SEAL_REHEARSAL_20261007_VALUES_OUTPUT.txt`（`f5bce0cea682936ea82749925a0ba9a57f45abf27df975648d9456b70dad4ab2`） 里 DETAIL 出现在 5 处：`A2 acceptance`、`A2 seal`、`A2 times`、`G2 interval`、`S7 seeds`；TAG 0 行（这半句对）。该记录已交付，不改，以本条为更正。 |
| run-integrity-2 | concern | 'S6 receipts the pin also binds = seal' compares 6 items on seed 08 (K, P, PSEUDOTRUTH, ROSTER, T, U) but 8 on the 07 rehearsal (which also included R_20261007 and V_20261007). The wave-2 pin does not cover R_20261008 or V_20261008, although it was written after both. Whether that is intended cannot be settled from the listed files. | 驳回 | 不改，记下事实，请审查方看是否需要另做。第二波代码钉 `records/review_w2a_close/CODE_PIN.json`（`137e83277299a7f16192dc265b8d0ce06c7ff7856a11e6b716dc6d93c1448aab`） 的 `gate_receipts` 只有 K、P、PSEUDOTRUTH、ROSTER、R_20261006、R_20261007、T、U、V_20261006、V_20261007，种子 08 的 R、V 摘要（cef43b2885fafcfc15f5f7a28316934663c1617a6b8cbc16d25cd0fd073a85dc、5a34bbfd52b3366824dfc6127d79e306dea1482dd139fa92ed88f688ea7321c7）在钉里任何位置都不出现；计划 `../wave2_plan/WAVE2_RUN_PLAN.md`（`0dfcb4ea0d405c006bd8b3aa6d3dd67fe7309920171dc73e0842fa7c6313229b`） 已写明：“GATE_R/V_20261006/07：第二波 pin 写死要它们（`cl308_gpu.py:418`）。”。所以本项在 08 上比 6 项（07 演练是 8）。08 的 R、V 由另外几项绑定：`PASS S6 seal gate receipts = files on 241 now: 8 items compared`；`PASS S6 seal gate receipts = binding record (gates/): 8 items compared`；`PASS S6 GATE_R_20261008.json: local copy = binding record: 1 items compared`；`PASS S6 GATE_V_20261008.json: local copy = binding record: 1 items compared`。 |
| stop-conditions-1 | concern | The stop rule 'a CL417 or CL286 process involved' can be settled only for CL417, and only through the guard flag. No record in scope carries a CL286 indicator, and the occupant of GPU 1 is never listed. | 成立 | 记下。封存与验收都在 CPU 上跑（`STAGE 2026-11-23T22:08:38,551913316+08:00 seal_20261008 start mode=cpu`；`STAGE 2026-11-23T22:35:40,546908389+08:00 accept_20261008 start mode=cpu`），不经 GPU 准入；十个分区的核对各有一行 `no training, CL286 or CL308 co-resident at admission` 为 PASS。本记录范围内的读数只列 GPU 0 的进程属主，GPU 1 的占用者没有记录；本会话对任何进程没有做任何动作（命令扫描）。CL286 的进程在封存与验收期间是否在 241 上，未核。 |

备注（代理原话，不作处理）：

- seal-side-1：There is an unexplained gap of about 30 s between each worker's last write and the end epoch of its stage. P1 does not depend on it.
- seal-side-2：The binding record has a 'SEAL_FILES 3' line that check_seal.py never reads, and its meaning cannot be worked out from the listed files.
- seal-side-3：Of the eight seal gate receipts, only six are bound by the code pin. R_20261008 and V_20261008 are bound only by the binding record and the local copies.
- accept-guard-side-1：Both stages end about 30 s after their worker wrote its receipt and exited. No check covers that time.
- branches-08-2：Branch that ran differently on 08 than on 07 but is neither tagged nor listed in STATUS_W2_SEAL_CHECK_PREP.md section 6
- branches-08-3：A2 'identity map, pin, R, V last written before the seal started' uses the receipt's 'started' field as the reference, not the EPOCH seal start
- branches-08-4：STATUS_W2_SEAL_CHECK_PREP.md section 6 describes 'A2 的回执文件时间上下界' (upper and lower bounds on the receipt file times)
- branches-08-5：Self-test coverage of the 08-only (TAG) branches
- manifest-vs-partitions-1：Task item 2 says each review output 'ends with "===== end rc 0"'. In all ten files the end-rc line is the second-to-last line, and the file ends with the 'script sha256 after' line.
- manifest-vs-partitions-2：None of the 24 self-test mutations exercises 'A4 manifest metadata = partition reviews' or either V2 check. Across every mutation run those three lines are PASS. The negative path of these checks is not shown in this output, so the independent table comparison above is the only evidence beyond the checker's own PASS.
- run-integrity-1：On seed 08 the three checks whose expected value flips (want false) still pass when the seal's values are removed or nulled, so on 08 they confirm only 'not the wave-1 value'. All 24 mutations were still caught by other checks.
- stop-conditions-2：The memory listed per process under 'gpu0' adds up to more than GPU 0's reported usage, so the list may cover more than GPU 0 or use another measure. Every listed process is classed 'other', so this does not change the CL417 reading.
- stop-conditions-3：Several stop-rule branches ran for the first time on real output and have no self-test mutation: chain halt (CHAIN_W2B third field), CHAIN_ENDED rc/stops/order, a YIELD file as distinct from STOP, a nonzero h5_open_refused, a nonzero H5 line outside the seal and acceptance lines (H5_ALL), and a numeric /home value below 10**12. I confirmed the raw values for each of these directly, so nothing was missed in this run.

十个分区核对的准入行（与 stop-conditions-1 有关）：

```
N1_0 PASS no training, CL286 or CL308 co-resident at admission: 1 items compared
N1_1 PASS no training, CL286 or CL308 co-resident at admission: 1 items compared
N1_2 PASS no training, CL286 or CL308 co-resident at admission: 1 items compared
N1_3 PASS no training, CL286 or CL308 co-resident at admission: 1 items compared
N1b_0 PASS no training, CL286 or CL308 co-resident at admission: 1 items compared
N1b_1 PASS no training, CL286 or CL308 co-resident at admission: 1 items compared
N1b_2 PASS no training, CL286 or CL308 co-resident at admission: 1 items compared
N1b_3 PASS no training, CL286 or CL308 co-resident at admission: 1 items compared
N2_0 PASS no training, CL286 or CL308 co-resident at admission: 1 items compared
N2_1 PASS no training, CL286 or CL308 co-resident at admission: 1 items compared
```

## 5 扫描

- 命令扫描 `records/COMMAND_SCAN_SEAL_20261008_OUTPUT.txt`（`9beff444c35f9bc3ac7753eba989c1ecc64bfb8be15c42dbfe580d947617ce98`）：`window 2026-11-23T14:12:35.047Z to 2026-11-23T15:02:53.659Z tool calls 48 {'Bash': 28, 'mcp__ccd_turn__update_plan': 12, 'Workflow': 2, 'Write': 1, 'SendUserFile': 1, 'mcp__ccd_turn__wrap_up': 1, 'Read': 3}`；`## counts {"1:REDIRECT": 2, "2:DELETE": 2, "2:KILL": 3, "2:OVERWRITE": 7, "3:created": 1, "6:compared": 163, "6:different": 0}`。第 1 节标出 2 行：摘要清单的 `set -C` 新建 1 行，记忆文件追加 1 行，其他 0 行。
- 第 2 节（被扫描脚本里的静态文字）比上一窗（records/COMMAND_SCAN_PARTITION_N2_1_OUTPUT.txt）多出的命中：`cl308_womd_noise_controls_presealing/wave2/resume01/check_seal_03.py`：`OVERWRITE \| "        cp = pre['resume01/check_partition_02.py']\n"`。`check_seal_03.py` 那一处是变量名 `cp`，不是复制命令。
- 发送内容扫描 `records/COMMAND_SCAN_SEAL_20261008_BODIES_OUTPUT.txt`（`1455abfaa98d520e9c2ad75e78521b447b45d13002eede9fc05f17b5400f677f`）：`pattern self-test: 10 strings, missed []`；`files 4, flagged lines 0`。
- 本窗之后（23:03）有一条命令把这份扫描的一段重定向到本机 `/tmp/s2_seal.txt`（任务目录之外，没有删除），落在下一扫描窗。

## 6 未核

- 核对输出 `not compared` 一行所列各项（分片字节与内容、身份映射的行、CL250 账本文件与检查点等，见第 1 节第 6 条）。
- 封存与验收期间 GPU 1 的占用者，CL286 的进程是否在 241 上（第 4 节 stop-conditions-1）。
- 种子 08 的 R、V 不在第二波代码钉的 `gate_receipts` 里（第 4 节 run-integrity-2），是否需要另做，请审查方看。
