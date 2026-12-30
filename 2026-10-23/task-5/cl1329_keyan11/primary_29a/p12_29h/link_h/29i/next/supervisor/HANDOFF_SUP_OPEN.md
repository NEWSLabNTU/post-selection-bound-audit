# P12　两格受托工作进程与行政监督交接 [C3374][C3420]

Tier 1 - 只交本机普通程序、人工边界证据和前提。仅在获准原域由保管岗接实际读端，本次未执行 [C3203][C3374][C3375]。
Action: none

**供统筹绑定。** [supervise_p12_open.py](supervise_p12_open.py) 取代首版 supervise_p12.py，[runtime_open.tsv](records/runtime_open.tsv) 取代 runtime_sup.tsv。首交 PORT_SUP_FIXED.md 中监督模块名改为 supervise_p12_open，其余接法从下节。旧接头、负例和原证完整保留。新件通过本机人工边界，不能据此认定现场已启动或收全 [C3390][C3394][C3400][C3401][C3414][C3420][C3424][C3426][C3431]。

## 1　第零步和权限 [C3374][C3375][C3376][C3377]

本单、原交接及 AutoBot 接点旁证核过存在、末行及填后摘要。两次补指均接原单。本人范围、两技能和纪律按原第 07 版及 v4 核过。本轮只走本机点名普通源码、行政件和自造量。原人工计量不能说明真实退出后的晚失败，本件补该边界。写钩子与首版时序冲突属统筹已指明的工程拒因，未见与本单理由相反的实证。原件见 [第零步](records/zero_sup.txt)、[原岗旁证](records/zero_port.txt)、[写钩子](records/zero_hook.txt) [C3202][C3203][C3371][C3372][C3377][C3379][C3397][C3398][C3399][C3404][C3405][C3406]。

## 2　一次调用与运行清单 [C3374][C3381][C3390][C3420][C3426]

1. 两格各自起一份，先齐先接。表内路径相对原树，导入根为本目录 supervisor。父端先导入 supervise_p12_open 为 s，调用 s.supervise(cell, worker_entry)。只给固定格名 Wayformer 或 AutoBot 与该格经统筹固定的绝对工作脚本路径。父端用同一 Python 隔离、禁字节码启动该脚本，并传 --p12-meter-worker 和固定格名。原岗工作脚本自定位同一导入根，先导入 s，再在主入口执行 raise SystemExit(s.worker(cell, owner))。原岗自身约束与隔离不得靠本件代发，受托准备与读入均置于 owner 内 [C3230][C3374][C3399][C3408][C3420]。
2. owner(run) 只在本进程原独占内接一次 result = run(reader)，仅按原批准范围在内存保管这一份。不要再调用共用拟合、监督、发布或另一读端。未增科学量输出、落盘、跨进程序列化或日志。原岗失败须向外冒出，不能吞错。父端不接结果、身份、路径或原始异常。唯一行政流在进入 owner 前固定，待其返回或失败才投影。子进程出口只能返回阶段、秒、采样树峰值、漏测和终态所需行政量，父端实退后仅调用一次原 after_wait。原阶段报表仍在子进程内，父端最终字典只含 terminal、worker_exit、stages、sample_misses、unmeasured、failed_stages。缺报、异常或计量不全不能认收，均不重读 [C3231][C3319][C3420][C3422][C3427][C3431]。
3. Wayformer 另用 cl1328_wf_origin 为包根，原岗传原包 p12_29h.fit_h.29i.custody_i 的同一 Origin 实例，保留原惰性视图。已指明的 owner_next_r2 原 Worker.run 内部自调 wayformer，旧 Supervisor.finish 也自调 after_wait。两者已成另一接法，不能叠加。若原岗保留旧完整监督则本件不进入该进程。使用本件时由原岗按 owner(run) 只交原读端，原进程约束、授权校验与写钩子仍归原岗。实际脚本、keeper、专有绑定和隔离均未在本件认证 [C3307][C3319][C3371][C3404][C3406][C3407][C3408][C3420]。
4. AutoBot 按统筹转达的 CL436 新回报，由原岗在独占 attempt 内交 read_ab 回调，一次取 data、独立 view、rep。第三颗只走 autobot_source_29i_r2.py 的内存重建路径，不混用原基础版。实际入口为 autobot_next_r2.autobot，原轮的 traces 仍在本进程。旧父端只外递数据及块，不作为本次额外调用层。没有为接线重做独占、实物核验或拟合 [C3352][C3353][C3379][C3382][C3383][C3385][C3387][C3389][C3399][C3400][C3420]。
5. 新表五十一件全为普通 Python 源码。两格都保留 both 的二十五件，含原共用十九件、硬绑定的 Wayformer 五件与新版监督端。首格另取 wf_owner，第二格另取 ab_io、ab_bridge、ab_pure。ab_owner_reference 六件为父端和生产定义依据，按原岗最终固定入口取所需件，不把旧父端当作另一必跑项。只校验摘要或抽取纯定义的源码仍需原位置。另一格专属件、人工工作脚本、验证器、表格、文证与日志均不作共用运行输入。本机 Python、NumPy、SciPy、psutil 版本见 [依赖观察](records/scope_sup.txt)，现场仍按原岗版本与系统约束。本表不含各岗另交的授权主体、私有依赖与实际入口脚本 [C3230][C3319][C3352][C3365][C3380][C3381][C3388][C3389][C3392][C3393][C3423][C3424][C3426]。

## 3　增量验收和差异 [C3411][C3412][C3428][C3429]

- [首版预案](PLAN_HOOK_SUP.md) 和 [另版计划](PLAN_SUP_OPEN.md) 分别在运行前绑定脚本、预期、来源及单项反例。首版 probe_hook.py 原样取原岗 require 和 _audit 两个定义，owner 返回后打开行政写流触发 WF_WRITE，仅在原拒因与先后标记都匹配时才实退 73。父端保留不完整，四项与预案一致。[首证](records/probe_hook.txt) [C3404][C3409][C3410][C3411][C3412][C3413][C3414][C3435]。
- [首次新增](records/added_sup.diff) 和 [另版差异](records/open_order.diff)。原版只在定稿前作过一次草稿编辑。定稿后另名，仅提前建立那一条流，两份人工脚本只换模块名，清单只换监督行。原钩子未变。[续验输出](records/check_sup.txt) 共六个真实人工子进程，三十二项观察与预期相符，核对器实退零 [C3395][C3418][C3420][C3421][C3422][C3423][C3424][C3425][C3426][C3427][C3428][C3429][C3430][C3431][C3435]。
- 保留写钩子与 AutoBot 正常例均退零并收。完全相同的计量字节，晚退 17 留不完整。去掉读段时长实退零仍不完整。原岗报错和重复调用均退一，仍只消费一次。各例实退一次后才核一次。回传字段逐项对照，人工附加值和双流文本均未进回件。这里只替代实际计算，用原函数的入口解析或人工钩子，不表示已执行真实父端或全格测量 [C3319][C3420][C3421][C3422][C3427][C3431]。

## 4　前提、破坏性命令扫描与编辑器自修 [C3432][C3433][C3434][C3435][C3436]

- 本轮 Codex 会话采集两页，范围为本单定位至采集器回读。[原事件](records/session_sup.json)、[扫描原样](records/audit_sup.txt)、[底单](records/premises_sup.tsv)。九十九条事件含七十一条命令、二十七项新增及一次定稿前编辑。未匹配破坏性或远端命令。底单一百一十六行标明前提、背景或工具。第 2 节的程序亦支撑第 3 节。无 SSH 记录、服务器读数或应有未见的本单文件 [C3432][C3433][C3434][C3435][C3436]。
- V8 自用编辑器第一次语法错误在执行前发生，原提示与表达式按工具输出手抄在 [首错](records/editor_first.txt)。[只印诊断](records/editor_shape.txt) 表明单引号前双反斜线致外层字符串提前闭合，四个目标当时均未占。另名保存修正表达式，改外层引号，一次生成。新旧关键行差异与接头差异同附。未改检查项、原预期或任何已验文件 [C3415][C3416][C3417][C3418][C3419][C3425]。
- 手补采集后脚本摘要回读、事件文件写入、审计脚本与底单、本稿和 gate_sup.py、相邻回执、records/gate_handoff_sup.txt。命令扫描不含工具内编辑、系统库与程序内部调用。原绑定程序按自身设计读普通代码，已列来源。子进程真实退出逐例见两份输出，未把反例的非零状态当成正常收件 [C3391][C3414][C3431][C3432][C3433][C3434][C3435][C3436]。

```claims
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3203 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C3230 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\r4\entry_h.py | d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c
C3231 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\meter_h.py | d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce
C3307 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\custody_i.py | 771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6
C3319 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b
C3352 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\ab_collect_r2.py | 9cc86888907f7f932c53e1bd7b12ddb9089edbd0697d79c97c0c2ae425de2e33
C3353 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\autobot_next_r2.py | 241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c
C3365 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\records\deps_next.tsv | 4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01
C3371 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\HANDOFF_FULL_NEXT.md | a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e
C3372 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\CLAIMS_HANDOFF_FULL_NEXT.txt | db5675fbcc081cdb9337931799f6972d14523589846cbdd680c80b64a92360a1
C3374 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_SUPERVISOR_29I.md | 6526072681b558be9a5c4d28a2b7613b41c3f46c8b19e614d1360a7ae4350eaa
C3375 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_SUPERVISOR_29I.txt | af3b989ee4edb7acd0c38f95f561dbeaad7950105f52c6d22ad1252aa4b31516
C3376 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\zero_sup.py | 3790dd777e1367daac3dbbb5aaa42b636d16a8b018be160f646503f25b8f70a6
C3377 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\zero_sup.txt | 307347ea54f402976e66828e499ad387ffc297eb64b22f7b44096b28f3e04feb
C3379 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\HANDOFF_AB_LIVE_AND_S0_29I.md | 7990e4f716b205954ce37a3e960ee2dd68c341ebf82a39670b48f1d062249b0f
C3380 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\scope_sup.py | 2c12a28b0609674b6631fb048f35b530f3cdd1efe1e0581bbda3580827969659
C3381 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\scope_sup.txt | 4739c54b1db585d7a32f6b67883e4cd6cd2b2f40f46ac6fb4c54f34941a325d0
C3382 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\autobot_source_29i_r2.py | d1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065
C3383 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\rebuild_s0_29i.py | 79deaa1cb487e2f09ff4793592397e88b00de0c06a5e33727bcd5ed0f1d1e3b3
C3385 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\autobot_parent_s0_29i.py | bdac8bcf33b0d79e572e8c4e695100b876ac469686a0f57d08f7fb911a002100
C3387 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\autobot_parent_29i.py | 35503c677dbbabbc54726e10d77cf5123ea57123d1c08bb005e67f26131a3d7f
C3388 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\parents_sup.py | 99aa2ccdf14b51db16d4df61b020b646122f0762ca37d5e812b5008272340d06
C3389 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\parents_sup.txt | 7a8e9271f8be9ae0a00e3397b935a97dbdaca34f2e4f7b15c3a8a351c0a82fd7
C3390 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12.py | 1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad
C3391 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\gate_sup.py | 2fe436de7dfc992158ec960021830ce28fcb53cc73cc80a092533d5ec27c5382
C3392 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\manifest_sup.py | d9fa2db6f257984bda79ab87dd524de6b094951aee7cb53ad544d49c59e05fbb
C3393 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\manifest_sup.txt | 90df76eb17fd9f03d13e01630ad14c4344912daffd43db2900d72081be30708d
C3394 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\runtime_sup.tsv | d6e513fd80cc0ad9fb77eceb40d0908b17ece22d3dd0531c4e8c7fd40d2c7a22
C3395 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\added_sup.diff | 79c9cfba17346bcb00810129840c9c565f9f6be15a0c8ed72608f1bb457e6ab2
C3397 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\CLAIMS_HANDOFF_AB_LIVE_AND_S0_29I.txt | 35ce2664aa455616f3ea3b370d6c16b9ae83258670fa28d0fe745c56829d0d8b
C3398 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\zero_port.py | f37c7d25da26b3f88b6d207acfbe318d331bae22cb038bbac3482dbb9c374167
C3399 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\zero_port.txt | 60454c2ecc8c4e77ab6f5af594ec9ae23a3535fa5067c551e945bad801f30dfb
C3400 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\PORT_SUP_FIXED.md | 21f9199d5b57c7ff5ce4ff5ec5854eda62fdc2ca221c5776a6c385c91e0f342b
C3401 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\CLAIMS_PORT_SUP_FIXED.txt | 642f31ddf023f644742a2e1ecb399b35cf8b548e41c76ce2d8b55ec262030084
C3404 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\owner_next_r2.py | c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8
C3405 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\zero_hook.py | 497823d9e00da59319b04bd54a2a9aeb42912b523e950b97884f8b0e595d5bab
C3406 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\zero_hook.txt | b3a2effdfe74562dcdde26228ad5d1ca56fbf195c2ba26a11f312aad3d8564c5
C3407 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\wf_shape.py | 8c1f728ce32bd35e86e2d26b1fbb691b64ed83be9c3b29b37d542eee7939b2f9
C3408 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\wf_shape.txt | 711867fecd9d063160caec7b3e8255b7bd8fb1884a7d2acd9a39f82c974897ee
C3409 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\audit_child.py | 140be58b6d9c200181addf94e0b60dd782b417c756464dceb30be81300dec9b9
C3410 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\probe_hook.py | 5cfe6933e7fa2341f08ec94b167affd0aecf64456b9558b26960cfda2591436c
C3411 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\PLAN_HOOK_SUP.md | 29f5ec20df7789166c4c5c8d920397ccf6e56d647015bc722b5549851b67574a
C3412 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\CLAIMS_PLAN_HOOK_SUP.txt | d315355c2d4c0eab22e38c6d0b2737c22f9c02a4f63f18a1bc20abbf5062ad5f
C3413 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\gate_hook_sup.txt | a906c1d4f6a904744df68642f0d3b564b7e8d1e7ef7cb14c18ad35d2970e7022
C3414 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\probe_hook.txt | 9b50ad573c0bd9b1c7364ac7672a3b1c1c8fd52fe4aaf82795be9a0bb01c9ef7
C3415 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\editor_first.txt | a018573e2712470745379d12e0ce68633f62926dbfcbe2d4eafc32008018204e
C3416 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\editor_shape.py | c9358d11e18ad11214d94deafad5e2f6ecee48f950cbdfb3af747a22ff5ec16c
C3417 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\editor_shape.txt | 948a0887efcaebd2721de45c797f756079667eafbbec2fe541b79f6d9c9d30c9
C3418 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\OPEN_ORDER.txt | b4095ea240c4149409d506a355b317a99844f0baa4259661390eaed78cd5b414
C3419 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\editor_fixed.js | bdfb5ba86c41def66b647fb27d5c4639ef3e8f3a1ca1c692eeda4ff2e800de21
C3420 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C3421 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\audit_child_open.py | cb1a88ac50e50c72c55866711e74c5606f11b3a724ef45a109c504eff7eaf3c1
C3422 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\standin_sup_open.py | b653a4d3584690a610ffafef45229c375c1bdcb41fb194d3df4af2e4ac6e90e1
C3423 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\diff_open.py | df8e9f81bbaaae941ba9af08c51f6e89225b8c5536c9ccdacf7f2019a0960f85
C3424 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\diff_open.txt | acdda5ec0eb0622863128c96f35951e25aede3589ff2a530db6bfd0a2a680a04
C3425 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\open_order.diff | 832cecd84b04ffa3c243d5fd71972ee397c7cabaf20560cbd0d91a521a0d5086
C3426 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\runtime_open.tsv | bf3f4c1e7d95d035240cabd4998026e9c778f14c0bf745070f7510ca14e5af33
C3427 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\check_sup.py | 6f8bd804280ffba9335b81f747f191f1c36cddd4069434bf0b1c5bf5b2cc8d74
C3428 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\PLAN_SUP_OPEN.md | 8d771baa170a1176795c8f022f0ac0ca0c8028fe796b2009dd77159265a59081
C3429 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\CLAIMS_PLAN_SUP_OPEN.txt | 2f99eea312ab5e21f791f2d3171dc5af0b3e2964b569a54914cbf4c55c3b5dcc
C3430 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\gate_plan_sup.txt | 6b6e94c785cba3923923d588bc3544534028398e32e873575e4d81562f5f1ab4
C3431 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\check_sup.txt | 702da5bd4c0b9758609b5180c04ba7e01bd91421446fef4a53cd783e79dfe7cc
C3432 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\pages_supervisor.js | 77fb6bd3b21de2918ea62e388e31fb75a37402cb40155bddb91b09ebbb56cde6
C3433 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\session_sup.json | 20f8d96bb5f6b1569f3a9a76da2d42dec43cbf83564fe1cddcb2892d6f3fc643
C3434 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\audit_sup.py | 58cd2256882ab3a94d8ced522bceb844b745e24c4a7f05327126c49ac68dc1f3
C3435 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\audit_sup.txt | b51387ea8ab2c2787edd31dfdd99c8dd4d0b5f7f2b5bd2e27181422731f0d242
C3436 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\premises_sup.tsv | e9de8114bb07f477f6679aa0951030c5522f25a41c258618dbaadc67548fecfa
```
