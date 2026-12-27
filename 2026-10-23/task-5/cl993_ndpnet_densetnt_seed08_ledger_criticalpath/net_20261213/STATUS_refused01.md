# 状态：12-13 傍晚断网之后，NDPNet/DenseTNT 这几条线的任务

Tier 0 - 若写错，会误以为某个任务还在跑；恢复：再读一次状态，约一分钟。

Action: read-only

时间：2026-12-13 19:52。写的会话：NDPNet和DenseTNT训练准备（2）。交给：负责人和科研（8）。

Inputs: 负责人 19:41 前后的要求（试连、读一次状态、看有没有要重挂的）[N01]；118、133、243 各只读一次；本机监视日志。没有占卡，没有写服务器 [N01]。

## 1. 结论

- **没有任务因断网停下，也没有程序要重挂。** 118 的零幅 N1 照常在跑，电脑端的监视自己接上了 [C01][C02]。
- **六台现在都能连。** 19:49:44 再测，133、139、241、243、118、142 的 22 端口都通 [C26]。
- 10.4.42 那一段（133、139、241、243）到 19:44 还不通 [N01]，19:45:29 NEWSLAB442 重新连上之后才通 [C27]。这次重拨不是我做的，我没有动 WiFi 和 VPN [N01]。

## 2. 逐台

| 主机 | 这条线的任务 | 现在的状态 |
|---|---|---|
| 118 | CL1077 零幅 N1（我的） | 在跑，没有停。36 片完成 16 片，16 片的检查都通过 [C01][C03]；两张卡各在跑第 9 片 |
| 133 | DenseTNT 三本主账本（我的） | 早已跑完，退出码都是 0 [C04][C05][C06]；三个库文件的大小和时间与今天早些时候的记录相同 [C28][C29][C30][C31][C32][C33]。我在这台没有程序在跑 [C07] |
| 243 | NDPNet 08 主账本（Codex 那条线的） | 在跑，进程还是 12-11 20:43 起的那一个 [C08]；已写 4,935 / 5,858 个窗口 [C09] |
| 139、241 | 这条线没有任务 | 只测了端口 [C26]，没有登录 [N01] |

- **118 没有受断网影响。** 18:24 之后有 4 片正常收尾 [C10]，片与片之间只隔 2 秒 [C11][C12]。
- **243 的限度。** 它的进度行不带时间，所以我只能说进程没有换过、读的时候还在写，不能证明中间没有慢下来 [N02]。243 上我没有看到我们的噪声程序占卡 [N02]；它该不该在跑，由 Codex 那条线核 [N02]。
- 133 的卡上是 MTR 的噪声程序，19:36:25 开始的新一段 [C13]，说明它的队列在断网期间也在往下走 [N02]。MTR 由它自己的会话报。

## 3. 电脑端的后台程序

- 我只有一个：118 的只读监视，每 10 分钟读一次。19:37 到 19:41 连续四次读不到 [C14]，19:41:54 自己恢复 [C15]，没有重启过。
- 它只负责看，118 上的任务不靠它 [N02]。

## 4. 118 接下来

- **预计结束：** 12-14 04:17 到 04:57 [C16]，按最近几片每片 53 到 56 分钟推算 [N02]。
- **可用空间：** 19:45 时 52.9 GB，每小时少 1.85 GB [C17]。约 12-14 00:02 会低于 45 GB 的提醒线 [C18]；到结束时约剩 35.9 GB，高于 30 GB 的停机线 [C19]。前提是没有别人再大量写盘 [N02]。
- 低于 45 GB 时，监视会按设计退出并叫醒我，我再接着挂；这不是故障 [N02]。

## 5. 文件

- 数字：`net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt` [C20]
- 端口测试和 VPN 断连时间 [C34]；118 原始读数 [C21]；133 原始读数 [C22][C23]；243 原始读数 [C24][C25]

没有要你定的事。

```access
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 133 | /var/tmp/thsxw_dense08_root_20261211
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
```

```claims
C01 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | regex ^118 shards done 16 of 36; | exactly 1
C02 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | regex ^118 last reading before the failures 2026-12-13T19:27:14\+08:00 first after 2026-12-13T19:41:54\+08:00$ | exactly 1
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | regex ^118 done shards whose check is rc=0 16 of 16$ | exactly 1
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\afterdrop_dense133_01.txt | regex full_densetnt_20261006/exit_code\.txt 0 2026-12-07 11:24:17 | exactly 1
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\afterdrop_dense133_01.txt | regex full_densetnt_20261007/exit_code\.txt 0 2026-12-09 01:37:31 | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\afterdrop_dense133_01.txt | regex full_densetnt_20261008/exit_code\.txt 0 2026-12-13 11:54:23 | exactly 1
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\afterdrop_dense133_01.txt | regex ^--- python processes that name this line\nEND$ | exactly 1
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\records\state243_01.txt | regex ^1015678 thsxw +Fri Dec 11 20:43:08 2026  | exactly 1
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | regex ^243 NDPNet 08 windows 4935 of 5858  | exactly 1
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | regex ^118 shards that ended after 18:24 \['20261006_s06', '20261006_s07', '20261007_s06', '20261007_s07'\]$ | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | regex ^gap end to next start 20261006_s07 20261006_s08 0:00:02$ | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | regex ^gap end to next start 20261007_s07 20261007_s08 0:00:02$ | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\afterdrop_host133_01.txt | regex ^ 766797 thsxw +Sun Dec 13 19:36:25 2026 .*tools/noise_share\.py  | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | regex ^watch 02 READ_FAILED lines 4  | exactly 1
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | regex first after 2026-12-13T19:41:54\+08:00$ | exactly 1
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | regex ^118 estimated end 2026-12-14T04:17:46\+08:00 to 2026-12-14T04:57:01\+08:00$ | exactly 1
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | regex ^118 free now 52\.9 GB at 2026-12-13T19:45:02\+08:00 slope -1\.85 GB/h  | exactly 1
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | regex ^118 free under 45 GB at about 2026-12-14T00:02:27 | exactly 1
C19 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | regex ^118 free at the estimated end 35\.9 GB; floor 30$ | exactly 1
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\outputs\NUMBERS_AFTER_DROP_01.txt | d81c3f83804d37f07317ca9e6399a3c473e3eb6f987b0704fa364b30b1fdbfcf
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\afterdrop_read118_01.txt | caa07eb50cbeb8b49fcf5cf564aecbb18f7d4471aacb47248e9fe8def3aab95e
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\afterdrop_host133_01.txt | 1d9a16e5b472d02a8bdab2f72be5e8ff530dda72f04ec38616915560062417ac
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\afterdrop_dense133_01.txt | 8dc90cdbcf58fddb396bc082109faeb6d0a9e5a656ff9d711071881489e3145a
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\records\state243_01.txt | 08d7a046625d4f6fcea9218c305cd1357bc6a337a06910dffe585477e28b5bc8
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\records\ndp08_243_01.txt | 18655a2a3f353ee6ae2bc50233331564c44153044fb75ec9d4239a01a8a4e85e
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\records\ports_01.txt | regex ^2026-12-13T19:49:44 port22 \d+ \S+ OPEN$ | exactly 6
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\records\ports_01.txt | regex ^2026-12-13T19:45:29 20225 NEWSLAB442$ | exactly 1
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\afterdrop_dense133_01.txt | regex ^28961202176 2026-12-07 11:22:51\.724223645  | exactly 1
C29 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1092_readback06_final_01.txt | regex ^BEFORE 28961202176 2026-12-07 11:22:51\.724223645  | exactly 1
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\afterdrop_dense133_01.txt | regex ^28961202176 2026-12-09 01:36:13\.598498370  | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1092_readback07_final_01.txt | regex ^BEFORE 28961202176 2026-12-09 01:36:13\.598498370  | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\afterdrop_dense133_01.txt | regex ^28961202176 2026-12-13 11:51:56\.3630237 | exactly 1
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | regex ^28961202176 2026-12-13T11:51:56\.3630237 | exactly 1
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\net_20261213\records\ports_01.txt | bfc012ff7aa6473fbab61afe90c64fa05bf02ac23f704f87a7409556b63c3b3d
N01 | nocode | 本会话这一轮的动作，以及没有另存的前几次端口测试
N02 | nocode | 推断与局限，依据写在同一条或相邻的条里
```
