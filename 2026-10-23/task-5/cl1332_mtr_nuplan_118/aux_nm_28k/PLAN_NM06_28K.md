# 28K　MTR nuPlan 开发 06 噪声评分接点验收计划 [C3700][C3900][C3770]

Tier 1 - 只核新增内存接点。若把抽次当替换或把零幅当正幅，后续将接错分母。原件保留，异常停在本机 [C3901][C3902][C3763][C1800]。
Action: none
台北 2026-12-28 23:32。第 07 版 research-core、research-analysis 核对见 C3805 第 13、15 行，沿 v4 全文。本机目录 aux_nm_28k，不接站、不用卡、不读实件、不增加实验或外部费用 [C27][C1800][C3805][C3700][C3770]。

## 第零步和边界 [C3700][C3701][C3770][C3771]

原单首核将前轮四个文件名的 J 抄为 K。保留首次输出、原值诊断、改动原因和差分。核准后同一组预期完整核一次，原两份交接及两份回执均相符。续单和原单的正文与回执相符，未见与本岗派发理由冲突的原据 [C3801][C3922][C3803][C3828][C3805][C3825][C3827]。

只补从已认证成员、同一选中作业和同一分片内存投影到逐窗评分函数的衔接。28J 的 P5、V、R 及原任务不重验。登记的主评分排除噪声。续单只并入依赖说明。合成仅用虚构的 Scope、Item、Member、Job、窗口、坐标和预测数组，不构造现场许可 [C3712][C3713][C3921][C3755][C3756][C3917][C3770][C3780][C3781]。

## 新接口与手例 [C3780][C3781]

本目录 noise06_window.py SHA-256 d73c14a97dcb6d73dce1fd23f0e7c9c0ba7ad24ee699a9d296d658d637094495。本目录 accept_k.py SHA-256 f35c9b379991ec6cb9448d5cee01fd432fc9b2bf47991d2b76f449e4a11bb17a。运行 python -IB -X utf8，参数为该检查脚本、脚本摘要、填时计划摘要、计划回执摘要。执行前后核七份绑定代码、检查本身与两份文证。只载入已有源码指定的纯函数、常量与类型，核新桥接模块，独占记录 records/accept_k.txt。每条均列观察和预期，原代码不改 [C3780][C3781][C3901][C1800]。

- K1　accept_k.py。两份 N2 虚构正幅索引 0、1 各对应 10、100 毫米，保留各自作业。只改零幅标志拒收 ARM，只换成员的作业依据拒收 PROVENANCE。按原生产幅序和同颗绑定 [C3754][C3904][C3905][C3915][C3919][C3921][C3781]。
- K2　accept_k.py。31 个占用槽、一个候选得到 63 行，原生、删除、替换顺序固定。仅第一替换将首选误差由一米减为零，选槽 1，增益 1000 毫米。无候选保留 32 行并弃权。只换第一替换的槽拒收 KEYS，只换目标窗拒收 TARGET [C3768][C3906][C3744][C3907][C3765][C3781]。
- K3　accept_k.py。原生行全 64 路同概率，最低索引 0 在六路之外，仅索引 1 的误差为零，其余一米。首选为 1000 毫米、六路最小为零、全路加权为 984 又 3/8 毫米。只改一处保留轨迹坐标，沿用原字段一致性拒绝 [C3908][C3909][C3910][C3920][C3747][C3781]。
- K4　accept_k.py。N1 和 N1b 各用 33 个候选、1023 抽，分别逐槽取前 32 和全局取前 992。索引 32 前者排除后者纳入。原生参照为零、首抽误差一米时保留负 1000 毫米。只改原生窗拒收 NATIVE，只换到标准入口拒收 N2_ONLY [C3903][C3911][C3912][C3913][C3918][C3747][C3781]。
- K5　accept_k.py。虚构四正幅清单对登记的两方法四档只作差集，缺每方法索引 1、2、3。补入全部虚构项则差集为空。只重复一个键拒收 ARM_INVENTORY。差集只报告工程缺口，不判资格、次数或现场是否已做 [C3914][C3916][C3754][C3902][C3780][C3781]。

SUPERSEDED-OK HANDOFF_NM10_PARENT_28J.md 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3712]。
SUPERSEDED-OK CLAIMS_HANDOFF_NM10_PARENT_28J.txt 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3713]。
SUPERSEDED-OK MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3753]。
SUPERSEDED-OK route_j.txt 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3754]。
SUPERSEDED-OK nm10_i.py 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3755]。
SUPERSEDED-OK nm10_parent.py 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3756]。
SUPERSEDED-OK WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3760]。
SUPERSEDED-OK noise_rows.py 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3763]。
SUPERSEDED-OK ledger_4090_r3.py 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3764]。
SUPERSEDED-OK ledger.py 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3765]。
SUPERSEDED-OK history.py 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3768]。
SUPERSEDED-OK registered_scores.py 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3744]。
SUPERSEDED-OK scoring.py 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3747]。
SUPERSEDED-OK step0_k.txt 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3801]。
SUPERSEDED-OK format_k.txt 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3803]。
SUPERSEDED-OK step0_k_r2.diff 只作本次指定的历史依据、原版本接口或纠因记录，保留原件 [C3828]。

```claims
C3700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_TO_EXECUTION_28K.md | 68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433
C3701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_TO_EXECUTION_28K.txt | ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446
C3770 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md | 48bf9338a01895eaa76919d51a688041c62e47113d912d174bc5ee71090e13ed
C3771 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.txt | ea3e3c3fe5ab5655b29f939c20b1d88bd60d96900e46bd08a0167f55235f800c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3801 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\records\step0_k.txt | a012b6aab7242bdb1a6d1bd4c6c907b9127c092b840ed8f9f090ac442124b864
C3803 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\records\format_k.txt | e80c3647800256ab72ed062b8d615431600685392937d0f1d8430826119f47bc
C3828 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\step0_k_r2.diff | ad17d1707df3c12f1a4a3103ea28247a6f3583c8e4ac6399af40603c5727d80b
C3805 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\records\step0_k_r2.txt | 3145a5438522e518c5f06053d3da06fb906c3996307711ca53b4ecb21c53744d
C3825 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\records\supp_k.txt | 67539657a01410ecbcc2ee32a63f6bf2338f8ef71d0b30eeecc4ceb2f7c29554
C3827 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\records\scope_supp_k.txt | d0f5a860eed19dda3f7da1552bbb1829517f9aae43d16796ef8f4557c23c2c71
C3712 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\HANDOFF_NM10_PARENT_28J.md | b1a36d8b2cc73c1f60f3aa51d02ae2f9ffccff5e394830c99d7b84d186d18556
C3713 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\CLAIMS_HANDOFF_NM10_PARENT_28J.txt | b07888f7cab3a47c277d474ac72aa49267d2936ebcf260b925e2994e3fbcd05c
C3753 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C3754 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\route_j.txt | 16103c5088ed0adccc8d309a4ca51f498c8fe47a2bca8a8d325f4acbad9f9b76
C3755 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9
C3756 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\nm10_parent.py | f0cf5bb84d96e3e8475d1a4e34a4698f8a0531b07d9f1ccc7348ee58673fcebb
C3760 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C3763 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\noise_rows.py | 2c032be31edcaffa6e386410259c72f14bc9f76b9d5771ace5a989d0b3fa9475
C3764 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\ledger_4090_r3.py | b98bcae8e26bd6cac6a4e3076601a4f3018590922f564bde8ed3f058c2f87865
C3765 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C3768 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C3744 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9
C3747 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e
C3780 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | d73c14a97dcb6d73dce1fd23f0e7c9c0ba7ad24ee699a9d296d658d637094495
C3781 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\accept_k.py | f35c9b379991ec6cb9448d5cee01fd432fc9b2bf47991d2b76f449e4a11bb17a
C3900 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_TO_EXECUTION_28K.md | 14 | contains "118 岗先核 N10 的 06 能否独立实跑及门证"
C3901 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_TO_EXECUTION_28K.md | 17 | contains "核新增部分并保留原输出"
C3902 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md | 7 | contains "不给 N1、N1b 拆次"
C3903 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 126 | contains "Substitute 31L searches and 992 U32 prefix"
C3904 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j\records\route_j.txt | 27 | contains "'method': 'N2', 'amplitude_index': 0, 'zero': False"
C3905 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\noise_rows.py | 49 | contains "amplitude = 0.0 if zero"
C3906 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\history.py | 76 | contains "Action('R', o, i)"
C3907 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 45 | contains "best = registered.window_best"
C3908 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 54 | contains "full 64-vector without renormalization"
C3909 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\ledger.py | 56 | contains "kept trajectories differ from the stored queries"
C3910 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 61 | contains "weighted_ade_mm=fsum"
C3911 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\noise_rows.py | 78 | contains "q % L if method == 'N1' else q"
C3912 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 264 | contains "N1 每槽取抽次 0…31，N1b 取头 992 次"
C3913 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "N1/N1b 对原 S0 算收益"
C3914 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 280 | contains "每颗一次共享进程为 N1/N1b 的四幅打分"
C3915 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 265 | contains "ε=0.01/0.1 m"
C3916 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 261 | contains "δ=0.1/0.3/1.0/3.0 m"
C3917 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 89 | contains "Noise and non-ego ledgers are outside this dual-scoring scope."
C3918 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\noise_rows.py | 77 | contains "o_slot=(q // L + 1"
C3919 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\ledger_4090_r3.py | 288 | contains "input_sha256=digest"
C3920 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 13 | contains "registered.loss_row"
C3921 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28j_parent\HANDOFF_NM10_PARENT_28J.md | 23 | contains "member 还需同账侧证及独立抽数"
C3922 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\records\step0_k.txt | 16 | contains "C3711 exists observed False expected True"
```
