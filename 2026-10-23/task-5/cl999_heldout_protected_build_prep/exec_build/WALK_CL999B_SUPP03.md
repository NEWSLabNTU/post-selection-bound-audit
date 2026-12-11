# CL999B 走查表增补（补充 03）：overlap20 两层范围、停点消息、v4 传送密钥

Tier 1 - 判错的代价是正式受保护构建按一张与将要运行的代码不符的走查表放行；恢复途径：本表只描述代码，正式构建没有开始，按所列文件与记录重核即可。[N01]
Action: none
写于 2026-12-07 02:01，执行会话「留出H5前提」。补充 03 [C01]。本表补在 `WALK_CL999B_SUPP02.md` [C02] 之后，原表与补充 02 增补都不改；下面只写本轮改动的步，其余步照补充 02 增补，只是行号属于新版作业。[N01]

本轮代码：243 作业 `prod\pb243_job_v4.sh` [C03]（发送时仍以 `pb243_job.sh` 之名进载荷）、241 作业 `prod\pb241_job_v3.sh` [C04]；启动模板没有改。演练根：243 `cl999_build_rehearsal/v4`，241 `cl999_build_rehearsal/r3`。[N01]

| 步 | 跑什么（文件:行） | 主机与进程 | 读 | 留下的状态 | 能在哪里失败 | 失败时丢什么 | 能否续跑 | 演练走到了吗 |
|---|---|---|---|---|---|---|---|---|
| T1′ | 243 生成 v4 传送密钥对，调用 A′ `scripts\a3_243_v4_keygen_probe.sh` [C05] | 243，SSH 会话里的 openssl | 无 | `v4/transfer/key.pem`（权限 600）、`pub.pem` | v4 已存在；openssl 失败 | 无 | 否：已存在即停 | 走了（#6205）[C06] |
| T5′ | overlap20 段 `pb243_job_v4.sh:85`，`prod\pb_overlap20_v2.py` [C07] | 243，python | published 下第 1、2 层目录的名字（`os.scandir`，不跟链接），不开任何文件 | `run/overlap20.out`（只有整数，两行） | 目录不存在、是链接或不可读（退出 2） | 无 | 是 | 走了：两层目录 45，形如录制编号 15，可打印 15，重合 0 [C08][C09]；C7、C7b、C8–C11 [C10] |
| T12′ | 部分状态停点，`pb241_job_v3.sh:39-40`、`pb243_job_v4.sh:60-62` 的 `done_or_partial` | 作业 bash | 标记文件 | `run/job_stopped_at.txt`，以 `partial_<段名>: ` 开头 | — | 无：不重算、不覆盖 | 停下等操作者 | 241 走了（#6208）[C11]；243 的停点只在本机冒烟走了 [C12] |

overlap20 第一行仍以 `OVERLAP20 entries <n>; overlap <m>;` 开头，所以 receipt243 与构建回执的读法不变；其中 entries 的意思从“顶层条目数”变成“两层目录数”，overlap 是可打印的去重录制编号与清单的重合数。[C09][N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_03_CL999B.md | 9fc8ecec7e06361733ddfc3fec18623cd9e3cbef673806898a4e640aaff259ee
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_build\WALK_CL999B_SUPP02.md | dbd7412baf38d2a9c043536534cadfd0967914ce71442637c83208d415661e4f
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | c4a77316a930dda0447cf4d1e02ce65fba0faa5058212df807eb194176c0b0d9
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v3.sh | 99aad65377026c901b50cdbea2e7ec1573099114d4698210bff3d39c0443d868
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\a3_243_v4_keygen_probe.sh | 4518542e91b1ba7d153928d734f8f8584e087474e35125676309de05fd69a000
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6205_10.4.42.243\stdout.txt | 13 | contains "private key mode 600, bytes 2484"
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_overlap20_v2.py | f399543882b096b41ccf50576c88f6249b035418491696414dd4fc5713bfd1b9
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 82 | contains "OVERLAP20 entries 45; overlap 0; level 1 dirs 15; level 2 dirs 30; level 1 dirs not readable 0"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 83 | contains "OVERLAP20 shaped like a recording id 15 (whole name 15); printable 15; distinct recording ids among printable 15; overlap of those with the list 0"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 176 | contains "controls PASS 23 FAIL 0"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6208_10.4.42.241\stdout.txt | 97 | contains "partial_elig: /home/thsxw/cl999_build_rehearsal/r3/safe exists without elig.done"
C12 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\smoke_supp03_part3_r2_wsl_01.txt | 4 | contains "pb243_job_v4.sh: partial_elig: out_elig exists without elig.done"
N01 | nocode | executor walk table addendum: changed steps, hosts, reads, state, failure points, resume and rehearsal coverage
```
