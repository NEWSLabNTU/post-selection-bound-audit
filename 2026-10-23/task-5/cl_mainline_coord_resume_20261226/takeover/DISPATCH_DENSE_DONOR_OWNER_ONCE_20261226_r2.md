# 科研（11）原保管端一次交还 DenseTNT 全部窗借菜单行 [C02][C04][C19]

Tier 2 - 只读已算汇总，错取或外流不能靠重算挽回。原件留在原域，取回与本人查看分开，一次性占用后遇异常保留原证并停止 [C02][C05][C19][N01]。
Action: read-only
台北 2026-12-26 22:08。负责人本人转发的正文和摘要是此笔授权。按便条第 1 节和原意见，先核第四格缺行的原因。原程序第 70、581 至 599、814 至 832 行表明同一程序已算四格，将这一格另写受限文件。原记录又给出整件身份和权限。这个缺口由保管分流解释，无须加实验。原转发只给一次单行，不给整表或其他用途 [C02][C04][C05][C06][C19][C71][C72]。

## 执行条件与交接 [C02][C19][C45][N01]

1. 科研（11）收到本件并由统筹明确交出 241 独占短时段后执行。先核相邻回执、全部绑定、未撤回、无并发，以及活动本人本机会话、未有正式请求、预记或收件。旧人工录号和旧显示件不用。取行模板与初版合成保持原字节，沿增补计划的自动接号与遮罩。初版合成和增补两项均有原输出，只证明指定替身，不推定真实界面或原机依赖已通过 [C02][C04][C19][C31][C33][C34][C35][C36][C37][C38][C39][C40][C41][C42][C43][C44][C45][C46][C47][C48][C49][N01]。
2. 限 PowerShell 7 的 -NoProfile -NonInteractive -File owner_r2.ps1 -Mode Once -ReviewedSha 后接 [C35] 原完整摘要，一次。仅在原账户本机启动受托进程，先立隐藏窗口。按原件排他预记和生成一次公钥，模板仅替换唯一公钥位，逐字读回。原包装器按现有审计走原主机一次，120 秒，原命令首句仅取帮助丢弃，禁卡禁 core。同一站端进程先以假消息自验公钥封装，后核原路径、权限 0600、属主、普通文件、大小 16937 和同描述符前后身份，整件一次进内存，先比原 SHA，再按批准前缀只取唯一行的 diff 和 A95，并仅核同文件全部窗支持 5858。不得另读、另取行值、碰真值、重算、改权限、另存原件或在站上写入 [C02][C06][C17][C31][C34][C35][C36][C37][C39][C71][C72][N01]。
3. 原包装器原号审计不变，流里只准行政字段和定长密文，不留密钥或单行明文摘要。核同一管道的原号、请求、原双流、实际元信息和退出，错误流须空。只在取回后显示遮罩；本人主动点显示、仍在同一控制台才呈现单行。关窗结束，不截图、不复制、不记录明文，不代点。仅凭行政收件即还 241，不为等本人占机。回统筹只报是否取到、行数、摘要是否相符和已还时段，不含数、方向、明文指纹或该行副本，不向其他会话转交。任何拒绝、超时、状态矛盾、交付异常或身份不明即停报，保留原件，不补发 [C02][C17][C35][C36][C37][C39][C45][C47][C48][N01]。

本件取代未交的初稿。初稿访问范围通过，版本检查要求说明四处新旧分工，见首次输出 [C73]。补齐如下，执行脚本、目的、条件、权限和预期不改 [C35][C36][C37][C45][N01]。
SUPERSEDED-OK synthetic.py [C33] 提供 [C38] 导入的造数和取行工具，同时是 [C35] 绑定依赖；增补管道核验由 [C38] 完成。
SUPERSEDED-OK PLAN_DONOR_OWNER_PC_20261226.md [C40] 保留原取行判据；交还方式按增补 [C45]，不采人工路径。
SUPERSEDED-OK synthetic.txt [C42] 只证初版取行和唯一模板，自动回执与遮罩按 [C47]。
SUPERSEDED-OK fixture.txt [C43] 仅为原保管测试的历史依据，正式接口仅依新版 [C35][C48]。
SUPERSEDED-OK ssh_log.py 沿用原审计口 [C17]，另一任务的 [C29] 不用。

```access
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # ssh_log.py L11-12 guard constant only, L40-59 logs locally [C17][N01]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # ssh_log.py L11-12 guard constant only, L40-59 logs locally [C17][N01]
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | pc | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226
WRITE | pc | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\request.sh
WRITE | pc | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records
RUN | pc | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\owner_r2.ps1
RUN | pc | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\bridge_r2.py
RUN | pc | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\display_r2.py
RUN | pc | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\transfer_zero.py
RUN | 241 | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\request.sh.in
READ | 241 | /home/thsxw/cl1329_b2_01/item4run03/out/densetnt/item4_densetnt.txt
NOWRITE | 241 | /home/thsxw/cl1329_b2_01/item4run03/out/densetnt/item4_densetnt.txt # only O_RDONLY in once, writes to pipes only [C31][C34]
READ | 241 | /usr/bin/env
READ | 241 | /usr/bin/python3
READ | 241 | /usr/bin/openssl
READ | 241 | /dev/fd/ # own public-key pipe only [C34]
```

```claims
C02 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_DENSETNT_DONOR_ROW_20261226.md | 57e782a9a4e599e598b2305843a80ccb802b9fbe691fd5722fddc9d5839f6a44
C04 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_DENSETNT_DONOR_ROW_20261226_2.txt | 6cf5bbbaca668bd3f28220a5ac9071be3639e6c3273a68e7f3db71c2a1d3dfcc
C05 | sha | T5\cl_mainline_owner_20261226\OWNER_CLAIM_DENSETNT_ROW_AND_MTR_ROW_2142_20261226.txt | b487d69bb9f3bfb0375aff466fbc36ac4c3b4a1e9b37c94ae39bb5f28a6fd7b6
C06 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C17 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_DONOR_TRANSFERRAL_20261226.txt | c1ddaf679c00cd1e21f35595dba804ab0eb03c24c323c9d2b4fd59673a3b0bac
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log_cl447_s15.py | f899ef3f25e8886589de4f9c46bcf314e0f6d0c2ed6e34c6cc74233a57cec5bc
C31 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\row241.py | db13910ba8bcaa6994c7796a8594d521930ed0ecd0a02a027225d5d3ccee9906
C33 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\synthetic.py | 6d546c1294dfed0e8a9d8890e880df274070b58d9e3e178ec0b10b6ab91494e7
C34 | exec | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\request.sh.in | dfba735f9045777296f77e81d3420174291b8bc3eb662aad274249c7927368b3
C35 | exec | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\owner_r2.ps1 | e6ca0902ce3d332047fb56c9acefa523b130cb0da3e63cb08ef5630eaa072ebf
C36 | exec | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\bridge_r2.py | 9a3e90f0d974ef496142c5b61ebe04c9778bcc5d95a3b2ddf91add51132097bd
C37 | exec | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\display_r2.py | 4cd79de2c501512a8a0c56ff575649fc8ce5a0bbf6c835da7973e7b9bd92512c
C38 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\synthetic_r2.py | d99f35a5b6e124a8031a6cb69cfc606da6849cb01cce3f8b0cbb45dfc840abf1
C39 | exec | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\transfer_zero.py | 04ff2cb32110c13cee3e6b2ae877b1f581eadc54443bcff2bce19381803f6700
C40 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\PLAN_DONOR_OWNER_PC_20261226.md | 121b3068897582dce1b2d772a33b4427e87e255aea6809726052b9f9b6bb36dc
C41 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\CLAIMS_PLAN_DONOR_OWNER_PC_20261226.txt | 804a70442ee03024c5e3ba1e35f432dc361e85ae0879bbfcf343864a9914c829
C42 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\synthetic.txt | d0de2a65e5bedc50d79c5361931515e9a271b56458f85c07969329053549adc2
C43 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\fixture.txt | ce88d77f56a9fccce335d500fd95e9685385d8762e028f932e969f9edaaae63f
C44 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\environment_r2.txt | 3fd24904efa16b3feaf0d70e5656ad43f9363e3c8d8c2c0d39e287da3eb89a83
C45 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\PLAN_DONOR_OWNER_PC_20261226_R2.md | 65743a408f9848f9dca036ced79e49a3df6b192eeac948d6195e456f5fe0cab0
C46 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\CLAIMS_PLAN_DONOR_OWNER_PC_20261226_R2.txt | 11c20d5a299d37275532e7bbae26cd39df8201723ee3d8bce194f37130c5628e
C47 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\synthetic_r2.txt | 9348601b6ec48ddf16b6dd0460fbb09614305013cd29cb2e5c33508e34e8101f
C48 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\fixture_r2.txt | 46a25c308fd96746b109fb0ffb2276a0b93e5794c4715302e165aba419725f50
C49 | sha | T5\cl1329_keyan11\b2_1226\pc_donor_owner_1226\records\transfer_zero.txt | 49ba9c67bf3e5414bf985ef3872cba3376f7721701adc418a17fa29abcc6e6fc
C71 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 569 | contains "sha256 1a86f225e609a3dd1bf6a1971b7aac9803495f63fd141ab35a54540dfbce28ec"
C72 | line | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 572 | contains "F /home/thsxw/cl1329_b2_01/item4run03/out/densetnt/item4_densetnt.txt 600 16937"
C73 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\draft_one_owner_access_20261226.txt | 468f25ea65efe230d716e44209e66c9d8b68f8913565558fb9eafd7d0b2f37d4
N01 | nocode | 仅依已转发的一次授权安排工程与交还，不另增数据权限。第 0 步照核对纪律执行。
```
