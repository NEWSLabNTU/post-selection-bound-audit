# CL1267 | Wayformer nuPlan B 九项合并核对单 [N01]
Tier 3 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 13:46 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 范围与状态 [C01][C02][N01]

**待核单，九项均未签发。** 本单供负责人先核对字节和签发顺序。三行决定相互独立，空白和阅知均不构成授权。CL1226 已签 O4 和 B 范围，CL1227 外部存证提交 285766c467abc8125a22ffa71e4540df7f7cc85a。存证不覆盖后来修改的入口与放行件 [C02][C03][C04][C09][C15][N01]。

范围 CL1206_DEV_BLIND_FIT_ONLY。拟由原 Wayformer nuPlan 执行方在 241 的 /home/thsxw/cl788/wf1206 按 06 → 07 → 08 串行办理各一次首次尝试，CPU 四线程，nice 19，关闭 CUDA。每颗一次开发读者生命周期，2,915 窗各取一次。许可发布间隔 900 秒，每颗上限 28,800 秒。上一颗成功并对账后才可办理下一颗 [C02][C15][C21][C26]。

## 需核准的共同字节 [C09][C11][C32][C31][C15][N01]

| 相对位置或对象 | SHA256 | 依据 |
|---|---|---|
| plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e | [C15][C21] |
| sign.json，未签摘要表 | e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c | [C11][C15][C22] |
| 43 项有序代码清单，按登记序列化 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8 | [C09][C15][C28][C30] |
| launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7 | [C09][C11] |
| code/launch/blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35 | [C09][C11] |
| 20261006.json | a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f | [C15][C23] |
| 20261007.json | 6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b | [C15][C24] |
| 20261008.json | 4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21 | [C15][C25] |
| 退出未知补充 O4 r3 | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf | [C03][C04] |
| B 的范围与限制 | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237 | [C02][C04] |

## 九项逐件核对 [C15][N01]

各行路径均在 241；前两类分别绑定 C22 摘要表内的拟签值，未生成操作件 [C09][C15][C22]。第三类在该颗的实名决定之后才能形成，不能用待审外壳的摘要占位 [C09][C11][C15][N01]。

| 行 | 241 绝对路径 | 拟签摘要字段或成件条件 | 状态 |
|---|---|---|---|
| 15 | /home/thsxw/cl788/wf1206/authority/20261006.unlock.json | sign.json → systems.20261006.unlock | 未签发 [C15][C22] |
| 16 | /home/thsxw/cl788/wf1206/authority/20261006.release.json | sign.json → systems.20261006.release | 未签发 [C15][C22] |
| 17 | /home/thsxw/cl788/wf1206/authority/20261006.owner.json | 未形成，待本颗决定后核定 | 未签发 [C15] |
| 22 | /home/thsxw/cl788/wf1206/authority/20261007.unlock.json | sign.json → systems.20261007.unlock | 未签发 [C15][C22] |
| 23 | /home/thsxw/cl788/wf1206/authority/20261007.release.json | sign.json → systems.20261007.release | 未签发 [C15][C22] |
| 24 | /home/thsxw/cl788/wf1206/authority/20261007.owner.json | 未形成，待本颗决定后核定 | 未签发 [C15] |
| 29 | /home/thsxw/cl788/wf1206/authority/20261008.unlock.json | sign.json → systems.20261008.unlock | 未签发 [C15][C22] |
| 30 | /home/thsxw/cl788/wf1206/authority/20261008.release.json | sign.json → systems.20261008.release | 未签发 [C15][C22] |
| 31 | /home/thsxw/cl788/wf1206/authority/20261008.owner.json | 未形成，待本颗决定后核定 | 未签发 [C15] |

**不可分离的拟签摘要表**　C15 的 ISSUANCE_INPUTS.tsv，SHA256 1428b2ae686a4075c6b9ac0c62ad1aa56601e12ea1b708899add12bed0f5596a，逐行以 C02_row 定位 proposed_sha256 和 target_241。六项拟签值逐项与上表指定的 C22 字段一致，另三项为 UNSET。表中数值是拟签约束，签发后再核实际文件。原稿因把拟签值列作可核文件摘要而遭拒，保留原件与拒绝回执 [C09][C15][C22][N01]。

**待授权的目录范围**　正式签发时另核 241 的 /home/thsxw/cl788/wf1206/authority 与 /home/thsxw/cl788/wf1206/runs 两个 0700 私有父目录，若缺须在该次许可内独占建立。49 项落点记录未覆盖这两处。逐颗子目录留给启动器独占创建，0600 的 shell 由 Bash 显式调用。本文不创建任何目录 [C10][C11][C31][C32][C33][N01]。

1. 由签发人对照原计划与各颗草案，核正式解锁载荷、指定评分语句、逐颗 release 的种子、绑定、代码清单和语句。用排序键、紧凑 ASCII JSON 加末尾 LF 得到确切字节。签发人与决定来源须在摘要表外验证 [C02][C09][C15][C26]。
2. 签前将本颗的成员清单、现场复核、独占日志安排、走查、证据表、独立终审作为定版附件，列路径和摘要。签署原文另存，写实名、台北时间、明确决定、范围、尝试号与上述完整摘要集合。owner 载荷再绑定签署人、时间、决定原文路径和摘要、sign.json、范围、尝试号、种子、binding、release。保存成件再单独核其摘要，避免自引用 [C02][C09][C15][C16][C17][C26][N01]。
3. 本单不能代替逐颗启动令。科研（9）按当时无冲突证据在锁内核正本及尾号，先记预约、回读，再对齐本颗凭据。记启动、实际访问或未知，分别回读。出现不明退出即停并追加待核，原预约保留，不探查残件、不重试。残件隔离，待负责人亲口点名主机和路径后才能销毁 [C02][C03][C04][C05][C06][C26][N01]。

| 首次尝试 | 终审附件与日志互斥凭据 | 负责人决定、实名、台北时间和原文摘要 | 签发后 owner SHA 与独立启动令 |
|---|---|---|---|
| wf20261006_a01 | 待齐 | ______ | 未形成 [C02][C15][N01] |
| wf20261007_a01 | 待齐 | ______ | 未形成 [C02][C15][N01] |
| wf20261008_a01 | 待齐 | ______ | 未形成 [C02][C15][N01] |

本版状态按 C14 与 C18 记录。六个特征文件已匹配，第一次成员核对停在 06，负责人批准按生产规则重新核三颗。不得据本单预约、访问、放置授权件、让卡或启动 142。7b 第 13 项和后续访问另签 [C01][C02][C14][C18][C19][C21][N01]。

```claims
C01 | sha | T5\cl1266_mtr_womd_highest_139\OWNER_CL1266.txt | 7c4f3522bfa1eba777b3232ee32f17154027180339f14bda6a9b7708afdca55c
C02 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C03 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C04 | sha | T5\cl1227_wf_o4_b_owner_record\REPORT_CL1227_TIMESTAMP.md | b45df95bc81dcecafa64fc8d485b5118ad2e6f743d87372af89e19623a73d5f5
C05 | sha | T5\cl1229_wf_b_rehearsal\GATE_CL1229_B_r2.md | d8c7d40aad19e43540db429bf1205a289a48caf52a94e326315daf2dd1acf294
C06 | sha | T5\cl1229_wf_b_rehearsal\LOCK_OBSERVATION_CL1229.txt | 1b047a93d16b602dbe47be08331ecb5783b5cf0006257f1001cd2e6614a27a4d
C07 | sha | T5\cl1229_wf_b_rehearsal\independent\REVIEW_CL1229C.md | a34b942f205ae76ce0394e6f2e45a8c19fa5ff93f306074281e2f3fa9b134b81
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\REPORT_CL1229C.md | 50782edf68608219b09dc12b67d9aec700ec327cea46e210ebfd0747da9518ed
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\REPORT_CL1251_BINDINGS_r2.md | ba69fdbc3b4e09e60dc95e07531f26c4b5424b11e2366e995ba8d7599f4e2bb4
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\REPORT_CL1258_PLACE49.md | 5b844e10d0b91756e2711fdb4c5cd32e00264b8028f51f8c676aad4d2a8a83b3
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\PLACEMENT_49.tsv | 40d3d1664b50f55730a704552a9a0de5c16fde17eabe2c3f6cfd1630e57216fb
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_runtime\REPORT_CL1258A_RUNTIME.md | eaa6919d9f2a7bdd885c684177dae0c519742d852f298ebd2c8ab08d3d6e2346
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1263_review\REPORT_CL1263_B.md | dbce9ffec99ea582be28e6fb6022bb365288a2615b70692c046e86604de77db3
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1267_live\REPORT_CL1267_STOP.md | 47244aaa91f8e221e71f2dcca9e905c96f2350802f293f4fb18dbde43296a719
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1267_live\ISSUANCE_INPUTS.tsv | 1428b2ae686a4075c6b9ac0c62ad1aa56601e12ea1b708899add12bed0f5596a
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1267_live\WALK_CL1267.tsv | 2733e351258682bc938c5b60ac22565dfc2cc1e397caa807215d771bda346414
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1267_live\EVIDENCE_CL1267.tsv | 640bebe20d3e28969c4c83f2f28bacbf4cbdcac1165d95967ee4d358be45b7c6
C18 | sha | T5\cl1267_wayformer_b_live_and_issuance\SUPPLEMENT_CL1267A_PRODUCTION_MEMBERS_r2.md | 48e11d508247898c43797f9235076da3d228236dc0351a307040881d8b5b0d3f
C19 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C20 | sha | T5\cl1210_wayformer_7b_route\NOTE_CL1210_WAYFORMER_7B_ROUTE.md | 29d59e149fa95bce0d66bc82a8a762852e279654b3923279d775f80f3aa9acf8
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\sign.json | e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261006.json | a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261007.json | 6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261008.json | 4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_LOG_r2.md | dccdfd4e26ddb3d4e41aef1ba799e2e1a7cddc63479dd029b7271c3a90f9f879
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_runtime\SECTION3_RUNTIME.tsv | c0577a15d66e4d017a1c0a554c721c1190e5de0c4e2e971c3aaafbb950a6ad4b
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\manifest_43.tsv | 078a4af6609ffb8b1563b156db08f9ee1aca7e2d5f3b2c8092fe1b1616e724c5
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\summary.json | 308731ee3b3c2a3ae795cebc20a5065e47c636427fd4a9354d92ae92d32893d1
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\receiver.py | cac35c3bde2ae00564351a39b574444324705176d2ac9f96a19a2067b819096b
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
