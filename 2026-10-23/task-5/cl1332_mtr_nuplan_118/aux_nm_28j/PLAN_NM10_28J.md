# 28J　MTR nuPlan 开发 N10 原格式接收计划 [C3300][C3430]

Tier 1 - 错配主账、噪声和原判会错报已收范围。按已签的格式、原回读与独立手例核回，保留首份输出 [C3300][C3307][C3414]。
Action: none
台北 2026-12-28 23:04。第 07 版 research-core 和 research-analysis 摘要见第零步第 15、17 行。核对纪律 v4。限本机 aux_nm_28j，程序只读本计划、回执、两版接收程序和自身，样例全为虚构。记录写入 records/accept_j.txt，供统筹核对接线。无外部费用、站点操作或真实输入 [C27][C1800][C3401][C3421][C3300][C3301]。

## 计划与来源 [C3430][C3431][C3421]

检查脚本为本目录 accept_j.py，SHA-256 3493f8e2e6af9f1279635702ae68a34d716c51c0d9e45580404201cbe9702682。适配器为 nm10_j.py，SHA-256 c6c5e9241e87eb6f111e2ed37498dc85459e42809eec62645ff8283b32df7249。各项共用同一脚本。原接口 nm10_i.py 按原摘要装入，沿用原材，不执行 28I 手例。首跑前核填时计划、相邻回执和程序，跑后复核。以下举各项一对，脚本列出同性质其余例，预期共 17 项正向观察与 23 项单错拒收。保留原判未过和待补为预期分流 [C3421][C3420][C3417][C3444][C3307][C1800]。

- P1　卡与签发。accept_j.py 用同名任务的两版作业，按完成记录选定一版，作业名可与任务名不同。只改所选卡拒收 LANE_JOB。依据为生产队列签发与逐卡映射 [C3421][C3413][C3432][C3447][C3418][C3419]。
- P2　用途。accept_j.py 接正幅首个索引。只把该件的登记用途换成零幅拒收 NOISE_ROLE，主账不可转成员。原程序区分方法、索引、用途和零幅标志 [C3421][C3430][C3418][C3411][C3433]。
- P3　支持。accept_j.py 先在全体按字节编号，再按原序取 N1、N1b 的有候选窗与 N2 全窗。只改清单缓冲末字节拒收 LIST_SHA。动作数量按原函数，排序与过滤各按原段 [C3421][C3411][C3434][C3435][C3436][C3449]。
- P4　原判。accept_j.py 用正式账回读与零幅父件收 V 和 R，保留 R 通过仍需查因。只把零幅父件换成同颗另一件拒收 GATE_ARGS。V 按原五字段数值口径，不增字节判据。R 保留原判和独立查因标志 [C3421][C3415][C3437][C3445][C3446][C3448][C3418]。
- P5　账头和回读。accept_j.py 分别接同一作业的完成记录和读回，再核账本摘要。只改回读中账本摘要拒收 JOIN。原输出键及完成语义各按写出端 [C3421][C3411][C3414][C3438][C3439]。
- P6　成员。accept_j.py 逐件核同序侧记录、独立抽数和尾批。只将一窗分批向量换成总和相同的另一分批拒收 TAIL。仅有汇总不补造逐窗依据 [C3421][C3412][C3440][C3441][C3420]。
- P7　原接口交接。accept_j.py 逆序到达的成员与独立同批记录相符交原接口，缺专用许可返回 PENDING_NOISE_PERMIT，原判失败保留 STOP_ZERO。只改一个已接成员的证据标识拒收 PRODUCTION_BINDING。两条均不发起执行 [C3421][C3442][C3443][C3417][C3307]。

手例只采用 06 队列的角色结构。序号、抽数、批次和判断字段都是本机造例，不能代证另两颗的适用范围、真实终态或许可。接收方仍须独立核物件来源、登记和对应签收 [C3418][C3419][C3420][C3421][C3430]。

SUPERSEDED-OK DISPATCH_PARALLEL_28J.md 只取本单所据原接口或原口径，其他版本不代签 [C3300]。
SUPERSEDED-OK CLAIMS_DISPATCH_PARALLEL_28J.txt 只取本单所据原接口或原口径，其他版本不代签 [C3301]。
SUPERSEDED-OK HANDOFF_NM_28I.md 只取本单所据原接口或原口径，其他版本不代签 [C3307]。
SUPERSEDED-OK ACCEPTANCE_PLAN_NOISE.md 只取本单所据原接口或原口径，其他版本不代签 [C3410]。
SUPERSEDED-OK ledger_4090_r3.py 只取本单所据原接口或原口径，其他版本不代签 [C3411]。
SUPERSEDED-OK noise_rows.py 只取本单所据原接口或原口径，其他版本不代签 [C3412]。
SUPERSEDED-OK chain118.py 只取本单所据原接口或原口径，其他版本不代签 [C3413]。
SUPERSEDED-OK readback_ledger.py 只取本单所据原接口或原口径，其他版本不代签 [C3414]。
SUPERSEDED-OK judge_noise_prod.py 只取本单所据原接口或原口径，其他版本不代签 [C3415]。
SUPERSEDED-OK compare_ledgers.py 只取本单所据原接口或原口径，其他版本不代签 [C3416]。
SUPERSEDED-OK nm10_i.py 只取本单所据原接口或原口径，其他版本不代签 [C3417]。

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
```
