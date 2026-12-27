# CL1302 · Wayformer 142 · r2 独立静态复核和 r3 套用调用方 [C01]
Tier 3 - An incorrect decision could compromise the one permitted read. Hold execution and retain evidence.
Action: none

科研（10） · 2026-12-15 22:35 台北 · T5 / cl635_skills_release_active · v6 · research-core、research-analysis · 仅供审阅 [C02][C03]

## 可以确认的范围 [C01]

论文要将对象选择造成的策略变化与置换、错账或套用错位分开。逐项重核 r1 与 r2 的八组摘要，独立沿调用关系从正式使用端倒查到每颗 done。保留 r2 的新头、双字段拒绝和前向重开检查。找到一处尚未交付的调用关系，现以独立 r3 源码接通。只做文本、摘要、语法树和静态顺序核对，没有调用、测试、部署或受理。此为协调方的独立走查，不能替代另人对真实部署件的签署。[C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C01]

- r2 的 phase 第 87–99 行能以给定上下文重验，bridge 第 12–20 行仍要求调用者提供上下文和另一本账。CALLS 逐件列出 CL1206 的 apply、host142r2 直属源码及两版草稿。对该范围内直接具名调用，r2 只见定义，r3 在 apply_session 第 123 行有调用。不据此推断其他系统一定不存在封装。[C14][C15][C11][C16]
- 交叉对读排除两个混淆。build142 第 163 行写 added，project_r2 第 117 行在构窗前转成 filled，符合 history 第 106 行。prechecks 的 registered_id 与 SPEED_WINDOWS 用于锁控制样本，套用用 census 第 11–13 行紧凑键。控制名单不含每窗锚点车速，后者同时影响特征、C_med 与供体。未找到已核签全量表及其生产方，不能拿控制样本填补。[C17][C18][C19][C20][C21][C22][C23][C24][C25]
- 控制协议仍为 04r5-r1。旧布尔只要出现就拒收新头，缺协议同样拒收。保留旧开发途径。控制正文和内嵌原字节仍在后续每次开账时验证。r3 仅改 phase 和 bridge，新增 apply_session，六个文件与 r2 逐字节一致。FILES、CHANGES.diff 和 STATIC 列明逐件差异、摘要及函数行段。[C26][C27][C05][C10][C28][C29][C30][C16][C09][C12]

## 真实调用链与依赖 [C25]

1. 经审引导在独立于用户参数的可信环境核验负责人签名、权限有效期、解释器、只读完整树、实际装入路径、同一第 13 项及历次申请。仅由它把服务句柄交给 once_from_verified_bootstrap，取回两个经核签的摘要。CLI 仍只接受原六阶段。独立引导、传输、持久计次和保管设施待落实。Python 类型检查不能证明签名。[C29][C16][C25][C31]
2. 由 phase 内部创建 Context。在同一把 access.lock 内再次排除既有记录，先由服务一次核销本次许可，再追溯六个 done 所钉原许可与前缀、access、清单、批准比较和冲突 STOP。写本次 access 之后重开投影、三颗账及控制，包括最后的 08。核销后断电、写入状态不明、缺终态或双终态一律保留并停报，不推定可重来。[C29][C32][C28][C16][C25]
3. 核对逐颗已锁首次成功及独立归档证明，逐颗核 launch、身份、回执、模型与盲件。公开成功而归档未明仍锁首次。获批批表绑定名单、共同键、缓存和速度来源，按序复查录制、城市、日期组与 L。速度值和车辆日期的真实来源还需外审。以已验三账、拟合件、批表及历史窗在进程内创建 handoff_ctx，按 06、07、08 各取一次。桥接不接受外传账或窗口。读历史与预测时各核分片，逐次读取都属于将来的获准套用范围，当前未读。[C33][C34][C35][C16][C30][C36][C19][C23][C25][C01]
4. 每颗两项私有返回值交隔离暂存，三颗摘要与账齐全后才写私有完成件。F06 第 331–349 行还要求共同支持、标志、命中键等全套封存项。暂存只覆盖本步骤，没有接标签接口。配置、转运、隔离、组合程序、外签和保管均无本轮实证。MODULES 仅列涉及的 24 个候选模块，按部署相对位置列摘要，不可当成完整环境或签名清单。[C31][C23][C16][C25][C37][C38]
5. 这一版选择预先统一程序清单，故即使先走前向，也须在建账前把后续使用代码和环境定稿。新增成员改变清单、投影和工具摘要，不允许以更换早期许可的办法补绑已成账。若真实端分机、只转运部分材料或用其他清单，需重新审查这个边界。[C29][C32][C28][C25][C17]

## 演练、编号与下一步 [C39][C40]

101 合成窗每颗设计 10,952 动作。100 个正 L 满窗可走原生 T5、原生及删后同步。剩下一窗 L＝0，只有一个非目标，可走 S0、单删、尾批、空槽、回读和名单排除。不能覆盖该窗原生同步、T5 或两非目标分支。101 不走真实套用或签收。31 个开发窗双卡对照另计。详见 BRANCHES 和原 COVERAGE。模拟根、清单、引导及部署差异未审签，当前无可启动演练。[C41][C13][C39][C19][C42][C20]

MTR nuPlan 07 保持原跑。仅实际父根仍为 a0001 时沿原单核暂停和发布，恢复另签未占用 a0002。若后续正式让卡前已用该号，再按真实祖先和空号另签，例如 a0002 至 a0003。已完训无需暂停。训练尝试、模拟根和正式阶段编号不共用。P、E、R、留出修订、7b、前向及套用各按自身授权。[C01][C40][C43][C44][C39][C31]

唯一下一步是原执行端核对受审引导、速度来源和私有暂存接口及模块落位，三项各约半天，合计约 1–2 人日，不用卡。外部能力到位时间未知。若后续另准原演练预算，整卡 120 分钟加两个 15 分钟，共 150 卡分钟，等待轮末和交接另计。无需为本轮静态复核签启动。[C01][C25][C37][C39][C40][C06]

## 来源与摘要

行号从 1 起，T5 是本机项目根。

G00 [C01] · H91 [C02] · H92 [C03] · G11 [C04] · F00 [C05] · L06 [C06] · L26 [C07] · Z01 [C08] · Z02 [C09] · Z03 [C10] · Z04 [C11] · Z09 [C12] · Z20 [C13] · Z16 [C14] · Z17 [C15] · Z08 [C16] · F75 [C17] · Z12 [C18] · F41 [C19] · F36 [C20] · Z13 [C21] · Z18 [C22] · F50 [C23] · Z15 [C24] · Z19 [C25] · F04 [C26] · F05 [C27] · Z11 [C28] · Z05 [C29] · Z07 [C30] · F06 [C31] · Z06 [C32] · B10 [C33] · B19 [C34] · Z14 [C35] · F45 [C36] · Z21 [C37] · B21 [C38] · Q14 [C39] · G12 [C40] · G13 [C41] · F46 [C42] · P00 [C43] · R00 [C44]

```claims
C01 | sha | T5\cl1302_keyan10_preparation\OWNER_CL1302.txt | cfeb307b6447c2a39d04cbacc21898a1f5f1bac69bf9de6510eba3c14348153e
C02 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C03 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C04 | sha | T5\cl1301_keyan10_mainlines\wf142\FILES.tsv | fc3436356f205ec4e72d12a4c9846c53d7550162dd1299150b677f7ee3c70946
C05 | sha | T5\cl1295_wf142_control_resume\REVIEW_CL1295_ENTRY_r2.md | d3ea03c3318835e552afbe3d07fc13020da63c81e833cd6ce041cac973f786a6
C06 | sha | T5\cl1301_keyan10_mainlines\wf142\REVIEW_CL1301_142.md | b5c1963cd2c9873d4dd9d5d1e3ff6f62030ee4c91aa37bf1267f33331770fc53
C07 | sha | T5\cl1301_keyan10_mainlines\wf142\CLAIMS_REVIEW_CL1301_142.txt | 833bf3f466740460b415e7c0db3b0dece08fb82b890414d3da79213701e3e47c
C08 | sha | T5\cl1302_keyan10_preparation\wf142\derive.py | e2efa4ba9b6eb56a209407aee57904ef1429e6026ec1632a06b6f9e017492dd1
C09 | sha | T5\cl1302_keyan10_preparation\wf142\CHANGES.diff | c3aa3f32f7585b423e035274ae64b19cb5a43e88ca5a5757c2326f766bcf31e2
C10 | sha | T5\cl1302_keyan10_preparation\wf142\FILES.tsv | 42d734712979d307fbf8943ddf2ac36a234789276a6401becf37d86c9fcb04e4
C11 | sha | T5\cl1302_keyan10_preparation\wf142\CALLS.tsv | 46618fb2dbab38a5b1f878165f4d43fad70dc26d8052e5fd7c13fe0b35c492d1
C12 | sha | T5\cl1302_keyan10_preparation\wf142\STATIC.tsv | faa05f3ac4fb9d164600fb22d362946502c1cb4116f0fede15c89e9a2fd75943
C13 | sha | T5\cl1302_keyan10_preparation\wf142\BRANCHES.tsv | 6235a8e28bf58b46cf5d54836988a4a07aa07ad6dff01750f49283329d50989e
C14 | sha | T5\cl1301_keyan10_mainlines\wf142\r2\host142\phase.py | 06f4fe48824ee9e6dd4b1d6d56eead503637bda279ba985007d4698b53695ef1
C15 | sha | T5\cl1301_keyan10_mainlines\wf142\r2\apply\bridge.py | b264c1f937095723765b7a79393e046eab7e643da63ad83199769b95d31df174
C16 | sha | T5\cl1302_keyan10_preparation\wf142\r3\host142\apply_session.py | 220f9423ce8f90d092dcd641b45571dea205394ad20174827ae487656fcfea04
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\build142.py | 88a3635d54fb426105d36ed4e039c74411d6ec3e73f0d013c32f1fc9f2217c13
C18 | sha | T5\cl788_wayformer_ledger_stage_b\code\project_r2.py | a9acbaafcb6ff716f1a30e249df312608f829e6e964702b0a14affcb278a3b07
C19 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C20 | sha | T5\cl1287_wf142_amend04_draft\r1\code\prechecks_r2.py | 0bc38cc31031cedbf022877aef6c75b86c547c30e037488f3d2e353391b4262e
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\census.py | 234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635
C22 | sha | T5\cl1301_keyan10_mainlines\wf142\r2\host142\forward142.py | d7cef10ff90a03ba3bd946443bac80d4abbf0e7a471ef73d4287e2718e7ed588
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\actions.py | 6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\inputs.py | 9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9
C25 | sha | T5\cl1302_keyan10_preparation\wf142\REQUIREMENTS.tsv | 9fd134c3b1114ceb9c42bf4557d6c958b49c62d940f17a74502e004477833d3d
C26 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C27 | sha | T5\cl805_wayformer_amendment_04\SIGNATURE_2026-11-30_1842_WAYFORMER_AMENDMENT04_r5_b.md | 80a36269cfa92b217252cf3f2c7d2358e7b15846cd32c65d10bd2b8dc97d920b
C28 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\control04.py | a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00
C29 | sha | T5\cl1302_keyan10_preparation\wf142\r3\host142\phase.py | 9f2ccb58a07e2d5924fe49ec86818df4343918326820c112f4b617f180bcbe3c
C30 | sha | T5\cl1302_keyan10_preparation\wf142\r3\apply\bridge.py | 18ba81476c206c49f7b282c9a20aff174b28cc6944cfd0f3aa4b7f06480f6eb9
C31 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C32 | sha | T5\cl1302_keyan10_preparation\wf142\r3\host142\forward142.py | d7cef10ff90a03ba3bd946443bac80d4abbf0e7a471ef73d4287e2718e7ed588
C33 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\handoff.py | cee9800ec3db3eb9150eeaf6702beef02864cfd2bdf4e9c2c10f38f0f7bd2e66
C36 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C37 | sha | T5\cl1302_keyan10_preparation\wf142\MODULES.tsv | c3dd8d569311507722acf1eabb6e41a90e2fab1c03d4edf293efbafb8d62ddce
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C39 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_REHEARSAL.md | e3321b287d53c3947f5c5f30f30908b14d2ae0f146c67c598897dc7beccef69e
C40 | sha | T5\cl1301_keyan10_mainlines\wf142\ATTEMPTS.tsv | 4203c96e9c35bf73e2527276dc0d196d56707d20d453252033d2079412391b48
C41 | sha | T5\cl1301_keyan10_mainlines\wf142\COVERAGE.tsv | 4aeaca3297fafee1e9150a1662f6a0ef51bd9b87bd9adfbd38298e4a00acf93a
C42 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\preflight.py | bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2
C43 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_PAUSE.md | b734bb71e7025b3d5b179ec40f2e9cbbf717a7adb5993177fcc3bcbc1463139c
C44 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_RESUME.md | 9d7b5a15c17c17dc517f95d71dde35e67e5413c8025c946b02565e6650c20970
```
