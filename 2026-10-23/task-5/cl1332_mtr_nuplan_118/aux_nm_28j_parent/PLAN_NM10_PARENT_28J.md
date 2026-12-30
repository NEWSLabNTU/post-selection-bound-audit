# 28J　N10 父任务归类修订版验收计划 [C3600][C3620][C3450]

Tier 1 - 若把错父任务判成退出异常，交接会误报故障来源。保留初版、首拒与原计划，按原断言复核 [C3600][C3452][C3627]。
Action: none
台北 2026-12-28 23:08。第 07 版 research-core 与 research-analysis 摘要见原第零步第 15、17 行。核对纪律 v4。只在本机 aux_nm_28j_parent 用虚构样例。新件取代原本机候选用于本次验收，原稿和原证照存。不读实件、不发站、无外部费用 [C27][C1800][C3401][C3603][C3600][C3601][C3300][C3301]。

## 原断言与新绑定 [C3450][C3451][C3621]

原适配器把任务父件和两个通过标志及退出码合并判断。首拒与诊断见 C3452、C3503。新件仅把父任务比对移到单独一行，错父仍拒，归类 READBACK_ARGS，另两处通过标志和退出码仍核。变更原因、逐字节差分和前置对照见 C3604、C3607 至 C3609。新单九件先核，相邻回执与原计划两对均相符。无可据以否定补单理由的原件 [C3420][C3421][C3452][C3503][C3600][C3602][C3603][C3604][C3607][C3608][C3609][C3622][C3623][C3627]。

本目录 accept_parent.py，SHA-256 75e1c9007bcf47f523694a45d1e37051b335d059b567003e420edcc8cc1062cc，绑定 nm10_parent.py，SHA-256 f0cf5bb84d96e3e8475d1a4e34a4698f8a0531b07d9f1ccc7348ee58673fcebb。检查脚本只改模块位置和摘要、计划与回执文件名和独占输出。原计划第 11–17 行的每项和原检查第 16–238 行的全部用例与断言不变。只在新版本执行一次完整 17 正与 23 反，含 P5 错父原例。原适配器不重测，不再跑 28I 套件。执行前后核自身、两版接口、填时计划和回执。输出 records/accept_parent.txt 仅供工程验收 [C3450][C3421][C3605][C3606][C3621][C3624][C3625][C3626][C3608][C3417][C3307]。

- P1　卡与签发。accept_parent.py 用同名任务的两版作业，按完成记录选定一版，作业名可与任务名不同。只改所选卡拒收 LANE_JOB。依据为生产队列签发与逐卡映射 [C3606][C3450][C3421][C3413][C3432][C3447][C3418][C3419]。
- P2　用途。accept_parent.py 接正幅首个索引。只把该件的登记用途换成零幅拒收 NOISE_ROLE，主账不可转成员。原程序区分方法、索引、用途和零幅标志 [C3606][C3450][C3421][C3430][C3418][C3411][C3433]。
- P3　支持。accept_parent.py 先在全体按字节编号，再按原序取 N1、N1b 的有候选窗与 N2 全窗。只改清单缓冲末字节拒收 LIST_SHA。动作数量按原函数，排序与过滤各按原段 [C3606][C3450][C3421][C3411][C3434][C3435][C3436][C3449]。
- P4　原判。accept_parent.py 用正式账回读与零幅父件收 V 和 R，保留 R 通过仍需查因。只把零幅父件换成同颗另一件拒收 GATE_ARGS。V 按原五字段数值口径，不增字节判据。R 保留原判和独立查因标志 [C3606][C3450][C3421][C3415][C3437][C3445][C3446][C3448][C3418]。
- P5　账头和回读。accept_parent.py 分别接同一作业的完成记录和读回，再核账本摘要。只改回读中账本摘要拒收 JOIN。原输出键及完成语义各按写出端 [C3606][C3450][C3421][C3411][C3414][C3438][C3439]。
- P6　成员。accept_parent.py 逐件核同序侧记录、独立抽数和尾批。只将一窗分批向量换成总和相同的另一分批拒收 TAIL。仅有汇总不补造逐窗依据 [C3606][C3450][C3421][C3412][C3440][C3441][C3605][C3420]。
- P7　原接口交接。accept_parent.py 逆序到达的成员与独立同批记录相符交原接口，缺专用许可返回 PENDING_NOISE_PERMIT，原判失败保留 STOP_ZERO。只改一个已接成员的证据标识拒收 PRODUCTION_BINDING。两条均不发起执行 [C3606][C3450][C3421][C3442][C3443][C3417][C3307]。

原判、抽数和身份均为本机符号。验收不为真实作业、到达或通过作证。交付时保留对两代文件与首拒的引用，计算、读取及许可边界不动 [C3600][C3300][C3606][C3450][C3452]。

SUPERSEDED-OK DISPATCH_PARALLEL_28J.md 限本单指定的历史程序或验收来源，保留原档 [C3300]。
SUPERSEDED-OK CLAIMS_DISPATCH_PARALLEL_28J.txt 限本单指定的历史程序或验收来源，保留原档 [C3301]。
SUPERSEDED-OK HANDOFF_NM_28I.md 限本单指定的历史程序或验收来源，保留原档 [C3307]。
SUPERSEDED-OK ACCEPTANCE_PLAN_NOISE.md 限本单指定的历史程序或验收来源，保留原档 [C3410]。
SUPERSEDED-OK ledger_4090_r3.py 限本单指定的历史程序或验收来源，保留原档 [C3411]。
SUPERSEDED-OK noise_rows.py 限本单指定的历史程序或验收来源，保留原档 [C3412]。
SUPERSEDED-OK chain118.py 限本单指定的历史程序或验收来源，保留原档 [C3413]。
SUPERSEDED-OK readback_ledger.py 限本单指定的历史程序或验收来源，保留原档 [C3414]。
SUPERSEDED-OK judge_noise_prod.py 限本单指定的历史程序或验收来源，保留原档 [C3415]。
SUPERSEDED-OK compare_ledgers.py 限本单指定的历史程序或验收来源，保留原档 [C3416]。
SUPERSEDED-OK nm10_i.py 限本单指定的历史程序或验收来源，保留原档 [C3417]。
SUPERSEDED-OK nm10_j.py 限本单指定的历史程序或验收来源，保留原档 [C3420]。
SUPERSEDED-OK accept_j.py 限本单指定的历史程序或验收来源，保留原档 [C3421]。
SUPERSEDED-OK PLAN_NM10_28J.md 限本单指定的历史程序或验收来源，保留原档 [C3450]。
SUPERSEDED-OK CLAIMS_PLAN_NM10_28J.txt 限本单指定的历史程序或验收来源，保留原档 [C3451]。
SUPERSEDED-OK accept_j.txt 限本单指定的历史程序或验收来源，保留原档 [C3452]。
SUPERSEDED-OK DISPATCH_N10_READBACK_CLASS_28J.md 限本单指定的历史程序或验收来源，保留原档 [C3600]。
SUPERSEDED-OK CLAIMS_DISPATCH_N10_READBACK_CLASS_28J.txt 限本单指定的历史程序或验收来源，保留原档 [C3601]。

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
```
