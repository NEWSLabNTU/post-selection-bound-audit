# 29F　MTR nuPlan 开发首笔 P06 采集源码交接 [C4600][C4700]

Tier 1 - 本机工程。误认双卷独立或软件来源会误导临启审核。只交源码和手例，缺证保持原停点 [C4600][C4701][C4702][C4749][C4750]。
Action: none
台北 2026-12-29 00:44。MTR nuPlan 118 原岗。只在 T5/cl1332_mtr_nuplan_118/primary_29a/collect_29f 增加本机候选及文证。第 07 版 research-core、research-analysis 摘要见第零步第 13、15 行，沿核对纪律 v4 全文。无实测、日志读取、接站、正式发件、评分或对外费用 [C27][C1800][C4604][C4605][C4732][C4764][C4768][C4773]。

**两项可分开审。** 双卷先缺原资源岗对两父、控制根和单一路径拓扑的确认。软件先缺原环境对首笔专属包、解释器及同版加载的确认。控制根未就位时仅双卷报缺，软件可独立核。独立期望、权威本和排期由统筹对接，均未在本轮生成。这里的缺项指没有相应证明，未据此判定现场文件有无 [C4700][C4701][C4718][C4748][C4749][C4750][C4753][C4757][C4758]。

## 0　第零步和复用范围 [C4600][C4601][C4602][C4603]

step0_f.py SHA-256 0bdd5e1b726e1e3c38e0e0ee8fae55e30270a5da6b3825beda71bdaa3a71bcca [C4604]，首份 records/step0_f.txt SHA-256 578ec9260499cf0b44c69642522eef1b3f3fe231bf91e7a937b077c553710d55 [C4605]。核本单和 29D 交接两对文证的正文、旁证、填时后摘要及末行，另核纪律、版本表、两技能及点名的接口、说明、预检和测量源码。原交接第 18 行仅有虚构回调，与派发一致，未发现与本次理由冲突的原证。旧验收只引 29D 第 35 行，未重跑 [C4730][C4731][C4732][C4704][C4705][C4412][C4605][C4614]。

只增补 receive06.source_part 第 66、69 行原来留空的采集实现。仍由原口交同一首笔引用。ADMIN06_29D.in.json 第 14 行绑定的 01_s06_f3.in 是普通未发模板，只比字节和模板字段。原 29D 接收、授权分工、初始对账、费用与选卷条件均保留。无直接可发的入口 [C4406][C4407][C4412][C3206][C4706][C4707][C4717][C4770][C4771][C4612]。

## 1　双卷采集 [C4606][C4706][C4719]

disks06.py SHA-256 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6 [C4606]。条件与接口见 DELTA_P06_29F.txt 第 3–7 行，SHA-256 fc3b3bb5d995ab8acd02474704601dc049c9884d2f4062ea76b7f96ae8f6744c [C4612]。原资源岗提供有效采样间隔。固定该参数后由原 read 接收两父与控制根。Linux 端依赖逐段禁止链接的目录描述符、有效身份的写和搜索权限、fstat 与 fstatvfs、主次号、指定块设备的 sysfs 属性、时钟与间隔。控制根只核所在设备，要求与 home 相同。缺根只报 control_missing，不替建 [C3323][C4710][C4711][C4733][C4734][C4739][C4612]。

只沿目标设备号复核分区与整盘对应，限能独立确认的直连 ATA 或 PCIe NVMe。整盘、控制器、整盘号或物理标识任一重合均报缺。设备不明、虚拟层、无法排除多路径或隐藏共享不得按双卷使用。两次取样各按同一顺序依次读两卷，保留轮首时间、可用块与块长、挂载块设备第七字段写扇区数。身份变化、时间倒退或计数下降拒收。扇区差乘 512 只供原排序，不能再扣费。没有同时原子快照，目标视图也不能独自排除隐藏别名或重置后反超 [C4708][C4709][C4711][C4712][C4729][C4735][C4736][C4737][C4738][C4740][C4749][C4612]。

## 2　软件采集 [C4607][C4707][C4720]

runtime06.py SHA-256 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996 [C4607]。按首笔 worker_template 的原 Python 3.10 解释器、-B、三段搜索根及导出项检查。原口须交由受信任加载器从同版 witness 字节加载的模块。另传同摘要字节不能证明对象的加载来源。原 measure 改写 sys.path 首项，限同环境隔离短命进程。候选不启动进程，不改环境变量或原判据 [C3206][C4713][C4715][C4728][C4741][C4745][C4750][C4612]。

- **部署前。** 可离线核模板、解释器引用、导出项和源码成员表。目录缺失或路径不能按原根确认，报 bundle_missing。包内任一必需件未就位，报 package_incomplete。两类均不调用测量，不用同名搜索结果替代。此时不回传主机、解释器、库、包内或外部模块的局部实测 [C4742][C4743][C4751][C4752][C4760][C4761]。
- **部署后另批。** 只用原 witness.measure，显式导入 NumPy 和 h5py。业务模块只按原 PathFinder 定位。原返回包含主机、解释器、三项版本与 21 个模块的来源。包内 15 件逐一对路径、实路径与模板摘要，余下 9 件不在原测量覆盖内。外部四个业务模块与两库来源仍需与独立依据比对。模块名前后检查不能证明任意加载器无副作用，本机没有验证现场导入。详情见增量说明第 8–11 行 [C3201][C3206][C4714][C4716][C4728][C4744][C4746][C4747][C4751][C4752][C4612]。
- **独立预期。** 只能由原环境方独立给出同组、不同源和不同回执的依据。禁止从本路回填。原日志保管证明、独立对账与授权时段也未由两项回调取得 [C4718][C4748][C4770][C4753]。

## 3　验收计划、程序和原始输出 [C4608][C4609][C4610][C4611]

PLAN_P06_29F.md 填时后 SHA-256 6bd6c32df6c067db68d316d8f98093193c302d427345737d8e4210ee13e4e8ac [C4609]。CLAIMS_PLAN_P06_29F.txt SHA-256 a89142f4377a363cd505f46132f3cc9d6fb64b6893f4420d7b57787f7f30d413 [C4610]。accept_f.py SHA-256 5cb8ff1605442921467e6a47bb1620060a78078150c3d6ad6d034215e0463470 [C4608]。首份 records/accept_f.txt SHA-256 6a8977fd128901509e63d552fd099ace0c441ba0a08a7516ad6c284796025d65 [C4611]。按计划第 13–19 行运行一次。第 1–18 行核计划、程序及引用，第 19–67 行核五组共用的双卷与软件正例和 20 个单错反例，第 68–78 行核原字节、程序自身和末行。各项与预期一致 [C4754][C4755][C4759][C4763][C4764][C4765][C4772]。

- F1–F3 只用虚构 Linux 响应。双卷完整字段、读序、实余与增量计算相符，11 个单错均按计划拒绝。设备共享、控制根错误或缺失没有给出成功结果 [C4721][C4722][C4723][C4755][C4756][C4757][C4763][C4611]。
- F4–F5 紧接控制根缺失手例独立取虚构软件响应，正常例测量替身一次。9 个单错均按计划拒绝，缺包与缺成员的替身调用各为零。该试验没有执行原 measure、读取本机设备或核站点 [C4724][C4725][C4758][C4759][C4760][C4761][C4762][C4763][C4764][C4611]。

## 4　前提文件与破坏性命令扫描 [C1800][C4613][C4614]

本岗 scan_f29.py SHA-256 84edaa687db99470b1d3fa14db0b6e7188d7b369bddfdfe73572bf7255daedad [C4613]。原样附 records/scan_f29.txt SHA-256 60ab5e1a252f96641d6e253f6eccaaa1079401ab1b233b016041c501495ce4cd [C4614]。来源仅本岗 Codex 会话自本单到交付前快照。第 2–32 行列 28 次工具输入及其字节位置、摘要和词面扫描，命中零。第 33–64 行按章节标明前提、背景、工具和人工补齐。第 65–70 行列调用范围和边界。无服务器指令、现场回执或观测时刻 [C4766][C4767][C4768][C4614]。

人工补充。扫描不展开动态参数和子程序。旧版文稿、脚本版式及原程序的已存文本只作本机编辑和点名原据。已绑定文证程序按自身设计核所引材料。快照后只读本轮材料、编本交接并核文证和摘要。没有断言应有的站端文件不存在，未为此列目录 [C4769][C4614][C4753][C4773]。

SUPERSEDED-OK HANDOFF_P06_29D.md 本单直接指定的既有材料和原接口，保留同版引用，旧验收不重办 [C4602]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29D.txt 本单直接指定的既有材料和原接口，保留同版引用，旧验收不重办 [C4603]。
SUPERSEDED-OK DELTA_AND_INPUTS_P06_29D.txt 本单直接指定的既有材料和原接口，保留同版引用，旧验收不重办 [C4412]。
SUPERSEDED-OK ADMIN06_29D.in.json 本单直接指定的既有材料和原接口，保留同版引用，旧验收不重办 [C4406]。
SUPERSEDED-OK receive06.py 本单直接指定的既有材料和原接口，保留同版引用，旧验收不重办 [C4407]。
SUPERSEDED-OK witness.py 本单直接指定的既有材料和原接口，保留同版引用，旧验收不重办 [C3201]。
SUPERSEDED-OK 01_s06_f3.in 本单直接指定的既有材料和原接口，保留同版引用，旧验收不重办 [C3206]。
SUPERSEDED-OK PREFLIGHT_241.in.json 本单直接指定的既有材料和原接口，保留同版引用，旧验收不重办 [C3323]。
```claims
C4600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_ADMIN_COLLECTION_PREP_29F.md | 61b5e189305284777a2b089acd07997b26b65addff2725dfb70e1f908de46e38
C4601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_ADMIN_COLLECTION_PREP_29F.txt | eecc091abdb6aeb0612fbd82bae1a872ad199d61dd260ed01a23923548849ecb
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4602 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\HANDOFF_P06_29D.md | 5620de81c765cc74caf3a6b9c0c3a959c4e35e73385ee9c5e478234064b7ab75
C4603 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\CLAIMS_HANDOFF_P06_29D.txt | 55a96cc90dccd92442526eff11742531458ba50a65be46534f7e4dc21c745668
C4412 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 594bde4960a9dd06c23ca9c9c099dcfb7038a357362da4de2149fce59ebcffd5
C4406 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6
C4407 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C4604 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\step0_f.py | 0bdd5e1b726e1e3c38e0e0ee8fae55e30270a5da6b3825beda71bdaa3a71bcca
C4605 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\step0_f.txt | 578ec9260499cf0b44c69642522eef1b3f3fe231bf91e7a937b077c553710d55
C4606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C4608 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 5cb8ff1605442921467e6a47bb1620060a78078150c3d6ad6d034215e0463470
C4609 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\PLAN_P06_29F.md | 6bd6c32df6c067db68d316d8f98093193c302d427345737d8e4210ee13e4e8ac
C4610 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\CLAIMS_PLAN_P06_29F.txt | a89142f4377a363cd505f46132f3cc9d6fb64b6893f4420d7b57787f7f30d413
C4611 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 6a8977fd128901509e63d552fd099ace0c441ba0a08a7516ad6c284796025d65
C4612 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\DELTA_P06_29F.txt | fc3b3bb5d995ab8acd02474704601dc049c9884d2f4062ea76b7f96ae8f6744c
C4613 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\scan_f29.py | 84edaa687db99470b1d3fa14db0b6e7188d7b369bddfdfe73572bf7255daedad
C4614 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\scan_f29.txt | 60ab5e1a252f96641d6e253f6eccaaa1079401ab1b233b016041c501495ce4cd
C4700 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ADMIN_COLLECTION_PREP_29F.md | 4 | contains "先交两个真正可审的采集函数源码和适用条件"
C4701 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ADMIN_COLLECTION_PREP_29F.md | 6 | contains "若当前未部署控制根，只报该项缺"
C4702 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ADMIN_COLLECTION_PREP_29F.md | 7 | contains "继续用 C3993 原 measure"
C4703 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ADMIN_COLLECTION_PREP_29F.md | 8 | contains "纯内存虚构系统和程序响应"
C4704 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\HANDOFF_P06_29D.md | 18 | contains "本机只提供虚构回调"
C4705 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\HANDOFF_P06_29D.md | 35 | contains "11 项正向观察和 11 项单错预期相符"
C4706 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 66 | contains "read(dict(route['parents']),route['control'])"
C4707 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 69 | contains "read(route['bundle'])"
C4708 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 105 | contains "st_dev underlying f_bavail f_frsize write_sectors"
C4709 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 124 | contains "a['sectors'] <= b['sectors']"
C4710 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 47 | contains "statvfs.f_bavail × f_frsize"
C4711 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 51 | contains "按目标挂载设备的主次号追到其底层设备身份"
C4712 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 55 | contains "写扇区计数之差乘 512"
C4713 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 39 | contains "同一步 worker_template 的解释器"
C4714 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 63 | contains "原业务模块只按既有搜索路径定位并核源码摘要，不导入"
C4715 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 23 | contains "def measure(bundle)"
C4716 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 38 | contains "PathFinder.find_spec(name,search).origin"
C4717 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 14 | contains "01_s06_f3.in"
C4718 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 25 | contains "Must not originate from runtime_observed"
C4719 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 134 | contains "def disks(parents, control, *, interval_s, io=None)"
C4720 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 77 | contains "def runtime_observed(bundle, *, first_template, witness_bytes, witness, context=None)"
C4721 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 249 | contains "available and written bytes"
C4722 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 253 | contains "shared_device"
C4723 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 256 | contains "control_missing"
C4724 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 275 | contains "scoped files and only one fake measurement"
C4725 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 280 | contains "business_preloaded"
C4726 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 287 | contains "(11,9)"
C4727 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 288 | contains "synthetic OS and fake witness only"
C4728 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 89 | contains "report = witness.measure(bundle)"
C4729 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 111 | contains "write_sectors=int(fields[6])"
C4730 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\step0_f.txt | 3 | contains "C4601 last observed RESULT: PASS"
C4731 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\step0_f.txt | 18 | contains "C4603 last observed RESULT: PASS"
C4732 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\step0_f.txt | 36 | contains "Ten designated materials plus release and both skills"
C4733 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 31 | contains "os.O_DIRECTORY"
C4734 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 41 | contains "effective_ids=True"
C4735 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 66 | contains "io.resolve('/sys/dev/block/'+number)"
C4736 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 78 | contains "== disk,'parent_device'"
C4737 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 82 | contains "Only direct ATA exposed via SCSI, or a direct PCIe NVMe namespace"
C4738 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 125 | contains "'shared_device'"
C4739 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 129 | contains "raise Missing('control_missing')"
C4740 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 144 | contains "'device_change'"
C4741 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 59 | contains "tuple(sys.path[1:4])==ROOTS"
C4742 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 85 | contains "bundle_missing"
C4743 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 86 | contains "package_incomplete"
C4744 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 101 | contains "deployed_origin"
C4745 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 25 | contains "sys.path[0]=bundle"
C4746 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 28 | contains "for name in ('numpy','h5py')"
C4747 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 39 | contains "python=file_record(sys.executable)"
C4748 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 28 | contains "原环境岗在当次实测之外独立确认"
C4749 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\DELTA_P06_29F.txt | 7 | contains "目标视图不能排除被硬件或外层隐藏的共享"
C4750 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\DELTA_P06_29F.txt | 8 | contains "另给的字节摘要不能证明传入对象真实加载"
C4751 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\DELTA_P06_29F.txt | 10 | contains "不代验模板全部 24 件"
C4752 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\DELTA_P06_29F.txt | 11 | contains "本口也不单报外部四件"
C4753 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\DELTA_P06_29F.txt | 12 | contains "权威日志保管及初始对账"
C4754 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 4 | contains "C4610 last observed RESULT: PASS"
C4755 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 19 | contains "F1 complete body observed True expected True"
C4756 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 27 | contains "F2 shared observed shared_device expected shared_device"
C4757 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 44 | contains "F3 control observed control_missing expected control_missing"
C4758 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 46 | contains "F4 measured after absent control observed True expected True"
C4759 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 47 | contains "F4 scoped files and only one fake measurement"
C4760 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 53 | contains "F4 bundle fake measurement count observed 0 expected 0"
C4761 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 55 | contains "F4 member fake measurement count observed 0 expected 0"
C4762 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 64 | contains "F5 hash observed deployed_origin expected deployed_origin"
C4763 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 66 | contains "single changes observed (11, 9) expected (11, 9)"
C4764 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 67 | contains "No real collector I/O or original measure"
C4765 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 78 | contains "RESULT: PASS"
C4766 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\scan_f29.txt | 32 | contains "call count 28 lexical flags by byte offset []"
C4767 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\scan_f29.txt | 33 | contains "Manual role map supplements generated references"
C4768 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\scan_f29.txt | 65 | contains "No remote command"
C4769 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\scan_f29.txt | 69 | contains "Limit: no dynamic expansion or child tracing"
C4770 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\HANDOFF_P06_29D.md | 30 | contains "同组不同源、不同回执的观测"
C4771 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\HANDOFF_P06_29D.md | 29 | contains "无费用不出主备"
C4772 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\PLAN_P06_29F.md | 13 | contains "两个正常样例分别作为各组正例"
C4773 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ADMIN_COLLECTION_PREP_29F.md | 2 | contains "未给接站、读日志、读标签、评分或预约权限"
```
