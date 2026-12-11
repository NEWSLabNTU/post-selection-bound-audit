# 披露：盲终拟合三份交接物在 7b 之后按摘要复制，封存目录被临时开过权限，状态改变时间因此改变

Tier 3 - 写错的代价是论文读者以为封存目录在接标签之前一直未被触动；恢复途径：本披露随推送加外部时间戳，后续推送可点名更正。
Action: none
写于 2026-12-08 12:56，会话「留出线7b」。[N01]

## 发生了什么

- 盲终拟合程序在回执提交后把每个系统的封存目录权限设为 0 [C01]，交接物本身为 000 [C02]。三份交接物的摘要已随外部时间戳推送 [C03]。[N01]
- 7b 资格凭据写明交接物的数值“7b 前不读，由套用入口在 7b 后载入” [C04]；7b 批准已签 [C05]。[N01]
- 2026-12-08，为让套用入口能读到交接物，执行方按补充 04 [C06] 对每个系统：给封存目录加用户读与进入、给交接物加用户读，按确切路径复制到套用的输入目录，核对复制件摘要等于回执，再把交接物设回 000、目录设回 0 并复核 [C07][C08][C09]。没有列目录，没有打开同目录的其他文件，没有解码或打印交接物内容。[N01]
- 三处封存目录的修改时间与大小前后不变；状态改变时间由 2026-12-06 的封存时刻变为 2026-12-08 10:54 前后（三处分别为 10:54:39、10:54:48、10:54:57）[C10][C11][C12]。复制件 0400 留在套用输入目录，只由套用驱动读取 [C13]。[N01]

## 这意味着什么

- 交接物的字节与已推送的摘要相同，这一点由摘要证明，不依赖目录元数据。[N01]
- 这是一次有授权的保管转移，不是“封存目录在接标签之前从未被触动”。论文与记录不写后一种说法。[N01]

```claims
C01 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 362 | contains "os.chmod(sealed, 0)"
C02 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 99 | contains "SEAL.json` 置 000"
C03 | sha | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261006_a1_RECEIPT.json | bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317
C04 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11_v2.md | 19 | contains "由套用入口在 7b 后载入"
C05 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C06 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999A.md | e8e7bce0e22ac130bdba269b140f92988b33b6210cb940c0c896e5e48d0f9dd1
C07 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | regex ^RESTORE OK$ | exactly 1
C08 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6469_stdout.txt | regex ^RESTORE OK$ | exactly 1
C09 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | regex ^RESTORE OK$ | exactly 1
C10 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | regex ctime 2026-12-08 10:54:39 | exactly 2
C11 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6469_stdout.txt | regex ctime 2026-12-08 10:54:48 | exactly 2
C12 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | regex ctime 2026-12-08 10:54:57 | exactly 2
C13 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 15 | contains "bytes 236889 mode 400"
N01 | nocode | disclosure of the authorized handoff copy and the resulting directory ctime change
```
