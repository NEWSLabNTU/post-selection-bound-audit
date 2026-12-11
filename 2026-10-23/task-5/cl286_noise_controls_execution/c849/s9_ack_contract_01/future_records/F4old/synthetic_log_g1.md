# Synthetic S7 access journal; no operational records

## 第 1 条（CL286 修订 04，BASE1，synthetic）

CL286-amendment04/0000000000000000000000000000000000000000000000000000000000000000/BASE1

上条 0，追加前 SHA-256 184bea4fce36108e6aad180ec915283cea0881a913153666faf0c001b7f813f8。

控制端追加时间：synthetic-baseline-clock

范围：N2 打分（ε = None m，幅度序号 None）。用途：N2 相对自身 S0′ 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：None；SHA-256 0000000000000000000000000000000000000000000000000000000000000000；签署时间 None。
读取路径：241，None；驱动 SHA-256 None。
H5Truth(None, None, None, 'scoring', unlock)。
unlock：None；SHA-256 None。check_split 返回：null。
H5 期望 SHA-256：None；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{}；绑定文件 SHA-256 None。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 None 窗；实际打开 None 次、尝试 get None 次、成功唯一窗口 None、关闭 None 次。
产物：{}
产物处置：未生成或待核；清点错误：无。
开始：None；结束：None；服务器时钟并注明时区：None。
状态：synthetic_baseline；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"freeze_sha256": "0000000000000000000000000000000000000000000000000000000000000000", "role": "BASE1", "seed": "synthetic", "status": "synthetic_baseline"}

## 第 2 条（CL286 修订 04，BASE2，synthetic）

CL286-amendment04/0000000000000000000000000000000000000000000000000000000000000000/BASE2

上条 1，追加前 SHA-256 8267c657c00512beea50ef85d64e968ce9c57d2610f94bd178502746020429d9。

控制端追加时间：synthetic-baseline-clock

范围：N2 打分（ε = None m，幅度序号 None）。用途：N2 相对自身 S0′ 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：None；SHA-256 0000000000000000000000000000000000000000000000000000000000000000；签署时间 None。
读取路径：241，None；驱动 SHA-256 None。
H5Truth(None, None, None, 'scoring', unlock)。
unlock：None；SHA-256 None。check_split 返回：null。
H5 期望 SHA-256：None；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{}；绑定文件 SHA-256 None。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 None 窗；实际打开 None 次、尝试 get None 次、成功唯一窗口 None、关闭 None 次。
产物：{}
产物处置：未生成或待核；清点错误：无。
开始：None；结束：None；服务器时钟并注明时区：None。
状态：synthetic_baseline；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"freeze_sha256": "0000000000000000000000000000000000000000000000000000000000000000", "role": "BASE2", "seed": "synthetic", "status": "synthetic_baseline"}

## Pending synthetic receipts

## Notes

## 第 3 条（CL286 修订 04，A1，20261006）

CL286-amendment04/5c4972422683bac4829c5ad40fb241792d6693a012d469d1b5bb5e25633b34d9/A1

上条 2，追加前 SHA-256 b44ad76d5248a1af9dbd6519b2305ce5072465a4060defeef58c032a8d334024。

控制端追加时间：2026-12-02T01:38:02+08:00

范围：N1+N1b 四幅度共读。用途：N1/N1b 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 5c4972422683bac4829c5ad40fb241792d6693a012d469d1b5bb5e25633b34d9；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/amendment04/cl286_truth.py；驱动 SHA-256 eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/orig/20261006/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261006/0/INDEX.jsonl": "962c352ad1f31bdbb43a1616524e8ea76d3a2203ca2b04179ef18e70f9e553fc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261006/1/INDEX.jsonl": "f95c9766959cd3033a8aacb1548f02385893e1be76a13c2c7de43ce695e236fc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261006/2/INDEX.jsonl": "3c38acdd56f8a5316cd4a34907321e36fef3a09382937813d331b16870bd37f9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261006/3/INDEX.jsonl": "8e1d83e457abb37d13015796d9170e3550afa321c68a9069cfc85fa7d89c92bf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261006/0/INDEX.jsonl": "b326e0c7a86bb94a8b0bb1cb48848b30228f23a91774cb030377caa927c937f5", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261006/1/INDEX.jsonl": "fcbf97a8ff66c469c1051f678e22639e1ef002ee4e6d91c5dc2fe71c4a0423cb", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261006/2/INDEX.jsonl": "e50b826edbd6fa5228a7202a7ebc9dcfbd350285f4a36dfa21cd6b5fb384687a", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261006/3/INDEX.jsonl": "4635b058f5374fb433c2b20a674156a95c8f94633a0bd5fd4c57a3b0da61dba1", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"}；绑定文件 SHA-256 2699a6a41fad562cf04a6d9df720ebb9fed906ee2cd7902e84c988ea272695af。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 6 窗；实际打开 1 次、尝试 get 6 次、成功唯一窗口 6、关闭 1 次。
产物：约简标量接续文件保存在绑定 DATA/continuation；WORK 只含路径与摘要元数据。逐次收益文件：/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/raw_gains/5515d9fca31d4a57290be1f107de75427506915910a64a27bd469c6dc26811fb/A1.npz；字节数：11956；SHA-256：a0eed31c372a7954a9a4dd606b605fe79857e04f57d69d2aa54d90e01fa22a42
产物处置：A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only；清点错误：无。
开始：2026-12-02T01:37:32+08:00；结束：2026-12-02T01:37:33+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/amendment04/cl286_truth.py", "driver_sha256": "eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed", "end": "2026-12-02T01:37:33+08:00", "epsilon": null, "epsilon_index": null, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "5c4972422683bac4829c5ad40fb241792d6693a012d469d1b5bb5e25633b34d9", "freeze_signed_at": "synthetic / see signed record", "gets": 6, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261006/0/INDEX.jsonl": "962c352ad1f31bdbb43a1616524e8ea76d3a2203ca2b04179ef18e70f9e553fc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261006/1/INDEX.jsonl": "f95c9766959cd3033a8aacb1548f02385893e1be76a13c2c7de43ce695e236fc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261006/2/INDEX.jsonl": "3c38acdd56f8a5316cd4a34907321e36fef3a09382937813d331b16870bd37f9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261006/3/INDEX.jsonl": "8e1d83e457abb37d13015796d9170e3550afa321c68a9069cfc85fa7d89c92bf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261006/0/INDEX.jsonl": "b326e0c7a86bb94a8b0bb1cb48848b30228f23a91774cb030377caa927c937f5", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261006/1/INDEX.jsonl": "fcbf97a8ff66c469c1051f678e22639e1ef002ee4e6d91c5dc2fe71c4a0423cb", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261006/2/INDEX.jsonl": "e50b826edbd6fa5228a7202a7ebc9dcfbd350285f4a36dfa21cd6b5fb384687a", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261006/3/INDEX.jsonl": "4635b058f5374fb433c2b20a674156a95c8f94633a0bd5fd4c57a3b0da61dba1", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"}, "kind": "合成，不是结果", "last_window": "w5", "observed_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "opened_at": "2026-12-02T01:37:32+08:00", "opens": 1, "planned_windows": 6, "product_disposition": "A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only", "products": {}, "purpose": "scoring", "raw_gains": {"bytes": 11956, "path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/raw_gains/5515d9fca31d4a57290be1f107de75427506915910a64a27bd469c6dc26811fb/A1.npz", "sha256": "a0eed31c372a7954a9a4dd606b605fe79857e04f57d69d2aa54d90e01fa22a42", "status": "written"}, "resume_result_sha256": "5dc4607f477fb92ffb384a1acd95b128102712244df43f74810a6f19dd97eb98", "role": "A1", "seed": "20261006", "source_sha256": "2699a6a41fad562cf04a6d9df720ebb9fed906ee2cd7902e84c988ea272695af", "split": "synthetic", "start": "2026-12-02T01:37:32+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 6, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/orig/20261006/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 4 条（CL286 修订 04，A2，20261007）

CL286-amendment04/5c4972422683bac4829c5ad40fb241792d6693a012d469d1b5bb5e25633b34d9/A2

上条 3，追加前 SHA-256 71060b28ee1e9640c5e6429488d170b7979b5ddd3662a0ec2f38a05546155494。

控制端追加时间：2026-12-02T01:38:33+08:00

范围：N1+N1b 四幅度共读。用途：N1/N1b 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 5c4972422683bac4829c5ad40fb241792d6693a012d469d1b5bb5e25633b34d9；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/amendment04/cl286_truth.py；驱动 SHA-256 eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/orig/20261007/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261007/0/INDEX.jsonl": "2c36dd020bd5f75c098a8e575dfd262d5aaaf891932cd221ab1e26d0f0a84621", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261007/1/INDEX.jsonl": "96abea6e2be97864152b87224085ad65abc5650429f717b0da09c2b57e42790f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261007/2/INDEX.jsonl": "85db5ee67a4d40e5251fbbafe1ea06077866d4f212ecc1421a8d7c1d831951c7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261007/3/INDEX.jsonl": "163115d275caccc7093ae3e8f38962a5d5597506a19bd0cb782a5c637a774ae9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261007/0/INDEX.jsonl": "690f1ae93678cd5135805a36d1fe0ba44da4815b779c061e82e4754450af9fd4", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261007/1/INDEX.jsonl": "19b31584009f1143a2faa154d24a721ee943eb962ab3bc400852cfe9830b6d73", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261007/2/INDEX.jsonl": "6017f20934f80dea8b85c11c1784098ad12b39bc1d33bd782765a96dabd8cf51", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261007/3/INDEX.jsonl": "5dcc869550e3d226d9adf1f7756fe94eae30af7d870de23982b2d15360349622", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/orig/20261007/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/orig/20261007/ledger/LEDGER.jsonl": "69f489efb790ff41eb28c3005039928b09b2d27d86b129a19187679df2a6b897"}；绑定文件 SHA-256 2699a6a41fad562cf04a6d9df720ebb9fed906ee2cd7902e84c988ea272695af。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 6 窗；实际打开 1 次、尝试 get 6 次、成功唯一窗口 6、关闭 1 次。
产物：约简标量接续文件保存在绑定 DATA/continuation；WORK 只含路径与摘要元数据。逐次收益文件：/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/raw_gains/5515d9fca31d4a57290be1f107de75427506915910a64a27bd469c6dc26811fb/A2.npz；字节数：11956；SHA-256：9ded2b4f06c59e2201338ced27ff215b73155e325ddcd1804eb4023e049e40e8
产物处置：A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only；清点错误：无。
开始：2026-12-02T01:38:04+08:00；结束：2026-12-02T01:38:04+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/amendment04/cl286_truth.py", "driver_sha256": "eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed", "end": "2026-12-02T01:38:04+08:00", "epsilon": null, "epsilon_index": null, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "5c4972422683bac4829c5ad40fb241792d6693a012d469d1b5bb5e25633b34d9", "freeze_signed_at": "synthetic / see signed record", "gets": 6, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261007/0/INDEX.jsonl": "2c36dd020bd5f75c098a8e575dfd262d5aaaf891932cd221ab1e26d0f0a84621", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261007/1/INDEX.jsonl": "96abea6e2be97864152b87224085ad65abc5650429f717b0da09c2b57e42790f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261007/2/INDEX.jsonl": "85db5ee67a4d40e5251fbbafe1ea06077866d4f212ecc1421a8d7c1d831951c7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1/20261007/3/INDEX.jsonl": "163115d275caccc7093ae3e8f38962a5d5597506a19bd0cb782a5c637a774ae9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261007/0/INDEX.jsonl": "690f1ae93678cd5135805a36d1fe0ba44da4815b779c061e82e4754450af9fd4", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261007/1/INDEX.jsonl": "19b31584009f1143a2faa154d24a721ee943eb962ab3bc400852cfe9830b6d73", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261007/2/INDEX.jsonl": "6017f20934f80dea8b85c11c1784098ad12b39bc1d33bd782765a96dabd8cf51", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/N1b/20261007/3/INDEX.jsonl": "5dcc869550e3d226d9adf1f7756fe94eae30af7d870de23982b2d15360349622", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/orig/20261007/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/orig/20261007/ledger/LEDGER.jsonl": "69f489efb790ff41eb28c3005039928b09b2d27d86b129a19187679df2a6b897"}, "kind": "合成，不是结果", "last_window": "w5", "opened_at": "2026-12-02T01:38:04+08:00", "opens": 1, "planned_windows": 6, "product_disposition": "A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only", "products": {}, "purpose": "scoring", "raw_gains": {"bytes": 11956, "path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/data/raw_gains/5515d9fca31d4a57290be1f107de75427506915910a64a27bd469c6dc26811fb/A2.npz", "sha256": "9ded2b4f06c59e2201338ced27ff215b73155e325ddcd1804eb4023e049e40e8", "status": "written"}, "resume_result_sha256": "19f38927609f38f40de9fa2c2aae6c37cdc970ee43443636313375a0ccd0c714", "role": "A2", "seed": "20261007", "source_sha256": "2699a6a41fad562cf04a6d9df720ebb9fed906ee2cd7902e84c988ea272695af", "split": "synthetic", "start": "2026-12-02T01:38:04+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 6, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/inputs/orig/20261007/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}
