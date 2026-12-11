# 7b 受保护构建后追加：实际输入清单摘要与构建身份

Kind: supplement
Tier 1 - 记错的代价是套用入口核对的输入清单摘要不对；恢复途径：本件只追加，数值都绑定在构建作业的原始输出上，可再出更正。
Action: none
写于 2026-12-08 00:14，会话「留出线7b」。已签批准记录要求构建后追加实际输入清单摘要，核符才前向 [C01]。本件追加于已签记录 [C02] 之后，不改它的任何字节；随下一次推送加时间戳。构建报告 [C03] 已由我把关，读数取自作业原始输出。[N01]

## 1 追加的摘要

- 实际输入清单（写入器读的 manifest）摘要：f0e4b74d…（完整值见 [C04]）[C04]；243 段录制、4817 行 [C05][C06]。[N01]
- 套用入口以 `source` 角色读这个字段（补充 02 定的对应），与此不符即拒，不前向。[N01]

## 2 构建身份（同一份构建回执）

- 构建回执摘要：332ce77c…（完整值见 [C07]）[C07]；模式 production [C08]。[N01]
- 确认侧清单摘要 e0a2073f…（完整值见 [C09]）[C09]，数据行 243 [C10]。[N01]
- 0.h5 两遍相同，40,520,953,665 字节 [C11]。[N01]
- 安全键 4817 行，摘要 a81ef6cd…（完整值见 [C12]）[C12]；覆盖回执摘要 ba98513b…（完整值见 [C13]）[C13]。[N01]
- 写入器、登记资格判定源与资格核对复制件的摘要见 [C14][C15][C16]；写 H5 的主机见 [C17]。[N01]
- 没有锚点的清单录制 0 段 [C18]；资格核对 4817 个、位差 0、部分有效排除 0 [C19]。[N01]

## 3 第 12 项声明的处置

12-05 范围内会被打印的 15 个录制目录名，与获批的 243 段录制重合 0 个 [C20]。只报个数，不报名字；与勘误 [C21] 一并推送。[N01]

```claims
C01 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 46 | contains "构建后的实际输入清单摘要随后追加，核符才前向"
C02 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C.md | 750fae9ae86e30389924f02cbff1b0bc918ee40b221f3916c75470a1696823de
C04 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 38 | contains "f0e4b74dc1b6413456e050477a3d4462c5fa4ee5739e1c14b5b1ebe1ef35d0c8"
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 36 | contains "input_manifest_recordings"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 37 | contains "4817"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 60 | contains "receipt sha256 332ce77cf38500845624132fe1251fbfdbc921e83f6e0c2a20249b54abcd0721"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 42 | contains "production"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 41 | contains "e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6253_10.4.42.243\stdout.txt | 77 | contains "data rows 243 (expected 243)"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 111 | contains "BYTES 0.h5: SAME; size 40520953665 / 40520953665; sha 41f9583d19493dbbbab084498001226ce43f0ee478759ecd2e585dc792653c3c"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 53 | contains "a81ef6cd1d039a3226ae01876f9b23e7370a0bc590e738239a1a39328062226c"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 17 | contains "ba98513b2fb24d72b0f054095840486600a3d2b7080fe54032759e54fee75707"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 58 | contains "651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 50 | contains "0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 18 | contains "d6881880b6024da25c830df2a4423f9a79986826521c5e4545bffb9cc20dc2b0"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 25 | contains "newslab-server-241"
C18 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | regex list_recordings_without_anchors.: 0, | exactly 1
C19 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | regex mask_checked.: 4817, .partial_excluded.: 0 | exactly 1
C20 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6253_10.4.42.243\stdout.txt | 82 | contains "printable 15; distinct recording ids among printable 15; overlap of those with the list 0"
C21 | sha | T5\cl999_heldout_protected_build_prep\ERRATUM_7B_STATEMENT_ITEM12_15_NOT_20.md | 996951b7c9afe876fe49e16a5637a19bab16ca0d33157d5f78aecde4bd2d12f0
N01 | nocode | the appended digests and counts, each read from the bound job output lines
```
