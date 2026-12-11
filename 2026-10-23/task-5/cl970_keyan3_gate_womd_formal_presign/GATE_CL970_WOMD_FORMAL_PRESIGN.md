# 把关：AutoBot WOMD 正式读取签前复核包（科研（3））

Tier 3 - 放过错误绑定，代价是正式读取占用三颗种子仅有的一次机会；恢复途径是签字前按本表重核，签字后靠签发器与种子进程在写种子状态前的原核对 [C19][C20]。
Action: none
写于 2026-12-05 23:51，会话「科研（3）」。被审包 CL436_FORMAL_READ_UNSIGNED_REVIEW.zip [C01]，签署对象 FORMAL_RELEASE_SIGNING_PACKET.json [C02]。审查工具 v6。

## 1 结论

可以签（统筹意见，签不签由负责人定）。签前复核包要求的每一项绑定，我都对原件或原始输出核过，或用自己的脚本重算过；没有发现会让正式读取失败或作废的问题。执行偏差一处（访问日志两条），只需披露。

## 2 核对表

| 项 | 依据 | 结果 |
|---|---|---|
| 1 包内容 | 包解开后逐文件重算；签署对象所列 18 个固定文件 [C02] | 18 个摘要全部相符；包内文件与 records 下同名文件逐个相同（脚本） |
| 2 S1 身份 | SOURCE_S1 [C03]、S3 读集 [C05]、正文 locators [C06]、普查映射 [C07] | 五处场景集合相同，各 5867 个；路径、场景、SDC 逐条相同；路径互不重复（脚本） |
| 3 S2 状态 | SOURCE_S2 [C04] 与 S3 读集 | 读集的 stat 与 S2 基线 5867 条全同；没有文件的 ctime 或 mtime 晚于 S2 的截止时刻（脚本） |
| 4 S3 摘要 | 原始输出 #5951 stdout [C09]，脚本 [C08] 全文 | 5867 条摘要与登记表 [C10] 全同，末行 S3_COMPLETE，stderr 为空，rc 0；请求里绑定脚本与读集摘要。脚本每个文件开前、读后都按 S2 核 lstat 与 fstat，不符即退出 4，所以完整结束即说明前后 stat 一致 |
| 5 原判据 | 原 check_source_metadata，provider [C11]，在本机副本上跑正文 [C06] | PASS，5867 行 |
| 6 track 计数与标注 | 正文 annotations 对 S1；CL196 记录 | track 计数 5867 条全同；标注文件摘要在 CL196 的本机哈希核验记录里检索到 |
| 7 代码与配置 | 清单 [C12]、配置 [C13] 对签前 HOLD 包里的同名文件 | 两份逐字节相同；清单即 22:43 分段验收所核那份 |
| 8 控制器 | formal_serial_controller.py [C14] 全文；seed_main.py 第 88 行 [C21]；joint_main.py 第 308 行 [C22] | 四段串行；任一段非零即记拒绝并整轮停，不重试；第 2、3 颗核 recorded_by_seed 为首颗，与 seed_main 只由首颗写、后续核对一致；joint 的 DONE 由 joint_main 写 |
| 9 签发器 | ISSUE_CL436_FORMAL_RELEASE.py [C15] 全文 | 核签署对象与 18 个文件；裁定块须绑同一签署对象与运行根；时间戳块须绑裁定摘要、签署对象与推送提交；批准时刻不晚于推送时刻且不在未来；只写新输出目录 |
| 10 次序 | seed_main.py 第 121、128、129 行 [C19][C20] | release 核验与标注存在检查在首次写种子状态之前；签后若 release 格式有误，在占用种子前被拒 |
| 11 控制文件 | FORMAL_CONTROL_LAYOUT [C16] | 三个控制文件排他创建，实测摘要等于期望；check_layout 通过；运行根与准入文件不存在（执行方读数，服务器未核） |
| 12 访问日志 | 意图回执 [C17]、结果回执 [C18] | 意图条目 23:35:38，SSH 23:35:59 至 23:36:06，结果条目 23:36:29；意图后摘要等于结果前摘要。日志本体按规定未打开 |

## 3 执行偏差与剩余风险

- 日志写了意图、结果两条，不是一条。两条都写明“不是真值读取”，指向同一次 S3；不影响任何科学量，照实披露。论文写 WOMD 评估文件“读取前未用于评分或读数”时，要把这次摘要计算与 11-17/18 转换时的回读一并写明。
- 正式控制器只在替身模式下跑过第 1 段；第 2、3 段与 joint 走这份控制器的路径我是读代码核的。首颗读完之后，后面任何一段被拒都会按登记的停步规则整轮停。
- 预计约 9 小时出自演练 A 的全规模运行（另一份包装器）；同机还有 MTR 训练，读取只用 CPU，用时可能更长，但不会因此作废。

## 4 未核及原因

- 241 现场的实际 stat、控制文件与磁盘余量：只有执行方读数，我不连服务器。
- 访问日志本体：按规定不打开。
- 签后才生成的 RELEASE.json 没有经过原 verify_release 实跑；按第 10 项，格式问题会在写种子状态之前被拒 [C19][C20]。

```claims
C01 | sha | T5\cl893_autobot_rehearsal_result_review\formal_presign\CL436_FORMAL_READ_UNSIGNED_REVIEW.zip | 32a50916b90fa2ba82090d94166d5f61d0b3e429aac8088c184cd4dd05f63e8c
C02 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_RELEASE_SIGNING_PACKET.json | 4dd8a3fbb629f3ef68dec1e2713d75ea765052ece82c333e47390e978dfe919b
C03 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\SOURCE_S1_METADATA_241.json | b09125ae8f819b6aea0601c2107fd39fb5fbe83161399d90f77dd55e72815d53
C04 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\SOURCE_S2_STAT_241.json | c4dae83fa071ec0c95185662388f0ae9057d624f720c5a28ef18e4a563e34078
C05 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\S3_READ_SET_241.json | 5a33f4f1e5975ab717c0f850a2f45f58a6893e71a95a767e27866a2ff95b5d8f
C06 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_RELEASE_PRESIGN_BODY.json | 6ecee8caf7da4666a0b1017a72955c4e9ea3366c4cccd3a23aab0349dfc93f37
C07 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\PRENATIVE_STAGE0_METADATA.json | dd7079c107418bf7b809297af6f5a4dc954f0bf585be78f0f974f654857801b1
C08 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\SOURCE_S3_HASH_R2.py | 7a2ea553a686f67c41452ba3ff40c02a5765a2bcb3573d5558259792f574184d
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5951_10.4.42.241\stdout.txt | 29e7112f016fe745edb33bb7fbfff703a98e60e23db52af46d50316c81dc5f32
C10 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\SOURCE_S3_SHA256_REGISTRY_241.json | 09154626d404f0a6fd7498ff701bcc9b3ffb0e197c163416102ba4d8b064ac34
C11 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc
C12 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CODE_MANIFEST.json | c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987
C13 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C14 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_evo_short\formal_serial_controller.py | 8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006
C15 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\ISSUE_CL436_FORMAL_RELEASE.py | 2ad544615bcd13c573faf1529a2acc5d41c47eaafddd17eba24fc8ff75ea2599
C16 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONTROL_LAYOUT_241.json | 539e080b522aa5a7256a35ba046c2ea53249f32d3dcdd7e2925139b5bfe05833
C17 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\S3_LOG_intent_RECEIPT.json | 75383f3e3d9a3d6f642948d8d42414ac4dd8010b118471026b324022060b359d
C18 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\S3_LOG_result_RECEIPT.json | ed51b3d662413e8114c0d9fe95f236cf62f01554e104a6e3b5f623c6a437df8c
C19 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 121 | contains "verified = REL.verify_release"
C20 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 128 | contains "claimed = True"
C21 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 88 | contains "if seed == SEEDS[0]:"
C22 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\joint_main.py | 308 | contains "joint/DONE"
N01 | nocode | 本句说明本把关的等级与恢复途径，不是对代码行为的断言
```
