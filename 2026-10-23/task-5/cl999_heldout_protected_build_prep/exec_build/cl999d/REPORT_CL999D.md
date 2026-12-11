# CL999D 报告：留出缓存与三份账本建成——第 2 步对照逐字节相同（换到 GPU0 也一样）；缓存 4817 个窗口全部 cached，三个表头摘要等于构建回执；三份账本各 4817 行，窗口集合彼此相等且等于缓存集合；属性文件 4817 行核对通过；清单编号在本轮记录中出现 0 次 [C01][C04][C28][C31][C39][C44][C52][C65][C66][C84]

Tier 2 - 判错的代价是套用用上不能用的缓存或账本，丢的是时间和一次重跑；恢复途径：H5、场景、安全键与检查点都没改，缓存与账本都能在新目录重建。本件不读真值，不删文件。[N01]
Action: none
写于 2026-12-08 06:58，执行会话「留出H5前提」。派发 CL999D [C01]，回执 [C02][C03]；补充 01 [C04]，回执 [C05][C06]。交给「留出线7b」。[N01]

## 0 结论（先读这里）

- **第 1–6 步全部做完，没有触发任何停止条件。** [N01]
  - 第 2 步的两个正对照逐字节相同 [C28][C31]，三个反对照都拒绝了，且没有留下输出目录 [C22][C23][C24][C25]。
  - 第 3–5 步的检查都是 PASS [C44][C52][C66]，各自的必败情形都是 FAIL [C45][C53][C67]。
  - 显存没有报错，四段 GPU 运行都是 rc 0 [C29][C55][C56][C57]。
- **交给 7b 的路径与摘要**见第 5 节。241 写入目录 W = `/home/thsxw/cl999_ho7b_decision`。[N01]
- **要你知道的一件事**（第 6 节）：三份账本跑完前，我读状态时只遮了录制名，没遮锚点时间戳。所以 6 份记录里留下了 7 个留出窗口的 16 位时间戳，共 70 行 [C87]。之后的读取已改为一并遮掉 [C91][C92]。按规则没有删文件。[N01]

## 1 第 0 步

- 派发回执 PASS，记的摘要等于收到的字节 [C02][C03]；补充 01 的回执同样如此 [C05][C06]。[N01]
- 派发与补充里的理由，没有被文件反驳的。[N01]
- 验收计划与 4 个工具的摘要，在第一次运行前（00:54:46）记下 [C07][C08]；之后没有改动 [C09][C10][C11][C12]。[N01]
- 补充 01 第 4 条：00:55 时残留的只读 find（pid 219600）已经退出 [C13]。[N01]
- GPU0 按负责人 00:36 的原话“剩余显存够用就行”办 [C15]。每段运行前都读了剩余显存，见第 2、4 节。[N01]

## 2 第 2 步：入口与开发集对照（00:57:38–01:09:11）[N01]

- **清单途径（补充 01 第 2 条）。** [N01]
  - 241 上解密 51395 字节，权限 600，摘要等于期望值 [C16]。明文留在 W 的 transfer 目录。
  - A5 必败情形：期望摘要改一位 → PREP STOP，rc 3，没有留下临时目录 [C17][C18]。
  - 4817 个窗口全部在安全键里，安全键也全部在窗口里 [C19]。准备步 PASS [C21]。
- **反对照**（控制作业 [C34]）：[N01]
  - neg_a，命令行给的 draft 摘要改一位 → REFUSED [C22]；
  - neg_b，signed 记录副本的首字节改掉 → REFUSED [C23]；
  - neg_c，21 个窗口对 20 个键 → REFUSED [C24]；
  - 三个输出目录事后都不存在 [C25]。
- **缓存正对照**（开发集前 20 个窗口）：[N01]
  - HEADER.json 与正式开发缓存字节相同，摘要 b3beef9b [C26]；
  - 40 个文件，每个都与正式同名文件字节相同 [C27]；自检（错开 20 行比）找到 0 行相等 [C33]；
  - 判定 PASS [C28]。
- **账本正对照**（20261007 检查点，GPU0，batch 128，full，highest）：[N01]
  - 开跑前 GPU0 剩余 19800 MiB [C29]；
  - 20 行都等于正式账本同一窗口的那行，分片字节相同 [C30]；
  - 自检（与 20261006 的正式账本比）找到 0 行相等 [C32]；
  - 判定 PASS [C31]。HEADER.json 也与正式相同 [C100]。
  - 开发集正式账本当时跑在物理 GPU1；这次换到 GPU0，结果可以逐字节复现。

## 3 第 3–4 步：属性文件与留出缓存（01:11:03–02:43:56）[N01]

- 主作业脚本 [C35]，作业文件摘要 [C36]。都 nice 19，缓存不用 GPU。[N01]
- **峰值（B3）**：按开发缓存体量推算约 3.90 GB，可用空间的十分之一约 218.7 GB [C37]，通过。[N01]
- **留出缓存**：[N01]
  - 4817 行，4817 个不同窗口，全部 cached [C39]；01:11:03 开始，02:43:52 结束，rc 0 [C101][C38]。
  - 表头摘要 edccc2b6，WINDOWS.jsonl 摘要 908f3340（全值见 C40）。
  - 三个表头摘要都等于构建回执 [C41][C42][C43]，期望值 h5 41f9583d、provenance 132ea04f、manifest f0e4b74d [C47][C48][C49]。
  - 判定 PASS [C44]。A6 必败情形（期望的 h5 摘要改一位）给出 no，判定 FAIL [C46][C45]。
  - 入口生产 H5 期间以读盘为主：01:47 时进程处于等待 IO 状态，CPU 4.9% [C95]。所以比开发集慢，开发集 2915 个窗口用时 19 分 42 秒。
- **属性文件**（第 3 步）：[N01]
  - 四列；4817 行，与缓存窗口集合两向都差 0 [C50]；
  - recording_id 与 vehicle_day 都等于缓存 meta，各 4817 行；空城市 0 [C51]；
  - 判定 PASS [C52]。A7 必败情形（拿开发集控制缓存去对）判定 FAIL [C54][C53]。

## 4 第 5 步：三份账本（串行，GPU0）[N01]

| 系统 | 开跑前 GPU0 剩余 | 时段 | 行 | 动作 | HEADER | LEDGER.jsonl | 检查点 |
|---|---|---|---|---|---|---|---|
| 20261006 | 20042 MiB | 02:43:56–04:02:49 | 4817 | 3139908 | c1378fc1 | 5659bad5 | 84e51bcd |
| 20261007 | 19152 MiB | 04:02:49–05:19:44 | 4817 | 3139908 | ee086a11 | adbab74f | e5faf007 |
| 20261008 | 22824 MiB | 05:19:45–06:49:18 | 4817 | 3139908 | 28115338 | 14437930 | 2fc343be |

- 表中读数出处：GPU0 [C55][C56][C57]；时段 [C69][C70][C71][C72][C73][C74]；写出行数与动作数 [C58]；HEADER 与 LEDGER.jsonl 全值见 C59–C64；检查点全值见 C96–C98。[N01]
- 三份的检查点摘要都等于绑定值，缓存表头绑定相符，每行都绑定到缓存 npz [C59][C61][C63]。[N01]
- 窗口集合彼此相等，且等于 4817 个 cached 窗口；每个窗口的动作数在三份间相同 [C65]。判定 PASS [C66]。[N01]
- A8 必败情形：把前两个检查点摘要对调，两份给出 no，判定 FAIL [C68][C67]。[N01]
- 账本工具自带的 10% 容量检查，三份都通过 [C58]。[N01]

## 5 交给 7b 的路径与摘要（W = `/home/thsxw/cl999_ho7b_decision`）[N01]

| 产物 | 路径 | 摘要 |
|---|---|---|
| 留出缓存 | W/cache | HEADER edccc2b6，WINDOWS.jsonl 908f3340（全值见 C40） |
| 账本 20261006 | W/ledger_s20261006 | HEADER c1378fc1（全值见 C59），LEDGER.jsonl 5659bad5（全值见 C60） |
| 账本 20261007 | W/ledger_s20261007 | HEADER ee086a11（全值见 C61），LEDGER.jsonl adbab74f（全值见 C62） |
| 账本 20261008 | W/ledger_s20261008 | HEADER 28115338（全值见 C63），LEDGER.jsonl 14437930（全值见 C64） |
| 逐窗属性文件 | W/inputs/window_attributes.csv | c4add5b3（全值见 C20），4817 行 |
| 缓存窗口表 | W/inputs/windows_ho7b.csv | 2b2b877e（全值见 C99） |

- 这些目录名都避开了套用驱动的禁用片段。确认侧清单的明文在 W/transfer，权限 600，没有打印过 [C16]。[N01]

## 6 结束读数与其他

- **第 6 步读数** [N01]：
  - 目录字节数：缓存 3985589386 [C76]；三份账本各 23148481840 [C77][C78][C79]；W 合计 73593482615 [C80]。
  - /home 可用空间：开始 2186966413312 [C82]，结束 2092397522944 [C83]。
  - 各段用时：对照 11 分 33 秒，缓存 1 小时 32 分 49 秒，账本 1 小时 18 分 53 秒、1 小时 16 分 55 秒、1 小时 29 分 33 秒。主作业 01:11:02–06:49:20 [C69][C74][C75]。
  - 清单编号（A9）：本轮 187 份文件，确认侧清单的 243 个编号出现 0 次 [C85][C84]。这 187 份包括 CL999D 的计划、代码、脚本、记录、公钥，以及我在 CL999D 的 29 次 SSH 调用 [C88][C89]。自检：对清单本身计数为 243，大于 0 [C86]。
- **锚点时间戳遗留（要你知道）。** [N01]
  - 状态读取 r1 遮了录制名与车日 [C81]，但账本输出尾部 `录制|时间戳|ego` 里的 16 位时间戳没遮。这个时间戳大致对应录制的时刻。
  - 留在 st_main_07、08、09 三份记录，以及对应的 SSH 调用 6414、6422、6428 的输出里：共 70 行，7 个不同时间戳 [C87][C90]。
  - 我没有读这些值去推算录制，也没有删文件。06:44 起改用 r2 读取，把这种时间戳一并遮掉；本地用合成行测过 [C91][C93]，最后一次读取遮了 21 行 [C92]。
  - 要不要对这 6 份文件另作处理，由你定。
- **SSH 调用。** 本轮发出的脚本，摘要都记在 sent_scripts_sha.txt [C94]。#6385 与 #6393 是放到后台的启动，包装器返回 timeout，作业在 setsid 下照常运行（见第 2、3 节的结束标记）。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999D_HELDOUT_CACHE_FORWARD.md | 74e125e6ce871a83b7a4929f650fe2a9690e8417fe3124bfb64713857735dd1e
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_DISPATCH_CL999D_HELDOUT_CACHE_FORWARD_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl999_heldout_protected_build_prep\CLAIMS_DISPATCH_CL999D_HELDOUT_CACHE_FORWARD_2.txt | 2 | contains "74e125e6ce871a83b7a4929f650fe2a9690e8417fe3124bfb64713857735dd1e"
C04 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999D.md | f9f8cdc5bef05ced6b8f80b951853f68e086b29de1b204ddcb26d0649db57106
C05 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_01_CL999D_3.txt | regex ^RESULT: PASS$ | exactly 1
C06 | line | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_01_CL999D_3.txt | 2 | contains "f9f8cdc5bef05ced6b8f80b951853f68e086b29de1b204ddcb26d0649db57106"
C07 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\PLAN_SHA256.txt | 1 | contains "recorded 2026-12-08 00:54:46 before the first run"
C08 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\ACCEPTANCE_PLAN_CL999D.md | 2917bc46abe49e481e33a24484a8c2c008ade12bbb7287db2f7d0f45ea8faab3
C09 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\code\ho7b_cache_entry.py | 0f1c73e07115f62714d5a9fdbbefefec2ffba4723f0afba8568116a22180183c
C10 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\code\ho_check.py | c0e5803e56cddbdfde51f23a221f465c8132f87d9b6efd7d2563eca661cc2a53
C11 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\code\ctl_check.py | b36011be73452c85c0f779496e2f05fefecbe3697a898db2cc7d69a1ac3a242a
C12 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\code\prep_ho7b_inputs.py | 5a78559d56d63e629bb7f5fe1ed2cd042663b8401ecd067bda1e649804e29e87
C13 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\s1_241_stage_console.txt | 9 | contains "leftover find 219600 alive: no"
C14 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\s1_241_stage_console.txt | 8 | contains "0, 100 %, 12623 MiB, 19528 MiB, 32607 MiB"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\owner_message_2026-12-08_0036.txt | 2 | contains "剩余显存够用就行，100% 占用且有两个进程不是阻碍"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\s2_241_decrypt_prep_console.txt | 11 | contains "DECRYPT bytes 51395; mode 600; digest equals expected: yes"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\s2_241_decrypt_prep_console.txt | 13 | contains "PREP STOP: list digest differs from the expected value"
C18 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\s2_241_decrypt_prep_console.txt | 15 | contains "prep_neg rc 3; scratch dir exists after: no"
C19 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\s2_241_decrypt_prep_console.txt | 20 | contains "safe keys rows 4817; qualified 4817; windows not in safe keys 0; safe keys not among windows 0"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\s2_241_decrypt_prep_console.txt | 22 | contains "window_attributes.csv bytes 495319 sha256 c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430"
C21 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\s2_241_decrypt_prep_console.txt | 27 | contains "PREP VERDICT: PASS"
C22 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_ctl_05.txt | 23 | contains "approval draft digest given on the command line is not the signed 816d8a18"
C23 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_ctl_05.txt | 25 | contains "approval signed file missing or its digest is not the signed 14ecc30a"
C24 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_ctl_05.txt | 27 | contains "window set differs from the qualified safe keys: 1 not in safe keys, 0 safe keys not in the set"
C25 | output | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_ctl_05.txt | regex ^neg_. output dir exists after: no$ | exactly 3
C81 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\st_main.sh | 10 | contains "<REC>"
C26 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_ctl_05.txt | 54 | contains "cache HEADER.json bytes equal to formal: yes (control b3beef9b"
C27 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_ctl_05.txt | 56 | contains "cache files listed 40; hash to their row 40; bytes equal to the formal file 40"
C28 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_ctl_05.txt | 58 | contains "CACHE CONTROL VERDICT: PASS"
C29 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_ctl_05.txt | 60 | contains "0, 100 %, 12351 MiB, 19800 MiB, 32607 MiB"
C30 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_ctl_05.txt | 72 | contains "rows equal to the formal row of the same window 20; shards hash to row 20; shard bytes equal to formal 20"
C31 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_ctl_05.txt | 74 | contains "LEDGER CONTROL VERDICT: PASS"
C32 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_ctl_05.txt | 73 | contains "self-test (must find 0): rows equal to the other system formal row: 0"
C33 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_ctl_05.txt | 57 | contains "self-test (must find 0): control rows equal to formal lines 21..40: 0"
C34 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s3_241_controls.sh | 6c4e7ebb8398713af86940305fea296e0fea98a3533c57d3579b5f7dfff13d82
C100 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_ctl_05.txt | 71 | contains "ledger HEADER.json bytes equal to formal: yes"
C35 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | f0c0d73afa8075d17105248c9efa09bbc1f3b16a54238541cc12081811707fd3
C36 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\s4_241_main_console.txt | 1 | contains "job file sha256 4c943da01ebf5f223b553630328014f2a8477ee037b30f3f4002b3fb0a9c5357"
C37 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 23 | contains "estimate for 4817 windows 3895448641; available 2186966409216; one tenth 218696640921"
C101 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 4 | contains "2026-12-08 01:11:03 cache start"
C38 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 5 | contains "2026-12-08 02:43:52 cache end rc 0"
C39 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 58 | contains "cache rows 4817; distinct windows 4817; status counts [('cached', 4817)]"
C40 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 59 | contains "cache HEADER sha256 edccc2b6ba953d6e57efedcb2c611b7155dd6ae8d96986f382694b62ce5ef8a8; WINDOWS.jsonl sha256 908f3340ca55cbdef27df7dc4adb7659daffffa0a7667bcb768604c2f378ad88"
C41 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 61 | contains "h5_sha256 equals 0.h5 of the receipt: yes"
C42 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 62 | contains "provenance_sha256 equals the receipt: yes"
C43 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 63 | contains "scene_manifest_sha256 equals input_manifest_sha256: yes"
C44 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 65 | contains "HO CACHE CHECK: PASS"
C45 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 74 | contains "HO CACHE CHECK: FAIL"
C46 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 70 | contains "h5_sha256 equals 0.h5 of the receipt: no"
C47 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 30 | contains "H5SHA=41f9583d19493dbbbab084498001226ce43f0ee478759ecd2e585dc792653c3c"
C48 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 31 | contains "PROVSHA=132ea04f3bc3526c446599ae546defc31a5bb53a0211cb8723762deefc42e96a"
C49 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 32 | contains "MANSHA=f0e4b74dc1b6413456e050477a3d4462c5fa4ee5739e1c14b5b1ebe1ef35d0c8"
C50 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 78 | contains "rows 4817; distinct ids 4817; ids not in cache 0; cache windows not in attributes 0"
C51 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 79 | contains "recording_id equal to cache meta 4817; vehicle_day equal to cache meta 4817; empty city 0"
C52 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 80 | contains "ATTRIBUTES CHECK: PASS"
C53 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 84 | contains "ATTRIBUTES CHECK: FAIL"
C54 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 82 | contains "ids not in cache 4817"
C55 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 88 | contains "0, 100 %, 12109 MiB, 20042 MiB, 32607 MiB"
C56 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 101 | contains "0, 100 %, 12999 MiB, 19152 MiB, 32607 MiB"
C57 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 114 | contains "0, 100 %, 9327 MiB, 22824 MiB, 32607 MiB"
C58 | output | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | regex ^..skipped.: 0, .written.: 4817, .repaired.: 0, .not_cached.: 0, .actions.: 3139908, .*.ok.: true | exactly 3
C59 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 127 | contains "ledger ledger_s20261006: rows 4817; actions 3139908; HEADER sha256 c1378fc1e19e4d6ab94b2c760795c3fda3ae85d28dada25fd1c9131485643df1; checkpoint digest equals bound: yes; cache header binds: yes"
C60 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 128 | contains "LEDGER.jsonl sha256 5659bad53f3b471cd2f90871fd66a13d74012cf4a0ebc63efa28021386ff54e6"
C61 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 129 | contains "ledger ledger_s20261007: rows 4817; actions 3139908; HEADER sha256 ee086a113088769c8a163dccfbe37a649cbea828b63b42804ee84388e93aed16; checkpoint digest equals bound: yes; cache header binds: yes"
C62 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 130 | contains "LEDGER.jsonl sha256 adbab74fa1d110fd28a398e85be296db8dec40e9336e8e828b1fd839471b7e68"
C63 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 131 | contains "ledger ledger_s20261008: rows 4817; actions 3139908; HEADER sha256 2811533823f15f897f31c5ddfaafcf2ca0183e6c64be3cb3a36eefa7a04fc05b; checkpoint digest equals bound: yes; cache header binds: yes"
C64 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 132 | contains "LEDGER.jsonl sha256 144379305b9b2312f26ada55512b8aa9eef06ebca61bdac728ab803889204a6b"
C65 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 133 | contains "cached windows 4817; ledger window sets equal to each other and to the cached set: yes; per-window action counts equal: yes"
C66 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 134 | contains "LEDGERS CHECK: PASS"
C67 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 143 | contains "LEDGERS CHECK: FAIL"
C68 | output | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | regex checkpoint digest equals bound: no | exactly 2
C69 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 10 | contains "2026-12-08 02:43:56 ledger_20261006 start"
C70 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 11 | contains "2026-12-08 04:02:49 ledger_20261006 end rc 0"
C71 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 12 | contains "2026-12-08 04:02:49 ledger_20261007 start"
C72 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 13 | contains "2026-12-08 05:19:44 ledger_20261007 end rc 0"
C73 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 14 | contains "2026-12-08 05:19:45 ledger_20261008 start"
C74 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 15 | contains "2026-12-08 06:49:18 ledger_20261008 end rc 0"
C75 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 18 | contains "2026-12-08 06:49:20 job end"
C76 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 147 | contains "bytes cache 3985589386"
C77 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 148 | contains "bytes ledger_s20261006 23148481840"
C78 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 149 | contains "bytes ledger_s20261007 23148481840"
C79 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 150 | contains "bytes ledger_s20261008 23148481840"
C80 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 156 | contains "bytes W 73593482615"
C82 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 21 | contains "5670303567872 2186966413312  73% /home"
C83 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 158 | contains "5764872458240 2092397522944  74% /home"
C84 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\count_ids_cl999d_final.txt | 189 | contains "ids in list 243; total occurrences 0"
C85 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\count_ids_cl999d_final.txt | 1 | contains "files 187; calls 29"
C86 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\count_ids_cl999d_final.txt | 191 | contains "ids in list 243; total occurrences 243"
C87 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\count_ts_heldout_01.txt | 1 | contains "files 6; lines 70; distinct timestamps 7"
C88 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\run_count_ids_cl999d.sh | 327670615865d3976d47cf612a48cd95f125b7ab5c087791f3d7fa2cfe53a6ca
C89 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\count_ids_in_records.py | 3bdbec5c6acbcbff775b16551f231425046433cee02450428be913f9356a1325
C90 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\count_ts_distinct.sh | c34e81677feb131f19efebf36ce38c689ef7a8ba46564c69f3c794d479369963
C91 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\st_main_r2.sh | a549960268dee88d0ae924a54c6af0d3a9cbbfb354a6f4c73404c23fa7bcfb70
C92 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | 167 | contains "masked timestamps on 21 lines"
C93 | output | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\test_fm_r2_01.txt | regex ^<REC>.<TS>.ego actions=5$ | exactly 1
C94 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\sent_scripts_sha.txt | dd36cc81aa469330cf5c6ce52a8cf83916cb7a2e4fb873b97908b23250e48fb9
C95 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_load_01.txt | 2 | contains "pcpu 4.9 nice 19 state DNl"
C96 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 64 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
C97 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 65 | contains "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645"
C98 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 66 | contains "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"
C99 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\s2_241_decrypt_prep_console.txt | 21 | contains "windows_ho7b.csv bytes 298706 sha256 2b2b877ef9bfaf46a3a8f4769a6d9ba2da25e106a360ecab29eb8009f6ddf985"
N01 | nocode | executor report of CL999D steps 0 to 6: controls, held-out cache, attributes, three ledgers, end readings, timestamp leftover
```
