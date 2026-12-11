# CL v0.98 CSHA 第一次状态读取：报告

**结果：作业已结束，终态 `completed`，`group_passed: true`。** 52 个目标全部读完，大小都等于登记值，读中没有变化，共读 395,305,635,457 B，等于硬限。

这只说明“这次读到的字节是这些摘要”。**它不是验收，不是冻结，也不批准 T8。** 所有摘要都标“本次当前读取的登记值”，不冒充旧回执记录过的值。

批准和现场确认在同一条消息里，原文：`我授权现在批准第一次状态读取，VPN已连接，其他会话和闲置后台已经处理。` argv 用标准批准行，`--confirmed` 保存上面的原文。本地列示在前，干净后才发。

证据：`evidence\csha_status\read_01\attempt_01\`。

## 1. 这次 SSH

| 项 | 值 |
|---|---|
| 次数 | 一次；退出码 0；stderr 0 字节；15 行全部可解析，末行是 `done` |
| 本机时钟 | 2026-11-02 14:59:14.8 至 14:59:15.9（约 1.2 秒，上限 900 秒） |
| stdin | `baead50dda170e935f21692d4641892eb1fbbfb9813203e3311ced9d0b50a35f` |
| `stdout.jsonl` | `20b98b47e9b018b8f530947967f40e0130179bf4450c8ee98bd7052ec123cb89` |
| `CSHA_STATUS_JUDGEMENT.json` | `c59d2bd43c5a7370cf310d60e137eeec63caabceb7e6429fbe50e4b7ac1550a6` |
| `job/terminal.json` | `eac1a3d1d9a23c3e41d17d0c292b78c576b9fb56a59214073266d9cceda3e5b6` |
| `job/results.jsonl` | `459ad071749f8def6d3c9741c28e65711e874c59e8383ad466c0a992153986ee`（49796 B，52 行） |
| `job/rows.jsonl` | `60ae2c21e03640b06266c69a7c5d6aaca736527dfa153f07d4287dad5d21fd7e`（24285 B） |

读到 6 个文件，都是整份，内容与服务器上算的 SHA 全部相符。这次读取没有写服务器，没有发信号。

## 2. 作业

- **进程 584527：** 已不在（`ps` 返回 1），`job/stderr.txt` 为 0 字节。
- **用时：** 2,129.0 秒，约 35 分半。服务器时钟 14:04:51 开始，14:40:20 结束。
- **读速：** 大文件平均约 186 MB/s，最低 111、最高 243 MB/s。我之前按 146 MB/s 估约 45 分钟，实际更快；那只是量级参考。这也是 T8 启动段哈希的参考，那里约 480 GB。
- **没有异常行，** 52 行都是 `read`，读前读后的 stat 都相同。
- **账本 daemon 2553001：** 还在。

**存活：** 作业在 SSH 断开后跑完了，linger 缺失也没有影响这次。

## 3. 与早先读数的核对

| 文件 | 这次 | 早先读数 | 结果 |
|---|---|---|---|
| `train-s02-batch-0007-autobot-full/file_list.pkl` | `49e20b586daac8bc…` | `49e20b586daac8bc…`（T3、T7 启动、v0.72） | **相同** |
| `train-s02-batch-0008-autobot-full/file_list.pkl` | `8fd43d5523e98668…` | `8fd43d5523e98668…`（v0.72） | **相同** |

其他 50 个目标本地没有早先的内容 SHA，所以**它们没有可比对的旧值，** 这次读数只说明现在的字节。

## 4. 摘要（本次当前读取的登记值）

| # | 文件（`P/data/h5/` 下） | 字节 | SHA-256 |
|---|---|---|---|
| 0 | `train-s02-batch-0002-autobot-full/0.h5` | 25,517,982,268 | `38ed09cc00e794cb1986c3a13587528a871bcabbe222d9012940e562da60a947` |
| 1 | `train-s02-batch-0002-autobot-full/provenance.jsonl` | 17,274,475 | `b4a8b70dd3a92130d6cdcdd32145969ecb15474ee4f10b09080dfde47af3e7ab` |
| 2 | `train-s02-batch-0003-autobot-full-r2/0.h5` | 25,450,915,281 | `60718cd2d57408239337ff39e9febc63224de95c7ab81712c61fdfb0965ebcaf` |
| 3 | `train-s02-batch-0003-autobot-full-r2/provenance.jsonl` | 17,192,931 | `98d8165bb3644d720e3239a9981c5a6471117d0bae5bf7e5d147708d8e82cd2c` |
| 4 | `train-s02-batch-0004-autobot-full/0.h5` | 23,195,753,653 | `19e8ae355554d9c5b461841056af5414a744f1b5f8453eaca19989483d9920e8` |
| 5 | `train-s02-batch-0004-autobot-full/provenance.jsonl` | 15,637,381 | `f8380d9a51be86c4d8aa4852a4671bd929a31ab56a9a20a01cd88b2a6ba5f9df` |
| 6 | `train-s02-batch-0005-autobot-full/0.h5` | 23,460,535,814 | `12e6bf9a6784efe83833bba313e19f2e6c03fbc1331ccb97f70f9908d5881b5d` |
| 7 | `train-s02-batch-0005-autobot-full/provenance.jsonl` | 15,841,463 | `d4a1f8d335e61c6c45234cf40950b009b0a15b9dd5715811c713befb3202d49f` |
| 8 | `train-s02-batch-0009-autobot-full/0.h5` | 24,280,183,370 | `2dcb76cd108caaabe79b2d69d59cb43ae702c12b23105cf011223aa3adb8af15` |
| 9 | `train-s02-batch-0009-autobot-full/provenance.jsonl` | 16,400,541 | `c4a26d476234cabefa7556f7792206bd193952dc3daea76ec74ac0d99c9080d0` |
| 10 | `train-s02-batch-0010-autobot-full/0.h5` | 24,070,850,540 | `1a20998144a0f8da93486a31efb8d4d97c2810f0175deac5c60c45ab71635936` |
| 11 | `train-s02-batch-0010-autobot-full/provenance.jsonl` | 16,278,269 | `11f29abbc11b618ead6c6341e47c14cd5313dcdf77d74ac1da8923d91e6e2c5c` |
| 12 | `train-s02-batch-0011-autobot-full/0.h5` | 23,881,299,381 | `9355374a45d41a55bd33e9bd799b2451373ebba80c93b90cc7417bcc161c41e3` |
| 13 | `train-s02-batch-0011-autobot-full/provenance.jsonl` | 16,132,250 | `8faa710fff678281ce8d81dcd09d70dd90af813f50f68f5e129205df38aab557` |
| 14 | `train-s02-batch-0012-autobot-full/0.h5` | 23,951,767,546 | `a3a46426b2e636afa3afaa61926c0dc4628d69678d913f10b8c8028d9c30d335` |
| 15 | `train-s02-batch-0012-autobot-full/provenance.jsonl` | 16,172,211 | `9bf50cb73e180b1cc7e9b0a8d73f78c2d6d61e3dc917f7ede968249268860a95` |
| 16 | `train-s02-batch-0013-autobot-full/0.h5` | 23,227,904,478 | `fec0a79cb911902fba6881650ded54025b76cc541f78bf15a2fce6b376511d08` |
| 17 | `train-s02-batch-0013-autobot-full/provenance.jsonl` | 15,614,382 | `fd2d78b55b6b99b72983d720fcecb6c7e303b340919895006b0ad9c65540cf00` |
| 18 | `train-s02-batch-0014-autobot-full/0.h5` | 24,239,802,630 | `45c39bd1c8f052c40b7cd025c346efb2dfa7ae3b23bcc258ab836a0a0fed1699` |
| 19 | `train-s02-batch-0014-autobot-full/provenance.jsonl` | 16,336,733 | `62b134639b724e19e18784845e78f2af687a57f567267f8824e791eccbfe6d74` |
| 20 | `train-s02-batch-0015-autobot-full/0.h5` | 29,946,097,443 | `d38b6bbf30b4f2e5a80585b23cc323f1cc23b80a4df2e0290f8d9919dd6ec426` |
| 21 | `train-s02-batch-0015-autobot-full/provenance.jsonl` | 20,311,584 | `41d370a166be50941c33c83fef3dae2ee22807605eb98ffa7cf3acd81e6597fa` |
| 22 | `train-s02-batch-0016-autobot-full/0.h5` | 21,529,060,951 | `2a1ab746d405d59e9707f5b43d71a12387b2762c9e9bf77b8e9dcaff9e60f80d` |
| 23 | `train-s02-batch-0016-autobot-full/provenance.jsonl` | 14,501,052 | `e46b992eb2f30c82c30c38e6fa7a5899fb3e423bf48dc2f0fa3e03075fcc4239` |
| 24 | `train-s02-batch-0017-autobot-full/0.h5` | 29,127,133,838 | `28bcd6ca64537fa3f3d6a2142aaf1d5adac68f517b90bb34b04491df4f85885b` |
| 25 | `train-s02-batch-0017-autobot-full/provenance.jsonl` | 19,744,213 | `eed6476bc981efce1e551676d79e708871243c24fe11be6ab9f61c769ca004e1` |
| 26 | `train-s02-batch-0018-autobot-full/0.h5` | 25,834,077,519 | `94e1e48cf90cd4e1413ecfa5fba0962e13a45a51eed778a9610e82a618c7812d` |
| 27 | `train-s02-batch-0018-autobot-full/provenance.jsonl` | 17,484,967 | `9143e815302366d51fd3fd32eb2bd786e3dc5779fa79a04983ddb5560b9b4568` |
| 28 | `train-s02-batch-0019-autobot-full/0.h5` | 25,444,767,742 | `fbc77d8e5537520bab9b34bdfceb6a215d780034481aa07c6ee44ede267f8a2c` |
| 29 | `train-s02-batch-0019-autobot-full/provenance.jsonl` | 17,229,133 | `5a3761b844ee95f30c40187c500909a260d93c02edf8df438597319e79f76a2f` |
| 30 | `train-s02-batch-0020-autobot-full/0.h5` | 21,523,569,897 | `7d5f4be2715490cf938d573eddbf6d867988a0c0148c319fcd9a8fe435398d37` |
| 31 | `train-s02-batch-0020-autobot-full/provenance.jsonl` | 14,604,080 | `79bb1eb1b32802333750029488d024d0630a69fa5a491b2a1d485547c731f708` |
| 32 | `train-s02-batch-0001-autobot-full/file_list.pkl` | 8,641,325 | `29deab0ecae6e287a7e755a36b2402a776f9f59d2df618e2651dc6ad4d13cfdd` |
| 33 | `train-s02-batch-0002-autobot-full/file_list.pkl` | 18,721,385 | `330bfde26dee68a703bd873d3e5bc59c5f0eb802fa564542f23cea2741021a3e` |
| 34 | `train-s02-batch-0003-autobot-full-r2/file_list.pkl` | 18,037,405 | `76bf0bea0156d0f4fa9c857e07d325357c8ae7a17d34e6a5356c38d6089a2aee` |
| 35 | `train-s02-batch-0004-autobot-full/file_list.pkl` | 16,309,683 | `74c39920fbc1aec37e3a8989761936429441b4d51774815399cebf5bdcec9f8e` |
| 36 | `train-s02-batch-0005-autobot-full/file_list.pkl` | 17,927,221 | `0177b7dccd12524f5b4f99f9c12496bb6467b8152bda54b748d75ca6c997918e` |
| 37 | `train-s02-batch-0006-autobot-full-r2/file_list.pkl` | 22,365,981 | `3c817b6f746e3f7ae34afa7c9fe8706fbe4d676523fa1148e4c2409139af19b4` |
| 38 | `train-s02-batch-0007-autobot-full/file_list.pkl` | 18,901,288 | `49e20b586daac8bcbd0c683f05fec1b354c45199a49f0e60979d6418501d0354` |
| 39 | `train-s02-batch-0008-autobot-full/file_list.pkl` | 15,399,640 | `8fd43d5523e986687188b2a57f837668a7b0e2687e387a5174dba4c250b49ace` |
| 40 | `train-s02-batch-0009-autobot-full/file_list.pkl` | 17,435,459 | `6e573e21e984e525a9a123c819822dc6ed2f51bd77fb3529272f5182e0d769f3` |
| 41 | `train-s02-batch-0010-autobot-full/file_list.pkl` | 18,182,277 | `30ea4b5258cff99a3cc05b9e08f3201c914ae18275008b9cb9bee9d39d23ecbd` |
| 42 | `train-s02-batch-0011-autobot-full/file_list.pkl` | 16,350,136 | `ddac7e43fb828efc67a716b7a49272c1b84416a8b15318825bcf9d2c4572f9cd` |
| 43 | `train-s02-batch-0012-autobot-full/file_list.pkl` | 17,121,032 | `33e36b57facf3e9011a36a89634dfb937b84423ea82646c05b046057ec2bdf95` |
| 44 | `train-s02-batch-0013-autobot-full/file_list.pkl` | 16,173,679 | `c36c94281245abaf0c72dc9eefedfa2355707fc33ac7e74847fe6ebf1a58c927` |
| 45 | `train-s02-batch-0014-autobot-full/file_list.pkl` | 17,194,026 | `0e615704cd1c46a7f88f726aaf849077628577fa6cefed93e37fe7f82ea56dd8` |
| 46 | `train-s02-batch-0015-autobot-full/file_list.pkl` | 23,118,788 | `b9485ff81d8224a08dea2db65545391fc471918d927f5cc0dd6c936432d55e01` |
| 47 | `train-s02-batch-0016-autobot-full/file_list.pkl` | 13,875,348 | `3e9a3d41df876dfd80a1e81d1a912dbb3668f24a6808e6b7a99491ad54912947` |
| 48 | `train-s02-batch-0017-autobot-full/file_list.pkl` | 23,470,167 | `e2b60303b9d5957a2ffe6d84d4ac07ad026dd4ba84a43c5af9d82f52bd4321c9` |
| 49 | `train-s02-batch-0018-autobot-full/file_list.pkl` | 19,864,008 | `cd1b1f96b6b2a24f7dcd5700459e1e7f876c4f641a39fe47d78a578ebca4d8f6` |
| 50 | `train-s02-batch-0019-autobot-full/file_list.pkl` | 19,038,602 | `c73c499aef5304ec0a34e3fd671fdbd95e3fc9aa0e845a4453a613b1d7b012b8` |
| 51 | `train-s02-batch-0020-autobot-full/file_list.pkl` | 19,049,991 | `9f6414405cb9c23905b10b3951421c3042e021cdc45a49164d0e11fb6ec437ee` |

机器可读的原件：`evidence\csha_status\read_01\attempt_01\files\1ae8dbcca428bc1b_results.jsonl`。

## 5. 现在的状态

- **CSHA：** 已结束，不能再启动，部署目录保留。没有清理。
- **本机结果登记：** 待批准。我没有写任何登记文件，也没有动 `ACCEPTANCE_LEDGER.jsonl`、`SUPPLEMENT_LEDGER.jsonl`。
- **冻结候选和签字：** 没有做，不在范围内。
- **T8：** 现在缺的只剩这两项（结果登记、冻结签字）。`T8_ROOTS_FINAL.json` 没有生成，T8 仍然没有启动 stdin。
- **没有证明的：** 摘要不说明内容正确，也不说明这些文件当年没被改过。映射、5,515 步和尾批 40 仍未验证，要等 T8。

**没有做的：** 没有第二次 SSH，没有重试，没有发信号，没有清理。
