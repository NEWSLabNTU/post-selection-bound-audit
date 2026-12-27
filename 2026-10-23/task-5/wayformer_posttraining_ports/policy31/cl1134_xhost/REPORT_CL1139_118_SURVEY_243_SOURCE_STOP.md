# CL1139｜243 备料第 2 项停报及 118 单次只读盘点

Tier 1
Action: read-only

**请科研（8）补充三颗末轮检查点的可读副本位置及访问范围。** 241 已核到三份账本与缓存，当前授权来源未找到完整权重文件。历史记录指向禁访的 142，按 CL1134 第 43 行停在第 2 项。请一并指明与账本头绑定的配置、源码及前向实现的取用位置，供恢复后核验。[C01][C03][C16][C19][C20][C21][C23][C25][C33][N01]

## 第 0 步

CL1139 摘要、相邻回执所记摘要和末行通过状态相符，前次停报与 CL1134 的摘要一致。核对了 118 工具及依赖、主机公钥记录和原 SSH 工具。本次先查 243，再独立查 118。未见与调整次序、补足连接路径或保护 118 空间的理由矛盾的证据。未用预计结束时间判定退出。[C01][C02][C03][C04][C05][C06][C07][C08][C10][C12]

## 1．118 只读盘点已完成

唯一一次调用的记录名为 cl1134_survey_a01.txt，脚本为本目录 probe118_39.sh，完整 SHA-256 见 C09 和记录第 3 行。记录只存 PC。服务器时间 2026-12-13 23:59:15 至 23:59:16（台北），退出码为零。[C05][C09][C10][C25]

- 两张 RTX 4090，驱动 615.71.09，每张 24,564 MiB。卡 0 已用 687 MiB，利用率 38%，卡 1 已用 716 MiB，利用率 31%。DenseTNT 零幅作业主进程 1511832 及计算进程 1422194、1422689 均在。用进程表核实，未进入作业目录或操作会话。[C09][C10]
- 唯一授权目标的父目录可写，目标目录不存在。根分区可用 45,398,704,128 字节。其他挂载点见记录第 51 至 58 行，未将其当作可用落点。系统 Python 3.10.12 可启动，未核模型依赖。[C01][C03][C09][C10]
- 若原样同时放齐缓存和三份账本，按 241 所查常规文件逻辑字节合计 62,758,206,217 计，尚缺 17,359,502,089 字节，未计权重、运行环境及余量。此读数仅适用于盘点时的整套驻留方案。未在 118 写入脚本、日志、环境或输入，不再发起盘点。[C01][C10][C16][C24][C25][C27]

## 2．243 已查目标与来源，尚未传输

243 盘点时 RTX 5090 已用 21,729 MiB，空闲 10,381 MiB。NDPNet 08 进程 1015678 仍在，另有两个其他账户的计算进程。数据盘可用 2,974,761,058,304 字节，家目录分区可用 152,487,206,912 字节。两个目标目录当时均未建立。系统 Python 3.10.12 可启动。[C11][C12][C13]

241 授权运行目录所查文件共 1,283,568 字节。开发缓存与每颗正式账本分别有 2915 个 NPZ 文件。缓存索引、三份账本头及三份账本索引逐一核对通过。此处未逐窗核验分片内容。[C14][C16][C17][C19][C20][C25]

**缺件核对。** 241 上五个授权源目录的枚举命令见 C14，输出见 C16。筛选出的超过一亿字节或具有权重后缀的文件只有三个账本索引。PC 本线查找范围与排除条件见 C22，未找到与三颗权重摘要相符的文件。此结论限于查过的范围。[C14][C16][C22][C23][C25]

下表来自既有 142 记录的本地副本第 35、38、41 行。三份文件各 182,659,484 字节。历史摘要与 CL1116 表一致，未重新连接 142。完整原路径和 SHA-256 在 C25 末段，配置、源码、代码摘要在 C20。[C20][C21][C24][C25][C27]

| 种子 | 第 150 轮所需文件 | 摘要前缀 |
|---|---|---|
| 20261006 | epoch=150-bddd2883f92674868.ckpt | aee1b31ce302ddc9 [C21][C25] |
| 20261007 | epoch=150-b0f892601a67d454b.ckpt | 1ed3f76a4214269f [C21][C25] |
| 20261008 | epoch=150-b38af0583069d4375.ckpt | 112099a1fc6f7e1a [C21][C25] |

## 验收计划及未执行项

243 本轮新增备料零字节。未安装环境、CPU 装载或估计前向用时。尚未确定子集、生成三个待批脚本或演练。第 5 项的 X-1 至 X-6、Y-1 至 Y-5 逐条验收计划未到执行点，未运行验收。恢复后仍需在首次运行前记录计划摘要。未占卡、挂等待程序、发信号或读取标签、留出。起跑须另获科研（8）按摘要批准。[C01][C03][C11][C14][C17][C27][C28][C33][N01]

## 前提文件与命令扫描

- 第 1 条前提为补充件、118 工具及其依赖、脚本和记录第 1 至 67 行，远端输出为第 6 至 65 行。空间计算另依赖第 2 条来源盘点。工具按设计使用已有 SSH 身份，无人工读取私钥。[C01][C05][C06][C07][C09][C10][C16][C25]
- 第 2 条前提为原派发、SSH 工具、三份探针、三份请求、输出与元数据、CL1116 身份表、旧训练记录和本机查找。下列时间均为台北。请求原文按 LF 还原后与发送脚本对齐，三个退出码均为零，标准错误均为空。[C03][C08][C11][C12][C13][C14][C15][C16][C17][C18][C19][C20][C21][C22][C23][C25][C30][C31][C32]
- 243 记录 7392 请求第 1 至 14 行，输出第 1 至 46 行。PC 记录 12 月 13 日 23:59:06，远端显示 23:55:45，两钟有差异，未把读数当作起跑依据。[C12][C13][C25][C30]
- 241 记录 7394 请求第 1 至 32 行，输出第 1 至 66 行，12 月 13 日 23:59:18 至 23:59:20。记录 7395 请求第 1 至 20 行，输出第 1 至 16 行，12 月 14 日 00:00:14 至 00:00:21。[C15][C16][C18][C19][C25][C31][C32]
- Codex 本会话第 833 至 939 行工具请求及四份发送脚本的破坏性命令扫描原样见 C27。premise 按上述两条归类，context 为背景，tool 为核对与扫描工具。第 846 行中原派发与传输模块也属前提。旧报告、路线清单为背景。第 930 行命中扫描词表自身，写入为本机留档。底单未展开变量，远端实际命令以上述脚本和回执为准。截止后仅本地整理、核摘要与过闸。[C24][C25][C26][C27][C29][N01]

```claims
C01 | sha | T5\cl1139_supp_cl1134_route_118_and_243_first\SUPP01_CL1134_ROUTE_118_AND_243_FIRST.md | 0d7188bdd5d064e5b0df8894020dfa3e695a1beba1b473d0d11f99be46b60dd9
C02 | sha | T5\cl1139_supp_cl1134_route_118_and_243_first\CLAIMS_SUPP01_CL1134_ROUTE_118_AND_243_FIRST.txt | 0083b377abd5075188b82737d15af10088a4128740f04ab24320e668f4222950
C03 | sha | T5\cl1134_dispatch_wf_nuplan_xhost_step2_118_243\DISPATCH_CL1134_WF_NUPLAN_XHOST_STEP2_PREP_243_118.md | c70d04a9fcdf07e39e81936d0d49a43ca46482235342bbd805433d48a8235c1b
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1134_STEP1_118_ROUTE_STOP.md | 58ffb6070539cc4400e7bdbe9fb6e14e0b525a8f7d61a044249704bbfe49eda0
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py | f20d38c3846d5eb7c5b3a27b1f4f9f5c422d9228380288d723290e6a34a88d58
C06 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C07 | sha | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519 | af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\probe118_39.sh | f751ed1ba72df8eeaaea921544dc8de5eaf2660beb0ee85b712c9bc637366460
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1134_survey_a01.txt | fb977ee0d537446625478f75cb17d6d0319046cbe77ecbc4b4a366c3ea8fe98d
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\probe243_39.sh | 1feb57e4e0629f3e6c159283363ff5e159dccf6c93b5fb67dd8cad6b6e73aa90
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7392_10.4.42.243\meta.json | dcad885693dc8336435948ebceb9ee570bf186bad720adb887bbeb9e77b108d7
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7392_10.4.42.243\stdout.txt | 089b98cbd1768ab5ceb54e72bfd3e8c3cb6ddbcd7e9f3ff70f0ea2317d29d177
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\probe241_39.sh | cf0094156d2e5962124e0d931488711e8fdedece5a92716280e1dc8ffa3878a8
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7394_10.4.42.241\meta.json | 4caaed4afa03506816034ea1f8fe7d9416e73301192a9c01078664df2ca04fb0
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7394_10.4.42.241\stdout.txt | d70fc773c4386ef46ab3fa841dc5cc593fe33aee41f1d27a79228ee749d27069
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\index241_39.sh | acc05be529c2f9482c6e9573d350a74a64eaaa451af1e1d9fe312215c81aab6f
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7395_10.4.42.241\meta.json | 164263d169ac02f97b1d16ee25ecafdd08e73920c62a477fc2b255fa492f0fe3
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7395_10.4.42.241\stdout.txt | b95e08f7e342a4f8b40546c44cc377cd9321007906c8680e3649da13c9c3bd62
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv | 84bf45e3fc3afb7d2ead2cf377bcaf07903c6c9f1dce167c89da093fc6492579
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\raw.txt | 9a3ea358863322fd491cef2347fa21ee368a41639cf6b9509ffd645098d20d7a
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\pc_source39.py | 2ec90d67577ef289562571e6c6cc24bbaa97855f749c895ec4b3ee8d7650fff2
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\pc_source39.txt | ebe2e282043ff9be32a027b9e2ed11e46aeccc3f1cf6119f3bc1a52902cbc0bc
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\audit39.py | 220b8ee1c16555c60eeada8f44608013f7294300c5dfc11734753d362d930697
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\audit39.txt | e72be325c3fc225e42b25350548c3a3f4b5db64c3b09932a075868c2b3315f40
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\scan39.py | 7605322e492f60f11f4c9a71605fa5b9e530a91a412adcdddd9056435d55d9af
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\scan39.txt | 5eb6ae6d9306a42b1a2fe830df460a583cba0b23975a2efd4ef33fe5013b359e
C28 | sha | T5\cl1116_dispatch_wf_nuplan_cross_host_forward_check\DISPATCH_CL1116_WF_NUPLAN_CROSS_HOST_FORWARD_CHECK.md | 1321b49abb88b4eeb6f2f22fd039e13d8a7b0ff1696992d21488baaf6738d2f4
C29 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7392_10.4.42.243\request.txt | aeb318180afc43c8b6d06249dfda02397b7831806d3aab6ae668254e76eb26be
C31 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7394_10.4.42.241\request.txt | 54bf106a09cc7df11ca035bc470ea98e2aa8443169a1c9d80de28ee1bd743051
C32 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7395_10.4.42.241\request.txt | 1fccfcdfb9c46eea96597e7c3e566ae72ef5d078db80ad026cc6d443c1854dd4
C33 | line | T5\cl1134_dispatch_wf_nuplan_xhost_step2_118_243\DISPATCH_CL1134_WF_NUPLAN_XHOST_STEP2_PREP_243_118.md | 43 | contains "要碰访问块之外的路径、标签或留出"
N01 | nocode | 恢复建议、未进行的步骤和后续边界
```
