# HP07 | Decision requested on a single metadata check [N01]
Tier 2 - A directory scan outside H0 would exceed the approved scope. Keep H0 closed and HP07 unspent.
Action: none

**Pending owner decision.** The existing material does not establish M. The new instruction at lines 49–50 asks for a minimal request where prior authority falls short [C01][C02]. No call, registration or external submission has taken place here [N01].

## Scope conflict

- SIGN_H0_CL1306 line 12 says “各作一次固定元数据核对”, “无部署、无遍历、无内容打开、无原件哈希、无权限变更、无数据和模型读取。” and “路径只限源码第 4–13 行列明对象和解析各路径必需的祖先目录自身。” Line 14 says “留出原端 9 项为缓存目录、三账根、属性表、三复制件与 a1 根。” The script lists the three roots at line 8 [C03][C04].
- OWNER_CL1307 lines 126–127 say “缺证时按批准的固定名单分别进行一次元数据核验。” and “保留原申请中的身份、运行号、名单、核对范围及未知状态处理。” H0_CLOSED line 2 reports one invocation, nine items, exit 0 and “current custody liaison only, closed, no retry” [C05][C06][C07].
- The later approval line 1 covers REQUEST_HP_CL1307 lines 18 and 22–26. Line 26 says “两项均准且可按序衔接时再开 H，避免一次核完后复开。” This conditional original run gives no separate pre-H directory inventory [C08][C09].

## Existing evidence and proposed decision

CL999D lines 63–71 and 79–82 establish three matching ledgers with 4,817 windows and 3,139,908 actions each. H1_READONLY lines 11–13, 15–17 and 19–21 match the six header and index digests in the original pins. Each total of 23,148,481,840 B covers 4,819 files including the header and index. Those totals and the original directory accounting cannot certify a largest shard. Each window was written by uncompressed np.savez in the original writer [C10][C11][C12][C13][C15].

**Requested decision, if no equivalent prior receipt exists.** Authorize the original AutoBot holder on 241 under the same identity and existing channel for one separately accounted, read-only metadata pass. Limit it to the direct entries of the w subdirectory under each of the three C12 ledger roots for 20261006–08. Allow necessary ancestor directory identity checks, no-follow directory access, local comparison of the three filename sets and regular-file type and logical byte size checks. Accept exactly 4,817 distinct matching names per root, each 24 lowercase hex characters plus .npz [C10][C13][C14]. Fail closed on any conflict, change, ambiguity, link or extra entry [C01][C10][C12][C13][C14][N01].

Require original custody evidence of version continuity tied to those six historical digests. Matching counts and names alone cannot prove unchanged contents. No opening regular files, reading headers or indexes, hashing inputs, recursion, other objects, permissions, staging, GPU, H or evaluation. Return counts by seed, one global maximum in bytes, aggregate binding basis, status and actual exit. No names, per-file sizes or keys leave the domain. Unclear initiation or failure stops the separate check without retry. This would leave the original H checks unchanged [C01][C08][C09][C10][C11][C12][N01].

```claims
C01 | sha | T5\cl_mainline_next_after1313_20261216\NEXT_KEYAN10_AFTER_CL1313.md | 0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be
C02 | sha | T5\cl_mainline_next_after1313_20261216\CLAIMS_NEXT_KEYAN10_AFTER_CL1313.txt | b23601382495c2b6cf6492740991358c6b87d994a5060a88ae320f52b124dc4e
C03 | sha | T5\cl1306_keyan10\SIGN_H0_CL1306.md | eb8b49d2f49cb055926d58878dc924c95f326705920fa0ddcab4261ea7f8ae62
C04 | sha | T5\cl1306_keyan10\auto\holder_stat.py | 647a0129b1ba3c07f66759b6ec22791cd48003e320e14883b7042eb17ba9fff3
C05 | sha | T5\cl1307_keyan10\OWNER_CL1307.txt | 0e6acc4b40dff48b3f22d258f4c2d7f690867bd9b3dcdda2ceeb1f3559bc3d1b
C06 | sha | T5\cl1307_keyan10\H0_CLOSED.tsv | 65b8d2b11f7672924f5a632937b45408ed9185ee6862fdce901f07ccecf98ddc
C07 | sha | T5\cl1307_keyan10\RECEIPT_H0_heldout_CL1307.json | e055465b5c41601ff88b8a3edd127a7ea5ff79533878b5fd54f8998e08f45645
C08 | sha | T5\cl1307_keyan10\OWNER_HP_CL1307.txt | 694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6
C09 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C10 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 11dadc3233be66fc26ff305467cc4d56f5a089e03ba2d0cf88adcdee822e4815
C11 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\H1_READONLY.txt | 461ab5454ae5dce97a88108256c3767b4a50a973ac4f43c85def8d4a4f89a336
C12 | sha | T5\cl1307_hp_heldout\pins.py | 22263adbf6d1b3b804270622a45c074d8e39cecac4003c862caf62e724f2b626
C13 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C14 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C15 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999D_HELDOUT_CACHE_FORWARD.md | 74e125e6ce871a83b7a4929f650fe2a9690e8417fe3124bfb64713857735dd1e
N01 | nocode | Proposed scope, no authorization, dispatch or attempt
```
