# 科研（11）　单行交还的增补验收计划

Tier 1 - 错认回执或自动明示会使受限信息误交。只在本机用合成管道核验。本页与初版合读，替代人工录号及自动消失的交接设计，保留原件及原判据 [C01][C22][C27][N01]。
Action: none

## 第 0 步

原便条、相邻 _2 回执及填时后摘要与末行已核，原转发第八至九行指回同一件，未发现相反材料 [C01][C02][C10][C11][C27][C28][C29]。原人工录号分支和旧显示件均不用于新交接，取行和加密模板保持原字节 [C17][C18][C19][C21][C30][C31][C32]。前次计划、文证、合成取行与保管原验收保留 [C20][C22][C23][C24][C25][C26]。

## 增补验收

| 目标和来源 | 核对脚本和 SHA-256 | 必须通过 | 各次只改一处，必须拒 |
|---|---|---|---|
| 原管道回传、真实格式及双流对应，原包装器的 main 及便条 L14–18 [C01][C04][C30] | synthetic_r2.py d99f35a5b6e124a8031a6cb69cfc606da6849cb01cce3f8b0cbb45dfc840abf1 [C33] | 由同次尾行取号，核全套字段、主机、原请求、回读、空错误、双流摘要和两级正常退出，保留行政白名单 [C30][C33] | 号、主机、返回值含超时和布尔、请求、时序、额外字段、双流、尾行、密文长度各自错位 [C30][C33] |
| 先独立核退，明文只在本人操作后提供。便条 L17–18 及本轮补充 [C01][C27][N01] | synthetic_r2.py d99f35a5b6e124a8031a6cb69cfc606da6849cb01cce3f8b0cbb45dfc840abf1 [C33] | 替身从隐藏到遮住。关闭不取行，或点击后读管道一次、画行、关闭清空 [C31][C33] | 错时点击、活动桌面丢失、重复点击及关闭后取行 [C31][C33] |
| 同一保管进程全程连通，无人工输入。便条 L17 及原保管计划 [C01][C22][N01] | owner_r2.ps1 e6ca0902ce3d332047fb56c9acefa523b130cb0da3e63cb08ef5630eaa072ebf 的 Fixture 模式 [C32] | 两个本机子进程模拟原站和显示端。原验收同款密文与原字段逐字对应，先核行政再允许点击，关闭后真退 [C17][C20][C32][C33] | 复用原单处坏密文必拒，另在上一行核混入第二次点击必拒，均不对真实实例试错 [C21][C26][C31][C33] |

先核本计划及回执，随后在本目录用 python -IB -X utf8 synthetic_r2.py --audit，再以 PowerShell 7 的 -NoProfile -NonInteractive -File owner_r2.ps1 -Mode Fixture -ReviewedSha 和表内入口摘要执行。仅生成独占的测试公件 records/fixture_public_r2.der，模拟日志仅在内存。实际原口、实件、正式公钥和可见界面均不启用 [C30][C31][C32][C33][N01]。

## 前提及破坏性命令扫描

- 初版身份和格式证据、工具、旧接口与结果按初版清单逐行合读。新增前提为转发与当时控制台观察、管道和本机环境件。控制台活动、账户匹配及原占位未见，不能核实实际观看者身份 [C03][C04][C12][C13][C22][C27][C28][C29][C30][C31][C32][C33][C34][C35]。
- 工具为本机编辑器、原文证核对和 Codex 自身记录扫描。原始底单覆盖 97542–97904 共 45 条调用。97661、97670、97706 是禁词匹配材料或文字说明，97812 是内存数组切片。路径补记原模板、原核验工具所读本清单和初版测试公件。新计划及其核验、更新测试和结果在后续底单补记。本轮未接站，无服务器命令、查缺目录或破坏性操作 [C05][C06][C14][C15][C16][C22][C36][N01]。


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
C22 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\PLAN_DONOR_OWNER_PC_20261226.md | 121b3068897582dce1b2d772a33b4427e87e255aea6809726052b9f9b6bb36dc
C23 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\CLAIMS_PLAN_DONOR_OWNER_PC_20261226.txt | 804a70442ee03024c5e3ba1e35f432dc361e85ae0879bbfcf343864a9914c829
C24 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\plan_gate.txt | a10285b71f3466f162108d29f8b4c4df3de78fc8b7bc7061f6635544a36b159a
C25 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\synthetic.txt | d0de2a65e5bedc50d79c5361931515e9a271b56458f85c07969329053549adc2
C26 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\fixture.txt | ce88d77f56a9fccce335d500fd95e9685385d8762e028f932e969f9edaaae63f
C27 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_DONOR_TRANSFERRAL_20261226.txt | c1ddaf679c00cd1e21f35595dba804ab0eb03c24c323c9d2b4fd59673a3b0bac
C28 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\transfer_zero.py | 04ff2cb32110c13cee3e6b2ae877b1f581eadc54443bcff2bce19381803f6700
C29 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\transfer_zero.txt | 49ba9c67bf3e5414bf985ef3872cba3376f7721701adc418a17fa29abcc6e6fc
C30 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\bridge_r2.py | 9a3e90f0d974ef496142c5b61ebe04c9778bcc5d95a3b2ddf91add51132097bd
C31 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\display_r2.py | 4cd79de2c501512a8a0c56ff575649fc8ce5a0bbf6c835da7973e7b9bd92512c
C32 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\owner_r2.ps1 | e6ca0902ce3d332047fb56c9acefa523b130cb0da3e63cb08ef5630eaa072ebf
C33 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\synthetic_r2.py | d99f35a5b6e124a8031a6cb69cfc606da6849cb01cce3f8b0cbb45dfc840abf1
C34 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\environment_r2.ps1 | 151485fe800281a086beb749825de933b9c72620c4186edd86f2183908046fbe
C35 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\environment_r2.txt | 3fd24904efa16b3feaf0d70e5656ad43f9363e3c8d8c2c0d39e287da3eb89a83
C36 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\scan_pre_r2.txt | cdef2be3b33fdc0ee7180f0d723c6e28faa732da96cd9fcb729584135b331d64
N01 | nocode | 本次工程范围和仅供独立审阅的交接条件
```
