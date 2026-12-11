# nuPlan split_registration_v1 登记报告

生成时间：2026-10-20T14:43:08.010496+08:00

## 结论

- 登记成功；全部输入门禁和代码断言通过。
- 11个ZIP仅读取中央目录：共 **1,649** 个 recording、**15,910** 个DB分片、**2,032,062,726,144** 未压缩DB字节。
- `train_pool_core` 为184个recording/59个vehicle-day；`train_pool_extended` 为 **257** 个recording，vehicle-day仍为59个。
- 封存20保持独立。确认集从1,020个候选recording、283个未用vehicle-day中按无盐SHA256规则每个vehicle-day机械选择一个recording。
- GPU在开始时被既有任务高负载占用；本任务未使用CUDA、未接触该进程。

## 输入门禁

| 输入 | SHA256 | 状态 |
|---|---|---|
| recording_ledger.csv | c856ff0b988682af5a52be44490f165acdd0f082c8c24f855e5b9a794c16276e | match |
| NEW_DATA_PARTITION.json | d385980d4ffc75060b5e3507906c368c868f269db452f2822423da2caf9d82b3 | match |
| confirmation_reservation_v2.json | 1324f5f88b0e065623fd5e5782b7c3f34c0a9dca7a4efdc1fa7661d4bcb74fdf | match |
| mini_split.csv | 0f17dad0e68b91c13d8741ffa94f257c381552822d454eb5c32b6b1ef1f488f2 | match |
| SUMMARY.json | 2b1b0433567a9db85fcf8375bde563c86691a505a80827287a678d7fd9b3d9c5 | match |
| SHA256SUMS.txt | 718064c4c5d2251658c76521b5dd7a859f21aea912c87eb1d50afccc60ee2b3d | recorded |

## 11个归档目录核对

| 归档 | recording | DB分片 | ZIP字节 | 成员压缩字节 | DB未压缩字节 | 核对 |
|---|---:|---:|---:|---:|---:|---|
| test | 132 | 1,349 | 95,919,476,643 | 95,919,125,840 | 162,281,553,920 | match |
| train_boston | 234 | 1,647 | 38,161,149,300 | 38,160,698,465 | 68,450,058,240 | match |
| train_pittsburgh | 204 | 1,560 | 30,620,248,893 | 30,619,808,916 | 55,726,387,200 | match |
| train_singapore | 343 | 2,396 | 34,959,594,178 | 34,958,927,787 | 62,683,811,840 | match |
| train_vegas_1 | 103 | 1,750 | 154,406,370,335 | 154,405,886,112 | 254,209,073,152 | match |
| train_vegas_2 | 101 | 1,926 | 152,025,130,331 | 152,024,598,476 | 252,759,867,392 | match |
| train_vegas_3 | 86 | 1,812 | 151,596,886,608 | 151,596,385,665 | 249,822,871,552 | match |
| train_vegas_4 | 118 | 946 | 143,595,811,311 | 143,595,545,896 | 241,395,679,232 | match |
| train_vegas_5 | 85 | 562 | 136,371,675,016 | 136,371,513,569 | 229,767,950,336 | match |
| train_vegas_6 | 101 | 581 | 175,541,219,902 | 175,541,053,215 | 292,426,600,448 | match |
| val | 142 | 1,381 | 96,957,279,835 | 96,956,923,872 | 162,538,872,832 | match |

## 集合规模

| 集合 | recording | vehicle-day | DB分片 | 成员压缩字节 | DB未压缩字节 |
|---|---:|---:|---:|---:|---:|
| train_pool_core | 184 | 59 | 1,929 | 150,771,434,895 | 252,701,388,800 |
| train_pool_extended | 257 | 59 | 2,638 | 208,180,256,197 | 349,630,537,728 |
| train_pool_extended_minus_core | 73 | 27 | 709 | 57,408,821,302 | 96,929,148,928 |
| development | 80 | 80 | 797 | 39,891,504,685 | 66,917,146,624 |
| sealed20 | 20 | 20 | 158 | 6,805,841,224 | 11,494,260,736 |
| confirmation_candidates | 1,020 | 283 | 10,008 | 861,669,616,911 | 1,445,401,182,208 |
| confirmation | 283 | 283 | 2,899 | 292,328,499,494 | 489,489,141,760 |

小时数：**待下一阶段从获准解压的训练池DB时间戳实测**。本阶段未按文件名、字节数或均值估算小时数。

## 1,649个recording的互斥归类

| 互斥类别 | recording数 |
|---|---:|
| confirmation_hash_not_selected | 737 |
| confirmation_selected | 283 |
| development_same_day_blocked | 227 |
| development_selected | 80 |
| sealed20_same_day_blocked | 45 |
| sealed20_selected | 20 |
| train_pool_extended | 257 |

A/B/C的159个vehicle-day合计覆盖 **629** 个recording。开发与封存同日但未在原名单中的recording没有进入训练池；详细原因见 `audit/unselected_recordings.csv`。

## vehicle-day与recording互斥矩阵

| 左集合 | 右集合 | vehicle-day交集 | recording交集 |
|---|---|---:|---:|
| train_pool_extended | train_pool_extended | 59 | 257 |
| train_pool_extended | development | 0 | 0 |
| train_pool_extended | sealed20 | 0 | 0 |
| train_pool_extended | confirmation | 0 | 0 |
| development | train_pool_extended | 0 | 0 |
| development | development | 80 | 80 |
| development | sealed20 | 0 | 0 |
| development | confirmation | 0 | 0 |
| sealed20 | train_pool_extended | 0 | 0 |
| sealed20 | development | 0 | 0 |
| sealed20 | sealed20 | 20 | 20 |
| sealed20 | confirmation | 0 | 0 |
| confirmation | train_pool_extended | 0 | 0 |
| confirmation | development | 0 | 0 |
| confirmation | sealed20 | 0 | 0 |
| confirmation | confirmation | 283 | 283 |

对角线是集合自身规模；非对角线均为0。四个逻辑集合的vehicle-day并集恰为442个，覆盖完整目录。

## 训练池城市分布

### core：按城市

| city | recording | vehicle-day | DB分片 | DB未压缩字节 |
|---|---:|---:|---:|---:|
| boston | 29 | 6 | 212 | 8,613,736,448 |
| las_vegas | 79 | 32 | 1,120 | 212,572,827,648 |
| pittsburgh | 27 | 6 | 192 | 6,470,459,392 |
| singapore | 40 | 8 | 282 | 7,166,025,728 |
| 未认证 | 9 | 7 | 123 | 17,878,339,584 |

### extended：按城市

| city | recording | vehicle-day | DB分片 | DB未压缩字节 |
|---|---:|---:|---:|---:|
| boston | 39 | 6 | 286 | 11,812,560,896 |
| las_vegas | 108 | 32 | 1,462 | 280,043,155,456 |
| pittsburgh | 35 | 6 | 239 | 8,159,997,952 |
| singapore | 42 | 8 | 300 | 7,665,979,392 |
| 未认证 | 33 | 7 | 351 | 41,948,844,032 |

### extended − core：按城市

| city | recording | vehicle-day | DB分片 | DB未压缩字节 |
|---|---:|---:|---:|---:|
| boston | 10 | 2 | 74 | 3,198,824,448 |
| las_vegas | 29 | 15 | 342 | 67,470,327,808 |
| pittsburgh | 8 | 2 | 47 | 1,689,538,560 |
| singapore | 2 | 1 | 18 | 499,953,664 |
| 未认证 | 24 | 7 | 228 | 24,070,504,448 |

### core：按归档

| archive | recording | vehicle-day | DB分片 | DB未压缩字节 |
|---|---:|---:|---:|---:|
| test | 9 | 7 | 123 | 17,878,339,584 |
| train_boston | 2 | 2 | 20 | 1,316,933,632 |
| train_pittsburgh | 3 | 2 | 18 | 873,799,680 |
| train_singapore | 3 | 1 | 27 | 635,617,280 |
| train_vegas_1 | 3 | 1 | 19 | 3,779,407,872 |
| train_vegas_2 | 6 | 4 | 138 | 18,369,269,760 |
| train_vegas_3 | 6 | 3 | 136 | 17,978,966,016 |
| train_vegas_4 | 4 | 2 | 26 | 9,769,668,608 |
| train_vegas_5 | 2 | 2 | 18 | 8,185,901,056 |
| train_vegas_6 | 4 | 3 | 23 | 11,374,612,480 |
| val | 142 | 32 | 1,381 | 162,538,872,832 |

### extended：按归档

| archive | recording | vehicle-day | DB分片 | DB未压缩字节 |
|---|---:|---:|---:|---:|
| test | 33 | 7 | 351 | 41,948,844,032 |
| train_boston | 12 | 2 | 94 | 4,515,758,080 |
| train_pittsburgh | 11 | 2 | 65 | 2,563,338,240 |
| train_singapore | 5 | 1 | 45 | 1,135,570,944 |
| train_vegas_1 | 4 | 1 | 30 | 5,138,915,328 |
| train_vegas_2 | 16 | 4 | 312 | 40,089,997,312 |
| train_vegas_3 | 10 | 3 | 221 | 29,418,725,376 |
| train_vegas_4 | 9 | 2 | 52 | 18,965,602,304 |
| train_vegas_5 | 6 | 2 | 40 | 19,318,218,752 |
| train_vegas_6 | 9 | 3 | 47 | 23,996,694,528 |
| val | 142 | 32 | 1,381 | 162,538,872,832 |

### extended − core：按归档

| archive | recording | vehicle-day | DB分片 | DB未压缩字节 |
|---|---:|---:|---:|---:|
| test | 24 | 7 | 228 | 24,070,504,448 |
| train_boston | 10 | 2 | 74 | 3,198,824,448 |
| train_pittsburgh | 8 | 2 | 47 | 1,689,538,560 |
| train_singapore | 2 | 1 | 18 | 499,953,664 |
| train_vegas_1 | 1 | 1 | 11 | 1,359,507,456 |
| train_vegas_2 | 10 | 4 | 174 | 21,720,727,552 |
| train_vegas_3 | 4 | 3 | 85 | 11,439,759,360 |
| train_vegas_4 | 5 | 2 | 26 | 9,195,933,696 |
| train_vegas_5 | 4 | 2 | 22 | 11,132,317,696 |
| train_vegas_6 | 5 | 3 | 24 | 12,622,082,048 |

城市口径：city-specific训练归档按归档名推断；val只有在同一车号于city-specific归档中唯一对应一个城市时才推断，否则标“未认证”。这不是官方城市标签认证。

潜在域偏移：**按预设阈值未触发**。判据：flag if a known city is absent on one side or the known-city vehicle-day share differs by >20 percentage points; unauthenticated test rows excluded。原因：无。此处只登记风险，未据此调整切分。

## 确认候选与确认集城市分布

### 1,020个候选recording

| city | recording | vehicle-day | DB分片 | DB未压缩字节 |
|---|---:|---:|---:|---:|
| boston | 129 | 25 | 916 | 38,841,417,728 |
| las_vegas | 471 | 164 | 5,737 | 1,218,283,708,416 |
| pittsburgh | 93 | 22 | 767 | 26,536,046,592 |
| singapore | 228 | 46 | 1,590 | 41,407,299,584 |
| 未认证 | 99 | 26 | 998 | 120,332,709,888 |

### 283个选中recording

| city | recording | vehicle-day | DB分片 | DB未压缩字节 |
|---|---:|---:|---:|---:|
| boston | 25 | 25 | 173 | 7,298,400,256 |
| las_vegas | 164 | 164 | 1,916 | 428,327,780,352 |
| pittsburgh | 22 | 22 | 177 | 5,916,581,888 |
| singapore | 46 | 46 | 340 | 8,523,890,688 |
| 未认证 | 26 | 26 | 293 | 39,422,488,576 |

test归档的99个候选recording全部为 `未认证 / unauthenticated_test_archive`；最终选中的test recording仍保持未认证，没有按车号猜测城市。

## mini与训练池包含关系

mini的52个recording、35个vehicle-day均满足：`mini ⊆ train_pool_core ⊆ train_pool_extended`。mini只是覆盖标记，没有重复计数。

## 确认集单recording规则的代价

283个确认vehicle-day每天只选择一个recording；其余 **737** 个同日recording因独立性规则闲置，既不进入训练也不进入确认名单。如果训练数据仍不足，只能在查看任何模型结果之前，把部分vehicle-day整体从确认侧拨到训练侧，并建立新版本登记、重做名单和哈希；不得静默修改v1。

## 正式名单和登记文件SHA256

| 正式文件 | SHA256 |
|---|---|
| confirmation_recordings.csv | 2876877f0c86b6ab42df1368d741df78155730c004ce57f765e1391f41cece81 |
| development_recordings.csv | 4c92ec62f45ae9aae9f785abb2812953ad7a8e945c7a9be9ffed5654c03e329a |
| sealed20_recordings.csv | 0bfaf42123b5e15b7df046328e96ed0fb0c08ce54b5c44f6dd53ce0f21a52d20 |
| split_registration_v1.json | c61d36bf9239dbc0ae0ebe8dc136b5dd5630b37247c51d9d66668d85ab329de6 |
| train_pool_core_recordings.csv | 05bfdd95e275d6a32e5734050758bfe641f7c1760636a48bd4b23ffd8b861524 |
| train_pool_extended_recordings.csv | 87cfac1933033a95baedfdea09c5246a4976d685dac7c4082d7d84c8ee37cde1 |

## 安全与停止点

- 未解压ZIP；未打开任何ZIP成员或DB；未执行SQL；未读取时间戳、schema、标签或结果。
- 未转换、缓存、训练或评估；未使用GPU/CUDA。
- 未修改服务器文件，未访问其他用户目录或操作其他用户进程。
- 后续只有另行授权后，才可按 `train_extended_development_db_extraction_allowlist.csv` 解压extended训练池与名单中的开发集。sealed20、confirmation及blocked recording均不在白名单。
- 本阶段到此停止。
