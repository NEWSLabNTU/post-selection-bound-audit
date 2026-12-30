# Wayformer WOMD 第 3 项　本机受限收件审查稿

Tier 1 - 现成汇总必须由原岗独享。原口落盘条件不满足，保持暂停。本件只交可审差异和纯内存替身 [C1][C3][C5][C25][C29]。
Action: none

## 0　原单与停点

两单和各自回执已对照字节与末行。前单 21 项、新单 12 项逐行匹配回执文字。原单执行件三项另核，新单十份点名原件另核，其内部 C13、C27 只对回执文字。没有发现与本次派发理由相矛盾的实证。原第 1 项和通信单已经停止。本轮无现场访问、占号、原收件、既有权限改动或旧件重发。没有确认通信恢复或接到新独占时段 [C1][C2][C3][C4][C5][C20][C21][C22][C30][C32]。

## 1　原岗与实发缺口

第 3 项仅限原有汇总。原线程与原执行身份声明、原收件脚本、主机和账户约定、本人原答均匹配。历史摘要没有给旧接收版本或五路独立身份补证。正式受理仍要由原岗按 C10 在原域先核原安装、计划、提交及实际五路退出，核到同一来源才按原限列两件至多各一次。本件不改变范围，不接旧程序，不重开第 1 项 [C3][C5][C8][C9][C10][C11][C12][C13][C18][C19]。

C5 第 29–31 行显示日志目录归当前用户、继承开启，Users 与 Authenticated Users 有可继承读取，后者还允许变更。这里只证权限风险，未见实际泄露证据。C8 第 40–43、53–58 行会普通建件、写两流和完整元数据、向共享索引追加两流摘要并回显。只屏蔽回显仍留两处风险。C6 的其他目录决定没有授权改变本口。C15 只取目录自身权限，本次新单沿用该原证 [C1][C5][C6][C8][C15][C16][C17][C22]。

## 2　只供独审的最小差异与受理次序

C25 仅描述原包装本项受限分支，不能将差异直接套到共享原件。不得另建发令口。C24 从原件生成差异，保留原第 1–39、44–52 行及唯一通道调用，原主机认证、账户、请求、超时、两流、内退及元信息构造不变。新分支无普通落盘回退。原包装与原限列请求均未改。若未来采用，须由统筹独审新口实际字节及索引兼容性，原摘要的放行不自动覆盖差异 [C1][C3][C8][C10][C23][C24][C25][C26]。

- 原岗外层独立核真实新交槽、确认通信恢复、无撤回、未用、身份、受限方式与当次准用字节。原指令的绝对路径与参数由外层固定。C23 第 96 行 outer 的 run 只允许原调用，discard 固定为标准空设备，三流不回显，真实外退单独保留。C25 的 trusted_original_context_38 在稿内故意未接入。本机替身的字段和布尔值不得作授权来源 [C1][C3][C23][C25][C28]。
- 同一排他时段内，由原包装按原目录数加一，独立核发行号、同号及在途。既有号不要求连续。只在原岗实核后排他登记，原命名独占新建。核本次之外的原计数与占号、子项身份和权限，核授权仍有效才在同一锁内一次记用。此后任何中断均留原号，不复发。未交槽不得预演真实编号 [C1][C3][C8][C23][C27][C29]。
- 原端实现 reserve_new 时，由原用户令牌独立核本人 SID。限定支持持久 ACL 的本机卷，先固定可信父目录、原请求和包装字节，排除重解析、替换及无关主体删除子项风险。以核过的父句柄逐级相对独占创建，创建参数直接携带当前用户为属主且禁继承的安全描述符。目录仅本人完全控制并标明子目录和文件继承，五个新文件各自显式仅本人完全控制。禁止先普通创建再收紧。已有同名、缺保护、额外 ACE、重解析、硬链或句柄漂移均停 [C1][C5][C6][C23][C25]。
- 原端须从同一组实际句柄读取属主、完整 DACL、卷及文件身份、链接数和实际父路径。保持不继承、不与外部共享写删的句柄，交班从原父保留的句柄或等效受核的同一对象读回。新文件均须在通道前为空并核符，先写受保护请求，原流按字节保留。不得在普通位置做临时文件、管道副本、异常文本或摘要日志。权限在途中变化立即停。单项写入失败只保留已成证据和仍安全可记录的原退，不能认作完整接收 [C1][C23][C25][C27][C29]。
- 完整原索引行进本号受保护目录，普通索引只追加 n、host、start、end、rc，均由原包装直接生成，含超时原义。普通行无正文及任何摘要。原端仅核本次追加位置与同号受限元数据，不能扫描或读取旧行。若消费者必须从普通索引读完整摘要，或无法保证原父、索引及句柄安全，则维持暂停，交统筹处理。受限文件独享不证明能抵御同一账户下的冒用，原岗身份及调用来源必须另核 [C1][C3][C5][C8][C23][C25][C29]。
- C23 第 104 行 finish 在原父拿到真实外退后，核本次原号与实物身份、原请求换行、完整索引、同次行政行及原退出。C9 原 inspect_once 接独立号及摘要、真实外退与两流，再用 C10 同版 validate。仅接受 RESTRICTED_WIRE_ONLY 且 downstream_release 为假。能否取用只回布尔，空值、未存、未过门不变。任何不明保留，不再取件 [C3][C9][C10][C23][C29]。

## 3　验收及前提

原 68 例采用已交结果。C27 先定范围和摘要，C28 仅在内存运行新边界。C29 的 30 例符合预期，含一次正常受理、29 个拒绝。旧继承类型、额外读取、同号和交槽漂移均在模拟通道前拒绝。途中替换、单流写入异常、索引不符、模拟通信失败、超时或外退错误均未签收。未调用原包装、未试 Windows 安全对象或实际落盘、未用真实号、未接站。尚需独审及实际原端实现和独立验证，未形成可发程序 [C1][C12][C14][C23][C26][C27][C28][C29]。

C30 为本次工具内存底单 x117–140，各行已列用途和对应节次。C15–C17 与 C20–C22 说明第零步和取证范围，C23–C29 为新接点、计划及输出。C31 扫描原件见 C32，原会话占用文件和旧两行未触碰。差异文字第 6、20 行仅含原防护语句与命令上下文。前次本机 run 只核点名目录权限，新增调用只用内存替身。exec 加载已钉本机定义并去除现场入口，replace 为字符串处理，写入按新名独占。底单结束后仅生成底单、扫描文件及本交付，回读原证和运行本地文件交付核验。无服务器命令或待查目录。本件未覆盖的方法不外推为现场证明 [C5][C7][C15][C16][C20][C21][C23][C24][C25][C28][C30][C31][C32]。

SUPERSEDED-OK ssh_log.py 保留旧基线用于本次静核，禁止用本件执行 [C1][C8]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\WF241_CUSTODY_BUFFER_PC_20261228.md | 5d7569bcf417b58e50d8c0489954a8c13f4247f7e93068ffd4d96e67862b3d73
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_WF241_CUSTODY_BUFFER_PC_20261228.txt | 86c5a609968f4be51b55a1f69ca7bf48c0ccd1d0caba7fd0a216ec014cb7fbbb
C3 | sha | T5\cl_mainline_coord_resume_20261226\takeover\READ_WF241_EXISTING_SUMMARY_CONDITIONAL_20261228.md | 84b01d5b141ff3ddd7228d8bf1c467a9b4da8276bcb042d45f74134dfb8535e4
C4 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_READ_WF241_EXISTING_SUMMARY_CONDITIONAL_20261228.txt | d512f438f9d4cade4bdfb6ae82aabdebc451bc40f28f6b506d1a99490ebf25b2
C5 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\records\readiness37.txt | 6d353c222c84d2133e5635d4fdc5dd778c78400d726f07758797a6e8698e1fe9
C6 | sha | T5\cl_mainline_threeway_20261226\DECISION_LOCAL_ACL_20261226.md | 3a3ff4b13b4ef384fbb3c44b427b5d7d28234ec9f521f1b7256c1652a3e9b7d7
C7 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C8 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C9 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\pc_receipt.py | 0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728
C10 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\summary_once.sh | 914e950288653fcffca53d339e81da14183b7797ece54088eb64e53c4ca08cee
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_wfsummary28.json | 765f2a1ecf5b89f8205ea831f60e6abdd94a7730c1b02e1bf9a25dbf27287292
C12 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\DELIVERY_WF_RESTRICTED_SUMMARY_PC_1228.md | 2a01778a102d1a930224c3210147fc9a66f3345a7d9d0ab43d3a8042dfbfa910
C13 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\CLAIMS_DELIVERY_WF_RESTRICTED_SUMMARY_PC_1228.txt | 4609b02a8bae9aa0a1f1eefdb72cc0995f5d210a536826ab8f321350ce0f9e76
C14 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\records\summary_test.txt | 995b9c59ea6f24a47609ac9054e863e14448af53f61671ee4d700aaaa3210cdb
C15 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\directory37.ps1 | 04645d14ca320dde4d773148858a9040eb5adff5f9a811da32bce1a5382be2cd
C16 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\readiness37.py | c0dfbd611aafe5d3e29dea1ece7fa1713b98f389ac58c28480f964c873b5a702
C17 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\scope37.txt | f19949ce627e2448effe4008bd99d4e622da3748b81b6fd6245389f9427e4e37
C18 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\records\build_summary.txt | 286a9c1066d3d53e23840ab7d155a6fe0c922dadc86c8885e3905a71a4469d52
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_starts28_27.txt | c0e99481b92225578ee298585722e005b15dbb7495f69fd002225cf2705ea186
C20 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\scope.txt | 85bc0e55d2f06cdde0d21bcc38bc48dbe21400456f1808bfa779b5e907841216
C21 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\step0.py | 993404e14893f90015dbcff0d378fed7f27c89187672f5e40d15faaeea5258bf
C22 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\records\step0.txt | 22e2167af1979e9556ca1e22b668f084fe02dfcdff08f3d10f2b8b83fab599b9
C23 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\flow38.py | 26003a729b45261aca6fe35d0ff8bdf56d1fae5dfe14635c61fb8f9dd3e0f607
C24 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\delta.py | 59e9eac8ada4de11015382bcdc50f9e437a4b7be2f95941806d579b91a260e98
C25 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\WRAPPER38.diff.txt | 40cc8391f32efde3e31f2b7b125576ec664bb56d1c2e1118f431d463713665b1
C26 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\records\delta.txt | 60418114c4b650af4c7d7158621117ec19febd9091036fe7ff29767bf88a14d7
C27 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\plan.txt | 55a486a7a1e01986b08d80653316faaaff2a9f5fbd48d0094791b3d1bb172339
C28 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\boundary.py | 94d3d00988e7336bfb2e39cbf785ba3d87eccf14cf87d53c57ddcf37f12012bf
C29 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\records\boundary.txt | fcda9fcf47ec641a870ffc48b383aea2c5f22ccdbd3385f1881a94251cdea040
C30 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\records\commands.tsv | d62d318a8bb8915ae1b221a31ae8b06813f8199b65d2f82249f3165972c3ef88
C31 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\scan.py | 853cc50d811ada44b0851094b741b4032973f117597ed12759427d5d991bbdfd
C32 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\records\scan.txt | 3a9dd861119297e893aaf74331724ae117bc3adc06d5576f40a6879578703a5d
```
