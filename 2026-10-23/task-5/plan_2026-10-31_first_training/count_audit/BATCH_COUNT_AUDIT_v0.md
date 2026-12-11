# 批次计数与清单机械汇总 v0（审查方本地实施，批准：2026-11-02 09:49 第①项）

- 实施：2026-11-02，仅用现有本地绑定材料；未连接服务器，未读任何原始 H5。
- 方法：`scan_batch_records.py`（61fc0c83…）扫描 21 个本地目录族中 2,219 个 JSON/JSONL 文件，提取所有携带 batch_id＋S/A 计数的记录到 `found_records.jsonl`（6203d721…），`build_audit.py` 聚合为 `batch_count_audit.json`。每批所有找到的记录计数一致（脚本断言），失败尝试行（FAILED_HELD_CLOSED，无计数）不计入。
- 证据层级：T1＝本地验收台账/验收 JSON；T2＝t0t1 取回的服务器回执副本；T3＝C-2R 运行轮询中的回执摘要行（**未读原始验收文件**）。全部层级都不等于读过原始 H5。

## 逐批清单（S/A/H、类 I、来源与完整 SHA）

| 批 | S | A | 类I | H | 层级 | 来源文件 | 来源 SHA-256 | 0.h5 内容 SHA（本地登记） | provenance 内容 SHA（本地登记） |
|---|---|---|---|---|---|---|---|---|---|
| 0001 | 15772 | 15772 | 0 | H=S(v0.74) | T1 | cl74_contract_revision/ACCEPTANCE_LEDGER.jsonl | 25fb8a08d4c2a681d2e08f1492a242346c33579e0ac74b7fa04e97d463d00bff | 0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486 | 7d70c5130e75ba8dbed4fef8d9b1561837c769a21f3c573fe706e8811e65c742 |
| 0002 | 37292 | 37291 | 1 | H=S(v0.74) | T3 | cl83_4_c2_tools/evidence/polls/poll_003.json | 743e1be3644358c4b073117d7829d37219d03a9910c6603c80da16d115d4da89 | **待登记** | **待登记** |
| 0003 | 37194 | 37193 | 1 | H=S(v0.74) | T3 | cl88_1_c2r_tools/evidence/polls/poll_006.json | 2a39a313ec5067179f8e15ebf785fe7da85c17fa08075e8808f44dfe7b7f4760 | **待登记** | **待登记** |
| 0004 | 33900 | 33900 | 0 | H=S(v0.74) | T3 | cl88_1_c2r_tools/evidence/polls/poll_009.json | 35ce0ce1ebc4f5222a5918eb28560fbd718f6b363a950fc37ce66902292c4592 | **待登记** | **待登记** |
| 0005 | 34287 | 34286 | 1 | H=S(v0.74) | T3 | cl88_1_c2r_tools/evidence/polls/poll_011.json | 1703613d4ed13810054c4efea9cd1bf8a6433bd975a58e0ad26661b35e1d7a7e | **待登记** | **待登记** |
| 0006 | 41600 | 41600 | 0 | H=S(v0.74) | T1 | cl74_contract_revision/SUPPLEMENT_LEDGER.jsonl | 3f228d9500ee11aefa36a29ffe31a3162c9e4e894ab1f549c7ffa346063b8a32 | 6949ea9a724f3640162f4eeff399ef47fbe067e3d43e87109a670fed048aca1f | f385d5e23c345b22aaf4da930d74d1d2eb3e629f1b1e8efb9a7921288aad363c |
| 0007 | 38063 | 38063 | 0 | H=S(v0.74) | T1 | cl74_contract_revision/SUPPLEMENT_LEDGER.jsonl | 3f228d9500ee11aefa36a29ffe31a3162c9e4e894ab1f549c7ffa346063b8a32 | 5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd | 381b8502285ee427ac1625028d36e6c4ac362a8d6d0303952515c7ad02dc7ce8 |
| 0008 | 33590 | 33589 | 1 | H=S(v0.74) | T1 | cl74_contract_revision/ACCEPTANCE_LEDGER.jsonl | 25fb8a08d4c2a681d2e08f1492a242346c33579e0ac74b7fa04e97d463d00bff | 1ed3a76415789c4c9e6076250f359c291c4a6f20c70e3a0e84342df97b208e68 | d56943a1a20d47eeae0d468b12bc44c43c87a115e42e204702c9b5539498ad75 |
| 0009 | 35485 | 35485 | 0 | 35485 | T2 | cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/BATCH_RECEIPT_0009.json | d06936419f02b036425f5b593be646bfa22d967c2bced8b40c43b8475de7eaba | **待登记** | **待登记** |
| 0010 | 35179 | 35179 | 0 | 35179 | T2 | cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/BATCH_RECEIPT_0010.json | acf035d72d1a056bd99e461b0a2d144232fff7a22801e215bd5c80f926e8bcc4 | **待登记** | **待登记** |
| 0011 | 34902 | 34902 | 0 | 34902 | T2 | cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/BATCH_RECEIPT_0011.json | c76028dd05e65aa7e3a9a63853ffe590c95d78855b99f7e9728b3b5c8923ef7b | **待登记** | **待登记** |
| 0012 | 35005 | 35005 | 0 | 35005 | T2 | cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/BATCH_RECEIPT_0012.json | 2635996c6e18e96a0287d3141521807818591c744d144cce119e3d706fcdd6c7 | **待登记** | **待登记** |
| 0013 | 33947 | 33946 | 1 | 33947 | T2 | cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/BATCH_RECEIPT_0013.json | f64ef8eac9d9936da0912a29561ee4a99989bca94d2df2ccbfb8834bd0c623d5 | **待登记** | **待登记** |
| 0014 | 35426 | 35426 | 0 | 35426 | T2 | cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/BATCH_RECEIPT_0014.json | 970a11900cb93182fb4c1b4df33f2c1fd4231d63f86b526112d265540c83a3db | **待登记** | **待登记** |
| 0015 | 43764 | 43764 | 0 | 43764 | T2 | cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/BATCH_RECEIPT_0015.json | c5ee5ee1e7efbc65d1acdb3a0b5517f5f3a55b161cb32394a54a2108a111b280 | **待登记** | **待登记** |
| 0016 | 31464 | 31464 | 0 | 31464 | T2 | cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/BATCH_RECEIPT_0016.json | c3490a6ac071fb8ae534e62c6023f539b8c5e20d1905824176d6d35fd064637f | **待登记** | **待登记** |
| 0017 | 42567 | 42567 | 0 | 42567 | T2 | cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/BATCH_RECEIPT_0017.json | 122842c4bbe3882ced1d4d667e1a889f53f2c0e7024ca0d7d500f7e76e7ad064 | **待登记** | **待登记** |
| 0018 | 37754 | 37754 | 0 | 37754 | T2 | cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/BATCH_RECEIPT_0018.json | 06f9b62a5d4cc1a84f13f77a04e7d172164c37ef47a528a3d061aa62ffe57ee6 | **待登记** | **待登记** |
| 0019 | 37185 | 37184 | 1 | 37185 | T2 | cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/BATCH_RECEIPT_0019.json | 15e76a2a026e3c8859feb0f60b59f9885d26ca5cf4c1adad3978d84aee229d78 | **待登记** | **待登记** |
| 0020 | 31456 | 31456 | 0 | 31456 | T2 | cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/BATCH_RECEIPT_0020.json | f0a440361bd6189f555a31d575d22b4b43d5090c4ba38e9543aa0edc9c480ee7 | **待登记** | **待登记** |

## 汇总与核对

| 项 | 本次汇总 | 11-02 09:40 裁定值 | 结果 |
|---|---|---|---|
| ΣS（=H，v0.74） | 705832 | 705,832 | 一致 |
| ΣA | 705826 | 705,826 | 一致 |
| 类 I 合计 | 6（0002/0003/0005/0008/0013/0019 各 1） | 6（0002/0003/0005/0008/0013/0019） | 一致 |
| 预期步数（batch 128） | 5515 | 5,515 | 一致 |
| 尾批 | 40 | 40 | 一致 |

N＝705,832 由此取得独立复核（相对 09:40 的汇总）。它仍是**待冻结登记值**：冻结记录以本清单为输入另行签字；本汇总不是冻结，不宣布全训练集已冻结。若后续任何重算与本清单不符：保留两边结果、列明差异、停止依赖该结论的定稿；不自动换采纳路径、改清单或以新总数直接冻结。

## 发现

1. **内容 SHA 的本地登记缺口是 16 批，不止 9–20 的 12 批。** 0.h5 与 provenance 的内容 SHA 本地仅 0001、0006、0007、0008 四批在录（验收台账/补充台账，均含 output_root）。0002–0005 与 0009–0020 均未在扫描源中找到。
2. 两类缺口性质不同：0002–0005 的验收文件在服务器 control 目录 acceptance/ 下存在（C-2R 轮询 receipts 段引用过其文件 SHA），**取回即得已记录值**；0009–0020 只有回执（无内容 SHA），须**首次现算**，所得标「当前读取的登记值」。
3. 0009–0020 的 0.h5 合计 297,056,515,335 B（约 276.7 GiB，来自回执 h5_bytes 字段）：成组哈希是一次大体量服务器 IO 作业，方案见 ② 草稿。
4. 采纳产物根：四个 T1 批次由验收记录给出（上表来源文件内 output_root 字段）；其余批次的根在回执与轮询中有多处出现（层级 T3），统一登记放到冻结清单，本汇总不代签。

## 交付物
- 本文件；`batch_count_audit.json`（机器可读全表）；`scan_batch_records.py`、`build_audit.py`（生成脚本）；`found_records.jsonl`（原始提取，176 行）。旧记录未覆盖；冻结记录未更新。
