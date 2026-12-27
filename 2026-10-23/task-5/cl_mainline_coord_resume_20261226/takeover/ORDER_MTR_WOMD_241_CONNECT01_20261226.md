# MTR WOMD 241 首次安装连接超时处置

Tier 2 - 本机已记录一条 SSH 尝试，现场若已有装件就不得再装 [C99]。验证不清即停 [N01] [C99]。
Action: run admin241.sh deploy.sh
台北 2026-12-26 14:55 [C99]。承接原工程委托、原批示、R1.P3 及原安装条件，本次以本单为接续依据，旧安装单及其补单已用，禁止再次凭旧单操作 [C11][C16][C17][C41][C70][C71][C75][C76][N01] [C99]。

**独核 [C99]。** 第 12682 号 14:53:45 至 14:54:00 [C99]。原字节请求已在本机记号，返回 255，错误明确在连接 22 端口时超时 [C99]。独立核两流和请求、拼接处修正与留档，连接未建立，未取得服务器执行或退出回执 [C99]。没有依据称已安装 [C99]。前一笔第 12681 号的目录状态只作前态，不能替代现场 [C45][C46][C47][C48][C56][C57][C58][C60][C61][C62][C85][C86] [C99]。

**受理条件 [C99]。** 仅 MTR WOMD 原 241 岗持独占短槽，先做第 0 步，核当前指令、相邻回执、原授权和全部原件，核无撤回、新发、同号占用和在途 [C99]。沿原 thsxw、10.4.42.241、SSH 包装器 [C12]，两条均经 --script 原字节，--timeout 600，首句只取帮助 [C99]。借用原看守断联间隔，台北 14:59:01 以后才可首次连接 [C74][N01] [C99]。

1. 先给 [C59] 一次，只取原身份、同用户本号进程匹配数、具名占用和资源短采样 [C99]。若且仅若此只读口再次明确在 TCP 连接时超时（原端口相同原错误、255、无 stdout），保留每次双流与编号、报告，距该次退出至少五分钟再给同一只读口，累计至多三次 [C99]。其他不明状态和非零退出均停止 [C99]。只读一旦成功不再查 [C12][C58][C59][C74][N01] [C99]。
2. 逐项对前态，须 SSH 真实退出 0、错误空、主机账户与八核相符、本人同号进程数零、run1 和 signed 原属主且 0700、RELEASE.json、root、parent.txt、watch、code 和备用目录仍未建 [C99]。两盘各余至少 20 GB [C99]。原脚本会再次检查原更正件、无其他签件、程序根和残件 [C99]。任何变化不碰现状，先报 [C20][C59][C64][C72][C85][C86] [C99]。
3. 仅在以上全符且原部署仍未到站时，批准一条新的安装连接 [C99]。原请求 [C64] 全长 789565 B，SHA-256 c91e1263c337818036b0e5b2528964294fe937d683507433e250763d8087381e，核原 88 件、原更正件及空备用目录，终态按原 R1.P3 [C99]。PC 辅助程序 [C61] 全字节另存同目录 install_connect01.py 使独占日志分离 [C99]。程序本体、参数和实际负载不变，先对全文再用其相同摘要为参数，记录到 records，原件全部保留 [C99]。此次安装无重试 [C99]。启动、标签、研究输入、封存、删除均不在本单 [C99]。不重填放行件 [C11][C12][C20][C61][C64][C70][C71][C72][C92][N01] [C99]。
4. 请先报原口每次编号、时点、双流摘要及回读 [C99]。接续准备三颗免标签入口、06 单起及后续看守的原命令、原机权限与本机替身核验、值守安排 [C99]。无论网络是否恢复，PC 的独立备审工作继续，不试跑研究，不代发站 [C74][N01] [C99]。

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
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\install_connect01.py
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
C99 | plan | R1.P3
N01 | nocode | 统筹在明确首次连接未建立后对只读核查和独立安装连接的安排
```
