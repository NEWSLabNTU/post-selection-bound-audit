# MTR WOMD 241　正式件原位安装

Tier 2 - 同一落点一旦占名，重复安装会损坏身份链。冲突保留原件，停止上报 [C11][C74][N01]。
Action: run deploy.sh
台北 2026-12-26 14:45。此版将安装验收项附在其所指各句，替代初稿。承接本机填件 [C88][C89]。依本人原批示和工程委托，仅 MTR WOMD 241 codex 岗持本次单口，先核本单原件与相邻回执及第 0 步 [C99]。主机 newslab-server-241，原账户 thsxw。既有 241 第 12681 号是一次现场观察，不能替代本次落点核验 [C16][C17][C27][C41][C56][C57][C58][C74][C99][N01]。

**唯一操作** [C99]。 按 R1.P3 计划，授权在 T5 本机以原 [C12] 传 241，--script 只用 [C01] 的 789565 字节，--timeout 600，单发。首句 nvidia-smi --help 丢弃。原请求含明文安装逻辑和压缩软件、行政件，仅这份字节 [C99]。加载程序遵原设计。核原主机、UID、权限、占用与旧更正件。只建原指定私有目录和原 88 件，原目录存在的部分只核身份。原根只列第一层查遗留制作目录，signed 只许原更正件在先。全量回读只限本号 code、watch、signed、新放行件和空备用目录。前序更正件摘要前后相同。无删改、无研究读取、无标签、无正式进程启动 [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C20][C74][C99][N01]。

**核收。** 清单 81 件在 code 下，看守两份独立，登记页和签字、原科学锁、本人批示四份补入 signed。唯一放行件 [C92] SHA-256 c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9 [C99]。已核 236 格中原 232 格不变，新四格及清单逐件符。脚本 [C73] 已用，不得再填 [C16][C20][C21][C25][C26][C28][C29][C30][C37][C73][C81][C82][C92][C93][C95][C96][C99]。

原岗验实际 SSH 元数据、原请求、两流、88 件及旧更正件与新件摘要。实退 0、空错误并核原回读行，一次回本会话。只授权一次安装。已有目标、退出不明、断线、任何拒绝按纪律原样保留，不重发，不另用入口。不在本站做替身。之后沿原 PC 单接着准备三颗免标签及单颗看守手续，正式启动按下一张有原件摘要的执行单 [C12][C74][C88][C89][C99][N01]。

SUPERSEDED-OK ssh_log.py 原 241 口 [C12]，另一任务 [C13] 增列 CL447 路径，不用于本号。无删除授权。

```access
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # ssh_log.py L11-12 guard constant only, L40-59 logs locally [C12][C99]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # ssh_log.py L11-12 guard constant only, L40-59 logs locally [C12][C99]
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\deploy.sh
READ | 241 | /home/thsxw
NOWRITE | 241 | /home/thsxw # parent identity only in deploy.sh, install_body.py L55-96 limits new children [C01][C02][C99]
READ | 241 | /mnt/evo/thsxw
NOWRITE | 241 | /mnt/evo/thsxw # parent identity only, install_body.py L55-96 creates only named spare beneath [C02][C99]
READ | 241 | /home/thsxw/mtr_womd_first_read_run1
READ | 241 | /home/thsxw/mtr_womd_first_read_5
READ | 241 | /mnt/evo/thsxw/mtr_womd_first_read_run1_spare
WRITE | 241 | /home/thsxw/mtr_womd_first_read_run1/RELEASE.json
WRITE | 241 | /home/thsxw/mtr_womd_first_read_run1/watch
WRITE | 241 | /home/thsxw/mtr_womd_first_read_run1/signed/OWNER_RULING_MTR_WOMD_20261226_1421.md
WRITE | 241 | /home/thsxw/mtr_womd_first_read_run1/signed/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md
WRITE | 241 | /home/thsxw/mtr_womd_first_read_run1/signed/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md
WRITE | 241 | /home/thsxw/mtr_womd_first_read_run1/signed/SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md
WRITE | 241 | /home/thsxw/mtr_womd_first_read_5
WRITE | 241 | /mnt/evo/thsxw/mtr_womd_first_read_run1_spare
```

```claims
C01 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\deploy.sh | c91e1263c337818036b0e5b2528964294fe937d683507433e250763d8087381e
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\install_body.py | 835fc1378501d72dda08fe68c5f1b5f7e8bd3fc38c3bd4caed9a5f57a28ba027
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\pack.py | a7494baa9dd68ab55105e25139b1a9072791133df22f06f00db55ff4e8d304be
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\test_install.py | b831d270ba99f3d55840f0132bb5674385ed528e98b69c52464f09c6abfa704a
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\test_install.txt | 71d21775e033813b651da6d7f8829a01bb8222dcd724c620c494aeb3c6a4c728
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\pack.txt | 4a047be1585629075714488f8f478a832faa6fe7ccbe30f882c0ea10da4ff886
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\data.z | 5e9c904de07290b0ecee85fa83f531a106a0363ad57ca47db0b9e7fc566572f3
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\contents.json | 94a234927aef49aa4ca6a43de484ddb6b3e8a1a4fd95a837a33158d04bdbcb20
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\match_install_admin_1226.py | 922fdbfce76349f6e40c37a46ee99dfd387a11e0494dfc389507fa6ee2440d31
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\match_install_admin_01.txt | ce28a90b767b5af0b5287b1772f56a5155c4f7dfdc011afa7fef77a9fe1d49cd
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\R1_P3_plan.txt | 70fce4428dfbb910af91a745a4e1d61b3e01b4e569a41c7b81f661bcb1604d7c
C12 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log_cl447_s15.py | f899ef3f25e8886589de4f9c46bcf314e0f6d0c2ed6e34c6cc74233a57cec5bc
C16 | sha | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_RULING_MTR_WOMD_20261226_1421.md | c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3
C17 | sha | T5\cl_mainline_owner_mtr_womd_20261226\CLAIMS_OWNER_RULING_MTR_WOMD_20261226_1421.txt | c0344f1a7c75782e7ebe519182742b7c30e7a614a480dc0735458c8acbc9391a
C20 | sha | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0
C21 | sha | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | cc4bfe90daa3f26d1d4c3de72cfb3f1a9ef857b61fbb12710b215a8c89bfc3c9
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\CLAIMS_WATCH_MTR_WOMD_FIRST_READ_20261225_r4.txt | 395474f991c7b864f7ccdee915d4e96efc6a1237fc2a43b61c92aeccde093015
C25 | sha | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 6d87b6c79d0abfd6946aeecab82b5e5f86642babc92edeec12beca97ce697c95
C26 | sha | T5\cl1340_signatures_womd_pages\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md | 082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\PROGRAMS_MTR_WOMD_20261225_r3.json | 43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\look41.py | 3f10cc3920c6a44b0ecee43ec3f4d73b1045ae4f52e31da0a6a37efb4c48d4f1
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\answer41.py | c64d02a4929464b79d094e636ee1d9d5628f8527c9aaca35a7e92687d6796ce6
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json | 73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C56 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12681_10.4.42.241\meta.json | a3271037e72babaaf69fcff586e1a415627c75990855565dbf4b02c9759f61f7
C57 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12681_10.4.42.241\stdout.txt | 4f5203623c7b5dc1c32c352d03e8aec3035e5a8b9e481cee381ed64f478f4688
C58 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12681_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\fill_ruling44.py | 7ce8983b3475933154d64c40bc0858bba92dd32d3ff97ff5b4c87b1165c4c8a8
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C81 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DESIGN_MTR_WOMD_EXECUTION_20261226.md | 3593c68dedc3adc9e217e3834de13b9cbf49d20848b80a381a5c68f702cc1034
C82 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DESIGN_MTR_WOMD_EXECUTION_20261226.txt | 8a88d938bb0d3881c0a6ff4f60d96886935c7c64dd887c80603339a76b930f28
C88 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_WOMD_PC_RELEASE_20261226_r3.md | 95a05fb3fdc1a9cf1107b779fafd94042b7f598f9387923d1e334609da1bb8c3
C89 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_WOMD_PC_RELEASE_20261226_r3.txt | 460a250c0f94bddc3c4943bc214963bdf2d39b2a6c415207e15febc21892112b
C92 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\RELEASE.json | c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9
C93 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_release_1226_c\records\delta.txt | 72e685ae4ab90bd6fe99861a0d3bff84953e737af6ededc104e0e38823fa9564
C95 | sha | T5\cl_mainline_coord_resume_20261226\takeover\audit_release_pc_1226.py | 5d05d9c1e03d9a762a6c2fa2bf3aa6939396b5b980fdf7a472f3b416ce7263a6
C96 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_release_pc_01.txt | 309c8e2c81f6a92acfa4bb9a0ef85f2cb907bce97c43b722daf82ce7e9a5b4c3
C99 | plan | R1.P3
N01 | nocode | 统筹对原岗的部署次数、核收范围、顺序和停报安排
```
