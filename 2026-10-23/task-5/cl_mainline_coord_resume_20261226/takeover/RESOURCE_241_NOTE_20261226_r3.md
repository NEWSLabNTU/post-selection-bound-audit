# 241 行政核查　同次访问说明

Tier 1 - 权限若含混会使一次核查被重复或越界。保留首件及原时点，新页只补明访问范围，已发的不得重发 [C10][C11][N01]。
Action: read-only

台北 2026-12-26 14:27。首件把本机文稿与一次行政核查合写，误列为 none，遗漏访问块。按研究规范 [C27] 纠正该节，沿原派发的唯一原岗、原号和一次上限。已发、在途、状态不明均不得再发。若未发，核本件及回执以后才按原范围一次。其余分工不变。权限来源及排期见 [C41][C49][C74]。本件不签批实验 [N01]。

输入仅限 C10 所列本机件和 241 行政状态。仅原 PC 包装器 [C12] 记录原命令和双流，核 meta 内真退。只取文件系统统计、固定路径本身状态、本人同号、设备级短间隔负载，路径存在不得打开其中业务件。禁止扫描任务外路径和其他用户进程，禁止远端写入，禁止启动研究程序，不触真值、私件、封存或账本。核查脚本由原岗在本机依核对纪律先定摘要，不复用一次性研究入口 [C10][C12][N01]。

SUPERSEDED-OK ssh_log.py 本线沿用 241 原口。另一件 ssh_log_cl447_s15.py 第 12 行另列两个 CL447 删除目录，本任务不涉及该演练，不扩大权限。第一版因同名检查未解释该分支退回，未发站，第二版两行注释缺少原程序引证，现逐行补齐，旧文保留 [C12][C13][N01]。

```access
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # ssh_log.py L11-12 guard constant only, L40-59 logs locally [C12]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # ssh_log.py L11-12 guard constant only, L40-59 logs locally [C12]
READ | 241 | /proc
READ | 241 | /sys
READ | 241 | /home
READ | 241 | /mnt/evo
READ | 241 | /home/thsxw/mtr_womd_first_read_run1
READ | 241 | /home/thsxw/mtr_womd_first_read_5/code
READ | 241 | /mnt/evo/thsxw/mtr_womd_first_read_run1_spare
```

```claims
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PREP_AND_GATE_20261226.md | c59594390dea5f1ad469189b7c208c3962187fcf9f6963acf5376fe68a45939f
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PREP_AND_GATE_20261226.txt | bf53ddc34c5ecf4242adc157b5cad26ccfd36e47606e04957397586f795da6d5
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C49 | sha | T5\cl1347_coordinator_20261226\HANDOVER_TO_CODEX_COORDINATOR_20261226.md | 07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log_cl447_s15.py | f899ef3f25e8886589de4f9c46bcf314e0f6d0c2ed6e34c6cc74233a57cec5bc
N01 | nocode | 对原行政口的范围限制及本次更正，访问块路径以正文所限操作为准，包装器中两处旧常量均不访问
```
