# CL541 裁定的采用

写前读钟：2026-11-23 01:14（+08:00）。执行方。
依据 `RULING_CL308_W2_HOLD_SCRIPT_APPROVED.md`（`c83ba58e8c86a9f9b512a9aff3d7beec6994d2c5c65da4932aa0766e991aef57`）。

## 一、按住脚本

- 获批字节：`6919e224c932df0c77a47759b0da20ddae7d331591dc8db2e235815114bf786f`。摘要已登记在 `HOLD_APPROVED_CL541_PRE_RUN.sha256`。没有发送、没有使用。
- 只在分区核对不符、且 08 的封存尚未开始时，按送审稿第四节那一行用一次。
- 退 5：先报告，不做别的；那份封存与验收回执即使写着 `passed: true` 也作废，不进入任何后续使用。
- 退 6：报告，由审查方定。
- 退 4、退 7、连接中断、超时：状态不明，只读确认，不重发。
- 用过之后链就结束。任何 `STOP*` 不删、不移，直到审查方逐个点名路径；续跑另审计划与启动器。

## 二、问题 6 重做

| 文件 | SHA-256 | 登记的三个检查点与本任务的表 |
|---|---|---|
| `code` 那份 `release.py` | `f3de8ad3142fe4b6be520d7fc45d9ecfe9383bb5251b2b4abd3e3291cfedba4e` | 相同 |
| dev33 那份 `release.py` | `5cc3e624d94369547304f94b0cb3b8437352bf00f0ac711de3fd211002007a44` | 相同 |

- 核对 11 项、不符 0：`RULING541_DEV33_CHECK_OUTPUT.txt`（`1b19eb56f1a81a728f5f2f0832b20cbef08d8e2b06d6cd8456bab4128f350437`）。
- 08 的登记值另与本波 R、V 回执里的身份相同。
- 未核：两份文件的其余部分（字节不同）；
  dev33 的 `receipts.py` 是否仍在同一处用这张表（未点名，没有读）。
- dev33 尚未冻结。它再变，这一项随之重做。总报告里两份都写。

## 三、现状

- 2026-11-23T01:14:08 读（SSH #1827）：`pos_20261008_N1_1` 在跑，无新事件。
- 原始输出：`RULING541_STATE_20261123_011358_OUTPUT.txt`（`c745eb51b1749e480b21713fe459eba166fdd975c9dd03b7cec79053d1a2d03c`）。

扫描随本次交付：`COMMAND_SCAN_RULING541_OUTPUT.txt`、`COMMAND_SCAN_RULING541_BODIES_OUTPUT.txt`。
