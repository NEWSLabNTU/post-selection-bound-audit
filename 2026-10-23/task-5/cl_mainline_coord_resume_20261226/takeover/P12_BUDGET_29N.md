# P12 后两格并行资源预批 [C4038][C5800][C6148]
Tier 1 - 工程调度预算，未发业务号，不在本单接站 [C13][C4038]。
Action: none
台北 2026-12-29 13:43。按第 07 版两技能与纪律 v4 第零步，并接上单第五项。主机 241 的原环境岗已交 12835 号，13:41:52 真退，可调度 CPU 配额 24 核，可用内存 98547527680 字节。只是采样，不保证临发实余 [C13][C27][C1800][C4038][C5800][C6137][C6138][C6139][C6148][C6149][C6170][C6171][C6190][C6191][C6192][C6193][C6194][C6195]。
1. 统筹批准 NDPNet、DenseTNT 同时准备各一个单线程 CPU 工作者及原监督父进程，不用 GPU。每格先按树内存含余量 32 GiB、独立墙钟 86400 秒给候选填预算，时限是排程预算，不是预计耗时。各岗按本格有据的工作集、实际软件、临时开销校验。若超出，交实际所需量，改按实需复核，不为套数而砍口径。预算含本格每笔增量，不重复计旧占用。科研（11）管统一准入和计量，两个原岗各管本格，先齐先核发，双齐并发，不等 AutoBot 或 Wayformer 退 [C4038][C5012][C5800][C6054][C6137][C6140][C6148][C6169][C6174][C6195]。
2. 按同卷同代核实内存、CPU、任务槽及盘增量。系统另留 8 GiB 净余。在本次采样下，给两格后尚可容纳约 19.78 GiB 的其他未体现增长。只给一格则约 51.78 GiB。按临发实际扣减旧任务未体现的增长并核实际预算，不拿工作进程高水位充当前可释放空间。若两格暂不能同起，先起可行者。沿用 29K 原监督、同批核验及本次十九段计量，保留超限和真退，不以等待全部空闲作开工条件 [C4038][C5012][C6137][C6148][C6169][C6174][C6191][C6195]。
3. 先验轴按合同第 25 行，以过滤前登记序列、完整模拟三十帧和独立锚点，在同次计量的原读入口复用只读缓冲。正式真值过滤结果不参与演练。DenseTNT 已核三类来源，NDPNet 仍逐件排除混存。核本格完整启动件、无标签成员与同代资源分配后各自交可执行的唯一原请求，未证项禁止开。立即交缺口与最短可发版本，不代签任何实权，不附研究值 [C4038][C6071][C6140][C6148][C6172][C6173][C6174][C6179][C6195]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5012 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_ACTIVE_29K_r2.md | 3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C6054 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\joint_n\teacher_r3\RUN_REQUEST.md | 7aaa6cd9256561af1c218f62b34accbe0b8de72fe39da4743e11374d05315659
C6071 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_JOINT_RUNTIME_29N.md | d11f0eb5c638e27e96d554e89479dcf817c49edf630da1e8b2fd967041caeda9
C6137 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\HANDOFF_RUNTIME.md | 783912e2d5ac3926ae669cbcd544d015a16981f6af331976b061c116280513d9
C6138 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\CLAIMS_HANDOFF_RUNTIME.txt | e662fb0130adfec5c2f4cabf70797c0c17b96bd88db8fb1c8abb5963806ca3d6
C6139 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\capacity_29n.sh | 1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad
C6140 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\runtime_n\HANDOFF_RUNTIME_N.md | 8bbf1826c9aa55429926132c484f8b7c7bb589d960f5d92810cdb2d3f36fb18a
C6148 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_SIGN_AND_ENGINE_29N.md | 201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52
C6149 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt | 84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9
C6169 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P12_scope_29K_15.txt | d03313046d555d3742598ef10fdb88548e4b56d417a4c70f3676fb1b3d278f3d
C6170 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_RESOURCE_ONLY_29N.md | 2071d874f195c060079bcf968af81732d5cd87908cab5a02e0c1c2bd2add8541
C6171 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_RESOURCE_ONLY_29N.txt | 7e111644a0678de72d7c3d600188cda91e2c812fc4c590d84f6c9f4d64ca4aad
C6172 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C6173 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\ready_n\records\source.post | 185b2606d8b8a170a5731f3463d69a58c84a0700e3a94e263124ad4dc61026c4
C6174 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\ready_n\REQUEST_DENSE_BATCH_29N.json | 3a54cabb2e8a8c0616353948cffd577854caede98294778f03fbe5039b871d4d
C6179 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\primary_sign_continued_29n.json | 1da0f9b200cf0146a85477cb2a25a690e6331a3b258b82d7487b845983086113
C6190 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12835_10.4.42.241\meta.json | 7c9de6154287492bededef21484d84a7a2dd42c5968c250dcba6a174a97e2fd0
C6191 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12835_10.4.42.241\stdout.txt | d4832d31a484d80a480f61d3b6fe9831a39e1dae7fb6490dc7f4aa76be41a9d7
C6192 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12835_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C6193 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12835_10.4.42.241\request.txt | 0da09e7cf90f33e42d1d0f7d2861d9df56c3cc741da41bab5e1d57849c0d9a45
C6194 | sha | T5\cl_mainline_coord_resume_20261226\takeover\resource_and_schedule_29n.py | dc8fb11be774ce45a66241aa1fd6a70492c2ba8269c9b8af8bb5ae8ad174f29d
C6195 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\resource_and_schedule_29n.txt | e96545e48b8e71af56864087b8fb9b2918d55db2108bf510900a6d3b052f0379
```
