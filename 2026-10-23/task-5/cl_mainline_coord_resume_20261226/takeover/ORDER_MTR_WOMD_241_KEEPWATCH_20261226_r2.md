# MTR WOMD　241 原口恢复值守与唯一安装 [C99]

Tier 2 - 防止在连接不明时重送或碰到别的运行 [C99]。保留所有原证 [C99]。仅续工程恢复，不开始研究 [C41][C43][N01] [C99]。
Action: run admin241.sh deploy.sh
台北 2026-12-26 15:11 [C99]。由原 MTR WOMD 241 岗接续 [C99]。负责人批示、更正件和首读次序均不变，R1.P3 仍适用 [C99]。本单是现行工程依据 [C99]。原安装令、补单和 CONNECT01 均结清，禁止再凭旧件发送 [C99]。旧主文由原件辅助程序按原设计读作字节和范围绑定 [C11][C12][C16][C17][C20][C21][C22][C40][C41][C43][C44][C70][C71][C75][C76][N01] [C99]。

## 已核的状态

第 12682 号在建连时超时，后续 12683、12684、12685 三次只读口均为相同 TCP 超时，未建立连接 [C99]。实退均 255，stdout 空 [C99]。三次间隔按前一退出到下一开始分别 305、306、306 秒 [C99]。原 241 岗已交还短槽 [C99]。PC 命令扫描曾误读后页结构，原页内容缺失照记，同范围补查记录保留 [C99]。未见到站回读，不假设现场未变 [C23][C24][C25][C26][C27][C28][C29][C30][C31][C32][C33][C34][C35][C36][C37][C39][C42][C45][C46][C47][C48][C56][C57][C58][C60][C62][N01] [C99]。

## 值守

1. 独占本线 241 短槽 [C99]。逐条核第 0 步与相邻回执、撤回、在途和占用 [C99]。原账户 thsxw、10.4.42.241、原 [C12]、--script、--timeout 600 [C99]。原脚本首句只取帮助 [C99]。台北 15:15:05 起，按 [C74] 原断联间隔，唯一原岗值守下手动逐次给 [C59] [C99]。只有原端口 TCP 连接超时、255、无 stdout、错误与第 12682 号原文逐字相同时，才可自前次退出至少五分钟后接续同一只读口 [C99]。每笔独立保留编号、双流、实际 rc、原请求与时点，不改账户、入口、地址或参数，不装自动重试 [C99]。首次成功立即结束只读重连 [C99]。其余异常即停，保全已占件 [C99]。每满一小时回一次实际情况，交班、撤回、未保持值守或离原期限不足以完成前置时停报 [C12][C16][C58][C59][C74][N01] [C99]。
2. 本机可从 [C38] 另起文件，只把现行工单、时序与新日志编号接到本单 [C99]。原检查、请求和预期不变，先审改动并用已存前态及原拒例核过 [C99]。本机助手仅核实和代送单条，逐次由人决定 [C99]。只读成功后，与 [C85][C86] 对原主机账户、八核、目录与占用 [C99]。须 SSH 真实退出 0、错误空、同号进程数零、run1 和 signed 原属主且 0700、RELEASE.json、root、parent.txt、watch、code 和备用目录未建 [C99]。两盘各余至少 20 GB，原资源条件全符 [C99]。任何不明先停 [C38][C43][C59][C64][C72][C74][C85][C86][N01] [C99]。
3. 上述实据全符且未发安装、[C40] 未运行，才准用该件原样一次，以该件实摘要为参数，记录独占，调用原 [C64] 一次 [C99]。原 789565 B 请求，SHA-256 c91e1263c337818036b0e5b2528964294fe937d683507433e250763d8087381e [C99]。核全部 88 件、更正件、空备用目录及双方真退 [C99]。成功或任何不明立刻交回证据 [C99]。安装不重试，禁止发起研究、标签、封存、清理或改动放行件 [C11][C40][C61][C64][C70][C72][C92][N01] [C99]。

SUPERSEDED-OK ssh_log.py 本任务用 [C12]，另一任务 [C13] 不适用 [C99]。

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
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_prep_1226_b\admin241.sh
READ | 241 | /home
READ | 241 | /mnt/evo
READ | 241 | /proc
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
C20 | sha | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C45 | sha | T5\cl_mainline_coord_resume_20261226\takeover\inspect_connect_241_1226.py | d51cbbd98067497c329b5f676e38571bedcffc176acf87a3244e62e81bf06eb3
C46 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\inspect_connect_241_01.txt | 4775c1f8f2049eb598fc2181420a679f5ac15cd9f5d7192b83eea98239c263e2
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\stop12682.txt | 4e97a7e406807352ced33f83b2cd6ee5c1a3c1bc49154f463d838690c850719b
C48 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\insert_lf.txt | 71e0b053fdd77dd121c7b7b77b0b21a6f7ac28ed5b7ca42f6b704dd6d9acd071
C56 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12682_10.4.42.241\meta.json | 13580105bacefa18826ea3dc522613ed77bf45cba5faee09fe0cd5a6d5f5376e
C57 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12682_10.4.42.241\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C58 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12682_10.4.42.241\stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C59 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_prep_1226_b\admin241.sh | b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99
C60 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12682_10.4.42.241\request.txt | b1dc3b1756f27d808f8d9b5cffab404dd1faaac79ea3efe39a4a976563a0f9b9
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\install_once_r2.py | 9560dd73555a186935e6c5a1e8c55b098dc6cf7cc895229863a97bdd52ce522a
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\install_once_r2.txt | 94389357dd7f36c18b58b9f1da1b5d8b2bb7aa082deed3d701832496cb5423ca
C64 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\deploy.sh | c91e1263c337818036b0e5b2528964294fe937d683507433e250763d8087381e
C70 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_WOMD_241_INSTALL_20261226_r2.md | 0461f6c74a61c4f907029eec39bf87d0ce6024c5254d50ac8e48d744ed845b55
C71 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_WOMD_241_INSTALL_20261226_r2.txt | 88dff62479257c19042ceff547ec745d4ecf4185db36a1627f6688c4986f4c1e
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\install_body.py | 835fc1378501d72dda08fe68c5f1b5f7e8bd3fc38c3bd4caed9a5f57a28ba027
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C75 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SUPPLEMENT_MTR_WOMD_INSTALL_LF_20261226_r2.md | eec7977be4faa161b88a67ba87443cb2b895d70ffe8d2266b5cc86fca9a4e95a
C76 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_SUPPLEMENT_MTR_WOMD_INSTALL_LF_20261226_r2.txt | 72bfa6e92e2aaee1ea5862c47f373191686e90874bbcb97f29a1dacbaa7bcec7
C85 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12681_10.4.42.241\meta.json | a3271037e72babaaf69fcff586e1a415627c75990855565dbf4b02c9759f61f7
C86 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12681_10.4.42.241\stdout.txt | 4f5203623c7b5dc1c32c352d03e8aec3035e5a8b9e481cee381ed64f478f4688
C92 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\RELEASE.json | c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_MTR_WOMD_241_CONNECT01_20261226.md | 4a0072cd4abfeb98e29ceed45f49b6167e2ec08c3fdb74776be6690451a89a1d
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_MTR_WOMD_241_CONNECT01_20261226.txt | 29de8c8313e649e5c1a27c0b9ed1849fb2d4713bb6be952cca904df0059a09fe
C23 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12683_10.4.42.241\meta.json | 81b352bee42ec551b85de6e095f44830f64874a658aa76af817cc42996f18964
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12683_10.4.42.241\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C25 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12683_10.4.42.241\stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\admin_connect_1.txt | 94cb0e3837ac3187dc21e8ba93f53dba1706c3f2fbade2d25ab0a916d5735d53
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12684_10.4.42.241\meta.json | 3a94114b658946f8f03d981419ca86ac3c201aec7ad7ca728cfa98e820ba4021
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12684_10.4.42.241\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12684_10.4.42.241\stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\connect01_scan_cursor_error.txt | 825871c907d79f36e4f8226caaa1feeb35a558ce6d13df1071da6c64445e8f23
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\admin_connect_2.txt | 2c59fdb714724f523d436bdb880526af8df542a0f5dda6599acc4d8b656f5361
C32 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_admin_recovery_26.py | c347640fddc8babd3997ed09352736e77ba7ff9a0ea69c670fa6324cd45d3380
C33 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12685_10.4.42.241\meta.json | 59d13126bbba99ee03ac2ff0098423ef102e3a7bee043b35c553618f713d6657
C34 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12685_10.4.42.241\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C35 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12685_10.4.42.241\stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\admin_connect_3.txt | 76ccdbaafb81fecc04fa2114f71ca432c684115b7cc2c51f67fe70a23fa3a52c
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\scan_connect.txt | 09576c5c2a899408accac553e9a2239d6023921e8956a75cbb272ba90ce408c7
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\admin_connect.py | a56f1b066850b062c4a6085bba756490aa10bba370c8378be242ee6625f02ab3
C39 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_admin_recovery_26_02.txt | 97e4ee4efc2858d5296e1670a707d5e1e07252971cc9cc9cff378ed1b678a2af
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\install_connect01.py | 9560dd73555a186935e6c5a1e8c55b098dc6cf7cc895229863a97bdd52ce522a
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\zero3.txt | 3f2659a5df67fe44c620ca2e9427c800e8475d10fa9caa8bc36a92daeca19234
C43 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PLAN_RUN1_WATCH_CONTRACT_20261226_r2.md | f82417f386766cae44d6f8de3196c51ef5f7d69d02249c3dfc12434aebd97f4f
C44 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PLAN_RUN1_WATCH_CONTRACT_20261226_r2.txt | 63ac96560e06eaf671ccca61e1ef41f52902e403ca18c3a579821f833a6573ca
C99 | plan | R1.P3
N01 | nocode | 现场读前恢复的排班、交还状态和原岗一次安装的范围
```
