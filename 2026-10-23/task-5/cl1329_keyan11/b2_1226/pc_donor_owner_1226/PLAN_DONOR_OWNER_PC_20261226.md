# 科研（11）　原表单行的本机合成验收计划

Tier 1 - 错行或多带内容会污染既有审计并泄露受限信息。本单先核本机替身，真实取回留待核定 [C01][N01]。
Action: none

## 第 0 步

派发便条及末尾 _2 旁证的原件摘要、正文填时后摘要、末行均符，旧回执不采用 [C01][C02][C10][C11]。按原甲部 L70、72、103、586–599、638、748–749、814–817、830–832 与便条所引两条行政原文对照，原程序将该模型的目标行写入受限文件，输出完整文件的身份，不可由此断言已核目标行本身。原 SSH 包装器持久化并回显双流。未见与本次派发理由矛盾的证据 [C03][C04][C12][C13]。

## 验收计划

候选只处理一份固定文件。所有合成案均用内存替身和测试公钥，原件未作为输入。下表程序在本目录，运行前固定本页及各件摘要 [C17][C18][C19][C20][C21]。

| 原要求及依据 | 检查脚本、SHA-256 | 正例 | 每次一处错，须拒 |
|---|---|---|---|
| 原件身份与同一缓冲。便条 L14、原程序 L594–599 [C01][C03] | synthetic.py 6d546c1294dfed0e8a9d8890e880df274070b58d9e3e178ec0b10b6ab91494e7 [C20] | 内存模拟普通文件、属主、权限 0600、16937 字节、单链接，打开一次读一次，摘要通过才按同一缓冲取行 [C17] | 分别错权限、属主、类型、链接数、长度、摘要或打开前后身份 [C20] |
| 精确目标、支持、原样字段。便条 L15–18，原程序 L814–817、830–832 [C01][C03] | synthetic.py 6d546c1294dfed0e8a9d8890e880df274070b58d9e3e178ec0b10b6ab91494e7 [C20] | 全窗与可换窗共存，全部窗支持头均为 n=5858，完整目标行唯一。两字段的负号、尾零、指数、区间分隔及原有 NA 原样保留 [C17][C20] | 单独错范围、重复、前缀冲突、错臂、额外字段、畸形、支持错数、多位或缺失 [C20] |
| 原审计与单行保管。便条 L17–18 [C01][C04] | owner.ps1 f1163a95c76a03e62b6e64db4a97a86ea8ab0ca1e203a4e3db4bb05754f76c13 的 Fixture 模式 [C21] | 本机测试公钥，合成端同一加密方法，PC 验固定长度与密文回读，原样比对留布尔，测试不显示 [C17][C19][C20][C21] | 单改密文一位、行政返回、请求摘要、双流之一、主机或编号均须停止 [C21] |

顺序为本机 python -IB -X utf8 synthetic.py --fixture-only，再由独立 PowerShell 7 进程以 -NoProfile -NonInteractive -File owner.ps1 -Mode Fixture 做一次合成。测试用公件 records/fixture_public.der 独占新建。测试不走 SSH，不打开显示窗。无真实钥、正式请求、部署、实件读取或权限改动 [C17][C18][C19][C20][C21]。

## 前提文件和命令扫描

- 前提逐行见上表。站点脚本为模板 [C18]，使用固定源码 [C17]。本地显示件 [C19] 只为待核通道。背景为上一轮甲部程序审阅。工具为本机两项研究规范、PowerShell、Python、编辑器、原文核对 [C10][C11][C12][C13] 及原 v6 [C05][C06][C16]。只比便条 C04、C05 所引的原行政行，不追读原结果 [C01][C13]。
- 本线程 Codex 自扫工具和原样底单 [C14][C15]。覆盖 97542–97700，18 条调用。97661 和 97670 命中的是拒词正则和通道说明。路径展开补录原 item4_run_03.sh 的前段源文、PC 环境与库位置探测、模板和本机新件。截点后本计划及其核验记录、合成结果与交付时自扫另列。无服务器读数、查缺目录或破坏性动作 [C15][N01]。
- 仅准备方案。本人私密交接方式须经统筹核定。原会话有持久化记录，不能借聊天或工具明文转交。站点依赖、控制台身份与私密桌面无法由本机造数自证 [C01][C04][C14][C21][N01]。

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_DENSETNT_DONOR_ROW_20261226.md | 57e782a9a4e599e598b2305843a80ccb802b9fbe691fd5722fddc9d5839f6a44
C02 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_DENSETNT_DONOR_ROW_20261226_2.txt | 6cf5bbbaca668bd3f28220a5ac9071be3639e6c3273a68e7f3db71c2a1d3dfcc
C03 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C05 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C06 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C10 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\donor_zero.py | 2ed6805aeef012a8e4a7257ba02260631de9b4b27fa45ead16051f30145862cd
C11 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\donor_zero.txt | 95032c554dc6b4b12251c0ecf353ec76f1df5692f57d341a4a455db30352ca19
C12 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\premises.py | da5c71e55026ed377b9f6f7eef43e173e697141d51b1e1fbaba97eb86d8406fb
C13 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\premises.txt | f35173354a7383f0b0c59a114bfd9cc729c2dcaeef1c34b6b185df950cb6b70f
C14 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\scan_donor.py | c8dc2427d64a262011c157804fda001c70cf9e9d515aa159e8252d7be007a9d1
C15 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\scan_before.txt | 049ec515f93445e3f79103ddc4842e2e5729a454a67da642094d4ce6b254026f
C16 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\paper_v6.py | 6471ea7729c5b80451c2499c4b10e3b95006103e27642958be7d21025aae3e7c
C17 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\row241.py | db13910ba8bcaa6994c7796a8594d521930ed0ecd0a02a027225d5d3ccee9906
C18 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\request.sh.in | dfba735f9045777296f77e81d3420174291b8bc3eb662aad274249c7927368b3
C19 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\display.py | ad5cf6183ebeef04031490dcd260b430d792d6b2f40c45e396a4a3a8dcd7a2c8
C20 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\synthetic.py | 6d546c1294dfed0e8a9d8890e880df274070b58d9e3e178ec0b10b6ab91494e7
C21 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\owner.ps1 | f1163a95c76a03e62b6e64db4a97a86ea8ab0ca1e203a4e3db4bb05754f76c13
N01 | nocode | 本次工程范围和仅供独立审阅的交接条件
```
