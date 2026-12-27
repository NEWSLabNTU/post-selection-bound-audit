# CL1322 · DenseTNT 07 补窗、08 存储与 B3 来源一次合并申请 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-17 23:46 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

**建议一次条件批准下列甲、乙、丙，分项生效。** 仅准备，未占新号。完全保留 a01 失败、06 和 07 两路原件，08 未启动，原 B3、B4 定时交接暂停。拒绝或证据不齐时保全停点，不能用两颗代表三颗。[C005][C006][C007][C008][C009][C010]
## 甲　118 原双卡补 07，验收后一次接 08 [C005][C006][C007]
1. 拟用 DT-B1-CL1322-07-a01 和 DT-B1-CL1322-08-a01 两个新号，逐号预记。申请原端现场核准、限定部署、签发、一次无标签生产、逐窗写核与每颗一次原序独立全读，以及仅实际差异的本机独审。沿用原卡 UUID、权重和历史摘要、单样本、解释器、实载、精度和确定性约束，核同颗 B2 a02。两路和收货进程用实退，异常封号，不自动重试。[C010][C011][C012][C008][C013]
2. 07 的两个旧进程没有 end 和 result。申请接受证据损失，仅凭原启动、权重与实载、失败退出、逐窗同步提交及新旧合并后的独立全读裁定完整窗口，不伪造正常结束。重验两份整本日志摘要及完整原分配，按 UUID 取 1,580 和 1,469 窗的严格前缀。仅在原序、唯一、同源、文件身份、长度均成立时跳过，内容摘要在合并全读核验，任何差异停而不补旧窗。[C014][C015][C016][C017][C018][C019]
3. 原生索引每颗至多四次，规划、两路、独立收货各一次，逐路一次核权重。07 只取两路余下 1,349 和 1,460 窗，合计 1,521,051 动作。明确包括重读 2933、3151 两窗历史，3151 原残件隔离不拼，整窗 1,334 动作重做，其中至多 1,328 次前向重复。2933 已读历史，尚未开始前向。其余每缺窗只读一次历史。08 按原 5,858 窗、3,299,254 动作执行。06 无生产及重复收货。[C014][C008][C009][C020][C021][C016]
4. 重启沿用原种子、原卡和原路内次序，保留跨进程差异披露。优先核实随机分支与历史状态无关。若无旧状态可恢复，申请接受从缺窗起按原初始化取值，不能声称与假设不停机逐位相同。发现实际依赖前缀的模型状态、配置变化或可比性冲突即停，不回放旧窗推进状态。[C020][C022][C023][C024][C025][C026][C027][C028]
5. 07 全部新写入只到第二盘私有新根，包括票据、日志、缓存、临时件及两个工作进程的产物。第一盘不设新产物配额，旧根只读，核安全定位、系统健康和真实负载。该设计不修改旧 30 GB 判断或挂载权限。沿用第二盘 15 GB 保留、每阶段至少 0.512 GB 辅助量，再计未覆盖峰值、竞争、块和 inode。高频输入留原 NVMe，本次不迁研究输入。[C029][C030][C006][C007][C016][C017]
6. 每窗锁定全局编号、原行起点与行数、物理卡、来源号、分配摘要、根和文件摘要。旧件按各自原盘打开，新件只按新根打开，逐窗单选，无别名或回退。按 stream 第 47–66 行逐行核原序、物理键、姿态、六路 60 帧、六个原对数分数、有限性、首最大、窗口摘要和 EOF。07 共 5,858 窗与 3,299,254 行及退出均通过才接 08。[C019][C021][C017][C018][C016][C014]
## 乙　08 容量按现场选一次，原件不动 [C007][C006]
7. 预先编好两种落点。07 收货后重测，扣实际承诺和峰值。能整颗放下即留 118，优先第二盘，必要时仅 08 以两盘原 30 与 15 GB 保留分配完整窗口。若波动或容量不支持整颗，才启用下一条。不得运行中碰壁再切换方案。[C030][C029][C017][C009][C031][C032]
8. 仅 08 新产物可走私人 Lab Drive。每批连续整窗，两路共用至多 3 GB 圆整量，原双进程常驻，批界共同等待。第二盘先独占写核，另容纳至多 3.1 GB 的本地完整封包。沿用原精度、每行 5,845 字节，不截帧。逐批签入卡、环境、来源、序号、窗口位置、长度、偏移、逐件及整包摘要，单独加密鉴别，密钥留 118 原保管域。包与索引均须有恢复路径。[C006][C007][C029][C017]
9. 申请每批一次本地组包、一次本地核包、一次向独立私目录上传、一次远端重开逐件全读核验，记录实际退出与恢复映射，核验全部通过才逐件释放该批本地暂存和本地包。不动 06、07 或任何失败件。无压缩抵扣，不直接向挂载写实时窗口。每批前核足两侧空间，不确定则留件停号。118 对全部批次再做甲中唯一一次整颗收货。[C006][C007][C018][C017]
## 丙　只修正 B3 来源和后续证据衔接 [C033][C005][C007]
10. 决定书第 6 行限定两处原根。申请仅增加以上获准新根及已验收的 08 封包入口，118 按三颗真实来源读，06 认原收货，07 联结旧失败及新补窗收货，08 认新收货。调整两端来源摘要、入口校验与下游证据，B2 a02、原账与 CL1205 均保留。[C033][C034][C035][C036][C012]
11. 三颗独立收货、外层、同源与实载核齐，重新绑定真实来源、双端清单、容量、有效期与未用号后，才按已准 B3 每颗一次额外原序遍历，由 118 解封，另制前 30 帧交给 241。60 帧存储与 B3 目录、密钥、计次和签收分离。三颗双向验收后接已准 B4。原交接不重启，不增加 B3 次数，不含私表、切源、正控运行或评分。[C037][C033][C034][C035][C007]
## 条款与成本 [C010][C029]
原申请第 12 行规定“正式发令后异常或不明锁号，保留原件，不自动重试或续写。”原号继续执行此条。第 26 行限定原号和双根，以上申请覆盖新增号、源根与重复访问。补充说明第 559 行针对真值运行，本次未触及。查原申请、统一 B 方案、R3 和补充说明，未发现须改变科学分母、数值定义或评价规则的条款。[C010][C029][C030][C033][C038][C039]
依据 20:32:04 至 23:33:16 的已记动作速度，07 补齐与 08 分别约 2.72 与 5.90 小时墙时，双卡共约 17.23 卡时，另计核验与批间等待。若全量封包，08 一份原生净载荷约 19.284 GB，上传、独立重开、整颗收货、将来 B3 各需一遍，未实测 NAS 耗时。[C013][C008][C009][C040][C041][C018][C033]


```claims
C001 | sha | T5\cl1322_keyan10\OWNER_CL1322.txt | cd9951e4eeaf36916890d410d660411272f1e61f43a55ddd65e9731912045566
C002 | sha | T5\cl_mainline_next_after1320_20261217\NEXT_KEYAN10_AFTER_CL1320.md | 28662f469929ba47fc1938f5de26fb1745323492c7fb5f93879f24895b894d67
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1322_keyan10\OWNER_BREAK07.txt | fcf16a25fe924ee1960b4fcee0bd0cf400ac5003379d36f53496f15351de9527
C006 | sha | T5\cl1322_keyan10\OWNER_PARALLEL.txt | 830198c7a37c40eaaaf9f75bac9382a1ac9cfd3d2fa4ce4d5d2eb5d80da3919b
C007 | sha | T5\cl1322_keyan10\OWNER_STORAGE.txt | 109424d4b9003cf0637ac5d93a75e096d0cd4ea39c9c750974a77e5850a48dd3
C008 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_terminal01 | e57ed9be102358169cb26442527e25d64992ee6f640544ff54577f345e430cee
C009 | sha | T5\cl1322_keyan10\work\audit_r2.txt | 657d3ef9a9ef4266a4bf2b0ee8cfc217ba9e596891f4aa4f0c442436fa1477a6
C010 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C011 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\MANIFEST.B1 | 0ff830ded961471952a148495457f842ded9479114652290241253afd2f2df03
C012 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\RECONCILE_CL1315_DENSE.md | e2c10d4ef23056b38c4c620e6f2dd5cbc060604b8eab086f712853133b8b27d0
C013 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1318_admin01 | cf1116bf7f8a7cbcd01624b631cd0f23aa1e5e69be87720c8430f2f0c2104d50
C014 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_break01 | 09b39975a96b20933b4135a204809f4e02cfd836933297a9c50fe8ccd3a1e593
C015 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\break07.sh | d7b5385936c836c01c027c517749c694b70c02803ea2df1bd53fe9f8d8bbda93
C016 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\control.py | b916b20cc4ea3081c828b5d3d6d58d5fd2d83413ba14d12e82bb50af49368a3e
C017 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\storage.py | 6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8
C018 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\stream.py | d62f44af4ae979e129f93975d45523364a1d1f66a58995907a180e4d7a50d666
C019 | sha | T5\cl1322_keyan10\plan07.py | c632f934654941521dd3d8ba9ffeac75cffaeb92bf567501da73d164a97fcd59
C020 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\b12.py | 77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411
C021 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\site118.py | d1148dc6e74a44a1062eff644ab3c0d8bfdb5a37e2267d892dce3892d4838499
C022 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C023 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\native\utils.py | a0ea9e5e252b1071388a568f0d97a06981cc7642da7209d27bf9695d4ca122b9
C024 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
C025 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\densetnt.yaml | b441206f7d45ec9c4158bd74f349c678b64a4ee8660c29f3809cbade8b53737d
C026 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\womd_dense.py | 77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09
C027 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_survey118_04.txt | 7290a5e6c9d8cd8c7636c5ceee64d8625f5f739488109f9217cf93da93e37429
C028 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_survey118_05.txt | a50a76a67a9edb25ad473e3f304219e1167833f5346de381f38343cd8e865de8
C029 | sha | T5\cl1306_keyan10\APPLICATIONS_CL1306_r2.md | 14bef71e2570765a37fc8279ea17eaf363b4a718ec1ccb6da63b9f18f9d2c98e
C030 | sha | T5\cl1307_keyan10\OWNER_CL1307.txt | 0e6acc4b40dff48b3f22d258f4c2d7f690867bd9b3dcdda2ceeb1f3559bc3d1b
C031 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_nas01 | 4159d4b2ff8b1729ac88d25a89734062f3ca50587ab7f4aeba1ed9710db48c17
C032 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cl1322_nas_admin\remote.txt | 12cddfa148a133a12b106aad56d1b93523f2d2adc39648301351d0aecca4633b
C033 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\DECISIONS.txt | 0a518eee7b43fb6cb351eba25ac4d0b1c415a37825dba0081837bc84bc0d082d
C034 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\AB\bridge\origin.py | 2873e3a08ccb307328e2b990359eb58d81da197db349fa3c692d9153d8d01cdc
C035 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\AB\bridge\transfer.py | b795514636adff81a49ae1cb478c046c1e1bda73a4bd842a3b13155de799a88f
C036 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\AB\bridge\admission.py | 59ea64a0d3574b02a602c4741864679e6f1fe774785b973cef4d0f065cd0c70e
C037 | sha | T5\cl1319_keyan10\B3_PLAN.txt | 6be6c02de0f3e1036f3feb5e1c33168160f970cfb282dbb38a8788261e91c988
C038 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C039 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C040 | sha | T5\cl1322_keyan10\work\audit_r2.py | 40e34f8d3d824663390ada11a4da23c0a07fdd935ebdfb5cd90be0cb7fa448b3
C041 | sha | T5\cl1322_keyan10\work\boundary.py | 3697e7928e81b7cfd9342f13d14b598c827f3c1298a9d87aacbfcf92c0086906
```
