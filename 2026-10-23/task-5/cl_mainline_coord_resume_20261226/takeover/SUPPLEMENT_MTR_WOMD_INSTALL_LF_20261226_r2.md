# MTR WOMD 241 安装前本机拼接错误处置

Tier 2 - 原装件安装若已送出，禁止重复 [C99]。[C70][C71][N01]
Action: run deploy.sh
台北 2026-12-26 14:50 [C99]。初稿未把编译所用的本机文本单列成文件摘要，留存拒绝记录，现以 [C77][C78][C79] 补足并取代初稿 [C99]。依原委托处置已停报的本机工具问题，沿用 R1.P3、原岗和原安装单全部限制，原候选与已填放行件不变 [C11][C16][C17][C41][C70][C71][C74][C92][N01] [C99]。

第 27 行两条语句拼在一起，Python 解析时退出，未运行发送函数，随后的两处取本机输出均找不到对应文件 [C99]。保留首次输出和旧助手，核过原岗前检 [C63][C65][C66] [C99]。统筹在内存中只在第 1179 字节后插入一个 LF，编译通过，核原部署脚本及三个本机名字，未执行助手 [C64][C75][C76] [C99]。

原岗先核本单及原安装单的原件与回执、第 0 步，确认未发、无在途和撤回，三处仍未占 [C99]。允许二进制方式从 [C65] 另存同目录 install_once_r2.py，只插上述一字节，核与 [C77] 同为 3656 B 和 SHA-256 9560dd73555a186935e6c5a1e8c55b098dc6cf7cc895229863a97bdd52ce522a，核逆向移去单字节即原件，预编译成功后传该新摘要为唯一参数，原方式执行一次，独占留记录 [C63][C65][C75][C76][N01] [C99]。仅为原单尚未发出的安装，沿原口 [C12]、原 789565 字节 [C64]、原 --timeout 600，部署体 [C72] 不变 [C99]。验 88 件、原更正件、实际退出及原始输出 [C99]。任何不明、失败或冲突保留并停报，不重发、不重填，不启动研究进程，不读研究数据 [C99]。后续免标签链待独立执行单 [C70][C71][C92][N01] [C99]。

SUPERSEDED-OK ssh_log.py 原口 [C12]，另一任务 [C13] 不适用 [C99]。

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
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\install_once_r2.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\deploy.sh
READ | 241 | /home/thsxw
NOWRITE | 241 | /home/thsxw # parent identity only in deploy.sh, install_body.py L55-96 limits new children [C64][C72][C99]
READ | 241 | /mnt/evo/thsxw
NOWRITE | 241 | /mnt/evo/thsxw # parent identity only, install_body.py L55-96 creates only named spare beneath [C72][C99]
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
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\R1_P3_plan.txt | 70fce4428dfbb910af91a745a4e1d61b3e01b4e569a41c7b81f661bcb1604d7c
C12 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log_cl447_s15.py | f899ef3f25e8886589de4f9c46bcf314e0f6d0c2ed6e34c6cc74233a57cec5bc
C16 | sha | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_RULING_MTR_WOMD_20261226_1421.md | c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3
C17 | sha | T5\cl_mainline_owner_mtr_womd_20261226\CLAIMS_OWNER_RULING_MTR_WOMD_20261226_1421.txt | c0344f1a7c75782e7ebe519182742b7c30e7a614a480dc0735458c8acbc9391a
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\install_once_first_error.txt | 50955a8eb73c3f8d8fa1d0f8cc8b10bdb5fb30879f8688998a5add662d967ff9
C64 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\deploy.sh | c91e1263c337818036b0e5b2528964294fe937d683507433e250763d8087381e
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\install_once.py | a0f63bbadd2d96d5be86698f24249aa3c2e16640e082233ecdbe8fb82701dc51
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\install0.txt | 4d4ce98afb3c0315ab65648d35aad92a4c5bc0ef53ba53e4d7b60afd17762a6a
C70 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_WOMD_241_INSTALL_20261226_r2.md | 0461f6c74a61c4f907029eec39bf87d0ce6024c5254d50ac8e48d744ed845b55
C71 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_WOMD_241_INSTALL_20261226_r2.txt | 88dff62479257c19042ceff547ec745d4ecf4185db36a1627f6688c4986f4c1e
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\install_body.py | 835fc1378501d72dda08fe68c5f1b5f7e8bd3fc38c3bd4caed9a5f57a28ba027
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C75 | sha | T5\cl_mainline_coord_resume_20261226\takeover\calc_insert_lf_1226.py | f3797eb99151db810d97e7b0b6719627bebcc7adbdb92a382d61ffe4958c2a14
C76 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\calc_insert_lf_01.txt | 9bf2d27be08153955253e6fde8ffa21b9a1ed0d2274ee713c02157137395f3fe
C92 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\RELEASE.json | c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9
C77 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\install_once_r2_source.txt | 9560dd73555a186935e6c5a1e8c55b098dc6cf7cc895229863a97bdd52ce522a
C78 | sha | T5\cl_mainline_coord_resume_20261226\takeover\pc_install_reference_1226.py | da51e59100c1647f97f26326eadd61341ba5758efd4466a4abef30e80c206d82
C79 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\pc_install_reference_01.txt | 81b82b18af16d95ddceec8b521d0b4f493baafa236fdd2a10ada182c79e4ffbf
C99 | plan | R1.P3
N01 | nocode | 统筹处置本机辅助程序拼接问题，安装原授权次数不增加
```
