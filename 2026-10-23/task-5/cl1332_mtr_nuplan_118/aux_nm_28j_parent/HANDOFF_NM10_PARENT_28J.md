# 28J　MTR nuPlan 开发 N10 父任务归类与本机验收交接 [C3600][C3616]

Tier 1 - 错父任务若归为退出异常会误导查因。对原版逐处比对、保全首拒，用完全相同的手例和断言核修订版 [C3600][C3608][C3609][C3627]。
Action: none
台北 2026-12-28 23:11。本次在 aux_nm_28j_parent 完成 N10 接收端工程修订，供统筹核收。适用范围为本机行政格式和虚构手例。没有站点动作、真实研究读取、评分或对外开支。N08、N09、A04 和初版停报另见上级原交接，原停点保持 [C3600][C3601][C3610][C3611][C3616][C3618]。

**结论**　修订版按计划首次完整运行退出 0，七组 40 项与预期相符。第 33 行错父归 READBACK_ARGS，第 34 行账本身份不一致归 JOIN。只核接口，不凭此作任何颗的真实签收 [C3614][C3615][C3616][C3630][C3631][C3636][C3637]。

## 0　派发与第零步 [C3600][C3603]

原第 07 版 research-core 和 research-analysis 的摘要见原第零步第 15、17 行，按 v4 执行。先核补单和相邻回执，再核原计划、旁证、初版、脚本、首拒、版本和纪律。九件相符，两个回执均为填后同摘要且末行通过。补单第 6 行的判断与首拒、原脚本及诊断一致，未见相反原证 [C27][C1800][C3401][C3602][C3603][C3600][C3601][C3450][C3451][C3420][C3421][C3452][C3503][C3620][C3627]。

## 1　旧件、差异和替代范围 [C3604][C3607][C3608][C3609]

- 保留 aux_nm_28j 下 nm10_j.py、accept_j.py、PLAN_NM10_28J.md 和相邻回执，首份 records/accept_j.txt 第 33–54 行留 READBACK_EXIT 与断言失败，原诊断保留。初版验收仍记首拒。修订前先写 parent_change.txt。新版供本机对接，未改签或覆盖旧件 [C3420][C3421][C3450][C3451][C3452][C3503][C3613][C3604][C3644]。
- nm10_parent.py 的 SHA-256 为 f0cf5bb84d96e3e8475d1a4e34a4698f8a0531b07d9f1ccc7348ee58673fcebb。只拆初版第 237 行。父任务不匹配先报 READBACK_ARGS，两个通过标志和退出码仍报 READBACK_EXIT。参数、摘要、覆盖与用途核验保持。原版与新版逐字节对应见 records/parent.diff 和 records/diff_parent.txt [C3420][C3605][C3607][C3608][C3609][C3622][C3623][C3639]。
- accept_parent.py 的 SHA-256 为 75e1c9007bcf47f523694a45d1e37051b335d059b567003e420edcc8cc1062cc。仅第 10–12、14、239 行换模块位置、计划及回执位置、候选摘要和独占输出。第 16–238 行原样，连同原第 194 行反例及总数断言。原 28I 仅供类型与 review_nm10 调用，未重跑旧套件 [C3606][C3421][C3417][C3608][C3609][C3624][C3625][C3626][C3640][C3641]。

## 2　计划、一次验收和接法 [C3614][C3615][C3616]

- 首跑前锁计划和脚本。计划七项、每项正反预期及来源见 PLAN_NM10_PARENT_28J.md。调用 python -IB -X utf8，参数依次为本目录 accept_parent.py、脚本摘要、填时后计划摘要和相邻回执摘要。按原 17 正、23 反一次执行。records/accept_parent.txt 第 1–7 和 50–56 行核五个文件执行前后摘要及回执。首份输出 SHA-256 为 57eb3ce1af187c8f176ffd5972c7147d9b92b732bc8182f26f6a38ea7018f45e [C3450][C3451][C3614][C3615][C3616][C3618][C3621][C3636][C3645]。
- 第 8–20 行验证两卡候选按实际卡选件，正式账仅作参照，首个幅度索引也可为正幅。全体字节序抽号独立于自然序输出和方法筛窗。第 21–27 行核 V、R 同颗父件，R 的通过和查因可并存。第 28–34 行核账头、退出及回读身份。第 35–44 行核六件虚构成员、缺侧证、抽号、尾批及独立抽数。第 45–47 行经旧接口保留缺许可、原判未过和成员身份错误，第 48–49 行核总数 [C3616][C3411][C3412][C3413][C3414][C3415][C3418][C3419][C3630][C3631][C3632][C3633][C3634][C3635][C3636][C3642][C3643]。
- 接收方式沿原版的原格式约定。由原岗在获准范围内提供已认证的 nm10_i 模块和同批缓冲，按颗构造 Receiver。main 只作正式参照，noise 绑定独立作业，ledger 与 readback 可分接，gate 只用对应父件。member 还需同账侧证及独立抽数。join 比对原生产交付并返回旧接口判断和查因项。实际签发、批次与来源认证、侧记录到原分片的一致性、真实视图及用途许可均由原域证明。接口无文件读取和执行入口 [C3605][C3606][C3417][C3430][C3432][C3437][C3439][C3441][C3442][C3641][C3610]。

## 3　前提底单、扫描与未收件 [C3610][C3612][C3617][C3618]

原分颗补证和初版首拒见 HANDOFF_NM_28J.md 及相邻回执。本轮补充仅取代其第 4 节之后的候选使用状态。07、08 仍分颗缺噪声专用发令、覆盖及交接，A04 仍缺实际主视图原序、完整池与逐窗资格等证明。各颗用于评分及影响量的接收均须沿各自登记查原件。手例不能填这些缺口，未重开历史停点 [C3610][C3611][C3307][C3300][C3600][C3616]。

前提、背景与工具及原样扫描见 records/scan_parent.txt。接本会话上一段末字节，覆盖初版交付收尾与本补单至扫描快照。第 4–21 行计 17 次工具调用，词表未命中。第 23–67 行列角色和陈述号。第 68–72 行列命令及范围。分析工具入参，不展开子进程，之后只办本机文证收尾。无服务器命令。未收件只指行政链未证，没有宣称实际目录缺件。本轮检查无缺失文件项 [C1800][C3612][C3617][C3618][C3638][C3603][C3608][C3616]。

SUPERSEDED-OK DISPATCH_PARALLEL_28J.md 限补单所据历史口径及首拒，候选按本件新版本接收 [C3300]。
SUPERSEDED-OK CLAIMS_DISPATCH_PARALLEL_28J.txt 限补单所据历史口径及首拒，候选按本件新版本接收 [C3301]。
SUPERSEDED-OK HANDOFF_NM_28I.md 限补单所据历史口径及首拒，候选按本件新版本接收 [C3307]。
SUPERSEDED-OK ACCEPTANCE_PLAN_NOISE.md 限补单所据历史口径及首拒，候选按本件新版本接收 [C3410]。
SUPERSEDED-OK ledger_4090_r3.py 限补单所据历史口径及首拒，候选按本件新版本接收 [C3411]。
SUPERSEDED-OK noise_rows.py 限补单所据历史口径及首拒，候选按本件新版本接收 [C3412]。
SUPERSEDED-OK chain118.py 限补单所据历史口径及首拒，候选按本件新版本接收 [C3413]。
SUPERSEDED-OK readback_ledger.py 限补单所据历史口径及首拒，候选按本件新版本接收 [C3414]。
SUPERSEDED-OK judge_noise_prod.py 限补单所据历史口径及首拒，候选按本件新版本接收 [C3415]。
SUPERSEDED-OK compare_ledgers.py 限补单所据历史口径及首拒，候选按本件新版本接收 [C3416]。
SUPERSEDED-OK nm10_i.py 限补单所据历史口径及首拒，候选按本件新版本接收 [C3417]。
SUPERSEDED-OK nm10_j.py 限补单所据历史口径及首拒，候选按本件新版本接收 [C3420]。
SUPERSEDED-OK accept_j.py 限补单所据历史口径及首拒，候选按本件新版本接收 [C3421]。
SUPERSEDED-OK PLAN_NM10_28J.md 限补单所据历史口径及首拒，候选按本件新版本接收 [C3450]。
SUPERSEDED-OK CLAIMS_PLAN_NM10_28J.txt 限补单所据历史口径及首拒，候选按本件新版本接收 [C3451]。
SUPERSEDED-OK accept_j.txt 限补单所据历史口径及首拒，候选按本件新版本接收 [C3452]。
SUPERSEDED-OK DISPATCH_N10_READBACK_CLASS_28J.md 限补单所据历史口径及首拒，候选按本件新版本接收 [C3600]。
SUPERSEDED-OK CLAIMS_DISPATCH_N10_READBACK_CLASS_28J.txt 限补单所据历史口径及首拒，候选按本件新版本接收 [C3601]。
SUPERSEDED-OK HANDOFF_NM_28J.md 限补单所据历史口径及首拒，候选按本件新版本接收 [C3610]。
SUPERSEDED-OK CLAIMS_HANDOFF_NM_28J.txt 限补单所据历史口径及首拒，候选按本件新版本接收 [C3611]。

```claims
C3300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PARALLEL_28J.md | 50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8
C3301 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PARALLEL_28J.txt | e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3307 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\HANDOFF_NM_28I.md | 737affec66fe6162ca03c54a1191872e478c7850b4b5868bd01a069a773b34f9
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
C3600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_N10_READBACK_CLASS_28J.md | 2f88e1212091f575e03c661ced99cd93eb17c3a47fbffd118908bffab3786789
C3601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_N10_READBACK_CLASS_28J.txt | 3902074ac892f5674d11480b51232d0a6aee5d0a5a4b31afeab9e3e81b6e9365
C3452 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\accept_j.txt | d83a6c4c378f6fc755dc432efa102ee357c339b373cbcf191b0b23746fd13953
C3450 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\PLAN_NM10_28J.md | b310eb374be969c0fd1ad198d38a6d0d8d4b9bffee7d10b062377126b2c71116
C3451 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\CLAIMS_PLAN_NM10_28J.txt | 66659b2bc5077b9656db9ff87ee3538e88676857042c91f108ca167545d5b0b1
C3503 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\diagnose_p5_j.txt | 24a5dd89d4a6601d3835cdc9d46cf252deb251060e0dfc337edf06fa7749f9e9
C3602 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\step0_parent.py | bb6688b71b7430fdf71223955b897439692f21a3ead78fcf99c01f074760504e
C3603 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\step0_parent.txt | cf025939d9c245a4d885013268c999327486e53f8c5c4aae39490476ad298201
C3604 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\parent_change.txt | 067ddbba459816e4d11f939329dfb4b29791d6277366031cfe0bfa7c4c5ffaaf
C3605 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\nm10_parent.py | f0cf5bb84d96e3e8475d1a4e34a4698f8a0531b07d9f1ccc7348ee58673fcebb
C3606 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\accept_parent.py | 75e1c9007bcf47f523694a45d1e37051b335d059b567003e420edcc8cc1062cc
C3607 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\diff_parent.py | b869af4ff7f469aa5211875ec0e6599d97862ebca759880db9554898319cc415
C3608 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\diff_parent.txt | 8603bc910bc9ef1768e1845b1ad190080ffb3af51afa4ed931a2104672994493
C3609 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\parent.diff | 00b2063d5f4455af18f85097614c7be0cf5de3ae0851fe398c5993b49a30172d
C3610 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\HANDOFF_NM_28J.md | d6f334a286b180d2d0b50cc809ea6928dca0919c50b6a72a03c45df7daea71cf
C3611 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\CLAIMS_HANDOFF_NM_28J.txt | 50e971e27807193ad5fcbb0e87bc9def516df3b8906970b293958a02901ade5d
C3612 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\scan_j.txt | 43c33441052cfc7f2c00ed7bca8a7a84e9dd9b3b2c3f74196177ea3c9d95cb67
C3613 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\diagnose_p5_j.py | c2c1830c15fa1688ba2c27510ca653317345f84d59379c0ccbdc969ae51ba034
C3614 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\PLAN_NM10_PARENT_28J.md | 3069713ea9cd14709405bc1976e0f86a50a7ebce033d308c2ffffee07ba913b4
C3615 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\CLAIMS_PLAN_NM10_PARENT_28J.txt | bfaaadf6894913ba9b42e02cc1a3f79879b26610a71a90a65e4bbe2559f761e7
C3616 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\accept_parent.txt | 57eb3ce1af187c8f176ffd5972c7147d9b92b732bc8182f26f6a38ea7018f45e
C3617 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\scan_parent.py | bd77e33285dd8f85080d61cf05c1638cc6d955468c94a3bda00c588eb1e455ae
C3618 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\scan_parent.txt | b3b9eeb6adf4422e5e00c49c74836a90bcb7e35e7dceaa62421b2a7cff7e5b6e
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
C3620 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_N10_READBACK_CLASS_28J.md | 6 | contains "错父归原定 ARGS"
C3621 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_N10_READBACK_CLASS_28J.md | 8 | contains "原验收 17 正 23 反整套保持"
C3622 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\nm10_parent.py | 237 | contains "require(needs == [job.task], 'READBACK_ARGS')"
C3623 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\nm10_parent.py | 239 | contains "'READBACK_EXIT'"
C3624 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\accept_parent.py | 194 | contains "'P5 wrong readback parent','READBACK_ARGS'"
C3625 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\accept_parent.py | 235 | contains "eq('coverage',counts,[17,23])"
C3626 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\diff_parent.txt | 37 | contains "unchanged checks and assertions lines 16-238 observed True expected True"
C3627 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\accept_j.txt | 33 | contains "observed 'READBACK_EXIT' expected 'READBACK_ARGS'"
C3630 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\accept_parent.txt | 33 | contains "observed 'READBACK_ARGS' expected 'READBACK_ARGS'"
C3631 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\accept_parent.txt | 34 | contains "observed 'JOIN' expected 'JOIN'"
C3632 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\accept_parent.txt | 36 | contains "observed 'PENDING_SIDE'"
C3633 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\accept_parent.txt | 38 | contains "observed 'TAIL' expected 'TAIL'"
C3634 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\accept_parent.txt | 45 | contains "PENDING_NOISE_PERMIT"
C3635 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\accept_parent.txt | 46 | contains "STOP_ZERO"
C3636 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\accept_parent.txt | 48 | contains "positive observations 17 expected 17 single-field negatives 23 expected 23"
C3637 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\accept_parent.txt | 57 | contains "PASS: 28J buffer adapter only"
C3638 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\scan_parent.txt | 21 | contains "call count 17 lexical flags by byte offset []"
C3639 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\diff_parent.txt | 29 | contains "affected old lines observed [237]"
C3640 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\diff_parent.txt | 36 | contains "affected old lines observed [10, 11, 12, 14, 239]"
C3641 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\nm10_parent.py | 324 | contains "old.review_nm10("
C3642 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\accept_parent.txt | 22 | contains "P4 R retains cause observed (True, True)"
C3643 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\accept_parent.txt | 47 | contains "PRODUCTION_BINDING"
C3644 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\diff_parent.txt | 38 | contains "first output observed d83a6c4c"
C3645 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\records\accept_parent.txt | 55 | contains "plan receipt observed 'RESULT: PASS'"
```
