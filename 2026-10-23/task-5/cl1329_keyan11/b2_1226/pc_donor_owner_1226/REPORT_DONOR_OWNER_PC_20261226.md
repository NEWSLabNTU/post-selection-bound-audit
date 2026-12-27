# 科研（11）　DenseTNT 全部窗单行保管与交还准备

Tier 1 - 取错行或回传范围过大会破坏原保管约束。新版入口已通过本机合成，未取回原行。等统筹核定原岗独占槽 [C01][C40][C41][C42][N01]。
Action: none

## 第 0 步

负责人转发 L8–9 与正式便条同名同摘要 [C01][C27][C29]。仅采便条的 _2 旁证，核过原字节、填时后摘要和末行 PASS。原甲部写表源文、指定两条行政记录和原口双流留档方式与派发理由相合，未发现相反证据 [C01][C02][C03][C04][C10][C11][C12][C13][C27][C28][C29]。

## 一　核定对象和顺序

1. 只提请核定 owner_r2.ps1 入口。它替代旧人工录号和限时显示。初版保管测试及原只读模板保留。正式运行须先有独占、未用、无在途、未撤回、本人私有桌面和统筹对本清单的核定。入口摘要参数只核版本 [C19][C21][C22][C27][C30][C31][C32][C37][N01]。
2. 拟由原岗在任务根执行一条命令，无须本人输入命令、编号或摘要。下列仅作核稿，未执行 Once。须保持本机查看进程存活直至关闭，不能把清单核验当作发令 [C32][C35][C42][N01]。

```text
pwsh.exe -NoProfile -NonInteractive -File cl1329_keyan11/b2_1226/pc_donor_owner_1226/owner_r2.ps1 -Mode Once -ReviewedSha e6ca0902ce3d332047fb56c9acefa523b130cb0da3e63cb08ef5630eaa072ebf  # [C32]
```

3. 入口校验自身及七件，先等本机隐藏窗口就绪，独占 records/attempt_r2.txt。公钥临时生成，除 request.sh.in 的单个公钥槽外字节不变。新建 request.sh，原岗同进程独算动态请求摘要。实际请求摘要在正式取回前尚不存在，本次交模板及替换规则供核定 [C17][C18][C28][C30][C31][C32][C35][C40]。
4. 原包装器 ssh_log.py、10.4.42.241、--script 指向上述正式请求、--timeout 120。由保管入口经本机子进程使用原包装器一次，不绕过它的守卫、编号、索引和双流记录。首句仅设备帮助，禁卡、禁 core，不改原文件 [C04][C18][C30][C32]。
5. 原程序 L70、72、103、586–599、638、748–749、799–801、814–817、830–832 和便条 L14–18 确定口径 [C01][C03][C13]。只读指定路径，核普通单链接、属主、0600、16937 字节和读前后身份。一次读取的同一缓冲先核全文件 SHA-256，再核目标前缀唯一、完整行 I4_SMINUS DenseTNT all Sdonor|F0 和同文件 I4_Q DenseTNT all 的支持头存在且均为 n=5858。仅取 diff 和 A95 原字串，不取其他量、不作重算 [C01][C03][C13][C17][C18][C25]。
6. 站端先用公钥试封装，再读。将原字段置于定长容器，用 RSA-OAEP SHA-256 加密。原双流只允许行政头带定长密文、错误流为空。回读编号来自同次包装器正常退出后的尾行。只读本号 meta.json、request.txt、stdout.txt、stderr.txt，核原号、主机、时序、内外正常退出、请求文本换行、原请求及双流摘要和同管道密文。原口外层返回码不能单独证明成功 [C04][C17][C18][C30][C32][C40]。
7. 两级核退且完成本机管道核验后，独占 records/received_r2.json，仅存原口行政身份、时间、请求与回执摘要、退出、行数和原件摘要相符标记。出现 RETRIEVED 再交还槽，回统筹限取到与否、行数和摘要是否相符。等待本人期间不占站。若有异常保留原号和原件、停报，不再发。未到达这个状态不能推断未耗次 [C01][C30][C32][N01]。
8. 取回与查看分开。提示为“DenseTNT 全部窗 S 减借菜单（mm）”，默认遮住。本人点“显示”时再核活动桌面，走匿名管道只交原两字段一行。没有等待点击的倒计时。未点即关则不解密，点后即释放密钥，关闭清空窗口并退出。关闭本身不证明本人已阅。聊天、正式行政交还及本机核对记录均不应出现明文或方向 [C01][C28][C31][C32][C40][C41][N01]。

## 二　预定验收与结果

正例、每次单处错误的反例、来源及检查脚本完整摘要按两页预定计划合读，均先经原文证核验，再作对应合成，脚本前后摘要相同 [C22][C23][C24][C25][C26][C37][C38][C39][C40][C41]。

| 核对范围 | 原始输出与结论 |
|---|---|
| 取行与单一缓冲 | records/synthetic.txt，28 项相符。含错误支持、重复、错臂、身份改变、读数和模板边界 [C17][C18][C20][C25] |
| 密文保管 | records/fixture.txt，14 项相符。合成行逐字回读、坏密文与错行政绑定按预期拒绝 [C21][C26] |
| 自动接回与显示次序 | records/synthetic_r2.txt，33 项相符。含错号、布尔返回、超时、双流错位、重复尾行、未点关闭和重复点击 [C30][C31][C33][C40] |
| 新入口与两个独立替身子进程 | records/fixture_r2.txt，17 项相符。先取回后遮罩，经点击才交原字段，核显示端退出。未开可见窗口 [C32][C33][C41] |

本机观察到活动控制台、对应账户、交互环境及三个拟用正式路径未占。未核真实站点的解释器、OpenSSL、继承描述符或目标文件现况。合成用 Windows 测试公件替代站端描述符，按原包装器格式合成内存日志，未调用真实包装器，未测试实际界面。代码不能证明观看者身份，不能防止旁观、录屏，也不保证托管内存物理擦除。若不能保证本人私密交接，发前停止 [C13][C17][C20][C28][C29][C30][C31][C32][C33][C34][C35][C40][C41][N01]。

## 三　前提文件和破坏性命令扫描

- 前提按上文逐项标注。便条、有效旁证、甲部源码、指定原行政行、原包装器、转发及核对记录支撑第 0 步和第一节。第二节原始输出与两份预定计划绑定。旧录号及旧显示源码作背景，不作为新版入口。原行政引文只用便条所列行和本机定点比对，不追读整表 [C01][C02][C03][C04][C11][C13][C19][C21][C22][C27][C29][C37]。
- 工具为两项研究规范、本机 PowerShell、Python、编辑器、Windows OpenSSL、Codex 自扫和原文证工具。测试公件仅供各自一次合成，均无真实密钥。文证程序按自身设计读取所引本机文件 [C05][C06][C10][C12][C14][C16][C20][C21][C28][C32][C33][C34][C42]。
- 本线程自扫原样附 records/scan_after.txt，覆盖 97542–97949 的 51 条调用。前两次底单保留。97661、97670、97706 命中拒词表或通道文字，97812 是内存切片。补记工具展开的本目录源码、两份计划和回执、records 下测试公件与各输出。截点后限本报告编写、文证规则查阅、校验、相邻回执和 records/report_gate.txt。无真实服务器命令、查缺目录或破坏性操作 [C14][C15][C16][C36][C42][N01]。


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
C37 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\PLAN_DONOR_OWNER_PC_20261226_R2.md | 65743a408f9848f9dca036ced79e49a3df6b192eeac948d6195e456f5fe0cab0
C38 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\CLAIMS_PLAN_DONOR_OWNER_PC_20261226_R2.txt | 11c20d5a299d37275532e7bbae26cd39df8201723ee3d8bce194f37130c5628e
C39 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\plan_r2_gate.txt | ac13283f90f3eefbb73b81e601587666179ed260fdc7b04aee9705fbc6c63362
C40 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\synthetic_r2.txt | 9348601b6ec48ddf16b6dd0460fbb09614305013cd29cb2e5c33508e34e8101f
C41 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\fixture_r2.txt | 46a25c308fd96746b109fb0ffb2276a0b93e5794c4715302e165aba419725f50
C42 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\scan_after.txt | 8f90a29371e59bc075cee2bc9917564eed3dea0a6851fd5b1d56aabd8b6d486f
N01 | nocode | 本次工程范围和仅供独立审阅的交接条件
```
