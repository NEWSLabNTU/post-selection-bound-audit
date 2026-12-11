# 批次计数与采纳身份机械汇总 v1.1（取代 v1、v0；批准：09:49 第①项＋10:22 第 1、2 条＋10:34 ①两处补正）

- v0（e0f91809…）保留不覆盖。v1 改动：①补齐每批采纳根、token、回执绑定与最终产物大小；②**撤回 v0「发现 2」中“0002–0005 取回即得已记录值”的断言**——本地证据只绑定普通 BATCH_RECEIPT 与轮询摘要，不能证明这四批各有带内容 SHA 的验收文件（10:22 第 2 条）；16 批统一现算，所得一律标「本次当前读取的登记值」。
- 计数部分（S/A/H、类 I、层级、来源 SHA）与 v0 相同，不重复，见 v0 表。ΣS＝705,832、ΣA＝705,826、类 I＝6（0002/0003/0005/0008/0013/0019）、5,515 步、尾批 40。
- 脚本与运行命令（Python 3；v1 此处写错，10:34 更正）：
  1. **从 `task-5` 根目录**运行 `python3 plan_2026-10-31_first_training/count_audit/scan_batch_records.py plan_2026-10-31_first_training/count_audit/found_records.jsonl`（脚本以当前目录为 ROOT）
  2. 以下三份**从 `count_audit\` 目录**运行：`python3 build_audit.py`（计数聚合 → batch_count_audit.json）
  3. `python3 extract_adopted.py adopted.json`（采纳身份与大小提取）
  4. `python3 build_supplement.py`（成对选定最终大小、锁定 0003 r2、合计断言 → batch_identity_supplement.json）

## 逐批采纳身份

| 批 | 采纳根（服务器） | token | 回执绑定 | 0.h5 最终字节 | provenance 最终字节 | 列入现算 |
|---|---|---|---|---|---|---|
| 0001 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full | 675f6a5dba724b13a7c382cb01884083 | 轮询登记的服务器回执 SHA c8a2e2e08e4bf44a468ed1373bce69beb8943194e3dbad649d78ace16e6af8f1（内容未取回；任务 cl63-train-s02-batch-0001-autobot-full） | —（内容 SHA 已登记批次） | — | 否（0.h5/provenance 内容 SHA 已在台账） |
| 0002 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full | 5e3dbde305b14ebca3652c817aadcb1c | 轮询登记的服务器回执 SHA c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2（内容未取回；来源 cl83_4_c2_tools/evidence/polls/poll_003.json 第 448–449 行 progress 结构，提取脚本漏采，按 10:34 裁定补正并经定位核验） | 25,517,982,268 | 17,274,475 | 是 |
| 0003 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2 | 0036955e581146be8aafd24fdc754831 | 轮询登记的服务器回执 SHA 1e9216e1487c7551180ddb7539a71a32d7e611b6ed4f504059b697e8c41ef725（内容未取回；任务 cl88-train-s02-batch-0003-autobot-full-r2） | 25,450,915,281 | 17,192,931 | 是 |
| 0004 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full | f8a54212aa8648dfb508a644498c3ea8 | 轮询登记的服务器回执 SHA 6d53a70354c7d832ebf5d20e4b34c64fd96fdd3d490af7b0335b6b2e7c7249b8（内容未取回；任务 cl63-train-s02-batch-0004-autobot-full） | 23,195,753,653 | 15,637,381 | 是 |
| 0005 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full | 302bfd89ec9e42c28bd9e2a0a7756247 | 轮询登记的服务器回执 SHA 1a7f76860482878b60eefd652e9c1b277e958869be30199df7e3c4d6e41fd2f4（内容未取回；任务 cl63-train-s02-batch-0005-autobot-full） | 23,460,535,814 | 15,841,463 | 是 |
| 0006 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0006-autobot-full-r2 | c8f9bda2e52743e59083faea2f10922b | 本地无回执文件引用；绑定值为验收行 h5_bytes | —（内容 SHA 已登记批次） | — | 否（0.h5/provenance 内容 SHA 已在台账） |
| 0007 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0007-autobot-full | 12840f22610844b9badbc95aaf087d91 | 本地无回执文件引用；绑定值为验收行 h5_bytes | —（内容 SHA 已登记批次） | — | 否（0.h5/provenance 内容 SHA 已在台账） |
| 0008 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0008-autobot-full | b7e7505aaaf54087aa1aa77c625496bf | 本地无回执文件引用；绑定值为验收行 h5_bytes | —（内容 SHA 已登记批次） | — | 否（0.h5/provenance 内容 SHA 已在台账） |
| 0009 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full | 042bb61d2fa040a5b80f414a3c616fe0 | 本地回执副本 BATCH_RECEIPT_0009.json SHA d06936419f02b036425f5b593be646bfa22d967c2bced8b40c43b8475de7eaba | 24,280,183,370 | 16,400,541 | 是 |
| 0010 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full | e64828b75550468bb093560428bddd9b | 本地回执副本 BATCH_RECEIPT_0010.json SHA acf035d72d1a056bd99e461b0a2d144232fff7a22801e215bd5c80f926e8bcc4 | 24,070,850,540 | 16,278,269 | 是 |
| 0011 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full | 808f2a5cd6414e3e9007564e1751554d | 本地回执副本 BATCH_RECEIPT_0011.json SHA c76028dd05e65aa7e3a9a63853ffe590c95d78855b99f7e9728b3b5c8923ef7b | 23,881,299,381 | 16,132,250 | 是 |
| 0012 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full | c9111d2465f944c785809d2706cbd8f6 | 本地回执副本 BATCH_RECEIPT_0012.json SHA 2635996c6e18e96a0287d3141521807818591c744d144cce119e3d706fcdd6c7 | 23,951,767,546 | 16,172,211 | 是 |
| 0013 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full | af531d2c53d34bc090a8ff281031c1a0 | 本地回执副本 BATCH_RECEIPT_0013.json SHA f64ef8eac9d9936da0912a29561ee4a99989bca94d2df2ccbfb8834bd0c623d5 | 23,227,904,478 | 15,614,382 | 是 |
| 0014 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full | 54d0f2e6740742678c759182d164d76e | 本地回执副本 BATCH_RECEIPT_0014.json SHA 970a11900cb93182fb4c1b4df33f2c1fd4231d63f86b526112d265540c83a3db | 24,239,802,630 | 16,336,733 | 是 |
| 0015 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full | 49b59e15c8c5428a885ce9fec6f75fe4 | 本地回执副本 BATCH_RECEIPT_0015.json SHA c5ee5ee1e7efbc65d1acdb3a0b5517f5f3a55b161cb32394a54a2108a111b280 | 29,946,097,443 | 20,311,584 | 是 |
| 0016 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full | 644dd476104d4a52989b7910de3391cd | 本地回执副本 BATCH_RECEIPT_0016.json SHA c3490a6ac071fb8ae534e62c6023f539b8c5e20d1905824176d6d35fd064637f | 21,529,060,951 | 14,501,052 | 是 |
| 0017 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full | 3c48bef48ff145f2945d556939ef674b | 本地回执副本 BATCH_RECEIPT_0017.json SHA 122842c4bbe3882ced1d4d667e1a889f53f2c0e7024ca0d7d500f7e76e7ad064 | 29,127,133,838 | 19,744,213 | 是 |
| 0018 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full | f1f06e51df35423592590990c87e6a79 | 本地回执副本 BATCH_RECEIPT_0018.json SHA 06f9b62a5d4cc1a84f13f77a04e7d172164c37ef47a528a3d061aa62ffe57ee6 | 25,834,077,519 | 17,484,967 | 是 |
| 0019 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full | 4f3adddcd188461c85d48e6cb183c63a | 本地回执副本 BATCH_RECEIPT_0019.json SHA 15e76a2a026e3c8859feb0f60b59f9885d26ca5cf4c1adad3978d84aee229d78 | 25,444,767,742 | 17,229,133 | 是 |
| 0020 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full | 015b0a94d77f4d8ba169ef0a00304ff1 | 本地回执副本 BATCH_RECEIPT_0020.json SHA f0a440361bd6189f555a31d575d22b4b43d5090c4ba38e9543aa0edc9c480ee7 | 21,523,569,897 | 14,604,080 | 是 |

- 大小选定规则：0009–0020 取本地回执副本 `product_checks.sizes`；0002–0005 取轮询 products 快照中「0.h5 等于验收行 h5_bytes」的那组，与 provenance 同快照成对（运行中快照一律弃用）。
- **警示（0003）：** 旧残留根 `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full` 仍存在，其 0.h5 与采纳 r2 文件**字节数相同**（25,450,915,281）。哈希目标必须按完整路径锁定 `-full-r2` 根；字节数相同也不证明内容相同，旧根不列入登记。
- 0006、0007 本地无服务器回执文件引用，绑定值为台账记录；0006 采纳根为 `-full-r2`（补充台账在录）。0002 的回执引用见上表（10:34 补正）。

## 现算目标（32 个文件，②工具的唯一读取集）

| # | 路径 | 登记字节数 | 大小来源 |
|---|---|---|---|
| 1 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full/0.h5 | 25,517,982,268 | 轮询 products 快照（0.h5 等于验收行 h5_bytes 的那组，与 provenance 同快照成对） |
| 2 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full/provenance.jsonl | 17,274,475 | 轮询 products 快照（0.h5 等于验收行 h5_bytes 的那组，与 provenance 同快照成对） |
| 3 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2/0.h5 | 25,450,915,281 | 轮询 products 快照（0.h5 等于验收行 h5_bytes 的那组，与 provenance 同快照成对） |
| 4 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2/provenance.jsonl | 17,192,931 | 轮询 products 快照（0.h5 等于验收行 h5_bytes 的那组，与 provenance 同快照成对） |
| 5 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full/0.h5 | 23,195,753,653 | 轮询 products 快照（0.h5 等于验收行 h5_bytes 的那组，与 provenance 同快照成对） |
| 6 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full/provenance.jsonl | 15,637,381 | 轮询 products 快照（0.h5 等于验收行 h5_bytes 的那组，与 provenance 同快照成对） |
| 7 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full/0.h5 | 23,460,535,814 | 轮询 products 快照（0.h5 等于验收行 h5_bytes 的那组，与 provenance 同快照成对） |
| 8 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full/provenance.jsonl | 15,841,463 | 轮询 products 快照（0.h5 等于验收行 h5_bytes 的那组，与 provenance 同快照成对） |
| 9 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full/0.h5 | 24,280,183,370 | 本地回执副本 product_checks.sizes |
| 10 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full/provenance.jsonl | 16,400,541 | 本地回执副本 product_checks.sizes |
| 11 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full/0.h5 | 24,070,850,540 | 本地回执副本 product_checks.sizes |
| 12 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full/provenance.jsonl | 16,278,269 | 本地回执副本 product_checks.sizes |
| 13 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full/0.h5 | 23,881,299,381 | 本地回执副本 product_checks.sizes |
| 14 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full/provenance.jsonl | 16,132,250 | 本地回执副本 product_checks.sizes |
| 15 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full/0.h5 | 23,951,767,546 | 本地回执副本 product_checks.sizes |
| 16 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full/provenance.jsonl | 16,172,211 | 本地回执副本 product_checks.sizes |
| 17 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full/0.h5 | 23,227,904,478 | 本地回执副本 product_checks.sizes |
| 18 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full/provenance.jsonl | 15,614,382 | 本地回执副本 product_checks.sizes |
| 19 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full/0.h5 | 24,239,802,630 | 本地回执副本 product_checks.sizes |
| 20 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full/provenance.jsonl | 16,336,733 | 本地回执副本 product_checks.sizes |
| 21 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full/0.h5 | 29,946,097,443 | 本地回执副本 product_checks.sizes |
| 22 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full/provenance.jsonl | 20,311,584 | 本地回执副本 product_checks.sizes |
| 23 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full/0.h5 | 21,529,060,951 | 本地回执副本 product_checks.sizes |
| 24 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full/provenance.jsonl | 14,501,052 | 本地回执副本 product_checks.sizes |
| 25 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full/0.h5 | 29,127,133,838 | 本地回执副本 product_checks.sizes |
| 26 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full/provenance.jsonl | 19,744,213 | 本地回执副本 product_checks.sizes |
| 27 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full/0.h5 | 25,834,077,519 | 本地回执副本 product_checks.sizes |
| 28 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full/provenance.jsonl | 17,484,967 | 本地回执副本 product_checks.sizes |
| 29 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full/0.h5 | 25,444,767,742 | 本地回执副本 product_checks.sizes |
| 30 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full/provenance.jsonl | 17,229,133 | 本地回执副本 product_checks.sizes |
| 31 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full/0.h5 | 21,523,569,897 | 本地回执副本 product_checks.sizes |
| 32 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full/provenance.jsonl | 14,604,080 | 本地回执副本 product_checks.sizes |

**合计 394,948,458,016 B（约 367.82 GiB），与 10:22 裁定所载 394,948,458,016 B 完全一致（脚本断言）。**

## 状态
- 本汇总不是冻结；冻结记录另出候选版、另行签字。所有现算所得标「本次当前读取的登记值」。
