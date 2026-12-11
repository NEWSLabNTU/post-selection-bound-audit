# CL999C 停止报告 01：第 1 步只读前提全部相符；第 2 步停下——确认侧清单在派发所写路径上不存在，什么都没建 [C01][C20][C21]

Tier 2 - 判错的代价是正式构建用错的清单开跑，或者因路径问题耽误；恢复途径：本次只做了两次只读调用和一次本机核对，两个正式根目录都没有建，派发更正路径后可以从第 2 步接着做。[N01]
Action: none
写于 2026-12-07 13:23，执行会话「留出H5前提」。派发 CL999C [C01]，回执 [C02]，统筹放行 [C04]。交给「留出线7b」。[N01]

## 0 结论

- **第 0 步：通过。** 回执末行是 RESULT: PASS，记着我收到的摘要 [C02][C03]。逐条核了依据：三条负责人原话都在 [C05][C06][C07]，两份作业的摘要等于演练时绑定的版本 [C08][C09]。没有找到与依据相抵的文件。[N01]
- **第 1 步：全部相符。** 两台都连得上。[N01]
  - 正式根：243 不存在 [C10]，241 也不存在 [C11]。
  - 可用字节：243 `/mnt/disk1` 3,490,294,161,408 [C12]；241 `/home` 2,404,113,039,360 [C13]。243 的可用空间高于派发的启动门槛 600 GB。
  - 压缩包目录：11 个文件，共 1,210,154,842,352 字节 [C14]，与 #6158 相同 [C15]。
  - 12-05 目录的修改时间仍是 2026-10-23 00:14:01.535081699 [C16]，与 #6200 相同 [C17]。
  - 241 绑定写入器的摘要是 651d3030 [C18]，与 #6159 相同 [C19]。
- **第 2 步：停下。** [N01]
  - 派发访问块给出的清单路径 [C20] 上没有这个文件；它的上一级目录 `split_registration_v2` 是存在的 [C21][C22]。清单核对脚本报 `input error FileNotFoundError`，退出 3 [C23]，摘要、表头、行数都没核成。
  - 照派发第 2 步“不通过即停，什么都不建”，第 3 步以后都没有做：没有生成密钥对，没有加密，没有启动作业。
- 对这份清单，我只用 Test-Path 查了它在不在；没有列它的目录，没有在别处按名字搜，也没有推算它在哪里。[N01]

## 1 交裁定：清单在哪里

- 批准草稿第 2 节写的是 `NL\数据集\split_registration_v2\confirmation_recordings.csv`，摘要 e0a2073f… [C24]。派发把 `NL` 展开成了 `D:\Codex\NewsLab RTX5090` [C20]。[N01]
- 期望摘要文件的内容就是 e0a2073f…（完整 64 位）[C25]，与批准草稿一致。所以要核的对象没有疑问，问题只是文件所在的位置。[N01]
- 请给出清单在本机的确切路径，并按需要更新访问块。我不自己去找：找它就得在目录里按名字列文件，超出本派发的读取范围。[N01]
- 给到以后，我从第 2 步接着做。第 1 步的读数是 13:17–13:20 的，开跑前我会再读一次两个正式根是否存在、各自的可用空间。[N01]

## 2 要知道的现象

- **243 的时钟比本机慢约 3 分钟**：#6247 本机开始于 13:20:30 [C26]，243 上打印的时间是 13:17:17 [C27]。只影响各段时长的读法，不影响判定。[N01]
- 本轮两次调用都是只读的；两个正式根都不存在，什么都没写。[N01]

## 3 文件

都在 `T5\cl999_heldout_protected_build_prep\exec_build\`：[N01]
- 探针：`scripts\c1_243_preflight.sh` [C28]、`scripts\c1_241_preflight.sh` [C29]；
- 控制台记录：`records\c1_243_preflight_console.txt`、`records\c1_241_preflight_console.txt`；
- 第 2 步记录：`records\c2_listcheck_pc.txt`、`records\c2_list_path_check.txt`。

没有打开的：切分登记目录、清单文件（不存在）、名字含受保护字样的其他文件、别的会话的 ssh_log。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999C_PROTECTED_BUILD_RUN.md | 4a17f78f17b4aec75ebfdddab0e1699161f5035ae779a2a2b6985680bad2807f
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_DISPATCH_CL999C_PROTECTED_BUILD_RUN_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl999_heldout_protected_build_prep\CLAIMS_DISPATCH_CL999C_PROTECTED_BUILD_RUN_2.txt | 2 | contains "4a17f78f17b4aec75ebfdddab0e1699161f5035ae779a2a2b6985680bad2807f"
C04 | line | T5\cl999_heldout_protected_build_prep\GATE_CL999C_PROTECTED_BUILD_RUN_20261207.md | 23 | contains "放行。"
C05 | line | T5\cl998_push_7b_approval\OWNER_MESSAGE_2026-12-06_2317.txt | 2 | contains "③ 写受保护构建派发"
C06 | line | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-06_2327.txt | 2 | contains "243能连上"
C07 | line | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 11 | contains "50 GB 上限按我刚才的决定取消"
C08 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | c4a77316a930dda0447cf4d1e02ce65fba0faa5058212df807eb194176c0b0d9
C09 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 770767f127398c93ce6d3b7a460e146ee6aedf0977642e2aafaa645a708ae908
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6247_10.4.42.243\stdout.txt | 9 | contains "R exists no"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6248_10.4.42.241\stdout.txt | 9 | contains "R exists no"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6247_10.4.42.243\stdout.txt | 13 | contains "available 3490294161408"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6248_10.4.42.241\stdout.txt | 13 | contains "available 2404113039360"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6247_10.4.42.243\stdout.txt | 15 | contains "regular .zip files directly inside: 11, total bytes 1210154842352"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6158_10.4.42.243\stdout.txt | 28 | contains "regular .zip files directly inside: 11, total bytes 1210154842352"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6247_10.4.42.243\stdout.txt | 17 | contains "published: modify 2026-10-23 00:14:01.535081699 +0800"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6200_10.4.42.243\stdout.txt | 2 | contains "published: modify 2026-10-23 00:14:01.535081699 +0800"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6248_10.4.42.241\stdout.txt | 16 | contains "base_dataset_provenance_cl133.py: 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6159_10.4.42.241\stdout.txt | 31 | contains "base_dataset_provenance_cl133.py: 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C20 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999C_PROTECTED_BUILD_RUN.md | 60 | contains "D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\confirmation_recordings.csv"
C21 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\c2_list_path_check.txt | 3 | contains "list file at the access-block path exists: False"
C22 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\c2_list_path_check.txt | 4 | contains "its parent folder split_registration_v2 exists: True"
C23 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\c2_listcheck_pc.txt | 1 | contains "LISTCHECK: input error FileNotFoundError"
C24 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 30 | contains "NL\数据集\split_registration_v2\confirmation_recordings.csv 的 SHA-256 为 e0a2073f"
C25 | line | T5\cl999_heldout_protected_build_prep\EXPECTED_HELDOUT_LIST_SHA256.txt | 1 | contains "e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6247_10.4.42.243\meta.json | 4 | contains "2026-12-07T13:20:30+08:00"
C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6247_10.4.42.243\stdout.txt | 7 | contains "2026-12-07 13:17:17 +0800"
C28 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\c1_243_preflight.sh | 36bd12fccdf5ff85462e3f35a1a7701752413f43b7cb0ed977a2bcf85a7b9fa0
C29 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\c1_241_preflight.sh | a2eea0eef771a060c6697eaa6033464ce43f2b8bde72c7911d0ecc3c5af18dbe
N01 | nocode | executor stop report: step 0-2 outcome, the missing list path, ruling requested and file list
```
