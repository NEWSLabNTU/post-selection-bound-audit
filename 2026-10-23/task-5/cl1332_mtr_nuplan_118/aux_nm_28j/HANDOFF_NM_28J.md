# 28J　MTR nuPlan 开发分颗补证及 N10 初版停报 [C3300][C3430][C3452]

Tier 1 - 错把主账放行或程序可用当作噪声签收会高报覆盖。按各颗原单、程序及回执分开核对，保留首份失败 [C3300][C3307][C3452]。
Action: none
台北 2026-12-28 23:10。交统筹核行政证据与本机首拒。本件只写 aux_nm_28j，依据点名的普通源码、交付清单、行政件及本机手例。无现场、真实研究输入、评分或外部费用。补单另在 aux_nm_28j_parent 留证，下面第 4 节记初版首拒，补单有独立验收记录 [C3300][C3301][C3505][C3600][C3601][C3603]。

## 0　派发与条件 [C3401][C3480][C3300]

第零步先验原派发相邻回执及填后正文，核十一件和两技能。四对正文及相邻回执末行、填后摘要相符。第 07 版 research-core 和 research-analysis 摘要在第 15、17 行。原核收与原交接保留专用噪声、范围与真实接收边界。本次沿声明向前追到程序，不改变原判。未发现与本岗派发理由相反的原件。原停点保持 [C27][C1800][C3300][C3301][C3302][C3303][C3304][C3305][C3306][C3307][C3308][C3480][C3401]。

## 1　N08 和 N09 的原签发与下游 [C3430][C3483][C3485]

- **N08 对应 07**。118 原交付旁证第 5、53 行的原引号 C02、C47 指向派发与 START_PROD_S07.sh。原派发第 46–49 行只放行正式和证书。启动器内两段作业与原引号 C24、C25 各自摘要相合，均为 ledger、全选、自然序。启动器第 147 行调用 ledger_4090_s07_pc.py，本机对应源码第 65 行可收 ledger、originals、future，不能接收 noise。原旁证还指向全比程序。链条到两账放行与比较，不能给噪声覆盖或签收号 [C3454][C3456][C3457][C3458][C3558][C3560][C3520][C3521][C3522][C3531][C3532][C3482][C3483][C3484][C3485]。
- **N09 对应 08**。118 原交付旁证第 4 行的原引号 C01 指向本颗放行件。第 11–14 行的正式、证书各一份，与本机两份 JOB 对应，原第 23 行排除评分。生产输入页第 55 行只对 chain_prod_s08.sh 作文本引用。该脚本第 14、20、29 行按 ORDER 选作业，调用 ledger_4090_s08_pc.py。逐名核本机两个包各两处，实际同名源码在 s08_seed/tools，第 66 行允许的三类仍不含 noise。上述源码定位不证明现场加载了哪个字节版本。原查因、装批及槽序处置照旧 [C3455][C3459][C3460][C3461][C3462][C3463][C3464][C3559][C3523][C3524][C3525][C3526][C3527][C3533][C3534][C3500][C3501][C3307]。
- **各自下一跳**。由统筹向原噪声签发与接收方分颗接查适用登记、专用令和同批作业清单，随后核加载程序、工件覆盖、退出、逐件读回、零幅原判和交接号。本次所核两条主账链均未给出这项专用令、经手人与终收，不能据此认定没有生产。06 只证明其自身的格式和原交付所列范围 [C3300][C3307][C3483][C3485][C3501][C3418][C3419]。

## 2　A04 从构建到声明的新增连接 [C3465][C3466][C3485][C3499]

- 原构建交付第 33 行给清单及每窗双摘要入口，第 63 行给原引号 C11 的规范摘要。构建检查第 16–23 行比较登记次序、缓存成员、数组、清单与输入摘要。原 28I 比对止于交付旁证中的直接引文，本次改沿作业声明逐一对接，未打开清单实物 [C3307][C3465][C3466][C3528][C3529][C3530][C3497][C3499]。
- **06** 的 QUEUE_S06 声明八条回读，其中一条同时充当 V 和 R 的正式账参照。八条的清单参数和十二份噪声作业的清单声明各自匹配构建端。核对位置在 records/bindings_j_r2.txt 第 19–39 行。十二份为两卡候选，不计为十二次实跑 [C3467][C3468][C3498][C3499][C3539][C3540][C3418][C3419]。
- **07** 由启动器内两份作业核到同一清单。**08** 由放行件所指两份作业再独立核到该清单。四份的清单摘要、总窗数与构建者声明相合，各为全选、自然序。证据分别见 records/trace_j.txt 第 38–45、46–53 行。证据达到作业声明层 [C3484][C3485][C3535][C3536][C3537][C3538][C3463][C3464]。
- **未接到的第一步**。仍要原域按颗出具实际主视图到上述清单的同批原序对应。历史保管方另需证明纯历史来源、双摘要与掩码、录制和车日、锚速与缺失。原域还需截断前完整有效池、原槽及槽外身份、合法替换和紧排后同键见证。主账清单声明不能替代实际签收或逐窗资格。保持未知，原适配未重跑 [C3475][C3476][C3307][C3466][C3485][C3499][C3505]。

## 3　N10 可分接的原格式 [C3418][C3419][C3420][C3430]

- **生产版本**。原 06 交付目录将六种逻辑作业各列两份。零幅 N2、N1 用 check，正幅 N2 两个索引、N1 和 N1b 各一个索引用 production。索引首项也可为正幅，必须看 zero、method 和用途。每对两卡声明共用一个目标，队列任务名与 JOB 名分开。队列按已选 lane、作业字节、核心摘要与放行文件对应。06 演练制单与演练判定没有充当生产口 [C3467][C3468][C3469][C3470][C3471][C3472][C3473][C3474][C3510][C3511][C3512][C3513][C3514][C3515][C3477][C3478][C3486][C3487][C3488][C3489][C3490][C3492][C3418][C3419][C3432][C3556]。
- **作业及回读**。chain118 第 99、221、262–264 行分别给出任务完成、账本与 CPU 命令的退出字段。noise 绑定单件实际选择，ledger 对 HEADER 原字节及 RESULT，readback 以 CPU 原命令输出位置、作业可选摘要集、清单及数量核对。外部正式账仅作 main 锚点。零幅和正幅读回独立，各自就绪便可核，不能由汇总推得逐窗抽次和尾批 [C3411][C3413][C3414][C3418][C3419][C3420][C3438][C3439][C3447][C3553][C3555]。
- **原门**。原队列 V 和 R 直接依赖对应零幅账任务与正式账回读。原输出没有独立作业身份，需凭两个父任务、原命令参数和目标位置对接。V 对五数组采用同形同类型下的数值相等及输入核对。R 按原六路、首选、输入和次序判定，保留全路诊断独立口径。通过且需查因可同时成立。适配保留原布尔和查因位，不接窗口明细，不改判据 [C3415][C3416][C3418][C3419][C3437][C3445][C3446][C3448][C3551][C3552][C3554][C3563]。
- **覆盖与交接**。抽号用全体窗口字节序排名，输出按原序，N1 与 N1b 过滤无候选窗，N2 用全窗。成员核同件账本、侧记录、独立抽数和实际批界后才可接原接口。原域须独立确认这些投影确属同一清单与分片。缺侧证留 PENDING_SIDE，主账不转噪声成员。最终仍由原批生产投影、原判、专用许可和各自用途回执决定接收范围。这里描述程序接口，验收情况见第 4 节 [C3410][C3411][C3412][C3417][C3420][C3434][C3435][C3436][C3440][C3441][C3442][C3443][C3449][C3561][C3562]。

## 4　初版计划与首拒 [C3450][C3451][C3452]

- 先锁原计划和原检查，预定七组 17 正与 23 反。初版首次执行退出 1。首份 records/accept_j.txt 第 8–32 行有 25 项相符，第 33 行 P5 错父任务被拒但归类错误，余 14 项当次未执行。未据此改预期，也不把计划的文证通过写成初版验收通过 [C3421][C3450][C3451][C3452][C3557][C3545][C3546][C3503]。
- 初版第 237–238 行把父任务比对和退出条件放在一起，先给 READBACK_EXIT。手例第 194 行要求 READBACK_ARGS。原始输出、首拒后文件摘要、诊断及原检查都保留。新的工程单只允许拆出父任务比对，另处核证，初版保持首拒 [C3420][C3421][C3452][C3502][C3503][C3541][C3542][C3543][C3544][C3545][C3547][C3550][C3600][C3601][C3603]。

## 5　前提、工具及命令扫描 [C1800][C3504][C3505]

- v4 E 的独立工具修正。清单引用脚本首次把第 33 行两栏正文按四栏声明解析，首次输出第 19 行留存。原值诊断第 2–4 行明确第 63 行才是同一份文件的声明。另版仅改取行和独占输出名，原 17 个输入、比较和预期不变，复核一次退出正常。此修正与 P5 首拒分开 [C3494][C3495][C3496][C3497][C3549][C3453][C3498][C3499]。
- 前提、背景、工具逐行见 records/scan_j.txt 第 81–171 行。第 2–80 行为本次派发至初版停报快照的 Codex 原会话工具输入扫描。75 次调用中第 66 行命中一次草稿编辑，系锁定计划前修正新写脚本的反例总数和手例显示。第 68–71 行才写计划、核文证并首次执行。脚本只核工具入参，不展开运行时子调用。扫描后另有本机文稿、摘要核回及独立补单，补单单列底单。无站点读取或服务器指令 [C3504][C3505][C3548][C3421][C3450][C3452][C3600]。
- 路径范围见 edges_j.py 直接来源目录及 entry08_j.py 第 42–50 行四个明确程序名的逐名核对。未将未接到凭证等同文件不存在，没有需补列的真实输出目录。文证工具按绑定来源读普通文件，不读取引用所指的研究对象。首拒交统筹，未对原号发起作业 [C3482][C3483][C3500][C3501][C3505][C3300]。

SUPERSEDED-OK DISPATCH_PARALLEL_28J.md 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3300]。
SUPERSEDED-OK CLAIMS_DISPATCH_PARALLEL_28J.txt 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3301]。
SUPERSEDED-OK RECEIPT_AUX_28I.md 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3303]。
SUPERSEDED-OK CLAIMS_RECEIPT_AUX_28I.txt 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3304]。
SUPERSEDED-OK FOUR_DECISIONS_28I_r3.md 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3305]。
SUPERSEDED-OK CLAIMS_FOUR_DECISIONS_28I_r3.txt 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3306]。
SUPERSEDED-OK HANDOFF_NM_28I.md 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3307]。
SUPERSEDED-OK CLAIMS_HANDOFF_NM_28I.txt 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3308]。
SUPERSEDED-OK ACCEPTANCE_PLAN_NOISE.md 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3410]。
SUPERSEDED-OK ledger_4090_r3.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3411]。
SUPERSEDED-OK noise_rows.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3412]。
SUPERSEDED-OK chain118.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3413]。
SUPERSEDED-OK readback_ledger.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3414]。
SUPERSEDED-OK judge_noise_prod.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3415]。
SUPERSEDED-OK compare_ledgers.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3416]。
SUPERSEDED-OK nm10_i.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3417]。
SUPERSEDED-OK nm10_j.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3420]。
SUPERSEDED-OK accept_j.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3421]。
SUPERSEDED-OK PLAN_NM10_28J.md 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3450]。
SUPERSEDED-OK CLAIMS_PLAN_NM10_28J.txt 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3451]。
SUPERSEDED-OK accept_j.txt 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3452]。
SUPERSEDED-OK CLAIMS_REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.txt 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3454]。
SUPERSEDED-OK CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3455]。
SUPERSEDED-OK DISPATCH_MTR_NUPLAN_118_20261222.md 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3456]。
SUPERSEDED-OK START_PROD_S07.sh 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3457]。
SUPERSEDED-OK ledger_4090_s07_pc.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3458]。
SUPERSEDED-OK RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3459]。
SUPERSEDED-OK PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3460]。
SUPERSEDED-OK chain_prod_s08.sh 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3461]。
SUPERSEDED-OK ledger_4090_s08_pc.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3462]。
SUPERSEDED-OK DELIVERY_CL1017_20_DEV_INPUT_20261212.md 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3465]。
SUPERSEDED-OK check_all.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3466]。
SUPERSEDED-OK DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212_r2.md 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3467]。
SUPERSEDED-OK QUEUE_S06.json 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3468]。
SUPERSEDED-OK HANDOFF_NM_A04_28D.md 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3475]。
SUPERSEDED-OK HANDOFF_NM_A04_28H.md 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3476]。
SUPERSEDED-OK judge_noise.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3477]。
SUPERSEDED-OK make_noise_jobs.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3478]。
SUPERSEDED-OK bindings_j.py 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3494]。
SUPERSEDED-OK bindings_j.txt 仅沿原指向追源、核初版或保存首次记录，后件不代原证 [C3495]。

```claims
C3300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PARALLEL_28J.md | 50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8
C3301 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PARALLEL_28J.txt | e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3302 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_and_pre_28j.json | 6a0e140cceaac5d996d55ee28caf4f15974a59d6413a4e79fef7cea313f083e7
C3303 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28I.md | b196adf8f934f7ed1f4fd98c8c6984d11e9de96dbc8f3ea6ec2e9444004796ed
C3304 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AUX_28I.txt | dade7b868d2a20020048a587162d9272b47f9b9a7b71fc7c653cc879a86ee30c
C3305 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_DECISIONS_28I_r3.md | 6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77
C3306 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_FOUR_DECISIONS_28I_r3.txt | 7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6
C3307 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\HANDOFF_NM_28I.md | 737affec66fe6162ca03c54a1191872e478c7850b4b5868bd01a069a773b34f9
C3308 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\CLAIMS_HANDOFF_NM_28I.txt | ff3f8be598529b3c78aca1df4f6e9ccd1f3efa13ed45cc29e2da9fd8afe1630e
C3401 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\step0_j.txt | 296540e49cbfba9e01b9bb101a1c05cf5695d11be03708d3d8f51b64d974e917
C3410 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\ACCEPTANCE_PLAN_NOISE.md | 103e8fe8dc8fd0620f4786f42d0b1388071e790a05157d183ed9c24c6c590498
C3411 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\ledger_4090_r3.py | b98bcae8e26bd6cac6a4e3076601a4f3018590922f564bde8ed3f058c2f87865
C3412 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\noise_rows.py | 2c032be31edcaffa6e386410259c72f14bc9f76b9d5771ace5a989d0b3fa9475
C3413 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\chain118.py | d14b9634f3311fa98443c8726a9b0c3b91b765be41c0473eb6bd02f8bb324366
C3414 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\readback_ledger.py | 537463c8ff3be7335ab372c1d7eeaa5240db986198b44240bfbbe30a2f753790
C3415 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\judge_noise_prod.py | acc50d0505a8ddff5a28f86d332f41e675c570176b69cc3127c518740e3984e2
C3416 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
C3417 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9
C3418 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\route_j.txt | 16103c5088ed0adccc8d309a4ca51f498c8fe47a2bca8a8d325f4acbad9f9b76
C3419 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\parents_j.txt | cb2e38c3f61fb0be4dbe2a4d53c047e032ccb55795fe2fbee652e9fb769225ab
C3420 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\nm10_j.py | c6c5e9241e87eb6f111e2ed37498dc85459e42809eec62645ff8283b32df7249
C3421 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\accept_j.py | 3493f8e2e6af9f1279635702ae68a34d716c51c0d9e45580404201cbe9702682
C3450 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\PLAN_NM10_28J.md | b310eb374be969c0fd1ad198d38a6d0d8d4b9bffee7d10b062377126b2c71116
C3451 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\CLAIMS_PLAN_NM10_28J.txt | 66659b2bc5077b9656db9ff87ee3538e88676857042c91f108ca167545d5b0b1
C3452 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\accept_j.txt | d83a6c4c378f6fc755dc432efa102ee357c339b373cbcf191b0b23746fd13953
C3453 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\bindings_j_r2.diff | 82fa8d2d2e2893f1f040758082db770cf2ca09b8410420b3ba6f2598cf9cef3d
C3454 | sha | T5\cl1332_mtr_nuplan_118\exec\CLAIMS_REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.txt | 538970b31abe55dd58ab5c8461a279bc3e2f68ec9ccd59e43abfe3ecf80f47b7
C3455 | sha | T5\cl1332_mtr_nuplan_118\exec\CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt | b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8
C3456 | sha | T5\cl1332_mtr_nuplan_118\DISPATCH_MTR_NUPLAN_118_20261222.md | ed96ae0291a6681f58e78781a91dbd07da1d7a81389f86472d855b480113ede4
C3457 | sha | T5\cl1332_mtr_nuplan_118\exec\s07_r1\start\START_PROD_S07.sh | b18328bc2761e65f540808e9c827f5069ec402b6ea6bbc4d53b6b7b794e646a4
C3458 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C3459 | sha | T5\cl1346_mtr_nuplan08_release_20261225\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md | eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616
C3460 | sha | T5\cl1332_mtr_nuplan_118\exec\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md | 32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4
C3461 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_release\chain_prod_s08.sh | 7da571f6320b9cf48ecca02a30dc576bed2c3e25f99de8d0fb650226154b17bc
C3462 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\ledger_4090_s08_pc.py | 468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262
C3463 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_formal_s08.json | 2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f
C3464 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_certificate_s08.json | 511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c
C3465 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | cad55aac5b562b58c556d9511e1d203d6f31f3332a1fab269042aa7a28c5d2ab
C3466 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\check_all.py | 4591beac75a586009c691f1d4b783a63479a6c1f93d5947dd87d4b98c7e6a16d
C3467 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212_r2.md | d56c68d50aaf59abc8fd3abc9d44e0cde00c907d7b2efe9833be35edcfccecdd
C3468 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\QUEUE_S06.json | 9ba3e3a4f0cf1809156181268af8a4956982ac10383c17a822ad9225abe2be95
C3469 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_zero_s06_gpu1.json | f5e6a72198b27bc54787821ecbb8650948e761e5aab92ffa3bb2719df61999dc
C3470 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1_zero_s06_gpu1.json | 033925b05a221474a246cdf409d729093e5e5707777a5c29e56c7f509c636c5a
C3471 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_01m_s06_gpu1.json | 9ffc3d5cad20e04afd5d2602f48302d9e90fc882f5d1140e88ea791785563bf7
C3472 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1_01m_s06_gpu1.json | 4412011e404a11268aebb59b26d23af21dc774f48e20540507213d4703de9eb5
C3473 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1b_01m_s06_gpu1.json | 822199e598d32239c187645f50e41d9b3e6fc925ec1a971cda0215768de0bbd2
C3474 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_001m_s06_gpu1.json | 029a3bc597a668ec4e10f1e0a155450c4ae0e5af2f3c8566393a3ac38396a9db
C3475 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\HANDOFF_NM_A04_28D.md | ccc84ef1a9a05135eec8bc3f0b27d7c0c3c50124b83084bda1e4ea4052a14577
C3476 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\HANDOFF_NM_A04_28H.md | 657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f
C3477 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\judge_noise.py | 2b872892cc1c9f166e88c541109ee996b2b51f761f01dfe346aef523f1dd7ef1
C3478 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\tools\make_noise_jobs.py | 0c90c12b0ea963bc5689b813534e9f519944db1fb7d107d91952fea6666b30d0
C3480 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\step0_j.py | 807e0761206625707ca33fa4ea298c8541f09230b4b9dc317a388e7b843331d2
C3482 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\edges_j.py | 025e76318f90fad13c783e6a98de4ee5fca095bbdd62961de62346eb9e7ef1c8
C3483 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\edges_j.txt | 44cf4111c444517b2ef86e55bf2928153019278c96aa783a3a43cd9f51fc707e
C3484 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\trace_j.py | e4820035f6f35b4127e61c888ab930a20d10e090f2b835ef0e250c8937906713
C3485 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\trace_j.txt | 026ffca6601a1711236fb8d50017d2ff8f1402608fb9cb25a400fbceb3301e87
C3486 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\producer_j.py | 757b3764c83146f3435859a93286742eb76ba2692a3e24143936d0d1a6e6ffd7
C3487 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\producer_j.txt | a2b27892891de3b0b5ff35bad71082a57c87f95c67641627dc8b2394034acd5d
C3488 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\interface_j.py | 464eec83d0ecf22e0277a62c154fa5a0eb1d7be343cda363579268ae5711398a
C3489 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\interface_j.txt | 79868f30d80082e0a3db6e971f73443445a95edd4ac665ef1e544a1592ed899f
C3490 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\route_j.py | f475bad2db04c4fb8502719921eec67a8fe3847f43bf1b4a866fa706415dae0c
C3492 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\parents_j.py | d6293cd9aa2412f462a260641f88e1f543ec04b40dcd523f0274b4012fe0a4f2
C3494 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\bindings_j.py | a9f33f5722db3df8ad91a1d56d29a8733524826e9d3c029297ee21b399139cb2
C3495 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\bindings_j.txt | db64cc02180c7ee9c2bf010881b99ede5dd3dc8eef43125a762a4e034f850596
C3496 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\inspect_format_j.py | 633869d5eb87cbc3b4f7f4d5ae11787b6438fe06a7bc8d795aa807b08abaa2e2
C3497 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\inspect_format_j.txt | 19378ff5c3de3da918e9360ff42a6bc7af192f608dc7d379c02b5d64817dfc81
C3498 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\bindings_j_r2.py | db8fd37261bbeec4368d1d9e1c19c4b36e001fe117967fa6ea11576a6477a66c
C3499 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\bindings_j_r2.txt | d46f62601693a0b267f270713dc39dc86cf9c701330a13be1c668a825ac9a09b
C3500 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\entry08_j.py | f2177097d1c38ac44dfa867f04635be0c9c989bbbe738fd0ed7562c85c7219b4
C3501 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\entry08_j.txt | d4ab2462b6bc0a0d1a91693a37263b8dce894ebe7caafa3f343bd92578b97e03
C3502 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\diagnose_p5_j.py | c2c1830c15fa1688ba2c27510ca653317345f84d59379c0ccbdc969ae51ba034
C3503 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\diagnose_p5_j.txt | 24a5dd89d4a6601d3835cdc9d46cf252deb251060e0dfc337edf06fa7749f9e9
C3510 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_zero_s06_gpu0.json | 0ca9a9dd123da246d419a0e7080b292682261e6b4496e0dac7379d345c6f7209
C3511 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1_zero_s06_gpu0.json | a1f14978f2fe0492e59b183ad1e0142602ce29cf8dec49037cb139e21260ba80
C3512 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_01m_s06_gpu0.json | 5f56d72ddab8b1a6c288f7f3aeaf48f13bb48536081da9ad68c7aa4e93e5222e
C3513 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1_01m_s06_gpu0.json | 13e5b9e7ff41bd9c99d088b181824b7507f39379bb2c7d82ad24eaef739483fd
C3514 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1b_01m_s06_gpu0.json | 111c60b393b71e44b058a4941faa18b7633bdef4d030da5fa1c86a13f177a7f3
C3515 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_001m_s06_gpu0.json | 57100a5b2b48192f45aafca7e59c7bcbe1ca8fe90e267f68f6b4396b0b3ad66f
C3504 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\scan_j.py | ed18c4acda14420091a7d0c32e48a85228be19772db0863f1d5c58f77b6d1fee
C3505 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\scan_j.txt | 43c33441052cfc7f2c00ed7bca8a7a84e9dd9b3b2c3f74196177ea3c9d95cb67
C3600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_N10_READBACK_CLASS_28J.md | 2f88e1212091f575e03c661ced99cd93eb17c3a47fbffd118908bffab3786789
C3601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_N10_READBACK_CLASS_28J.txt | 3902074ac892f5674d11480b51232d0a6aee5d0a5a4b31afeab9e3e81b6e9365
C3603 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\step0_parent.txt | cf025939d9c245a4d885013268c999327486e53f8c5c4aae39490476ad298201
C3430 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PARALLEL_28J.md | 16 | contains "严分零幅、主账与噪声"
C3431 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PARALLEL_28J.md | 20 | contains "先锁计划和核验脚本"
C3432 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\chain118.py | 131 | contains "v['job_sha256'].encode() not in doc"
C3433 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\ledger_4090_r3.py | 71 | contains "job['zero'] or job['selection'] != 'all'"
C3434 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\noise_rows.py | 32 | contains "over ALL evaluation windows"
C3435 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\noise_rows.py | 40 | contains "occupied * candidates"
C3436 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\ledger_4090_r3.py | 98 | contains "if r['n_actions']"
C3437 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\judge_noise_prod.py | 63 | contains "'cause_needed'"
C3438 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\readback_ledger.py | 63 | contains "'ledger_jsonl_sha256'"
C3439 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\ledger_4090_r3.py | 424 | contains "header_sha256=sha_file"
C3440 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\ACCEPTANCE_PLAN_NOISE.md | 15 | contains "尾批取实际长度"
C3441 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\noise_rows.py | 52 | contains "window_ordinal=ordinal"
C3442 | line | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 145 | contains "def review_nm10("
C3443 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\nm10_j.py | 323 | contains "old.review_nm10("
C3444 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\accept_j.py | 235 | contains "eq('coverage',counts,[17,23])"
C3445 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\ACCEPTANCE_PLAN_NOISE.md | 13 | contains "登记的 V 门"
C3446 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\ACCEPTANCE_PLAN_NOISE.md | 14 | contains "登记的 R 门"
C3447 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\chain118.py | 99 | contains "'pass': bool(ok)"
C3448 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\compare_ledgers.py | 46 | contains "== b[k].reshape"
C3449 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\readback_ledger.py | 44 | contains "('N1', 'N1b')"
C3520 | line | T5\cl1332_mtr_nuplan_118\DISPATCH_MTR_NUPLAN_118_20261222.md | 46 | contains "本件就是 07 两份生产作业的放行件"
C3521 | line | T5\cl1332_mtr_nuplan_118\exec\s07_r1\start\START_PROD_S07.sh | 147 | contains "ledger_4090_s07_pc.py supervise"
C3522 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 65 | contains "('ledger', 'originals', 'future')"
C3523 | line | T5\cl1346_mtr_nuplan08_release_20261225\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md | 11 | contains "放行下面两份作业在 118 上的生产"
C3524 | line | T5\cl1346_mtr_nuplan08_release_20261225\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md | 23 | contains "不读标签，不评分"
C3525 | line | T5\cl1332_mtr_nuplan_118\exec\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md | 55 | contains "chain_prod_s08.sh"
C3526 | line | T5\cl1332_mtr_nuplan_118\exec\s08_release\chain_prod_s08.sh | 20 | contains "ledger_4090_s08_pc.py supervise"
C3527 | line | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\ledger_4090_s08_pc.py | 66 | contains "('ledger', 'originals', 'future')"
C3528 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | 33 | contains "每窗两个文件的摘要"
C3529 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\check_all.py | 18 | contains "members equal the accepted cache"
C3530 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\check_all.py | 21 | contains "windows_jsonl_sha256"
C3531 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\trace_j.txt | 30 | contains "matches C24 observed True"
C3532 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\trace_j.txt | 32 | contains "matches C25 observed True"
C3533 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\trace_j.txt | 34 | contains "matches C02 observed True"
C3534 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\trace_j.txt | 35 | contains "matches C03 observed True"
C3535 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\trace_j.txt | 40 | contains "7F C11 direct match"
C3536 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\trace_j.txt | 44 | contains "7C C11 direct match"
C3537 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\trace_j.txt | 48 | contains "8F C11 direct match"
C3538 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\trace_j.txt | 52 | contains "8C C11 direct match"
C3539 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\bindings_j_r2.txt | 20 | contains "formal reference of ['V', 'R'] listing equals C11 observed True"
C3540 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\bindings_j_r2.txt | 39 | contains "C45 listing equals C11 observed True"
C3541 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\nm10_j.py | 237 | contains "needs == [job.task]"
C3542 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\nm10_j.py | 238 | contains "'READBACK_EXIT'"
C3543 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\nm10_j.py | 245 | contains "'READBACK_ARGS'"
C3544 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\accept_j.py | 194 | contains "'P5 wrong readback parent','READBACK_ARGS'"
C3545 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\accept_j.txt | 33 | contains "observed 'READBACK_EXIT' expected 'READBACK_ARGS'"
C3546 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\accept_j.txt | 54 | contains "AssertionError: P5 wrong readback parent"
C3547 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\diagnose_p5_j.txt | 32 | contains "No new acceptance call."
C3548 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\scan_j.txt | 79 | contains "call count 75"
C3549 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\inspect_format_j.txt | 3 | contains "line 63 column count 4 label 'C11'"
C3550 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PARALLEL_28J.md | 22 | contains "超出即留原证停该支报统筹"
C3551 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\judge_noise_prod.py | 56 | contains "c['rows_failing'] == 0"
C3552 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\judge_noise_prod.py | 49 | contains "fail = ~order"
C3553 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\chain118.py | 221 | contains "rc=rc, waits=waits, continued=fails"
C3554 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\judge_noise_prod.py | 60 | contains "formal, zero, windows, rows, out"
C3555 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\readback_ledger.py | 93 | contains "d, job_sha, listing, listing_sha, windows, actions, out"
C3556 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\ledger_4090_r3.py | 66 | contains "'future', 'noise'"
C3557 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\PLAN_NM10_28J.md | 9 | contains "17 项正向观察与 23 项单错拒收"
C3558 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\edges_j.txt | 5 | contains "parent 07 5 C02"
C3559 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\edges_j.txt | 18 | contains "parent 08 4 C01"
C3560 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\edges_j.txt | 9 | contains "reference 07 53 C47"
C3561 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\nm10_j.py | 264 | contains "'PENDING_SIDE'"
C3562 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\nm10_j.py | 278 | contains "return old.Member("
C3563 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\nm10_j.py | 302 | contains "return Verdict("
```
