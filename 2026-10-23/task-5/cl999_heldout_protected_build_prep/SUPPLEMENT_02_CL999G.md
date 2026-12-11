# CL999G 补充 02：按摘要绑定并放行 v₀ 与数值 L 的无标签复算；补核开发集 h5_b1 构建回执的写出代码摘要；开发集正对照的四个值在此绑定，但等 cl149 日志一条写好后才运行 [C01][C04]

Tier 1 - 判错的代价是复算读到不该读的东西或封存件与 a1 不一致；恢复途径：复算不读任何标签，对账不符就不封存，可重跑。开发集正对照本件不运行。
Action: run restage_v0L.py [C01]
写于 2026-12-08 19:45，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\cl999g\REPORT_CL999G_SUPP01.md` [C02]。[N01]

## 0 把关补充 01 的交回

- 收下。写出代码两处摘要相同 [C05][C06]，没有打开留出 H5。三份脚本、读取器的两个模式、访问记录格式都照补充 01 写成，合成自测全过 [C07]。第一版轨迹核对器的预期写错，改成新文件、原文件保留、被测代码未改，这样处理是对的 [C08]。[N01]
- 放行单格式照读取器的要求：各恰好一行 `seal_manifest_sha256:` 与 `heldout_h5_sha256:` [C09]。我起草放行单时照此写。[N01]
- 留出模式下，读取器会在写完访问记录前半条之后，先对整个留出 H5 算摘要，再打开 [C10]。这一步算在唯一一次接标签之内 [C20]，我会在 WALK 里写明。[N01]
- st01 里约 4.19 GB 的替身文件留着，不删。删除另由负责人决定。[N01]

## 1 先补核：开发集 h5_b1 自己的构建回执

- 只读 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/` 下的 `build_receipt.json` 与 `writer_identity.json`。只取其中的写入器与驱动的代码摘要字段，与 651d3030、00180434 比 [C05][C06]。不读这个目录里的其他文件，不读 H5。不同就停下报告。[N01]

## 2 放行复算（只读决策时输入，不读标签）

- 运行绑定的脚本：复算 `restage_v0L.py` [C01]，轨迹分类 `classify_restage_01.py` [C11]，启动脚本三份 [C12][C13][C14]。先核这五个文件的摘要，任一不符就停。[N01]
- 写权限只给三处：`W/code_g1`、`W/private_ho7b_v0L_a1`、`W/run_v0L_a1.exit`（`W` 即 `/home/thsxw/cl999_ho7b_decision`）。[N01]
- 通过的条件，缺一不可：[N01]
  - 退出码 0；[N01]
  - 分档不符的窗数为 0，由数值 L 按登记分档 [C15] 必须与 a1 已封存的 L 档逐窗相同；[N01]
  - 窗数等于 a1 的覆盖数 [C16]；[N01]
  - 轨迹里禁用片段的命中按白名单分类，白名单外为 0 [C04]。[N01]
- 任一不满足就停下报告，不重跑，不改检查让它通过。[N01]
- 交回：PUBLIC.json 的四项、清单 `v0L_manifest.json` 的摘要与字节数、私有根里全部文件的摘要（不打开）、轨迹分类计数。新封存件的摘要随接标签前那次推送加时间戳。[N01]

## 3 开发集正对照：本件只绑定，不运行

- 四个值照下面绑定，填进 `d_01_dev_control_241.sh` [C17]，另存为新文件，交回它的摘要：[N01]
  - `PURPOSE`：`ho7b_reader_dev_control`。[N01]
  - `REGISTRATION_PATH`：把负责人 18:03 的决定原文 [C04] 原样复制到 `W/inputs/OWNER_MESSAGE_2026-12-08_1803.txt`，填这个路径。[N01]
  - `REGISTRATION_SHA256`：这份文件的摘要 [C18]，复制后先核。[N01]
  - `DEV_CACHE_DIR`：规格绑定的开发集缓存 `cache_v2`，即 `HEADER.json` 摘要 b3beef9b、`WINDOWS.jsonl` 摘要 0cf18363 的那个目录 [C19]。路径由你在 241 上按这两个摘要找到并报给我；找不到或不唯一就停 [C19]。[N01]
- 不运行 `d_01`。cl149 开发集访问日志那一条由谁写，我交负责人定；那一条写好之后，我另发一条放行再跑。[N01]

## 4 停下的情形

- 第 1 节摘要不同；第 2 节任一通过条件不满足；要读任何标签、留出 H5，或第 1 节所列以外的文件；要改已绑定的脚本才能往下做。不懂的地方停下问，不猜。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl439_heldout_blind_final_fit\out
READ   | pc  | T5\cl413_rulings_1635_freeze_heldout
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl999_ho7b_decision
READ   | 241 | /home/thsxw/cl999_glue_rehearsal
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/build_receipt.json
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/writer_identity.json
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/code_g1
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/private_ho7b_v0L_a1
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/run_v0L_a1.exit
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/inputs
WRITE  | 241 | /home/thsxw/cl999_glue_rehearsal/join_build
```

```claims
C01 | exec | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\restage_v0L.py | be26f604e17482c304ce66d26bdad451fd5258665fd5a95e64cade555e4529ac
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\REPORT_CL999G_SUPP01.md | a6d38f962e1ee7f9e5695b97185cba9d2a5e21438f9d80f77eafa0b99fc17d13
C04 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_1803.txt | 3 | contains "白名单外为 0 才算通过"
C05 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 233 | contains "651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C06 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 232 | contains "00180434764001f3ff3276c906fb19a6e44f01db6a77dc25bec3e82a4d7757d0"
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\SHA256SUMS_CL999G_SUPP01.txt | 4fe259dd9cf070d16b56c4c06f0290f2b6f1700732e64a0497f19ba5c95adc97
C08 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6503_stdout.txt | regex TRACE CHECK 31/31 PASS | exactly 1
C09 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | regex for name in ..seal_manifest_sha256., .heldout_h5_sha256 | exactly 1
C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 241 | contains "if sha_file(h5_path) != binding.heldout_h5_sha256:"
C11 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\classify_restage_01.py | 854c8d90bac843c6e8269b7abfa45059ecfe7d02cc8ae7e6506a2a3670412828
C12 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\v_00_precheck_restage_241.sh | 1ab979c81fde911bd66b2557d2a255147f86974815e37a6a9dff336fad90012c
C13 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\v_01_start_restage_241.sh | 7ab94032f0a320418f9db1c4894505efc8d40ebc8bd96ae2da4ced47ecbb953d
C14 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\v_02_end_restage_241.sh | 0a0f3ccaad3d955f0b5d2358c6d27df1b93524675556f9cb04862d21de2521ae
C15 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 149 | contains "1–26、27–52、≥53"
C16 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | regex .expected_rows.:4817 | exactly 1
C17 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\d_01_dev_control_241.sh | b3e37fd63ee02a60618ca7b519b183fe32a391a6593708aa56cc72468f3c0ac4
C18 | sha | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_1803.txt | dffb3fe8560b894dd9c6ccd89d581bae7a0475cbe0f020da2c8d6fd0e8afac8c
C19 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 20 | contains "`WINDOWS.jsonl` SHA `0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57`"
C20 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "之后才接入标签，只读一次"
N01 | nocode | gate of supplement 01, the recompute release, the receipt check, the dev control binding and stop conditions
```
