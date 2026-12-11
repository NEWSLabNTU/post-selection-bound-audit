# CL308 第二波最终报告（种子 20261008）：W2A、十个正幅分区、封存与验收全部完成

写前读钟：2026-11-24 00:12（+08:00）。依据派发 `cl477_cl308_wave2/PROMPT_CL477_cl308_wave2_run.md`（`95765d1a20341191c795f511174f0e4db53fb00d0b39bd4c379531f4df5fd771`） 与裁定 `cl477_cl308_wave2/RULINGS_2026-11-22_0100_cl308_wave2.md`（`903fb437b70fc68b2dcd2e73aa8e3349a8000076f7a36b2562707b9fdaab3756`），计划 `wave2_plan/WAVE2_RUN_PLAN.md`（`0dfcb4ea0d405c006bd8b3aa6d3dd67fe7309920171dc73e0842fa7c6313229b`）。本报告不批准、不启动任何东西。
本版是第二版：数字、时刻、摘要与引文都由 `wave2/resume01/make_report_w2_04.py`（`6ccc62b36b895efa0645b3c6f4d6b9b9cf9b18544616484605832f3739e2a595`）（在内存里改 `wave2/resume01/make_report_w2_03.py`（`d5f010cf16df5d026a2c48d526adb9fb7ea8d288be7421b83c999f89590abf75`） 一处匹配式，后者唯一一次运行在写任何文件之前停下：`wave2/records/REPORT_W2_03_MAKE_OUTPUT.txt`（`d6bfd3532a487b52fbfe964465e907062cae86965f585f34edc8d946f7756ee9`））从保存的文件读出。第一版草稿 `wave2/records/REPORT_CL308_WAVE2_DRAFT.md`（`8cac841500f2c981fb474ab3a0f36cf0f1cfbbc763e60dc0f74c11734cc42b66`） 经只读交叉核对，确认 32 处要改，逐条处理见第 17 节；越界调用的记录 `wave2/records/STATUS_W2_RULE13_OVERSTEP_20261123_2346.md`（`6b3d95e23bd787a271fa3d36858bee1a6fb734fc0ede9e9d4cc7643eaaaadaef`） 与审查方裁定 `cl640_cl308_rule13_2346/RULING_CL308_W2_RULE13_2346.md`（`143378e38fe10a143eb509e7ebe2f7da726402effea5459782ca5491341c4a1e`）。本版没有用任何代理。

## 1 结论

- 链 W2A（`plan_W2A.txt`）11-22 10:37:32 开始、11-22 23:26:59 结束；链 W2B（`plan_W2B.txt` `2474462f64843df53d889676f496056bab088b0be531642e21fb53504a257ea7`）11-22 23:27:29 开始，启动器记下 `CHAIN_ENDED` 11-23 23:00:08，`rc 0`、`stops []`；`CHAIN_W2B 1 1 0`。
- 有 stage 行的 18 个阶段（k、伪真值、R、V、钉、钉核对、十个分区、封存、验收）全部 `rc=0`；`roster_w2` 的 stage 行没有取回，它的结果见第 4 节。
- ROSTER 对 20261008 通过（第 4 节）；K、伪真值、R、V、钉与绑定五份核对全部 `different 0`；十个分区各 59 项、不符 0；封存与验收 checks 67, different 0，self-test mutations 24, missed 0 []，逐项值 SAME。
- 守卫计数：十个分区与封存、验收的 H5GUARD 全为 0（第 12 节）；没有 STOP、YIELD 或未查守卫。
- 请审查方看的三件事：种子 08 的 R、V 不在第二波代码钉的 `gate_receipts` 里（第 6、13 节）；封存与验收期间 CL286 与 GPU 1 的占用者未核（第 13 节）；已交付记录里要更正的几处（第 10 节）。

## 2 各阶段用时

| 阶段 | 开始 | 结束 | 用时 | rc | 来源 |
|---|---|---|---|---|---|
| 链 W2A | 11-22 10:37:32 | 11-22 23:26:59 | 12 h 49 min（769.4 min） | — | `wave2/records/review_w2a_close/RAW.txt` |
| roster_w2 | （stage 行未取回） | — | — | （未取回） | H5GUARD 行时刻 `2026-11-22T10:38:21+0800`，在链开始与 k_w2 开始之间（`wave2/records/review_w2a_close/RAW.txt`） |
| k_w2 | 11-22 10:38:33 | 11-22 20:58:53 | 10 h 20 min（620.3 min） | 0 | `wave2/records/review_k_w2/S80_RAW.txt` |
| pseudo_w2 | 11-22 20:58:53 | 11-22 21:15:54 | 17.0 min | 0 | `wave2/records/review_pseudo_w2/RAW.txt` |
| r_20261008 | 11-22 21:15:54 | 11-22 22:08:57 | 53.0 min | 0 | `wave2/records/review_r_20261008/RAW.txt` |
| v_20261008 | 11-22 22:08:57 | 11-22 23:24:59 | 1 h 16 min（76.0 min） | 0 | `wave2/records/review_w2a_close/RAW.txt` |
| pin_w2 | 11-22 23:24:59 | 11-22 23:25:59 | 1.0 min | 0 | `wave2/records/review_w2a_close/RAW.txt` |
| pincheck_w2 | 11-22 23:25:59 | 11-22 23:26:59 | 1.0 min | 0 | `wave2/records/review_w2a_close/RAW.txt` |
| 等 PUSH58_DONE 与 W2A 结束 | 启动器上膛 11-22 15:54:43 | 条件满足 11-22 23:27:29 | 7 h 32 min（452.8 min） | — | `wave2/records/LAUNCHER_ARM_OUTPUT.txt`；`wave2/records/review_w2a_close/RAW.txt` |
| 启动器决定 | 2026-11-22T23:27:29.478+0800 | — | — | `START`（pincheck_w2 passed） | `wave2/records/review_w2a_close/DECISION.json` |
| pos_20261008_N1_0 | 11-22 23:27:29 | 11-23 01:02:34 | 1 h 35 min（95.1 min） | 0 | `wave2/records/review_pos_20261008_N1_0/RAW.txt` |
| pos_20261008_N1_1 | 11-23 01:02:35 | 11-23 03:00:40 | 1 h 58 min（118.1 min） | 0 | `wave2/records/review_pos_20261008_N1_1/RAW.txt` |
| pos_20261008_N1_2 | 11-23 03:00:41 | 11-23 05:04:47 | 2 h 04 min（124.1 min） | 0 | `wave2/records/review_pos_20261008_N1_2/RAW.txt` |
| pos_20261008_N1_3 | 11-23 05:04:47 | 11-23 07:51:55 | 2 h 47 min（167.1 min） | 0 | `wave2/records/review_pos_20261008_N1_3/RAW.txt` |
| pos_20261008_N1b_0 | 11-23 07:51:55 | 11-23 10:30:03 | 2 h 38 min（158.1 min） | 0 | `wave2/records/review_pos_20261008_N1b_0/RAW.txt` |
| pos_20261008_N1b_1 | 11-23 10:30:03 | 11-23 12:29:07 | 1 h 59 min（119.1 min） | 0 | `wave2/records/review_pos_20261008_N1b_1/RAW.txt` |
| pos_20261008_N1b_2 | 11-23 12:29:08 | 11-23 14:31:13 | 2 h 02 min（122.1 min） | 0 | `wave2/records/review_pos_20261008_N1b_2/RAW.txt` |
| pos_20261008_N1b_3 | 11-23 14:31:13 | 11-23 17:01:21 | 2 h 30 min（150.1 min） | 0 | `wave2/records/review_pos_20261008_N1b_3/RAW.txt` |
| pos_20261008_N2_0 | 11-23 17:01:22 | 11-23 19:42:30 | 2 h 41 min（161.1 min） | 0 | `wave2/records/review_pos_20261008_N2_0/RAW.txt` |
| pos_20261008_N2_1 | 11-23 19:42:30 | 11-23 22:08:38 | 2 h 26 min（146.1 min） | 0 | `wave2/records/review_pos_20261008_N2_1/RAW.txt` |
| seal_20261008 | 11-23 22:08:38 | 11-23 22:35:40 | 27.0 min | 0 | `wave2/records/review_seal_20261008_20261123_230034/RAW.txt` |
| accept_20261008 | 11-23 22:35:40 | 11-23 22:59:42 | 24.0 min | 0 | `wave2/records/review_seal_20261008_20261123_230034/RAW.txt` |
| 链 W2B（到 CHAIN_ENDED） | 11-22 23:27:29 | 11-23 23:00:08 | 23 h 32 min（1412.6 min） | 0 | `wave2/records/review_seal_20261008_20261123_230034/RAW.txt` |

- 十个分区合计 1361.1 min；封存加验收 51.1 min；从链 W2A 开始到 `CHAIN_ENDED` 36 h 22 min（2182.6 min）。
- 归档（ssh_log #1411）与部署（#1413）各只一次调用，时刻见第 3 节两份状态记录；它们没有 stage 行。

## 3 归档与部署清单

- 第 1 步状态 `wave2/records/STATUS_W2_STEP1_ARCHIVE.md`（`94564ff808927d0bfdcd4038acaa5a166dbb991a68e220ffb256dbff8b940d62`）；第 2 步状态 `wave2/records/STATUS_W2_STEP2_DEPLOY.md`（`a4bc19234112e76370cbf86ceb6a436cebaaf11190925b321c99fb722c408c16`）；第 5 步（等 PUSH58_DONE）`wave2/records/STATUS_W2_STEP5_PUSH58.md`（`4b8acf64574a25b7b579f332a717bbef7c8774e48190a3445eef70b75c85af2d`）；`PUSH58_DONE.md` `cl477_cl308_wave2/PUSH58_DONE.md`（`5154bf07f40cc6a9d6fd022af1a8b007894148107b3cd3a6a3ea003f69ac2052`）。
- 两步用到的 ssh_log 编号：#1410、#1411、#1413。
- 归档记录 `wave2/records/ARCHIVE_WAVE1.json`（`034c80588aa1608846393d0f7016ae79dca715e560524242d7ed9d4e693099bc`）：时刻 `2026-11-22T10:36:27+0800`，`all_equal True`，`code_wave1_equals_wave1_pin True`，`ktest_renamed work/ktest -> work/ktest_wave1`。

- 第 1 步状态原句：“`work/gates/` 的 23 个文件字节复制到 `work/gates_wave1/`，逐文件核摘要，全部相等。复制后整个目录设为只读。”
- 第二波期间 `gates_wave1` 没有变：11-23 00:48 的绑定读数 `wave2/records/review_binding_now/RAW.txt`（`dfab249dbce805711d1bddc3925cd9e47e22447cc42c5e42d2ae60898e809d83`）（`[ssh_log] #1801 host=10.4.42.241 rc=0`）里 `gates_wave1/` 的 23 份与 `code_wave1/` 的 3 份，摘要逐份等于下表的归档值（本脚本比较）。那次读数之后到链结束，未再读（未核）。

复制到 `work/gates_wave1/` 的 23 份（逐份 `equal`）：

| 文件 | 摘要 | 字节 | equal | 来源 |
|---|---|---|---|---|
| `ACCEPT_20261006.json` | `3723f7f27f3721b7dfb655f2cacdb4ae037806cb2d8e4e48044069da7d332682` | 1712 | True | `gates/ACCEPT_20261006.json` |
| `ACCEPT_20261007.json` | `0b1efe94c24a2d5d62266100865dbc04dfbb96eecca93d03cb69cb8139b59d6f` | 1712 | True | `gates/ACCEPT_20261007.json` |
| `CODE_PIN.json` | `4da65dcd043aed70c9ec25833b75127c058dc5a4e5aa6d3116c83146387a6a30` | 12640 | True | `gates_wave1_moved/CODE_PIN.json` |
| `DENIAL_TEST.json` | `44d9ee2ddad59aea27d7511bac5bf13a3bd8190b183f8f3530bd74d414dd0048` | 5701 | True | `gates/DENIAL_TEST.json` |
| `GATE_K.json` | `e72a4b205066a95b044558896bd3896467f8abe3cbce7280b3057d1f4da4519e` | 13993 | True | `gates_wave1_moved/GATE_K.json` |
| `GATE_P.json` | `1756636cd3ec506af6a83e27d8c62613b81b484781ea9c254957ca80ab3c74c3` | 6147 | True | `gates/GATE_P.json` |
| `GATE_PSEUDOTRUTH.json` | `b8aec9547000e72bcaf37c7e3bc86fe240be4c897bfabfaf7b9a24ff913d1659` | 7468 | True | `gates_wave1_moved/GATE_PSEUDOTRUTH.json` |
| `GATE_ROSTER.json` | `284c31d299024dd4f66aae70124673d10c17e7437d59a474255522000f21893b` | 5636 | True | `gates_wave1_moved/GATE_ROSTER.json` |
| `GATE_R_20261006.json` | `ef62b5069c2cea759eb5796aa505025d748a67bb627206bbf1a674742fd774e1` | 10769 | True | `gates/GATE_R_20261006.json` |
| `GATE_R_20261007.json` | `9128af7907a66a906b1242f37a5c7d9308d2047cfd9b44043ecdbe090d0fb8be` | 10815 | True | `gates/GATE_R_20261007.json` |
| `GATE_T.json` | `166b758b2f358db19c37c9049298551f3d9cd81e988227d6b6c0a211e4588623` | 6147 | True | `gates/GATE_T.json` |
| `GATE_U.json` | `0d2361457eedee52d757ce74baf70b22a8dd0d9cf563ba99802d4a0bf300207b` | 6147 | True | `gates/GATE_U.json` |
| `GATE_V_20261006.json` | `e7e710f0d9b55e9ae8e29eb0fc34165cf599f92c61d5874296ca06d478fe3b11` | 5469 | True | `gates/GATE_V_20261006.json` |
| `GATE_V_20261007.json` | `118c61a3bf8a47e0acc25062c6a435e376a95fb15807885ac5ae506975b0f537` | 5469 | True | `gates/GATE_V_20261007.json` |
| `GUARD_CHANGE_RECORD.json` | `6dc2126f381c172260e6fb06c16e65d8d0cb97d33aad3693540dcb248bdb7b1b` | 31076 | True | `gates/GUARD_CHANGE_RECORD.json` |
| `IDENTITY_MAP.jsonl` | `844bae602b8460739c72a05308284c06734e75b20baadac2572ddcd060e850b7` | 6907600 | True | `gates_wave1_moved/IDENTITY_MAP.jsonl` |
| `INSPECT_ROSTER.json` | `e42277d414bdad5f22ddefb99653ea752590b45939157eaf2f06ff2baae7ca6f` | 5657 | True | `gates/INSPECT_ROSTER.json` |
| `SEED_MANIFEST_20261006.jsonl` | `48dff7403e9a3895604281c71503143367da27a8372b10679c1b86653a67e7d8` | 21149302 | True | `gates/SEED_MANIFEST_20261006.jsonl` |
| `SEED_MANIFEST_20261007.jsonl` | `9069d6b8e87954bf30d196c0dbaaaa1eeb16612516d8c140426451ca37d90037` | 21149302 | True | `gates/SEED_MANIFEST_20261007.jsonl` |
| `SEED_SEAL_20261006.json` | `7d791fd8919039bde1728613bf69f70fb9d87d47195900a66a7504e5b5686c8f` | 3468 | True | `gates/SEED_SEAL_20261006.json` |
| `SEED_SEAL_20261007.json` | `88735d965f8792a72d9c8828cf850a0814ea7988cb6ef42c5c00ded51345a423` | 3468 | True | `gates/SEED_SEAL_20261007.json` |
| `V_20261006.jsonl` | `f087e25dffaaaad3f718af9aa8b0f529e38c077ee0f85f947e54b6816e0b825d` | 2164657 | True | `gates/V_20261006.jsonl` |
| `V_20261007.jsonl` | `df414dd389923ed787186841b4fc6116d4de7c34230039f06eb13fb5e52ced11` | 2164657 | True | `gates/V_20261007.jsonl` |

- 移到 `work/gates_wave1_moved/`（`mv`，不删除）的 5 份：`CODE_PIN.json` `4da65dcd043aed70c9ec25833b75127c058dc5a4e5aa6d3116c83146387a6a30`；`GATE_K.json` `e72a4b205066a95b044558896bd3896467f8abe3cbce7280b3057d1f4da4519e`；`GATE_PSEUDOTRUTH.json` `b8aec9547000e72bcaf37c7e3bc86fe240be4c897bfabfaf7b9a24ff913d1659`；`GATE_ROSTER.json` `284c31d299024dd4f66aae70124673d10c17e7437d59a474255522000f21893b`；`IDENTITY_MAP.jsonl` `844bae602b8460739c72a05308284c06734e75b20baadac2572ddcd060e850b7`。
- 第一波钉住的三个文件，复制到 `work/gates_wave1/code_wave1/`：`cl308_common.py` `7704c4ad89f2a63edbba22792ef21d18c709abfce561bd731e9f6d8583947faa`；`cl308_config.json` `e713eff6c7cceb4bf08a84ecca01d1dd757ceab3513f3157a4b10de6c2a20cb7`；`sandbox.sh` `83e468adb4dc21057428fcb3cee2f118747cd763aecee78c40bdf2f7fba708d0`。
- 留在 `work/gates/` 的 18 份：`ACCEPT_20261006.json`、`ACCEPT_20261007.json`、`DENIAL_TEST.json`、`GATE_P.json`、`GATE_R_20261006.json`、`GATE_R_20261007.json`、`GATE_T.json`、`GATE_U.json`、`GATE_V_20261006.json`、`GATE_V_20261007.json`、`GUARD_CHANGE_RECORD.json`、`INSPECT_ROSTER.json`、`SEED_MANIFEST_20261006.jsonl`、`SEED_MANIFEST_20261007.jsonl`、`SEED_SEAL_20261006.json`、`SEED_SEAL_20261007.json`、`V_20261006.jsonl`、`V_20261007.jsonl`。

部署清单 `wave2/records/manifest_w2.sha256`（`069cfdaa7b8816fc8148f997de627ba5044f442781edb8449717bf748dcd968e`）（16 项；三个种子文件等于本机拟议版本，本脚本重算相同）：

| 文件 | 摘要 |
|---|---|
| `admission.py` | `231c41120166a450b891c40ea94c49e3b8d05f40382841ee98dc74e9915e6bb1` |
| `chain.sh` | `27a3a34bb511d0800aafe5015bfcb00e522362cbcc9c85d4e7f7c818ee29d36b` |
| `cl308_common.py` | `6918ead2ad4d660dbf98a088920711b938700fada36f1febb58abf168ff8eed7` |
| `cl308_config.json` | `d6fb735716872cca6d8cc2e23060c9f8141e5a8bf448a6ba28bea390d8a125b0` |
| `cl308_consumer.py` | `2a59b539503ee48a7c54b2dd6d8ab9218bb85adb8f2361ae955759a15f04a6dd` |
| `cl308_cpu.py` | `52e8078bb71e3f9e11993eb7222c76fea3ca91cc15ae9e564914ad89952e98bc` |
| `cl308_forward.py` | `2b76c78a5139a6341bb8dddc896249a5cbb491ebdff2ab2950f2c49a83b45ba8` |
| `cl308_gpu.py` | `20b07f9b8fa053ad45750fb78c0a26340d5947f3ac8395f8c058e27c7ad6ba24` |
| `cl308_kernel.py` | `87dd559ba07ecb93b6533744a09146693f0542566dea74564b9fda33a2f19987` |
| `cl308_trace.py` | `b4837097e0f49dea6db22b43f9a3343653502baef9c12e5771e1770613034184` |
| `denial_test.py` | `4123757d523d2ef26787df0dba1d29ff586e5c2245c88960af6e0c50c24160a8` |
| `inspect_roster.py` | `4e9adaebb139c81c882f8d76204b87144fc963152356259f7ef0c900b5d9d62c` |
| `sandbox.sh` | `c43347ad8372d869ccc31b6d26dc2148480dcd8b0fe6ba69c681a0769aaf993f` |
| `stage.sh` | `0e88a38bc94aaeb1f1c4d666b658d97cadd32538c124d0ebc803b6fbcc1e97e4` |
| `tests/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `tests/cl308_reference.py` | `11dd01198c08fc01db344892b693609ae39438611f53ff7983438427e71379d0` |

第 2 步状态记录的部署核对与处理（原样）：

> - 部署的代码等于 `manifest_w1r7`；
> - 第一波已归档（`ARCHIVE_WAVE1.json` 存在）；
> - 241 上无 CL308 进程。
> - **`stage.sh`：** 保持 `0e88a38bc94aaeb1f1c4d666b658d97cadd32538c124d0ebc803b6fbcc1e97e4`，未改回。
> - **`SEEDS` 行注释：** 未改。
> - **新部署清单 `ctl/manifest_w2.sha256`：** SHA-256 `069cfdaa7b8816fc8148f997de627ba5044f442781edb8449717bf748dcd968e`，本机副本 `wave2\records\manifest_w2.sha256`。按它核对代码目录逐文件相符，没有清单以外的文件。
> - **偏离记录 `work/DEVIATION_WAVE2.md`：** SHA-256 `06e8668acb72c168615a90ad1b43330755309871b3c6d62290d5cda2991b6349`，本机副本 `wave2\records\DEVIATION_WAVE2.md`，摘要相同。

- 偏离记录 `wave2/records/DEVIATION_WAVE2.md`（`06e8668acb72c168615a90ad1b43330755309871b3c6d62290d5cda2991b6349`），各节标题：`# CL308 第二波（种子 20261008）偏离记录`；`## 1 方案 A：三个文件只追加 20261008`；`## 2 `stage.sh` 的两个摘要`；`## 3 各阶段：重做或沿用`；`## 4 第一波文件的归档位置（241，`/home/thsxw/cl131/cl308_womd_noise_w1/work/`）`。
- 偏离记录里计划的摘要写成 `0dfcb4ea4d405c006bd8b3aa6d3dd67fe7309920171dc73e0842fa7c6313229b`，正确的是 `0dfcb4ea0d405c006bd8b3aa6d3dd67fe7309920171dc73e0842fa7c6313229b`（本脚本重算计划文件）；勘误 `wave2/records/ERRATA_CL308_RECORDS_2026-11-22.md`（`ab66dfbd9bf5a4e0e5823ba554416a0a95a28251effe25212ce0d688e4c2f23c`） 与 `wave2/records/ERRATA_CL308_ADDENDUM_01.md`（`6d772b075ffd90773bd702e45290c805d087d4165dc523f8f1a972228b6ee364`） 已写明，偏离记录不重出。
- 第 2 步状态记录里 241 上三份 diff（`ctl/w2_notes/cl308_common.py.diff` `fc7f063c…`、`ctl/w2_notes/cl308_config.json.diff` `8edc517c…`、`ctl/w2_notes/sandbox.sh.diff` `8b57e4ef…`）与本机拟议目录的三份 diff（`proposed/cl308_common.py.diff` `64366cf0…`、`proposed/cl308_config.json.diff` `07cfd768…`、`proposed/sandbox.sh.diff` `4761a5ad…`）摘要不同；两组在不同地方生成，没有比较内容（未核）。

## 4 20261008 的 ROSTER、K、伪真值、R、V 与代码钉

- **ROSTER**：`roster_w2` 写出后 10:39 的只读读数 ssh_log #1415（脚本 `s66_w2_roster_check.sh`，第一波日志里的一行），输出 `cl131_post_seed2_tools/phase_b/ssh_log/1415_10.4.42.241/stdout.txt`（`619a16f19217ca93e0846589856d5449b39f31af2029108c4bf93f0409c6539d`）。下面是它的第 3 行到 `=== end` 之前（第 1、2 行是两张卡的显存读数，未列）：

```
c299571173e3869b6da6bcbb7a288e129249458f0c0d6c4c845a598ba145f996  /home/thsxw/cl131/cl308_womd_noise_w1/work/gates/GATE_ROSTER.json
baa343d75363b1fb73bfaea5689fb87072812776ef8d93ab3024d423c565487a  /home/thsxw/cl131/cl308_womd_noise_w1/work/gates/IDENTITY_MAP.jsonl
844bae602b8460739c72a05308284c06734e75b20baadac2572ddcd060e850b7  /home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1/IDENTITY_MAP.jsonl
passed True failures {} fail_samples []
per_seed {"20261006": {"actions_incl_order": 2505514, "bytes": 3746795532, "main_actions": 2427836, "order_rows": 77678, "windows": 5858}, "20261007": {"actions_incl_order": 2505514, "bytes": 3746795532, "main_actions": 2427836, "order_rows": 77678, "windows": 5858}, "20261008": {"actions_incl_order": 2505514, "bytes": 3746795532, "main_actions": 2427836, "order_rows": 77678, "windows": 5858}}
totals_ok True lexical True npz True
ledger digests bound ['20261006', '20261007', '20261008']
identity map: rows 5858 5858 same keys True rows failing the wave rule 0
```

- 封存时 241 上 ROSTER 回执的摘要 `c299571173e3869b6da6bcbb7a288e129249458f0c0d6c4c845a598ba145f996`，与该读数第一行相同。
- 保存的核对脚本只用了这份读数的一部分：W2A 收尾核对取它的 GATE_ROSTER 摘要（`receipts['ROSTER'] = re.findall(r'^([0-9a-f]{64})  \S+/gates/GATE_ROSTER\.json$', out66, re.M)[0]`）；绑定核对取两份身份映射的摘要与身份映射规则那一行。`passed`、`per_seed`、`totals_ok`、`ledger digests bound` 几行没有被任何保存的脚本比较，依据只是这份读数本身。
- R 的调查分支跑了（R 核对输出原样）：

```
PASS max at or below R_FAIL_M (0.001)
PASS investigation needed = max above R_INVESTIGATE_M
PASS investigation: three windows
PASS investigation: first window is the worst row window
PASS investigation: E1 bitwise in every window: 3 items compared
PASS investigation: E2 deterministic in every window: 3 items compared
PASS investigation: explained
investigation {"explained": true, "reading": "explained = the formal batch is reproduced bitwise from the cache and repeated forwards are deterministic; E2/E3 show whether the remaining difference follows the batch shape", "windows": [{"E1_formal_batch_rebuilt_bitwise_equal": true, "E2_repeat_deterministic": true, "E2_s0_repeat_formal_size_bitwise_equal": true, "E3_max_abs_m_by_batch_size": {"14":…（全文见 R 核对输出）
```

- 验收回执 `ACCEPT_20261008.json`：`6d8cda09e2001d018e62f923325bc172e3e1d4fadcb609faa30c708b77a0b988`，1712 字节（封存时 241 上的读数）。

| 核对 | 输出 | 汇总 | 值 | 没比的 |
|---|---|---|---|---|
| K | `wave2/records/K_REVIEW_CHECK_OUTPUT.txt`（`4d8882ce74a374b2d57add678e178d4f31828b1a9097314ec47bf209f49dd746`） | `checks 37, different 0` | `partitions 30, seconds 37182.3, home available 4553952919552` | not compared: the test shards themselves (K verifies and removes them); HEADER / INDEX of the ktest directories; runtime platform, nice and thread settings; wall times; P, T, U and ROSTER receipts; any other gates_wave1 file |
| 伪真值 | `wave2/records/PSEUDO_REVIEW_CHECK_OUTPUT.txt`（`551bb616bb95c62a8598a9749cb9a12ac869f2a425756cb38cb7db5e690245e4`） | `checks 31, different 0` | `seeds 3, seconds 976.9` | not compared: per-window values (the gate stores none); runtime platform, nice and thread settings; wall times; the ROSTER receipt; any other gates_wave1 file |
| R | `wave2/records/R_REVIEW_CHECK_OUTPUT.txt`（`ae7d2eeaa0abe52f42500447b41320006c3946282a63458fe3ef70fcf7434653`） | `checks 69, different 0` | `values: max_abs_traj_xy30_m 0.00012969970703125, max_abs_probs 5.900859832763672e-06, T1D mean mm 0.0007362086819878458, T1D max mm 0.02201199811232013, windows > 0.01 mm 31, seconds 3123.3` | not compared: per-row values (the gate stores none); GPU memory; max_abs_probs (the gate sets no limit); E3 values; platform, nice and thread settings; wall times |
| V、钉、钉核对（W2A 收尾） | `wave2/records/W2A_CLOSE_REVIEW_CHECK_OUTPUT.txt`（`e6f2f9cf7a73eeebdaec8aa9282a8862882820262807365246670a428e5ba4b4`） | `checks 76, different 0` | `ROSTER reference: ssh_log #1415`；`values: V seconds 4511.8, gpu_mem {"max_allocated": 2100440576, "max_reserved": 3944742912}; guard checks 911, largest gap s 30.885`；`pin gate_receipts names: K P PSEUDOTRUTH ROSTER R_20261006 R_20261007 T U V_20261006 V_20261007` | not compared: shard arrays (compared on 241 by gate V itself; only its record digest and line counts are held here); per-line action and batch numbers of that record; GPU memory; wall times; platform, nice and thread settings |
| 绑定（23 日 00:48） | `wave2/records/BINDING_NOW_CHECK_OUTPUT.txt`（`8dc9a63cd9a81f87404d08d7062bf972c857022a22c79838f98c8707100b1c6d`） | `checks 21, different 0` | — | not compared: identity-map rows (their rule was checked at 10:39; the bytes are unchanged if the digest passes); compare_common / compare_config / compare_sandbox of the reader; the CL250 ledger; gates_wave1_moved |

- 本机保存的回执副本与封存时 241 上的摘要逐份相同：`GATE_K.json` `d9d071f0b9b0c6f09b18d42ccdc09c6c63687ee74b6293764b3756b9dd284906`；`GATE_PSEUDOTRUTH.json` `86649a855091c889b32a37d8da36d20192e51f27fad65dcdbcfea02ef4d0375b`；`GATE_R_20261008.json` `cef43b2885fafcfc15f5f7a28316934663c1617a6b8cbc16d25cd0fd073a85dc`；`GATE_V_20261008.json` `5a34bbfd52b3366824dfc6127d79e306dea1482dd139fa92ed88f688ea7321c7`；`CODE_PIN.json` `137e83277299a7f16192dc265b8d0ce06c7ff7856a11e6b716dc6d93c1448aab`。
- 伪真值回执自己的状态字段：`"status": "array arithmetic PASS / production equivalence pending"`（`wave2/records/review_pseudo_w2/GATE_PSEUDOTRUTH.json`（`86649a855091c889b32a37d8da36d20192e51f27fad65dcdbcfea02ef4d0375b`）；与第一波同一字段相同，见伪真值核对）。
- 第二波代码钉的 `gate_receipts`：K、P、PSEUDOTRUTH、ROSTER、R_20261006、R_20261007、T、U、V_20261006、V_20261007。

## 5 十个分区与封存、验收

“最低余量”照各分区余量记录：时刻、当时空闲 MiB、距要求；距要求 = 空闲加本任务进程再减 8192（推断，即若此刻准入会读到的空闲）。N1_0、N1_1 没有余量记录。

| 分区 | 起止 | 用时 min | 核对 | 守卫 ticks | 准入时空闲 MiB | 最低余量 | 状态记录 | 交付清单 |
|---|---|---|---|---|---|---|---|---|
| N1_0 | 2026-11-22T23:27:29 至 2026-11-23T01:02:34 | 95.1 | `checks 59, different 0` | 190 | 18707 | （无余量记录） | `wave2/records/STATUS_W2_PARTITION_N1_0.md`（`3cd8c5844b1211157b2d72978de38d42a525d90ea60fef36b61582103b1854c3`） | `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1_0.txt`（`e807feddf17916989204c73e62c7c19442bd7f67c544992d6d7ab101446578ec`） |
| N1_1 | 2026-11-23T01:02:35 至 2026-11-23T03:00:40 | 118.1 | `checks 59, different 0` | 236 | 22849 | （无余量记录） | `wave2/records/STATUS_W2_PARTITION_N1_1_r2.md`（`0aca5f34fa4d9e8df2ad761ead16c35978e6507369963671f7281b7846a14f4c`） | `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1_1.txt`（`2f86a18291838aaebbc6e2a88d05b22725b0b33540e87733aa0e5a3856744fc2`） |
| N1_2 | 2026-11-23T03:00:41 至 2026-11-23T05:04:47 | 124.1 | `checks 59, different 0` | 247 | 19575 | 04:48:04，3760 MiB，距要求 -26 | `wave2/records/STATUS_W2_PARTITION_N1_2.md`（`52a97004874fa289e9dc2083687383b779d519c622349a788c4ba5bc0e4beb6b`） | `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1_2.txt`（`1249a81ba960af71103dd84a243ccba4d866d5858313f6301786ba0f5b27bc7b`） |
| N1_3 | 2026-11-23T05:04:47 至 2026-11-23T07:51:55 | 167.1 | `checks 59, different 0` | 333 | 12015 | 07:11:10，6115 MiB，距要求 +2329 | `wave2/records/STATUS_W2_PARTITION_N1_3.md`（`cf0273930077aa4ff5b57d1e2804c282927e008ef112facce06d947bb2eb39ae`） | `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1_3.txt`（`131f4895e103184545f6c8b5c2f8157bccf9776b6eb0bd9b7764e5e89cd1c059`） |
| N1b_0 | 2026-11-23T07:51:55 至 2026-11-23T10:30:03 | 158.1 | `checks 59, different 0` | 316 | 10825 | 09:00:26，5843 MiB，距要求 +2057 | `wave2/records/STATUS_W2_PARTITION_N1b_0.md`（`37f72b49a2e20dff7c0ab703fbc82e09dc0354de183313d931dd4382d3a1e241`） | `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1b_0.txt`（`8db6929be50640b9beb03df9b0fa941cdafc65c97f064c2abf5eff02765a7851`） |
| N1b_1 | 2026-11-23T10:30:03 至 2026-11-23T12:29:07 | 119.1 | `checks 59, different 0` | 237 | 12745 | 12:13:57，6139 MiB，距要求 +2353 | `wave2/records/STATUS_W2_PARTITION_N1b_1.md`（`29bd7d8912f53daa0b7a8ba7ae68ffd3027ba6e2dcf0bd8495d68c25c2c302ea`） | `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1b_1.txt`（`9d22c7e137ddf88c933a9d8fdc2a1456c478e2f939fb78684d039af95f35160c`） |
| N1b_2 | 2026-11-23T12:29:08 至 2026-11-23T14:31:13 | 122.1 | `checks 59, different 0` | 244 | 12659 | 14:16:05，7591 MiB，距要求 +3805 | `wave2/records/STATUS_W2_PARTITION_N1b_2.md`（`f2660b2d86458cb6b5bf5ab016d256bb41690853aa7f643039ffcf1d22486929`） | `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1b_2.txt`（`503411797b195a7876853fef2210e163149ee883dead28a6a12d3d2ca50980e6`） |
| N1b_3 | 2026-11-23T14:31:13 至 2026-11-23T17:01:21 | 150.1 | `checks 59, different 0` | 299 | 11611 | 14:32:08，7199 MiB，距要求 +3413 | `wave2/records/STATUS_W2_PARTITION_N1b_3.md`（`c9aad6a9e059f457ae6e71edd689f48bae073b84032d8ee547115afd2bc586cd`） | `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1b_3.txt`（`d5b34d707360f53bdfa589d1a72545c550cd3fcdd5778c77cd0cf64e51afbf8d`） |
| N2_0 | 2026-11-23T17:01:22 至 2026-11-23T19:42:30 | 161.1 | `checks 59, different 0` | 321 | 12221 | 17:11:59，4487 MiB，距要求 +703 | `wave2/records/STATUS_W2_PARTITION_N2_0.md`（`8ecbee0a5f9c48c192546c4c42bc28403f98c070b09bf80118631a7ac30e2d1a`） | `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N2_0.txt`（`38404417ddcf11ea9c73dd344c2f0701008224fb6b1746d447d69d332effdbc6`） |
| N2_1 | 2026-11-23T19:42:30 至 2026-11-23T22:08:38 | 146.1 | `checks 59, different 0` | 292 | 15613 | 20:53:15，10520 MiB，距要求 +6736 | `wave2/records/STATUS_W2_PARTITION_N2_1.md`（`1dc6d2c37572abb7f037cadf50ba08b6b8619b15804ad25604e1b067abcd5b31`） | `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N2_1.txt`（`ecc555acc0dd634445b9acff5bb65417a716560261ac278a05d8776cbefdc2bf`） |

- 十份核对输出都由同一个核对脚本 `check_partition_02.py` 写出（每份第一行的脚本与摘要）。N1_0 到 N1b_0 的取回、核对、状态与余量由本会话逐条运行（N1b_0 的取回没有经 `run_check2.sh`，第 8 节）；N1b_1 起由存好的复核脚本 `review_partition_02.sh` 一次运行（CL566）。RAW 与核对输出只在未查守卫为 0 时交付（CL557 对 s89 守卫行的要求），十份都满足。
- 封存与验收：`wave2/records/STATUS_W2_SEAL_20261008.md`（`e6d68dc6d759904ab79b2a08afaafd57aef4ef9a826bae1ed4e44d93d45acb67`）。`checks 67, different 0`；`self-test mutations 24, missed 0 []`；`compared lines 68 68`；`SAME`。
- 只在 08 上才走的分支（CL557 第 2 节）：第一次在真实输出上执行 10 项，“本波”预期为 False 的 3 项，观察值都等于预期值；逐项见封存记录第 2 节。

```
values: seal 2026-11-23T22:08:39+0800 to 2026-11-23T22:35:11+0800, 1592.4 s; files 51532, bytes 34709167550
SEAL_LOG_RESULT {"seal": "20261008", "passed": true, "files": 51532, "manifest_sha256": "c2bb284b9b8b030148f6e09854872dd2933d26d7add8aa5ed92742b8adb91203"}
ACCEPT_LOG_RESULT {"accept": "20261008", "passed": true}
```

## 6 读取器两波配置应填的路径与摘要（计划第 3.5 节，方案二）

计划第 3.5 节原文：

> - **第一波：** `gates_dir`、`code_pin`、`identity_map`、`guard_change` 指向 `$T/work/gates_wave1/…`；三个种子文件指向 `$T/work/gates_wave1/code_wave1/…`；`data_dir` 仍是 `$T/work/data`（06/07 的分区不动）。
> - **第二波：** `gates_dir` 为 `$T/work/gates`，`data_dir` 为 `$T/work/data`，`code_pin` 与 `identity_map` 为 `gates` 下的新文件；三个种子文件指向 `$T/code/`（第二波版本）；`deviation` 指向第 3.1 节第 5 步的偏离记录。
> - **20261008 的 noise_gates 条目：** ROSTER 在方案一指第一波的（`gates_wave1/GATE_ROSTER.json` 或复制回来的同一份），在方案二指第二波的；P、T、U 指第一波的；K、伪真值、R、V、封存、钉住记录指第二波的；`guard_change` 指第一波的（`receipts.py:397`）。
> - **账本：** `ledgers['20261008']` 的 header、index、identities 三个摘要为 `f9878fb4…`、`377c0ffb…`、`018e82f1…`，目录为 `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008`。

路径由 `cl308_common.py` 的 `T = '/home/thsxw/cl131/cl308_womd_noise_w1'`（本机拟议副本，摘要等于部署清单）与计划给的相对位置拼出；摘要分别取自归档记录（第一波）、封存时 241 上的读数（第二波）、部署清单与 `LEDGER_SHA`。

| 配置 | 项 | 241 上的路径 | 摘要 |
|---|---|---|---|
| 第一波 | gates_dir | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1/` | 逐文件见第 3 节 ARCHIVE 表（23 份） |
| 第一波 | code_pin | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1/CODE_PIN.json` | `4da65dcd043aed70c9ec25833b75127c058dc5a4e5aa6d3116c83146387a6a30` |
| 第一波 | identity_map | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1/IDENTITY_MAP.jsonl` | `844bae602b8460739c72a05308284c06734e75b20baadac2572ddcd060e850b7` |
| 第一波 | guard_change | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1/GUARD_CHANGE_RECORD.json` | `6dc2126f381c172260e6fb06c16e65d8d0cb97d33aad3693540dcb248bdb7b1b` |
| 第一波 | common_py | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1/code_wave1/cl308_common.py` | `7704c4ad89f2a63edbba22792ef21d18c709abfce561bd731e9f6d8583947faa` |
| 第一波 | config_json | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1/code_wave1/cl308_config.json` | `e713eff6c7cceb4bf08a84ecca01d1dd757ceab3513f3157a4b10de6c2a20cb7` |
| 第一波 | sandbox_sh | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1/code_wave1/sandbox.sh` | `83e468adb4dc21057428fcb3cee2f118747cd763aecee78c40bdf2f7fba708d0` |
| 第一波 | data_dir | `/home/thsxw/cl131/cl308_womd_noise_w1/work/data/` | 06 的清单 `48dff7403e9a3895604281c71503143367da27a8372b10679c1b86653a67e7d8`，07 的清单 `9069d6b8e87954bf30d196c0dbaaaa1eeb16612516d8c140426451ca37d90037` |
| 第二波 | gates_dir | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/` | 逐文件见本节末表（封存时 241 上 13 份）与第 3 节“留在 gates”的 18 份 |
| 第二波 | data_dir | `/home/thsxw/cl131/cl308_womd_noise_w1/work/data/` | 08 的清单 `c2bb284b9b8b030148f6e09854872dd2933d26d7add8aa5ed92742b8adb91203` |
| 第二波 | code_pin | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/CODE_PIN.json` | `137e83277299a7f16192dc265b8d0ce06c7ff7856a11e6b716dc6d93c1448aab` |
| 第二波 | identity_map | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/IDENTITY_MAP.jsonl` | `baa343d75363b1fb73bfaea5689fb87072812776ef8d93ab3024d423c565487a` |
| 第二波 | common_py | `/home/thsxw/cl131/cl308_womd_noise_w1/code/cl308_common.py` | `6918ead2ad4d660dbf98a088920711b938700fada36f1febb58abf168ff8eed7` |
| 第二波 | config_json | `/home/thsxw/cl131/cl308_womd_noise_w1/code/cl308_config.json` | `d6fb735716872cca6d8cc2e23060c9f8141e5a8bf448a6ba28bea390d8a125b0` |
| 第二波 | sandbox_sh | `/home/thsxw/cl131/cl308_womd_noise_w1/code/sandbox.sh` | `c43347ad8372d869ccc31b6d26dc2148480dcd8b0fe6ba69c681a0769aaf993f` |
| 第二波 | deviation | `/home/thsxw/cl131/cl308_womd_noise_w1/work/DEVIATION_WAVE2.md` | `06e8668acb72c168615a90ad1b43330755309871b3c6d62290d5cda2991b6349` |
| 20261008 noise_gates | ROSTER（方案二：第二波） | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/GATE_ROSTER.json` | `c299571173e3869b6da6bcbb7a288e129249458f0c0d6c4c845a598ba145f996` |
| 20261008 noise_gates | P（第一波） | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1/GATE_P.json` | `1756636cd3ec506af6a83e27d8c62613b81b484781ea9c254957ca80ab3c74c3` |
| 20261008 noise_gates | T（第一波） | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1/GATE_T.json` | `166b758b2f358db19c37c9049298551f3d9cd81e988227d6b6c0a211e4588623` |
| 20261008 noise_gates | U（第一波） | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1/GATE_U.json` | `0d2361457eedee52d757ce74baf70b22a8dd0d9cf563ba99802d4a0bf300207b` |
| 20261008 noise_gates | K | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/GATE_K.json` | `d9d071f0b9b0c6f09b18d42ccdc09c6c63687ee74b6293764b3756b9dd284906` |
| 20261008 noise_gates | 伪真值 | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/GATE_PSEUDOTRUTH.json` | `86649a855091c889b32a37d8da36d20192e51f27fad65dcdbcfea02ef4d0375b` |
| 20261008 noise_gates | R | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/GATE_R_20261008.json` | `cef43b2885fafcfc15f5f7a28316934663c1617a6b8cbc16d25cd0fd073a85dc` |
| 20261008 noise_gates | V | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/GATE_V_20261008.json` | `5a34bbfd52b3366824dfc6127d79e306dea1482dd139fa92ed88f688ea7321c7` |
| 20261008 noise_gates | 封存 | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/SEED_SEAL_20261008.json` | `c77eac614fa07e3ed6f09f73b346fbae798df1b2252b70de3742506b76375395` |
| 20261008 noise_gates | 验收（计划 3.5 未列，供参考） | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/ACCEPT_20261008.json` | `6d8cda09e2001d018e62f923325bc172e3e1d4fadcb609faa30c708b77a0b988` |
| 20261008 noise_gates | 钉住记录 | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/CODE_PIN.json` | `137e83277299a7f16192dc265b8d0ce06c7ff7856a11e6b716dc6d93c1448aab` |
| 20261008 noise_gates | guard_change（第一波） | `/home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1/GUARD_CHANGE_RECORD.json` | `6dc2126f381c172260e6fb06c16e65d8d0cb97d33aad3693540dcb248bdb7b1b` |
| ledgers['20261008'] | header | `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008/HEADER.json` | `f9878fb40e41ceb8e990df0908bfb97f5c5599b08c2340ed969604a24d98165c` |
| ledgers['20261008'] | index | `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008/INDEX.json` | `377c0ffb857496769b7cd9d25ab4eb2c0deb10ac4451ff3859ffc6a93bdfa616` |
| ledgers['20261008'] | identities | `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008/ACTION_IDENTITIES.jsonl` | `018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5` |

- 第一波三个种子文件的真实位置是 `work/gates_wave1/code_wave1/`：绑定读数的请求写作 `for n in cl308_common.py cl308_config.json sandbox.sh; do h "code_wave1/$n" "$W/gates_wave1/code_wave1/$n"; done`（`wave2/records/review_binding_now/REQUEST.sh`（`7b6d7559f3bce8f5af7ec5a5898eaad4d32ab377988c2f8fd7aaf4a11fef55b8`）），读数里的标签 `code_wave1/…` 是简写。
- P、T、U 在 `gates/` 与 `gates_wave1/` 里字节相同（本脚本比较了两处摘要）；方案二按计划指第一波那份。
- 种子 08 的 R、V 由封存与绑定记录绑定，不在第二波代码钉的 `gate_receipts` 里（第 4、13 节）。
- 封存时 241 上 `work/gates/` 的读数（`wave2/records/review_seal_20261008_20261123_230034/RAW.txt`（`9e844a159ee89408c5273d3f25cdd8ac165139fe3efd7952642f284d08f79ce4`） 的 `REC` 行：文件、摘要、字节）：

| 文件 | 摘要 | 字节 |
|---|---|---|
| `SEED_SEAL_20261008.json` | `c77eac614fa07e3ed6f09f73b346fbae798df1b2252b70de3742506b76375395` | 3468 |
| `ACCEPT_20261008.json` | `6d8cda09e2001d018e62f923325bc172e3e1d4fadcb609faa30c708b77a0b988` | 1712 |
| `SEED_MANIFEST_20261008.jsonl` | `c2bb284b9b8b030148f6e09854872dd2933d26d7add8aa5ed92742b8adb91203` | 21149302 |
| `CODE_PIN.json` | `137e83277299a7f16192dc265b8d0ce06c7ff7856a11e6b716dc6d93c1448aab` | 16718 |
| `IDENTITY_MAP.jsonl` | `baa343d75363b1fb73bfaea5689fb87072812776ef8d93ab3024d423c565487a` | 7897602 |
| `GATE_ROSTER.json` | `c299571173e3869b6da6bcbb7a288e129249458f0c0d6c4c845a598ba145f996` | 6078 |
| `GATE_P.json` | `1756636cd3ec506af6a83e27d8c62613b81b484781ea9c254957ca80ab3c74c3` | 6147 |
| `GATE_T.json` | `166b758b2f358db19c37c9049298551f3d9cd81e988227d6b6c0a211e4588623` | 6147 |
| `GATE_U.json` | `0d2361457eedee52d757ce74baf70b22a8dd0d9cf563ba99802d4a0bf300207b` | 6147 |
| `GATE_K.json` | `d9d071f0b9b0c6f09b18d42ccdc09c6c63687ee74b6293764b3756b9dd284906` | 18614 |
| `GATE_PSEUDOTRUTH.json` | `86649a855091c889b32a37d8da36d20192e51f27fad65dcdbcfea02ef4d0375b` | 7864 |
| `GATE_R_20261008.json` | `cef43b2885fafcfc15f5f7a28316934663c1617a6b8cbc16d25cd0fd073a85dc` | 10759 |
| `GATE_V_20261008.json` | `5a34bbfd52b3366824dfc6127d79e306dea1482dd139fa92ed88f688ea7321c7` | 5468 |

## 7 交付清单

| 清单 | 行数 |
|---|---|
| `wave2/records/SHA256SUMS_CL308_W2_CL557.txt`（`c48cce467d9437fdda997222efa794d1643a1f17c1793ea2e4d0f4b37f1eeed4`） | 8 |
| `wave2/records/SHA256SUMS_CL308_W2_HOLD_SUBMISSION.txt`（`8df765eef1ff56754f1bec5e8bf518a24c84d73cad6ecdeb47165606ab2bb14d`） | 29 |
| `wave2/records/SHA256SUMS_CL308_W2_NOTE02.txt`（`2b91270129e9834974a6c37c466042b484ce52e6055e272c1390b0fda292a9f1`） | 47 |
| `wave2/records/SHA256SUMS_CL308_W2_OUTAGE_20261123_0209.txt`（`f243758eed52f8f33f5b8eb6a156cda578c11901500eb50a92eecde76836a636`） | 24 |
| `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1_0.txt`（`e807feddf17916989204c73e62c7c19442bd7f67c544992d6d7ab101446578ec`） | 26 |
| `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1_1.txt`（`2f86a18291838aaebbc6e2a88d05b22725b0b33540e87733aa0e5a3856744fc2`） | 13 |
| `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1_2.txt`（`1249a81ba960af71103dd84a243ccba4d866d5858313f6301786ba0f5b27bc7b`） | 11 |
| `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1_3.txt`（`131f4895e103184545f6c8b5c2f8157bccf9776b6eb0bd9b7764e5e89cd1c059`） | 11 |
| `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1b_0.txt`（`8db6929be50640b9beb03df9b0fa941cdafc65c97f064c2abf5eff02765a7851`） | 11 |
| `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1b_1.txt`（`9d22c7e137ddf88c933a9d8fdc2a1456c478e2f939fb78684d039af95f35160c`） | 30 |
| `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1b_2.txt`（`503411797b195a7876853fef2210e163149ee883dead28a6a12d3d2ca50980e6`） | 24 |
| `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N1b_3.txt`（`d5b34d707360f53bdfa589d1a72545c550cd3fcdd5778c77cd0cf64e51afbf8d`） | 22 |
| `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N2_0.txt`（`38404417ddcf11ea9c73dd344c2f0701008224fb6b1746d447d69d332effdbc6`） | 19 |
| `wave2/records/SHA256SUMS_CL308_W2_PARTITION_N2_1.txt`（`ecc555acc0dd634445b9acff5bb65417a716560261ac278a05d8776cbefdc2bf`） | 20 |
| `wave2/records/SHA256SUMS_CL308_W2_RULE13_2346.txt`（`5c9c0e430b9e2c509d61d7699d2876031a5f794048dba1d41ad8955bd2cf030d`） | 20 |
| `wave2/records/SHA256SUMS_CL308_W2_RULING541.txt`（`632af99c8e7ffde5672c91ddfd32423431f99def20f15ac82d6d44388816b994`） | 9 |
| `wave2/records/SHA256SUMS_CL308_W2_SEAL_20261008.txt`（`fc55a6c32772ba3b41258313089df8e588ee770bc20707302b5b7b0f8a019e71`） | 16 |
| `wave2/records/SHA256SUMS_CL308_W2_SEAL_CHECK_PREP.txt`（`66a9b127d2009ae479bb0843d8484ba7216ee5dd8d967f6b97e8e7d446661b9b`） | 31 |
| `wave2/records/SHA256SUMS_CL308_W2_SUPPLEMENT_01.txt`（`c93bcedafe9a0aff70ed15edca271fd39c8cbfa857f9738b3811136cbe23abb7`） | 44 |
| `wave2/records/SHA256SUMS_CL308_W2_SUPPLEMENT_03.txt`（`26928df5647fe1c024a588c3a7e2f5c25bf0140a0db6ff89f41e478fefcfe896`） | 20 |
| `wave2/records/SHA256SUMS_CL308_W2_SUPPLEMENT_04.txt`（`b6954019de2a7486969ce2b43dffddd0747ad6627b5c248f1dd0a9e63c8ee5ba`） | 12 |
| `wave2_plan/SHA256SUMS_CL475.txt`（`c7e2b29bdf3135f82c720675d9b5eaf180330a3c1b0c3c67f420773e1ee9d5ac`） | 10 |

## 8 事件、连接中断与裁定

- 02:09 的连接中断：`wave2/records/STATUS_W2_OUTAGE_20261123_0209.md`（`c25c35d12bb38c9100a9680dfe893839ec29b85a447d7aab260386831a8b1e33`）；09:47 的连接中断与 N1b_0 读取的偏差：`wave2/records/STATUS_W2_CONNECTION_20261123_0947_r2.md`（`8081640bb3b6d329b692e3c9daf90496516170bd4d67813b19dd91b64e1f147e`）。
- N1b_0 的读取没有经 `run_check2.sh`：“这次 `fetch_partition.py 20261008 N1b 0` 直接运行，没有像 N1_0–N1_3 那样经 `run_check2.sh` 包一层，所以没有 `PARTITION_REVIEW_N1b_0_FETCH_OUTPUT.txt`。这是一次性调用，不重发。”。CL566 之后其余分区只用存好的复核脚本（`wave2/records/STATUS_W2_CL566_REVIEW_SCRIPT.md`（`1a3ce82a045b3a14b484f521fc853e7e9e198ce202bef7b11cfe510608a59bf1`））。
- 看门事件：12:02 `gpu0_unreadable:3288901`（`wave2/records/STATUS_W2_CL566_REVIEW_SCRIPT.md`（`1a3ce82a045b3a14b484f521fc853e7e9e198ce202bef7b11cfe510608a59bf1`） 第 4 节）；20:23 `gpu0_unreadable:4024843`（`wave2/records/STATUS_W2_PARTITION_N2_1_ADDENDUM.md`（`be5b0d2d6e02658f880bbdddfb4318e49df95c28e8982f4d8628d0e3161e42d3`） 第 3 节）。两次都对 241 没有任何动作，重新布置看门。
- 按住脚本：获批字节：`6919e224c932df0c77a47759b0da20ddae7d331591dc8db2e235815114bf786f`。摘要已登记在 `HOLD_APPROVED_CL541_PRE_RUN.sha256`。没有发送、没有使用。；第二波全部 SSH 调用（第 15 节）里脚本名含 `s87` 的 0 次。十个分区核对的“未查守卫”一行全部 PASS（10 行）。
- 退出码不为 0 的 SSH 调用逐次出处：

  - #1459 `s67_w2_wait_A.sh` rc 255：“client_loop: send disconnect: Connection reset by peer”（`cl131_post_seed2_tools/phase_b/ssh_log/1459_10.4.42.241/stderr.txt`（`9f488eef6999f9dc9b1b10f3d92520f71eaab292333fdddd29b587974e603f55`））
  - #1855 `s84_20261123_010328.sh` rc 255：“\| #1855 \| 02:01:30–02:09:41 \| 255 \| client_loop: send disconnect: Connection reset by peer \|”（`wave2/records/STATUS_W2_OUTAGE_20261123_0209.md`（`c25c35d12bb38c9100a9680dfe893839ec29b85a447d7aab260386831a8b1e33`））
  - #1862 `s84_20261123_021000.sh` rc 255：“\| #1862 \| 02:10:00–02:10:16 \| 255 \| ssh: connect to host 10.4.42.241 port 22: Connection timed out \|”（`wave2/records/STATUS_W2_OUTAGE_20261123_0209.md`（`c25c35d12bb38c9100a9680dfe893839ec29b85a447d7aab260386831a8b1e33`））
  - #1863 `s84_20261123_021029.sh` rc 255：“\| #1863 \| 02:10:29–02:10:45 \| 255 \| ssh: connect to host 10.4.42.241 port 22: Connection timed out \|”（`wave2/records/STATUS_W2_OUTAGE_20261123_0209.md`（`c25c35d12bb38c9100a9680dfe893839ec29b85a447d7aab260386831a8b1e33`））
  - #1865 `s84_20261123_021112.sh` rc 255：“\| #1865 \| 02:11:12–02:11:28 \| 255 \| ssh: connect to host 10.4.42.241 port 22: Connection timed out \|”（`wave2/records/STATUS_W2_OUTAGE_20261123_0209.md`（`c25c35d12bb38c9100a9680dfe893839ec29b85a447d7aab260386831a8b1e33`））
  - #2135 `s84_20261123_075221.sh` rc 255：“[ssh_log] #2135 host=10.4.42.241 rc=255”（`wave2/records/STATUS_W2_CONNECTION_20261123_0947_r2.md`（`8081640bb3b6d329b692e3c9daf90496516170bd4d67813b19dd91b64e1f147e`））

- 报告交叉核对里一次越界的工具调用（Grep 指向不存在的路径，没有读到文件）：记录 `wave2/records/STATUS_W2_RULE13_OVERSTEP_20261123_2346.md`（`6b3d95e23bd787a271fa3d36858bee1a6fb734fc0ede9e9d4cc7643eaaaadaef`），清单 `wave2/records/SHA256SUMS_CL308_W2_RULE13_2346.txt`（`5c9c0e430b9e2c509d61d7699d2876031a5f794048dba1d41ad8955bd2cf030d`）；CL640：“1. **不另行登记。** 这一次调用指向一个不存在的路径，没有读到任何文件，也没有列出任何目录；你已停下并逐项记录，记录本身就是登记。在报告下一版的“偏离与事件”一节里写一行并指向这份记录即可。”“2. **继续写报告的下一版，另存新文件名；可以再用只读代理核对。** 草稿原样留着。写报告、改你自己的扫描解析脚本、再跑只读核对，都是你自己的工作，不需要逐项来问。”

| 文件 | 摘要 | 内容 |
|---|---|---|
| cl478_cl308_wave1_gate/GATE_CL308_WAVE1_FINAL_AND_WAVE2_START.md | `03d771537da781e592403d1093c5bdb7840f31d309bab4a0ec87a5c898a31c48` | 第一波最终回报与第二波第 1–4 步的闸门记录 |
| cl492_cl308_errata/GATE_CL308_ERRATA_1540.md | `c9c4b7c9f38e6a3a5ecfedf7150c8575f0f84d53fd01c6c314ffc84f213b1ec3` | 勘误闸门；核对纪律收紧 |
| cl492_cl308_errata/PROMPT_CL308_W2_SUPPLEMENT_01.md | `225802d7b87581c5e71ccd43bde3ffbe6a467072aace16a01222eb7c9446f4c7` | 补充 01 派发 |
| cl493_cl308_supp01_gate/GATE_CL308_W2_SUPPLEMENT_01.md | `38583e064aae245e75f89a83784e5bc276d72a9a87b5b6a55d73ae65a2a17010` | 补充 01 闸门（第 8 项：计划第 7 行） |
| cl493_cl308_supp01_gate/PROMPT_CL308_W2_SUPPLEMENT_02.md | `33fdc338e5e95148f5dbe0ed71a066b0502170432b33f58dda430a6bb5d4b129` | 补充 02 派发 |
| cl539_rulings_0054/RULING_CL308_W2_SIX_QUESTIONS.md | `1c4960409dbd322ec7aed10aeb4f56f1f970b4d4271526d37636d48b947dd2ec` | 六问裁定（暂停只用于封存前的分区核对不符；连接中断；最终报告要写明的项） |
| cl541_cl308_hold_script/RULING_CL308_W2_HOLD_SCRIPT_APPROVED.md | `c83ba58e8c86a9f9b512a9aff3d7beec6994d2c5c65da4932aa0766e991aef57` | 按住脚本获批；dev33 release.py 的比对两份都写 |
| cl552_cl308_outage_0209/RULING_CL308_OUTAGE_0209_ACKNOWLEDGED.md | `5d3d30c9a6de0b352a0908f6abae8123bed571f203fdf14904fe037684bcfa65` | 02:09 中断记下；以后同样处理，不必停 |
| cl557_cl308_seal_check_prep/RULING_CL308_SEAL_CHECK_PREP_ACKNOWLEDGED.md | `b52e922e9ed001cb85f48c86f7caf5ad316227042b403874c8c8eea652b60109` | 封存核对准备认可；08 报告逐项给观察值与预期 |
| cl566_cl308_n1b0_acknowledged/RULING_CL308_N1B0_ACKNOWLEDGED.md | `62083bdec772d7e187b7ca647d1a7c08d2614c4b326139966d12b46f107be878` | N1b_0 记下；剩余分区只用存好的复核脚本 |
| cl571_cl308_n1b1_and_draft_edits/RULING_CL308_N1B1_AND_DRAFT_EDITS.md | `ca61f0584bd98971cdaaf2139b68cac763708dc1a268a389a168f2990cd1bd22` | N1b_1 记下；草稿原地修改的界线 |
| cl600_cl308_n1b3_acknowledged/RULING_CL308_N1B3_ACKNOWLEDGED.md | `1b8922038935359dea897dafa8e10507c5d09ea460bb66432581ac74e310a987` | N1b_3 记下；快照不算读数；N2 两个分区补充从简 |

## 9 自己工具的问题（说明 02 B 节，单列，CL541 要求）

依据：“你自己处理的两例工具问题（生成脚本的编码、核对脚本取错字段）：符合适用说明 02，随最终报告单列即可。”；CL600：“你自己修的两处（扫描包装脚本补入清单；生成器停在格式匹配上后另存 `_02`）：做法对，属于自己工具的问题，不需要裁定。”。

1. `scan_agent_calls.py` 首次运行把 332 次 Read 全判在表外：`NOTE02S01_AGENT_SCAN_INTERIM_20261123_003221_OUTPUT.txt`（`62c88cc80e8f7e4a052347a7851f7b412a26fc83393fa2b305c717d35c526cd2`）。（wave2/records/STATUS_W2_NOTE02_ADOPTION_AND_AUDIT.md）
2. 第二例：本记录的生成脚本第一次把工作流结果当紧凑 JSON 解析，rc 1，未写任何文件：`STATUS_NOTE02_MAKE_OUTPUT.txt`（`9dd0c1a88e84b3936bb5ee2c60316631aa0d9210aed73882a3d107e35b93df9f`）。诊断：`STATUS_NOTE02_MAKE_DIAG_OUTPUT.txt`（`af36879c0430cd412da2fb0e015bf6a0b76bcef0f8e0696ce71c0307d7fe811d`）。修正另存 `resume01/make_status_note02_02.py`，diff 与只再跑一次的输出在 `STATUS_NOTE02_MAKE_RERUN_OUTPUT.txt`；比较与处理一项未动。（wave2/records/STATUS_W2_NOTE02_ADOPTION_AND_AUDIT.md）
3. 说明 02 B 节第三例：本文的生成脚本第一次因编码解析报错，rc 1，未写任何文件：`records/SUBMISSION_HOLD_MAKE_OUTPUT.txt`（`ff5fa307a56c1e0e84b291be8494a6c05ab7d50875298ad2e8d7bb19bdf450ae`）；诊断 `records/SUBMISSION_HOLD_MAKE_DIAG_OUTPUT.txt`（`35277377bc54b31a100f33fd1c71a5a41215c2e9d813d5a7916f112026366634`）；修正与只再跑一次的输出 `SUBMISSION_HOLD_MAKE_RERUN_OUTPUT.txt`。（wave2/records/SUBMISSION_W2_HOLD_SCRIPT.md）
4. Supersedes check_partition.py, which is kept unchanged (note 02 r2 B, supplement 01 item 1). Why, from diag_partition_rehearsal.py's raw output, written before this runs and before any seed-08 partition is read: runtime_at_launch is recorded before torch is imported, so it has no torch / cuda / cudnn keys; the same launch record holds those three in adapter_env.identity.  Change: those three are taken from there.  The expected values, from gate V's runtime, are the same; still three items; numpy, python and tools_sha256 stay where they were.  The diff is printed.（wave2/resume01/check_partition_02.py）
5. 案例 5（核对脚本的解析）。** 第一次输出 `SEAL_REHEARSAL_20261007_CHECK_OUTPUT.txt`（`3fc9e749544c94bc11b670457871240247429d4b64eed9baa3d39abc67a4e68c`） 只有一项不符：`S4 manifest kinds`。诊断 `SEAL_REHEARSAL_20261007_DIAG_KINDS_OUTPUT.txt`（`0e847587d7f216d6016c6b8c1209e9060fd88518b5237dcac84555d16f212e6f`） 只印原始值：远端 awk 把整段 `"kind":"HEADER.json"` 印出，解析按裸名 `HEADER.json` 取。计数本身（4×10、51492）正是预期。修正另存 `check_seal_02.py`，只改这一行，预期值不动，不再向服务器发送，在已存输出上只再跑一次：`SEAL_REHEARSAL_20261007_CHECK_02_OUTPUT.txt`（`564820f65ac8216dcb22cb78e20934ded0e0fe60c37fede0a19c2b20b68547fe`）。差异见该输出开头。（wave2/records/STATUS_W2_SEAL_CHECK_PREP.md）
6. 案例 6（代理调用扫描）。** `AGENT_SCAN_SEALPREP_wf_bbcdb194-5fd_OUTPUT.txt`（`0fde28aa851c013626a6cf8103a7a80dc672577c25ba84f9bdfc0ea2fa5550ea`） 报一处 OUTSIDE：综述代理的 `SubagentHandback`，即代理交回最终文字的通道，与 `StructuredOutput` 同一角色，不读文件、不检索。修正另存 `scan_agent_calls_04.py`，只把它与 `StructuredOutput` 同等看待；每次 Read、Grep 仍按同一份点名清单比较。再跑一次：`AGENT_SCAN_SEALPREP_wf_bbcdb194-5fd_04_OUTPUT.txt`（`f6c438982678724ff47390218bc5226ac6348421f703d5bf2c6f83bd2db0c6d8`）。这一处是否算越界，请审查方裁定。（wave2/records/STATUS_W2_SEAL_CHECK_PREP.md）
7. Supersedes make_addendum_n1b_3.py, which is kept unchanged.  Its one run stopped before writing anything (records/ADDENDUM_N1b_3_MAKE_OUTPUT.txt). Why, written before this runs: it looked for the runner's closing digest line as 'script NAME sha256 after', but run_check2.sh writes 'script sha256 after HASH' (no name), so it stopped at the first run output.  Changes: a. that one pattern; b. one paragraph before section 1 that says so, with the digests of both scripts and the stopped output. Nothing else; no check is removed.  Each replacement must apply exactly once; the diff is printed.（wave2/resume01/make_addendum_n1b_3_02.py）
8. 冻结清单部分：22 项里 0 项列入本次清单。运行输出部分：5 项里 1 项列入本次清单（`resume01/scan_commands_since.py`）。（wave2/records/STATUS_W2_PARTITION_N1b_3_ADDENDUM.md）
9. Supersedes make_report_w2.py, which is kept unchanged.  Its one run stopped before writing anything (records/REPORT_W2_MAKE_OUTPUT.txt: TypeError at line 347). Why, written before this runs: line 347 wrote R / 'NAME_%s.txt' % p, which Python reads as (R / 'NAME_%s.txt') % p. Changes: a. the two expressions on that line get parentheses: R / ('NAME_%s.txt' % p); b. the report's second line names this wrapper, the original and the stopped first run, with their digests. Nothing else; no check is removed.  Each replacement must apply exactly once; the diff is printed.（wave2/resume01/make_report_w2_02.py）

- 第 1 例的结果：“新旧 diff：`NOTE02S01_AGENT_SCAN_DIFF_20261123_003337_OUTPUT.txt`（`998581c5db6c66a95fd545e53b367ef04383c84d41c2a07dcf15f53efb0fb172`）；只再跑一次：`NOTE02S01_AGENT_SCAN_RERUN_20261123_003337_OUTPUT.txt`（`369ceb53c96fcfd4417464b3608dbf004aee5a7628401c13ef5764233ef67d26`），表外 0。预期值未动，未向服务器发送。”。
- 第 4 例的原始输出：`wave2/records/PARTITION_REHEARSAL_20261006_N1_0_CHECK_OUTPUT.txt`（`b21b986fe5f83dc33ba25d18d85504cf68e5252e7ee67801baa615cf0cdcef20`） `===== end rc 1 2026-11-23 01:07:07 +0800` → `wave2/records/PARTITION_REHEARSAL_20261006_N1_0_CHECK_RERUN_OUTPUT.txt`（`509e9d316c959a0b8edde3b4c1168d93aca29573275ef84294da1a1df72a3677`） `checks 57, different 0`；`wave2/records/PARTITION_REHEARSAL_20261006_N2_1_CHECK_OUTPUT.txt`（`8c6b0c39abeadd60c832d42f992d4ddc9861e2657758b469778289a0589e6834`） `===== end rc 1 2026-11-23 01:07:30 +0800` → `wave2/records/PARTITION_REHEARSAL_20261006_N2_1_CHECK_RERUN_OUTPUT.txt`（`1d53277d97cef2f42b615cdac98a6a17f90287cbccc249787c4714c27c31c32a`） `checks 57, different 0`。
- 第 5、6 例的裁定（CL557，记于 `wave2/records/STATUS_W2_CL557_RECEIVED.md`（`ea34e16fbf6c66c790202e022598fd2705979ebb0b373e8291c40ed8b15fdea0`））：“第 1 节四项认可，不需要动作：`SubagentHandback` 不登记；解析修正与案例 6 属 B 节；08 读取照状态记录第 5 节四步；守卫字段的加严认可。”
- 第 7 例第一次运行的输出：`STOP: PARTITION_REVIEW_N1b_3_FETCH_OUTPUT.txt: 0 lines match '^script \\S+ sha256 after '`；第二次（_02）运行写出补充，rc 0。第 8 例是 CL600 所说的另一处（扫描包装脚本补入清单）。第 9 例：本报告第一版生成脚本第一次运行的输出 `wave2/records/REPORT_W2_MAKE_OUTPUT.txt`（`73324bc47ab5aca5ea8e2b1a25ce70cd3643ba0f40a2ebf8acb9216482919896`）。
- 起稿后、第一次运行前原地改的草稿（CL571 定界，裁定不算违规）：`wave2/records/STATUS_W2_PARTITION_N1b_1_ADDENDUM.md`（`17a55098a22926b91a37e43f20a2cbfd19f05c1a82a701f72d344e9b16165e1a`） 的“3 起稿时原地改过的三个自己的文件（都在第一次运行之前），请审查方裁定”一节。

## 10 更正（已交付的记录不改，以这里与所注记录为准）

1. 余量记录里那句固定推断与数据不符：见 `STATUS_W2_PARTITION_N1b_2_ADDENDUM.md` 第 2 节与 CL600 第 3 节；只有 N1_2 一次成立。
2. `wave2/records/STATUS_W2_CL557_RECEIVED.md`（`ea34e16fbf6c66c790202e022598fd2705979ebb0b373e8291c40ed8b15fdea0`） 原句：“07 上 TAG 不打印（只在 08）；DETAIL 只走到 A2 时刻与 G2 区间两处。07 存档的封存文件时间 ≤ 封存结束刻、验收文件时间 ≤ 验收结束刻，在 DETAIL 里可见（07 上这条上界不参与判定）。” 前半句（07 不打印 TAG）对；后半句写错：07 演练的 VALUES 输出 `wave2/records/SEAL_REHEARSAL_20261007_VALUES_OUTPUT.txt`（`f5bce0cea682936ea82749925a0ba9a57f45abf27df975648d9456b70dad4ab2`） 里 DETAIL 共 5 行，按位置是 3 处（`S7`、`A2`、`G2`）；封存记录写的“DETAIL 出现在 5 处”数的是行的种类。
3. `wave2/records/STATUS_W2_PARTITION_N2_1_ADDENDUM.md`（`be5b0d2d6e02658f880bbdddfb4318e49df95c28e8982f4d8628d0e3161e42d3`） 第 3 节说发送内容扫描列出的是“发送文件”：“本窗发送内容扫描（`records/COMMAND_SCAN_PARTITION_N2_1_BODIES_OUTPUT.txt`（`28548fef6a4c849f3a76803a4c25dcc6044b965dd223247be9dd1d04a043e453`））列出的本会话新建的发送文件：`records/review_pos_20261008_N2_1/REQUEST.sh`、`records/watch_w2b/s84_20261123_202410.sh`、`records/watch_w2b/s84_20261123_220855.sh`、`resume01/make_addendum_n2_0.py`；没有别的。”。其中 `resume01/make_addendum_n2_0.py` 是本机脚本，没有发送；那份扫描列的是本窗新建、可能发送的脚本与请求体。
4. 偏离记录里计划的摘要错一个字符（第 3 节）。
5. `STATUS_W2_NOTE02_ADOPTION_AND_AUDIT.md` 第六节标题“一例”：“3. **第六节标题写“一例”，实际列了两例。** 两例都如该节所列。”。
6. 后来补进交付清单的文件：`records/ARCHIVE_WAVE1.json 等五份` 于 SHA256SUMS_CL308_W2_PARTITION_N1b_2.txt；`resume01/scan_commands_since.py` 于 SHA256SUMS_CL308_W2_PARTITION_N1b_3.txt；`records/review_r_20261008/GATE_R_20261008.json` 于 SHA256SUMS_CL308_W2_SEAL_20261008.txt。N1b_2 的覆盖说明：“比对的是 `records/SHA256SUMS_CL308_W2_*.txt` 共 15 份已交付清单。每一项的摘要先与现在的文件重算相同。”。
7. 2026-11-23 23:03 有一条命令把一份扫描的一段重定向到本机 `/tmp/s2_seal.txt`（任务目录之外，没有删除），落在第 16 节第一个扫描窗里。
8. 本报告第一版草稿 `wave2/records/REPORT_CL308_WAVE2_DRAFT.md`（`8cac841500f2c981fb474ab3a0f36cf0f1cfbbc763e60dc0f74c11734cc42b66`） 不改，以本版为准；它的 32 处见第 17 节。

## 11 已披露的偏离与违规（汇总）

- 补充 01 闸门（`cl493_cl308_supp01_gate/GATE_CL308_W2_SUPPLEMENT_01.md`（`38583e064aae245e75f89a83784e5bc276d72a9a87b5b6a55d73ae65a2a17010`））的决定（原样）：

> **1. 启动器：接受。**
> **2. 第 6 节第 1 项（删除本机空目录）：记为违规，不作补救。**
> - 推理：删除前 20 秒的列表显示目录为空；里面放的是从 241 取回的副本，权威文件在 241 上，并由回执绑定；同一条命令随即重新取回。没有丢失任何数据。
> **4. 第 6 节第 3 项（换来源重跑）：按已披露接受。**

- 补充 02（`cl493_cl308_supp01_gate/PROMPT_CL308_W2_SUPPLEMENT_02.md`（`33fdc338e5e95148f5dbe0ed71a066b0502170432b33f58dda430a6bb5d4b129`））对其中两项的结论：“1. **删除 `wave1\fetched\final`：** 记为违规，不作补救。目录当时为空，随即被重新取回，权威文件在 241 上。不需要再做什么。”“3. **换来源重跑的摘要核对：** 按已披露接受，不重做。”
- 其余已在本报告各节写明的：偏离记录里计划摘要错一个字符（第 3 节）；N1b_0 取回没经运行器（第 8 节）；`/tmp` 重定向（第 10 节）；起稿后原地改的草稿（第 9 节）；报告交叉核对里的一次越界调用（第 8 节，CL640 不另登记）；种子 08 的 R、V 不在代码钉里（第 13 节）。
- 子代理与工作流：`wave2/records/STATUS_W2_NOTE02_ADOPTION_AND_AUDIT.md`（`75920c1d9ce7b684b5af82dc9f367873fbddeac275f3894437a2097aa0b9bc4e`） 原句“用户在 00:19 的消息里准许本任务用子代理与多代理编排。这取代各派发里“不使用”一句，只对 CL308 第二波有效。”。之后各次只读工作流的代理调用扫描见第 16 节。工作流运行环境里我没有用到把代理工具限制为只有 Read 的设置，靠提示里的规定与事后扫描。

## 12 真值与守卫计数

- 本任务没有读真值的步骤（照各派发）。取回本机的是各阶段的读数 RAW（21 份，合计 850196 字节，内容是计数、摘要、回执与元数据）；预测分片（约 35 GB）留在 241。
- 十个分区核对：N1_0 `PASS all H5GUARD lines zero: 1 items compared`；N1_1 `PASS all H5GUARD lines zero: 1 items compared`；N1_2 `PASS all H5GUARD lines zero: 1 items compared`；N1_3 `PASS all H5GUARD lines zero: 1 items compared`；N1b_0 `PASS all H5GUARD lines zero: 1 items compared`；N1b_1 `PASS all H5GUARD lines zero: 1 items compared`；N1b_2 `PASS all H5GUARD lines zero: 1 items compared`；N1b_3 `PASS all H5GUARD lines zero: 1 items compared`；N2_0 `PASS all H5GUARD lines zero: 1 items compared`；N2_1 `PASS all H5GUARD lines zero: 1 items compared`。
- 封存与验收核对：`PASS S10 seal log H5GUARD line: 6 items compared`；`PASS A3 acceptance log H5GUARD line: 6 items compared`；`PASS H5GUARD: 10 positive lines, then one seal line, then one acceptance line: 4 items compared`；`PASS G1 H5GUARD seal and acceptance lines zero: 12 items compared`；`PASS G1 all H5GUARD lines zero: 1 items compared`。
- 封存读数：`H5_ALL 50 0`；链结束时的看门读数 `W2B_WATCH_20261123_230014.txt`：`home_avail 4459827212288 h5_nonzero 0 h5_lines 50`。

## 13 未核（CL539、CL541 要求写明的各项与其他）

- CL539：“验收时我要看的一项不变：封存绑定的是种子 08 的 R 与 V 回执。你的绑定核对没比的三样（身份映射的行、读取器的三处源码比对、CL250 账本）在最终报告里逐项写明核了还是没核。”
  - 身份映射的行：没有逐行比；它的规则在 10:39 读数里检查过（第 4 节 `identity map` 一行），之后只比摘要。
  - 读取器的三处源码比对（compare_common、compare_config、compare_sandbox）：本任务没有运行读取器，未核。
  - CL250 账本：本任务的核对没有比；封存只抄常量，验收自己算了账本摘要（封存核对“not compared”一行）。
- 绑定核对没比的：`not compared: identity-map rows (their rule was checked at 10:39; the bytes are unchanged if the digest passes); compare_common / compare_config / compare_sandbox of the reader; the CL250 ledger; gates_wave1_moved`
- 分区核对没比的：`not compared: shard bytes against their INDEX digests and shard content (the seal recomputes both); PIDs (namespace and host differ); GPU memory; wall times; thread and nice settings; H5 counters cover finished workers and two kinds of call only, and do not show that no HDF5 was opened`
- 封存核对没比的：`not compared: shard bytes and content (the seal and the acceptance each recomputed them; about 35 GB); identity-map rows; the CL250 ledger files and the checkpoint (copied constants; the acceptance hashed the ledger itself); code bytes at seal time (only now); STOP / YIELD between readings; monitor reasons text`
- CL541：“第一个分区 59 项相符、种子 06 两个分区预演 57 项相符：是你的读数，我没有打开那些输出。最终报告里照你写的列出没核的（分片字节与内容，由封存重算）。”
- CL541：“准许只读 dev33 的这一个文件，把登记的检查点那一段与你的表再比一次，在最终报告里两份都写上。dev33 尚未冻结；它若再变，这一项随之重做。” 两份：

| 文件 | SHA-256 | 登记的三个检查点与本任务的表 |
|---|---|---|
| `code` 那份 `release.py` | `f3de8ad3142fe4b6be520d7fc45d9ecfe9383bb5251b2b4abd3e3291cfedba4e` | 相同 |
| dev33 那份 `release.py` | `5cc3e624d94369547304f94b0cb3b8437352bf00f0ac711de3fd211002007a44` | 相同 |
- 核对 11 项、不符 0：`RULING541_DEV33_CHECK_OUTPUT.txt`（`1b19eb56f1a81a728f5f2f0832b20cbef08d8e2b06d6cd8456bab4128f350437`）。
- 08 的登记值另与本波 R、V 回执里的身份相同。
- 未核：两份文件的其余部分（字节不同）；
  dev33 的 `receipts.py` 是否仍在同一处用这张表（未点名，没有读）。
- dev33 尚未冻结。它再变，这一项随之重做。总报告里两份都写。

- CL417 的缺口（补充 01 状态记录）：“CL417 的匹配式在真实进程表上只用 shell 的同一匹配式核过（#1519）：GPU 1 的 CL417 训练匹配，GPU 0 上另一用户的进程不匹配。启动器自身的函数只在假输入上见过命中。”；“CL417 若在一个分区运行中途来到 GPU 0，要到该分区结束才会停。只能识别命令行含 `cl417` 与 `train_entry` 的训练。”
- 封存记录 `wave2/records/STATUS_W2_SEAL_20261008.md`（`e6d68dc6d759904ab79b2a08afaafd57aef4ef9a826bae1ed4e44d93d45acb67`） 第 6 节（原样；其中的节号指那份记录）：

> - 核对输出 `not compared` 一行所列各项（分片字节与内容、身份映射的行、CL250 账本文件与检查点等，见第 1 节第 6 条）。
> - 封存与验收期间 GPU 1 的占用者，CL286 的进程是否在 241 上（第 4 节 stop-conditions-1）。
> - 种子 08 的 R、V 不在第二波代码钉的 `gate_receipts` 里（第 4 节 run-integrity-2），是否需要另做，请审查方看。

## 14 原样收入的说明

- 补充 01 闸门要求：“执行方在 `REPORT_CL308_WAVE2.md` 里写一行说明，依据用本把关记录的第 8 项。”；该闸门第 8 项：“\| 8 \| 第 6 节第 2 项：计划第 7 行的 `d4d6a83d…` \| `cl436_womd_reader_implementation\exec\stage\dev27.tar.sha256`、`dev28.tar.sha256` 第 62 行；`CODE_SHA256SUMS.txt` 第 66 行；文件时间 \| **审查方已查明**：`d4d6a83d…` 是 CL436 dev27/dev28（补充 05 版）的 `womdr/receipts.py`。计划写于 11-22 00:52，当时它就是现行版本；01:03 补充 06 改了 `receipts.py`，现为 `458b06fa…`（dev29）。所以这一行写的时候是对的，现在过时了；不是错摘要 \|”
- `wave2/records/REPORT_NOTE_PLAN_LINE7.md`（`21b25fcecab609b0535b3b4333aa33f3e529ff32a72ecee976e78a54fcdfa76d`）：

> 计划 `wave2_plan/WAVE2_RUN_PLAN.md` 第 7 行的 `d4d6a83d…` 是 CL436 dev27/dev28 的 `womdr/receipts.py`（`d4d6a83de86fbe0abaa06f2d26c97f94f59a2d4b36770fc8f24ca715f49f783b`，`exec/stage/dev28.tar.sha256` 第 62 行）；该文件后来被 CL436 补充 06 修改，现为 `458b06fa1ab63321b2df452a2af9a51f667c79f14226aa6df0fae993b9fa36d0`。该行写时为真、现已过时，不是错摘要；不出勘误、不改计划（补充 02 决定 2）。
> 核对范围：6 项，全部相同，原始输出在 `PLAN_LINE7_NOTE_CHECK_OUTPUT.txt`。“写时为真”是审查方的查明；本机另核了文件时间（计划 2026-11-22 00:52:32，现行 receipts.py 2026-11-22 01:03:14）。没有解包 dev27/dev28 的 tar 核成员内容，只读了两份摘要清单。

- `wave2/records/REPORT_NOTE_SEALED_SSH_LOG.md`（`04522f195d764dffb356d1a1c9f08f007b5ea36372b88066e743d2d296d9f4f5`）：

> `wave1/records/ssh_calls.jsonl` 封存后追加了 16 行第二波调用（封存时 146 行，`26f9c3ee7273ce5dda12acc424a5fdc5d1bb8b086d2ab688dcbb7c973d6ffbed`；现为 162 行，`946498c73fafe2d92ebc98bbdd4d1762d63bc05e687a69234e0b7adc7feafda7`）；封存版本见 `wave2/records/ssh_calls_wave1_as_sealed.jsonl`。
> 核对范围：6 项，全部相同。封存摘要与 `SHA256SUMS_CL308_WAVE1_RESUME4.txt` 第 178 行相同；前缀按字节比较；追加的每一行只核了脚本归属与行数，没有核对各次调用的 SSH 日志内容。原始输出：`wave2/records/S04_LOG_NOTE_CHECK_OUTPUT.txt`。没有恢复或改动该日志。

## 15 ssh_log 编号

- 第一波日志 `wave1/records/ssh_calls.jsonl`（`946498c73fafe2d92ebc98bbdd4d1762d63bc05e687a69234e0b7adc7feafda7`） 封存后追加的 16 次（封存版本 `wave2/records/ssh_calls_wave1_as_sealed.jsonl`（`26f9c3ee7273ce5dda12acc424a5fdc5d1bb8b086d2ab688dcbb7c973d6ffbed`），146 行）：编号最小 #1410、最大 #1507（按行序不全递增）。
- 第二波日志 `wave2/records/ssh_calls.jsonl`（`7daee4bbea27ec86ffdd675b17081bee79d227b38c4217cb58eb1839aa17a731`）：211 次，编号最小 #1513、最大 #2518。
- 两份合计 227 次；退出码不为 0 的 6 次，逐次出处见第 8 节。ROSTER 读数 #1415 是第一波日志追加部分的一行（`s66_w2_roster_check.sh`，rc 0）。

## 16 范围记录与扫描

本报告两版的写作期间共三个扫描窗（节标题按行首识别）。本版生成脚本的运行在最后一窗之后，随本版交付另扫。

- 命令扫描 `wave2/records/COMMAND_SCAN_REPORT_W2_OUTPUT.txt`（`cc53227a36854618aa7f8624531d318f467a83b0b8166efdb8b983f4bdbd0ce1`）：`window 2026-11-23T15:02:53.659Z to 2026-11-23T15:43:34.478Z tool calls 56 {'Bash': 41, 'Read': 4, 'Write': 3, 'mcp__ccd_turn__update_plan': 3, 'Edit': 3, 'SendUserFile': 1, 'Workflow': 1}`；`## counts {"1:OVERWRITE": 1, "1:REDIRECT": 3, "2:DELETE": 2, "2:KILL": 3, "2:OVERWRITE": 6, "3:changed_or_failed_or_pending": 3, "3:created": 3, "6:compared": 163, "6:different": 0}`。第 1 节标出 4 行：`2026-11-23T15:03:09.252Z REDIRECT \| cd /d/Codex/2026-10-23/task-5/cl308_womd_noise_controls_presealing/wave2/records && awk '/^## 2 /,/^## 3 /' COMMAND_SCAN_SEAL_20261008_OUTPUT.txt \| cut -c1-200 > /tmp/s2_seal.txt 2>/dev/null \|\| true; `；`2026-11-23T15:17:18.573Z REDIRECT \| cd /d/Codex/2026-10-23/task-5/cl308_womd_noise_controls_presealing/wave2 && set -C && sha256sum -b records/STATUS_W2_SEAL_20261008.md records/SEAL_20261008_FETCH_OUTPUT.txt records/review_seal_2026100`；`2026-11-23T15:17:30.856Z REDIRECT \| cd "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory" && printf '\n## 2026-11-23 23:17 08 seal + acceptance check delivered\n- chain W2B ended rc 0: seal 22:08:38-22:35:40, accept 2`；`2026-11-23T15:35:24.344Z OVERWRITE \| with open('scratchpad/report_facts.tsv','w',encoding='utf-8') as g:`。第 3 节（Write / Edit）6 行：`2026-11-23T15:16:03.354Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_seal_status_08.py`；`2026-11-23T15:16:22.391Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_seal_status_08.py`；`2026-11-23T15:35:33.396Z Write created C:\Users\12254\AppData\Local\Temp\claude\137d7563a809368e\b7db7e46-e205-48cc-800c-56f818617dcc\scratchpad\facts_to_tsv.py`；`2026-11-23T15:42:36.996Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2.py`；`2026-11-23T15:43:17.397Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2.py`；`2026-11-23T15:43:19.397Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2.py`。
  发送内容扫描 `wave2/records/COMMAND_SCAN_REPORT_W2_BODIES_OUTPUT.txt`（`3ba74cdce10fca0a7a8d028289ed7ab278134a77c381ceb51d9f485729c65884`）：`files 2, flagged lines 0`；扫过的文件：`resume01/make_report_w2.py ffd41c9450cb605f076c3b0507fe6372587fa03989eaf1628a2d7e8f8bf9882e`；`resume01/make_seal_status_08.py 04cc4626e2df7e50bcda2c2f42f31cc2a26073bba46db9f9aaa3037b3bdf3267`；`not covered: the main transcript (scan_commands_since.py), agent calls (scan_agent_calls_02.py), shared wrappers`。
- 命令扫描 `wave2/records/COMMAND_SCAN_RULE13_2346_OUTPUT.txt`（`3216968f540d21b97861dfcded3994fe4ece84acb5008a19ab0a614454207c0e`）：`window 2026-11-23T15:43:34.478Z to 2026-11-23T15:59:18.558Z tool calls 27 {'Bash': 21, 'Write': 2, 'Read': 1, 'Workflow': 1, 'mcp__ccd_turn__update_plan': 2}`；`## counts {"1:REDIRECT": 2, "2:DELETE": 2, "2:KILL": 3, "2:OVERWRITE": 6, "3:created": 2, "6:compared": 163, "6:different": 0}`。第 1 节标出 2 行：`2026-11-23T15:45:56.616Z REDIRECT \| cd "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory" && printf '\n## 2026-11-23 23:46 REPORT draft\n- draft records/REPORT_CL308_WAVE2_DRAFT.md 8cac8415 via resume01/make_report_w2`；`2026-11-23T15:54:04.486Z REDIRECT \| " > ../scratchpad/xcheck_upheld.txt; wc -c ../scratchpad/xcheck_upheld.txt; head -c 20000 ../scratchpad/xcheck_upheld.txt`。第 3 节（Write / Edit）2 行：`2026-11-23T15:44:25.686Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_02.py`；`2026-11-23T15:58:35.119Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_rule13_record_2346.py`。
  发送内容扫描 `wave2/records/COMMAND_SCAN_RULE13_2346_BODIES_OUTPUT.txt`（`aafa86e4ab23e9b0928da5849d7c36400101cffd0f50209cadb5c955a0f5519f`）：`files 2, flagged lines 0`；扫过的文件：`resume01/make_report_w2_02.py 7a39b36d0fb75efb576bc288b0a037ad52863c4d5805108824bf4c8fb39486ac`；`resume01/make_rule13_record_2346.py d8b57cc4d81009dbdc5fb97bb7911ec83538fe6014f34e83556fc4d1b1c4ddb5`；`not covered: the main transcript (scan_commands_since.py), agent calls (scan_agent_calls_02.py), shared wrappers`。
- 命令扫描 `wave2/records/COMMAND_SCAN_REPORT_W2_R2_OUTPUT.txt`（`e30b3bf894aab2ae2b14f1498d09e549a2a1fbe76d027cd86417774d4c0d4a68`）：`window 2026-11-23T15:59:18.558Z to 2026-11-23T16:11:35.084Z tool calls 47 {'Bash': 8, 'SendUserFile': 1, 'mcp__ccd_turn__wrap_up': 1, 'Edit': 36, 'Read': 1}`；`## counts {"1:OVERWRITE": 1, "1:REDIRECT": 2, "2:DELETE": 2, "2:KILL": 3, "2:OVERWRITE": 6, "3:changed_or_failed_or_pending": 36, "6:compared": 163, "6:different": 0}`。第 1 节标出 3 行：`2026-11-23T15:59:43.297Z REDIRECT \| cd /d/Codex/2026-10-23/task-5/cl308_womd_noise_controls_presealing/wave2 && set -C && sha256sum -b records/STATUS_W2_RULE13_OVERSTEP_20261123_2346.md records/RULE13_RECORD_2346_MAKE_OUTPUT.txt resume0`；`2026-11-23T15:59:56.817Z REDIRECT \| cd "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory" && printf '\n## 2026-11-24 00:00 STOPPED (rule 13) before final report\n- report cross-check wf_26bd07ab-d6e: agent a252a752535`；`2026-11-23T16:08:04.199Z OVERWRITE \| cd /d/Codex/2026-10-23/task-5/cl308_womd_noise_controls_presealing/wave2/resume01 && cp -n make_report_w2.py make_report_w2_03.py && sha256sum make_report_w2.py make_report_w2_03.py \| cut -c1-16`。第 3 节（Write / Edit）36 行：`2026-11-23T16:08:10.534Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:08:12.333Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:08:13.581Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:08:15.682Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:08:21.924Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:08:23.725Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:08:24.973Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:08:27.079Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:09:12.742Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:09:17.140Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:09:20.189Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:09:23.096Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:09:28.555Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:09:30.413Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:09:34.846Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:09:39.198Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:09:43.574Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:09:47.128Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:09:50.622Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:09:52.815Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:09:55.565Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:10:04.424Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:10:07.341Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:10:10.038Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:10:14.089Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:10:18.706Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:10:20.560Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:10:26.447Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:10:27.786Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:10:37.136Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:10:43.566Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:10:45.568Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:10:51.277Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:11:01.858Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:11:06.648Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`；`2026-11-23T16:11:22.495Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_report_w2_03.py`。
  发送内容扫描 `wave2/records/COMMAND_SCAN_REPORT_W2_R2_BODIES_OUTPUT.txt`（`df8b618bb9a38215abed0b62998b9a9f3626018299ec8649b69ecd9d12a61ee2`）：`files 1, flagged lines 0`；扫过的文件：`resume01/make_report_w2_03.py d5f010cf16df5d026a2c48d526adb9fb7ea8d288be7421b83c999f89590abf75`；`not covered: the main transcript (scan_commands_since.py), agent calls (scan_agent_calls_02.py), shared wrappers`。
- 本报告取材的只读定位工作流 `wf_e15b01a8-24f`（7 个代理，只准用 Read 读点名文件，提示原样带纪律第 13 条；它只定位行号，结论不入报告）：`wave2/records/REPORT_W2_MAP_WORKFLOW_RESULT.json`（`c59045cafdffe0dcfa87758829b806e7b36beb01a2c52532747abf750d30b970`）；`wave2/records/REPORT_W2_MAP_WORKFLOW_JOURNAL.jsonl`（`4b572c0e629905eb8f33b34f803f8d5034b869d4213c31892103dcb91a308072`）；`wave2/records/REPORT_W2_MAP_WORKFLOW_SCRIPT.js`（`0a5917b783151dbac66fb41fca8f64c1750694fce47799a3a1dbfb371c6525dc`）；代理调用扫描 `wave2/records/AGENT_SCAN_REPORT_MAP_OUTPUT.txt`（`d60a395d36d05ffd9b79d58e5cc77aa95b3823c404e73da0d20f786564f59be5`）：`transcripts 7 calls {"Read": 366, "StructuredOutput": 7} outside 0`。
- 第二波全部代理调用扫描（`outside` 不为 0 的三份：NOTE02S01 的中间输出是第 9 节第 1 例的解析错误，重跑为 0；SEALPREP 第一份是第 9 节第 6 例，CL557 裁定不登记；报告交叉核对一份见第 8 节，CL640 不另登记）：

| 扫描 | 结果 |
|---|---|
| `wave2/records/AGENT_SCAN_CL566_wf_30f3d899-ea9_OUTPUT.txt`（`b1ec2df62fbb8b858661f360f854daa26223933cd5f8950559b23050c98980ef`） | `transcripts 5 calls {"Read": 218, "StructuredOutput": 5} outside 0` |
| `wave2/records/AGENT_SCAN_N1b_2_CROSSCHECK_OUTPUT.txt`（`e72bc5caaf2856cfc00e9f48c3f63c44b23b866d9bca3aa539d7a1c63a140b6e`） | `transcripts 10 calls {"Read": 228, "StructuredOutput": 10} outside 0` |
| `wave2/records/AGENT_SCAN_N1b_3_CROSSCHECK_OUTPUT.txt`（`84ed9622d5e62d3b73d5035f5761222593a3a3c241cc7faf6761d52e1accf985`） | `transcripts 10 calls {"Read": 316, "StructuredOutput": 10} outside 0` |
| `wave2/records/AGENT_SCAN_N2_0_CROSSCHECK_OUTPUT.txt`（`4a0c12c8b208c9cda15e57d87a2f6757d36bd1ec66da29a4f87177af49ba4b93`） | `transcripts 8 calls {"Read": 230, "StructuredOutput": 8} outside 0` |
| `wave2/records/AGENT_SCAN_N2_1_CROSSCHECK_OUTPUT.txt`（`7a36b982e0afa252de61a6146cf899c68a1b04150a6b2a8a3e03acbf164613cf`） | `transcripts 9 calls {"Read": 247, "StructuredOutput": 9} outside 0` |
| `wave2/records/AGENT_SCAN_REPORT_MAP_OUTPUT.txt`（`d60a395d36d05ffd9b79d58e5cc77aa95b3823c404e73da0d20f786564f59be5`） | `transcripts 7 calls {"Read": 366, "StructuredOutput": 7} outside 0` |
| `wave2/records/AGENT_SCAN_REPORT_XCHECK_OUTPUT.txt`（`b2c374346127178302572d99fe36ec93413bcd49e359de11ac181c582033f00e`） | `transcripts 45 calls {"Grep": 1, "Read": 887, "StructuredOutput": 45} outside 1` |
| `wave2/records/AGENT_SCAN_SEAL_20261008_CROSSCHECK_OUTPUT.txt`（`4ff941a45462df24503bb6665064764910a023b8ac276618beefd5ae0b505a70`） | `transcripts 9 calls {"Read": 258, "StructuredOutput": 9} outside 0` |
| `wave2/records/AGENT_SCAN_SEALPREP_wf_bbcdb194-5fd_04_OUTPUT.txt`（`f6c438982678724ff47390218bc5226ac6348421f703d5bf2c6f83bd2db0c6d8`） | `allowed files 30 transcripts 5 calls {"Grep": 7, "Read": 72, "StructuredOutput": 4, "SubagentHandback": 1} outside 0` |
| `wave2/records/AGENT_SCAN_SEALPREP_wf_bbcdb194-5fd_OUTPUT.txt`（`0fde28aa851c013626a6cf8103a7a80dc672577c25ba84f9bdfc0ea2fa5550ea`） | `allowed files 30 transcripts 5 calls {"Grep": 7, "Read": 72, "StructuredOutput": 4, "SubagentHandback": 1} outside 1` |
| `wave2/records/AGENT_SCAN_SEALPREP_wf_cd2f1bed-268_OUTPUT.txt`（`c4d2b60ebd3a05d443ca4a5a820cb2b82cefd02c3f58c08bc3c3115f6e7c9ff4`） | `allowed files 14 transcripts 8 calls {"Grep": 12, "Read": 172, "StructuredOutput": 8} outside 0` |
| `wave2/records/AUDIT_20261123_003824_AGENT_SCAN_FINAL_OUTPUT.txt`（`a6258a98ae46d6e15a89520b082ba4ec4c244b0bfe2ba8432c3b83897b3f4076`） | `transcripts 7 calls {"Read": 406, "StructuredOutput": 7} outside 0` |
| `wave2/records/HOLD_REVIEW_AGENT_SCAN_OUTPUT.txt`（`8c5f9858b8049614f00c71a9ca7fa7a255beb965c29781f9f661b4cf79c82b56`） | `transcripts 2 calls {"Read": 64, "StructuredOutput": 2} outside 0` |
| `wave2/records/NOTE02S01_AGENT_SCAN_DIAG_20261123_003305_OUTPUT.txt`（`6b299ba7a731f74eb654ed98fe3337e2bcf08f59a96ca0f82a5f22d8d887f5e3`） | `（本文件不是汇总扫描，是诊断或比较输出）` |
| `wave2/records/NOTE02S01_AGENT_SCAN_DIFF_20261123_003337_OUTPUT.txt`（`998581c5db6c66a95fd545e53b367ef04383c84d41c2a07dcf15f53efb0fb172`） | `（本文件不是汇总扫描，是诊断或比较输出）` |
| `wave2/records/NOTE02S01_AGENT_SCAN_INTERIM_20261123_003221_OUTPUT.txt`（`62c88cc80e8f7e4a052347a7851f7b412a26fc83393fa2b305c717d35c526cd2`） | `transcripts 6 calls {"Read": 332, "StructuredOutput": 3} outside 332` |
| `wave2/records/NOTE02S01_AGENT_SCAN_RERUN_20261123_003337_OUTPUT.txt`（`369ceb53c96fcfd4417464b3608dbf004aee5a7628401c13ef5764233ef67d26`） | `transcripts 7 calls {"Read": 406, "StructuredOutput": 6} outside 0` |

## 17 第一版草稿经交叉核对确认要改的 32 处与本版的处理

交叉核对结果 `wave2/records/REPORT_W2_XCHECK_WORKFLOW_RESULT.json`（`fa74760790aa68a324f4805f0380d933dce3f2ac355c699d4742c57986b4c211`）；代理调用扫描见第 16 节。“内容”是代理原话的开头。

| 编号 | 类别 | 内容 | 本版的处理 |
|---|---|---|---|
| archive-deploy-2 | concern | Section 3 leaves out deployment items that CL477 step 2 required and that STEP2 recorded. Its only check statement is a local comparison. | 第 3 节加入第 2 步状态记录的部署核对与处理原句。 |
| archive-deploy-3 | concern | Section 3 does not record that gates_wave1 was set read-only. It also shows no evidence that gates_wave1 stayed unchanged through wave 2, yet section 6 uses sec… | 第 3 节加入“设为只读”原句，并比较 00:48 绑定读数与归档值（相同）；其后未核。 |
| gates-1 | concern | Draft line 109-120: '`roster_w2` 写出后 10:39 的只读读数 `…/1415_10.4.42.241/stdout.txt`（`619a16f1…`）…:' followed by a code block of 8 lines, presented as the reading. | 第 4 节写明代码块是该文件第 3 行到结束标记之前，第 1、2 行未列。 |
| gates-2 | concern | Draft line 109: '（核对脚本 `check_binding_now.py` 读的同一份）'. Section 4 gives no check that compared the ROSTER result itself. | 第 4 节写明保存的脚本只用了这份读数的哪几行，ROSTER 的通过与逐种子行没有脚本比较。 |
| gates-3 | concern | Section 4 as the place for the 20261008 results (draft line 107 heading; table lines 126-130). | 第 4 节加入 R 调查分支的原样行与验收回执摘要。 |
| partitions-seal-1 | concern | L151: '每个分区由存好的复核脚本 `review_partition_02.sh` 核对（N1b_1 起；N1_0–N1b_0 由同一组核对脚本逐步运行），核对输出与 RAW 只在守卫行 PASS、不符为 0 时交付。' | 第 5 节改写分区复核方式的说明，按十份核对输出的第一行与 CL557、CL566。 |
| partitions-seal-2 | concern | Table column '最低余量', e.g. L142 N1_2 '04:48:04，3760 MiB，距要求 -26' (likewise L143–L149). | 第 5 节表前写明“距要求”是空闲加本任务进程减 8192 的推断值。 |
| reader-config-2 | concern | Draft line 182 points to section 4 for per-file digests of the wave-2 gates_dir, but section 4 has no such table. Section 4's table lists check outputs. The per… | 第 6 节改指本节末新加的 241 读数表，并加验收一行。 |
| events-tools-corrections-1 | concern | S10 #2 (draft l.276): "`STATUS_W2_CL557_RECEIVED.md` 的“07 上 TAG 不打印（只在 08）；DETAIL 只走到 A2 时刻与 G2”写错" | 第 10 节第 2 条引全句，写明前半句对、后半句错。 |
| events-tools-corrections-2 | concern | S9 basis (draft l.259) cites CL600: "你自己修的两处（扫描包装脚本补入清单；生成器停在格式匹配上后另存 `_02`）", but the numbered list (l.261-267) contains only the generator case (item 7) | 第 9 节加入扫描包装脚本补入清单一例。 |
| events-tools-corrections-3 | concern | S9 item 6 (draft l.266) ends "这一处是否算越界，请审查方裁定。" and so reads as still open | 第 9 节加入 CL557 对第 5、6 例的裁定原句。 |
| events-tools-corrections-4 | concern | S9 items 4 and 7 (draft l.264, l.267) are raw English fragments cut mid-sentence: "…The expected values, from gate V's" and "…as 'script NAME sha256 after', but… | 第 9 节第 4、7 例改为整段说明，不截断。 |
| events-tools-corrections-5 | concern | S10 #3 (draft l.277) quotes the N2_1 addendum as "本窗发送内容扫描（`records/COMMAND_SCAN_PARTITION_N2_1_BODIES_OUTPUT." | 第 10 节第 3 条引全句。 |
| not-checked-notes-ssh-1 | mismatch | Section 13, draft line 330: '只读的 ROSTER 读数 #1415 不经本任务的运行器，没有写进这两份日志；它的输出见第 4 节。' | 第 15 节改正：#1415 是第一波日志追加部分的一行。 |
| not-checked-notes-ssh-2 | mismatch | Section 14, draft line 334: '第 1 节标出 1 行：`2026-11-23T15:03:09.252Z REDIRECT \\| cd /d/Codex/.../wave2/records && awk '/^`。第 3 节（Write / Edit）：`2026-11-23T15:17:… | 第 16 节按行首识别节标题，不再被命令里的文字截断。 |
| not-checked-notes-ssh-3 | concern | Section 13, draft line 327: '封存后追加的 16 次（…146 行）：#1410 至 #1505。' | 第 15 节改写为编号最小与最大，注明行序不全递增。 |
| not-checked-notes-ssh-4 | concern | Section 12, draft line 314: '该闸门第 8 项：“\\| 8 \\| 第 6 节第 2 项：计划第 7 行的 `d4d6a83d…` \\| … \\| **审查方已查明**：… 01:03 补充 06 改了 `receipts.py`，现为…”' | 第 14 节引第 8 项全文。 |
| not-checked-notes-ssh-5 | concern | Section 11, draft lines 306-310: '- 封存记录第 6 节：' followed by top-level bullets '…（…见第 1 节第 6 条）', '…（第 4 节 stop-conditions-1）', '…（第 4 节 run-integrity-2）…' | 第 13 节把封存记录第 6 节作为引文，注明节号指那份记录。 |
| not-checked-notes-ssh-6 | concern | Section 14 (lines 334-336) is presented as the scope record and scans for this report. | 第 16 节列三个扫描窗、扫过的文件与“未覆盖”一行，并写明本版生成脚本的运行在窗后、随交付另扫。 |
| not-checked-notes-ssh-7 | concern | Section 14, draft lines 337-350: '第二波全部代理调用扫描' table, with row 'AGENT_SCAN_SEALPREP_wf_bbcdb194-5fd_OUTPUT.txt … `（无 transcripts 行）`' | 第 16 节的表按汇总行取结果，列全部扫描，并说明三份 outside 不为 0 的来由。 |
| obligations-1 | concern | The draft does not record the violation the supplement 01 gate logged: deleting wave1\fetched\final, recorded as a violation and not remedied. | 新第 11 节汇总，原样列补充 01 闸门的决定（含删除记为违规）。 |
| obligations-2 | concern | The digest audit rerun, which the gate accepted as disclosed but found to break rule 2 of the discipline, is not in the draft. | 新第 11 节列闸门第 4 项与补充 02 的结论。 |
| obligations-3 | concern | The draft has no consolidated disclosed-deviations section like wave-1 section 9; wave-2 deviations are scattered or missing. | 新第 11 节为偏离与违规的汇总。 |
| obligations-4 | concern | No statement that no evaluation truth was read, or of what was fetched to the local machine. | 新第 12 节写取回本机的内容与大小，真值没有读取步骤。 |
| obligations-5 | concern | No wave-2 h5py / H5GUARD count summary, although CL539 makes non-zero counts a bar to reporting completion. | 新第 12 节列全部 H5GUARD 计数行。 |
| obligations-6 | concern | The acceptance receipt ACCEPT_20261008.json digest is not given anywhere in the draft. | 第 4、6 节加入验收回执摘要。 |
| obligations-8 | concern | Section 9 item 6 still asks the reviewer to rule on SubagentHandback, but CL557 has already ruled it is not a violation. The ruling on the case-5 parse fix is a… | 第 9 节加入 CL557 裁定原句。 |
| obligations-11 | concern | The own-tool cases are listed separately as CL541 requires, but two entries are cut off mid-sentence and one has no outcome. | 第 9 节补第 1、7 例的结果，整段说明不截断。 |
| obligations-13 | concern | Three of the six rc 255 calls are not explained, and the draft does not say whether each was a connection failure and where it is recorded. | 第 8 节逐次列 rc 255 的出处。 |
| obligations-14 | concern | The draft never states that the gates_wave1 files stayed unchanged through wave 2, as CL477 requires; its wave-1 digests are archive-time values. | 第 3 节比较 00:48 绑定读数与归档值；其后未核。 |
| obligations-16 | concern | The draft does not state the permission under which subagents and workflows were used. One agent scan cited is timed before the permission CL557 records. | 新第 11 节引用户准许的原句。 |
| obligations-17 | concern | Section 14 says section 1 of the command scan flagged 1 line, but the counts quoted in the same sentence show 4 section-1 entries, and three of those lines are … | 同 not-checked-notes-ssh-2。 |
