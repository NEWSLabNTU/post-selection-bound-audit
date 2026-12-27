# 交付 CL1153 加 CL1156：DenseTNT 三颗主账的前三十帧派生件，已在 133 导出核过，并经 NAS 送到 241

Tier 1 - 若写错，读取线会按错的字节或错的摘要做到站验收；恢复：派生件不读标签，133 上的原件留着，可重导、可重传。

Action: read-only

时间：2026-12-14 02:01。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1153 [C01]；补充 CL1155 [C02]；放行 CL1156 [C03]；133 的导出记录 [C04]；241 的到站记录 [C05]。

## 1. 结论

- **三颗都到了 241 的 `/home/thsxw/womd_recv_v1/densetnt/`。** 在 241 上对落点文件算的摘要，与 133 的源文件相同：写完各算一次，全部写完后又重算一次 [C10][C11]。
- 到站标记 `LANDED_CL1156.json` 最后写，01:47:38 [C12]。读取线可以开始到站验收。
- 三颗的独立核对都是不同 0 窗；六个分数按源库原字节写，没有取指数 [C13][N01]。
- 没有删任何文件，没有占卡，没有读标签 [N01]。

## 2. 三份文件

每份 5,858 窗、3,299,254 行、9,676,711,982 字节 [C13]。

| 颗 | `densetnt_<颗>_first30.bin` 的 SHA-256（133、NAS 中转、241 三处相同） |
|---|---|
| 06 | 0b6793ba148d5e2427f713808c79aa84b73b4925d79c6be031c4ccbd14a7677d [C20] |
| 07 | 35759b9cf8cd0a778278e41904bc58745686f57100cd3c38b45c2b6dced64f52 [C21] |
| 08 | 64e08baca44f15a277f37473fde84d9ed116755d5fbf7fbc5a95fdfec32c40e9 [C22] |

随附的窗口清单、清单、源库回执、核对结果每颗四个，共十二个小文件，也都一起到站并核过 [C11]。全部 15 个的字节数和摘要在到站标记里，它自己的摘要是 10abe84c8837…  [C12]。
源库在导出前后的字节数、整库摘要和回执摘要都没有变 [C13]。

## 3. 盘和用时

| 项 | 之前 | 之后 |
|---|---|---|
| 133 `/mnt/p5plus` 可用 | 58,209,423,360 [C30] | 29,111,455,744 [C31] |
| 241 `/home` 可用 | 1,859,979,145,216 [C32] | 1,830,316,756,992 [C33] |

| 段 | 用时 | 实测速度 |
|---|---|---|
| 133 导出加独立核对，三颗 | 01:05:15 到 01:27:40 [C30][C31] | |
| 133 写 NAS，三颗 | 01:31:00 到 01:37:54 [C34][C35] | 76.6、64.3、78.9 MB/s [C36] |
| **241 从 NAS 读**，三颗 | 165、155、148 秒 [C37] | **58.5、62.5、65.3 MB/s** [C37] |
| 241 全程（试必败情形、落点、重核、写标记） | 01:31:10 到 01:47:38 [C32][C33] | |

NAS 可用约 17.86 TB [C34]，中转的三份留在上面。

## 4. 必须失败的情形

原始输出在两份记录里 [C04][C05]。

| 性质 | 情形 | 结果 |
|---|---|---|
| T-1 | 少写一行 | 核对报错 [C40] |
| T-2 | 第 0 行换成整块的前一半 | 核对报错 [C40] |
| T-3 | 调换两行；调换两行但序号不动 | 都报错 [C40] |
| T-4 | 一个双精度值按单精度重写；六个分数取指数 | 都报错 [C40] |
| T-5 | 源库摘要、字节数、回执摘要各与清单不同 | 导出都不开始 [C41] |
| X-1 | 落点改一个字节；中转件改一个字节 | 核对报错；落点停下，不留成品 [C42] |
| X-2 | 余量读数比门低一个字节 | 不写 [C43] |
| X-3 | 落点已有同名同大小的另一份 | 停下，原来那份没动 [C44] |
| X-4 | 拷贝中途断掉再续；半截文件不是源的开头 | 续完摘要相同；停下 [C45] |
| X-5 | 有一颗没到 | 没有到站标记 [C46] |

CL1153 共 10 条，CL1156 共 13 条，包括没改动时必须通过的情形，全部合格 [C47][C48]。CL1153 的情形用 06 的前 12 窗试；CL1156 的情形在 241 上用小的合成文件试，跑的是同一份程序 [N01]。

## 5. 程序和验收计划

| 文件 | 摘要 |
|---|---|
| CL1153 验收计划；摘要在首次运行前记下 | [C50][C51] |
| 导出 `code\export_first30.py`、核对 `code\verify_first30.py` | [C52][C53] |
| 必败 `code\must_fail.py`、作业 `code\export_job.sh`、配置 `code\config_133.json` | [C54][C55][C56] |
| CL1156 验收计划；摘要在首次运行前记下 | [C57][C58] |
| 传输 `code_cl1156\copy_verified.py`、必败 `code_cl1156\must_fail_cl1156.py` | [C59][C60] |
| 作业 `relay_job.sh`（133）、`land_job.sh`（241）、配置 `config_cl1156.json` | [C61][C62][C63] |

## 6. 要说明的

1. 241 的落点目录由我建，三份文件权限是只读。旁边的 `cl1156_work` 里留有回执、日志和约 0.8 GB 的合成测试件，没有删。要清的话请负责人写明主机和路径 [N01]。
2. NAS 的落点用的是 sshfs，权限位显示全部可写，防改只靠摘要 [N02]。
3. 133 的 `/mnt/p5plus` 还剩 29.1 GB。NDPNet 的三份若一样大，约 29.0 GB，写完就几乎不剩，低于你定的 10 GB 停线。所以 NDPNet 的导出要换地方落，或先由负责人决定这三份怎么处置 [N02]。
4. 自己修的：第 1 步回报过门时因一个正则写法被拒一次；133 工具的 deploy 方式不许写这次的落点，改用 run 方式（两件你已知道）；传输程序首次运行前改过两次，让半截文件在改名之前就核摘要 [N01]。

```access
READ   | pc  | T5\cl1153_dispatch_densetnt_derived_export_on_133
READ   | pc  | T5\cl1155_supp01_cl1153_densetnt_scores_are_log_scores
READ   | pc  | T5\cl1156_release_densetnt_derived_transfer_133_nas_241
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\*
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/cl1153_recv_export
WRITE  | 133 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay
READ   | 241 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay
WRITE  | 241 | /home/thsxw/womd_recv_v1
```

```claims
C01 | sha | T5\cl1153_dispatch_densetnt_derived_export_on_133\DISPATCH_CL1153_DENSETNT_DERIVED_EXPORT_ON_133.md | f34786b89d3c2dd3aa7c24350d80309bb2a1891afb37484dc93681a225149e11
C02 | sha | T5\cl1155_supp01_cl1153_densetnt_scores_are_log_scores\SUPP01_CL1153_DENSETNT_SCORES_ARE_LOG_SCORES.md | 28efcfa13a83dceda021bb6851ecdde9be5fcaab697d29734e60cb4a1d1cae3f
C03 | sha | T5\cl1156_release_densetnt_derived_transfer_133_nas_241\RELEASE_CL1156_DENSETNT_DERIVED_TRANSFER_133_NAS_241.md | da5a176dc06036217fe75e64bb96f30f1d7913e4f5726414eb0fd80874e267e6
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1153_watch_10.txt | c0cda257e7b0ac6866b0ea19d8bc692e1545f64f809965230448c26c65d70f3f
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | b95fa42379a6e7a925720cd55d9a8f50a6051c6924c4770c6c0d1ad8a33573ed
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex  LANDED densetnt_2026100[678]_\S+ \d+ [0-9a-f]{64} .* COPIED$ | exactly 15
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex  CHECK densetnt_2026100[678]_\S+ [0-9a-f]{64} OK$ | exactly 15
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex ^2026-12-14T01:47:38\+0800 FINAL \S+/LANDED_CL1156\.json 10abe84c8837c1d7c967e6b63e3839b195174c85f1b4372cd567b8af2ea38006 files 15$ | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1153_watch_10.txt | regex ^VERIFY PASS .*windows.: 5858, .rows.: 3299254, .file_bytes.: 9676711982,  | exactly 3
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex  LANDED densetnt_20261006_first30\.bin 9676711982 0b6793ba148d5e2427f713808c79aa84b73b4925d79c6be031c4ccbd14a7677d  | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex  LANDED densetnt_20261007_first30\.bin 9676711982 35759b9cf8cd0a778278e41904bc58745686f57100cd3c38b45c2b6dced64f52  | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex  LANDED densetnt_20261008_first30\.bin 9676711982 64e08baca44f15a277f37473fde84d9ed116755d5fbf7fbc5a95fdfec32c40e9  | exactly 1
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1153_watch_10.txt | regex ^2026-12-14T01:05:15\+08:00 JOB_START pid 3354325 free 58209423360  | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1153_watch_10.txt | regex ^2026-12-14T01:27:40\+08:00 JOB_END all three done rc=0 free 29111455744$ | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex ^2026-12-14T01:31:10\+08:00 STEP must_fail free 1859979145216$ | exactly 1
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex ^2026-12-14T01:47:38\+08:00 JOB_END landed, checked, marked rc=0 free 1830316756992$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final133_01 | regex ^2026-12-14T01:31:00\+08:00 JOB_START pid 3362299 share free 17863856304128$ | exactly 1
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final133_01 | regex ^2026-12-14T01:37:54\+08:00 JOB_END relay rc=0$ | exactly 1
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final133_01 | regex  RELAYED densetnt_2026100[678]_first30\.bin .* MB_per_s (?:76\.6)?(?:64\.3)?(?:78\.9)? resumed_from 0 COPIED$ | exactly 3
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex  LANDED .*_first30\.bin .* share_read_s (?:165\.4)?(?:154\.7)?(?:148\.1)? share_MB_per_s (?:58\.5)?(?:62\.5)?(?:65\.3)? copy_s  | exactly 3
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1153_watch_10.txt | regex ^PASS T[1234]b? .* exit 1 expected 1  | exactly 6
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1153_watch_10.txt | regex ^PASS T5[bc]? .* exit 3 expected 3 .*EXPORT_REFUSED | exactly 3
C42 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex ^PASS T1b? X-1  | exactly 2
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex ^PASS T2 X-2 reading one byte below the floor: nothing written  | exactly 1
C44 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex ^PASS T3 X-3 another file of the same name and size: stops, left as it was, no marker  | exactly 1
C45 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex ^PASS T4b? X-4  | exactly 2
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex ^PASS T5 X-5 one seed not landed: no marker  | exactly 1
C47 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1153_watch_10.txt | regex ^PASS T\d | exactly 10
C48 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex ^PASS T\d | exactly 13
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\ACCEPTANCE_PLAN_CL1153.md | 73aec72907939904ab7a56551c7d8636a66be242c886d7781e954b45cce752dc
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\PLAN_DIGESTS_CL1153_01.txt | 9269e630544be87a6925c39f65b806b4c116dc9f2c90d7481efe1d57fa44c875
C52 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\code\export_first30.py | 718563da9cc197675aedbd3898a53fd7a409fcc2d3ecaced38a6ea15aa8cbd32
C53 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\code\verify_first30.py | 5a1deb3be5a0046dc1577f1f75887b9d4914a692ad5ae233175148cd9899bfb6
C54 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\code\must_fail.py | 52e018273c815060674b0a535f5168761b76b4d444e3b6d7b0b0f11bff1b0b60
C55 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\code\export_job.sh | 98c582e290c1306d85daa314a503ba4d1a9788dcb93354e0e96ac6421c410f95
C56 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\code\config_133.json | 6d6a9027c5ee92ecdbb12077f2ae9a85046c42ff94bb8d118ed14aecb1dfa51a
C57 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\ACCEPTANCE_PLAN_CL1156.md | 6302b76ad0d8582636844252f88ebf71b7487ffe412359d42e32c0b352108190
C58 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\PLAN_DIGESTS_CL1156_01.txt | 7d488dcf3d2f1c1928ee64a9cd69f5354c552f326bcd020078a623e3971ff78d
C59 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\code_cl1156\copy_verified.py | 83bd12f8bac3d831bf9b3983b38070c8db34fa67f63d77e2c66499be2492a617
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\code_cl1156\must_fail_cl1156.py | f8a274890f2bfff5e5e58895f9aba2a1b69e33463c87b261dce1a237f4240c54
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\code_cl1156\relay_job.sh | 58ccb292f1a39b35c7670feb245a6c21705ad5152d73f4d4293de08c4dd7c603
C62 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\code_cl1156\land_job.sh | 19f26962d633208026a08987cdf91879215b221a389a489543c83ba59a888a27
C63 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\code_cl1156\config_cl1156.json | ca047c6f6d46a18606f449c6c8369d3dc35209c015a97ce9aa5b57bf4a23629a
N01 | nocode | 本会话这次的动作、自修清单和各行的说明；如实列出
N02 | nocode | 由实测数推出的判断和提醒，不是测量结果
```

