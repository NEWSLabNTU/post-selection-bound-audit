# MTR WOMD 主表受限交付的连接核查和本机交接准备 [C910][C998]

Tier 1 - 漏判首次连接可能造成重复访问。原调用已结束，证据保留。只允许独立的连接核查与本机准备 [C975][C1006]。
Action: read-only ssh_log.py
台北 2026-12-27 02:23。研究规范第 07 版。按工程、排期及验收委托由 MTR WOMD 原保管岗办理 [C13][C27][C910]。

## 核收停报 [C998][C999]

第一单核 58 件，独享权限与未用状态相符。原 12742 号台北 02:20:45 至 02:21:01，原请求摘要正确，SSH 在连接阶段超时，退出 255，标准输出为空，接收器退 1。原岗核过双流、名单、主表及凭据缺席，统筹独核元信息与原错误。四件均未读。无据判断是否网络、主机或其他原因。原单至此终止，原号不重发，原证不改。首次扫描的五处命中为检查首句和错误分类文本 [C920][C952][C959][C973][C974][C975][C976][C1000][C1001][C1002][C1003][C1004][C1005][C1006][C1007][C1008][C1009][C1010]。

## 新单的上限 [C910][C998]

- 第零步核本单及旁证、当前独占、前序真实退出与精确连接错误。核齐后使用同账号同主机同原口，独占短槽仅限下行，核主机检查、真实退出及两流，立即还槽。此命令只问设备工具帮助并丢弃，零退出且双流空方能说明该时点原口可用。任何异常立即交还停报，无切换、循环或重试 [C13][C920][C975][C1006]。

```text
python -IB -X utf8 cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --cmd "nvidia-smi --help >/dev/null 2>&1" --timeout 60
```

- 独立的本机准备可先作。此前 once 含原始证据，必须再用本机新位置。仅在原 main_held_pc_1227 目录另版 receive_after_timeout.py，将接收器对 once 的各处定址改为同一父目录中未用的 handoff02。不得更改旧程序和旧件。原请求、全部验证、保护、单次性、拒例和写出范围均不变。差异只核定址、独占和保留旧证，先定计划，核前后原件与脚本，替身只在新模拟位置，不重跑已收部分。交原差异、证据及扫描，实取须另单 [C927][C942][C952][C959][C960][C963][C967][C968][C1006]。
- 禁止调用真实取件入口或向站端发送取件请求。无研究读取、无服务器写入、无速度接口、无其余作业。只回行政状态、出处和摘要 [C910][C998]。

SUPERSEDED-OK ssh_log.py 指定原主机包装器 [C920]，其他分支不使用 [C921]。

```access
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227
READ | pc | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227
CHECK | pc | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\handoff02
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # original guard only [C920]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # original guard only [C920]
FORBID | 241 | /home/thsxw/mtr_womd_first_read_run1
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
FORBID | 241 | /mnt/evo/thsxw/womd_probe/raw
```

```claims
C1000 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\step0_held241.py | 8f144cc391ab732f85c16772902c2b9a036478a51b62e1dda4f9dad60928b21d
C1001 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\step0_held241.txt | 93842a8565163ddbcb9d4d977bf11483e79fc40ad1243fca4392e7d6ef32b12e
C1002 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\before_held241.py | a58f2d7bda13a7c8a48ddeaef7916e8a5a1aa62068ddb67e56a4690e4a9193cc
C1003 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\before_held241.txt | 32e1680449b42a4177c48f34a6f2533793d73fe6e47ef594676009722953dd79
C1004 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\sole_held241_outer.json | 04e13f3faea886889d4fcd8f9afaa0177f1a080f1288c3d84470b14ec748f5ad
C1005 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\sole_held241_admin.py | 3f476fe8ca7a8f7109fce43ade7bde003c8bdcf8b25bb1fbb6c48808d2a3e8d6
C1006 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\sole_held241_admin.txt | 3da47c9cb164966851798243a5f3b52c69c5ceaa32bbe5b3c77ce1cac0a09816
C1007 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\scan_sole_held241.py | a89ba48fa45391d4fb7d98ed8decad3b56b7863dd0c5f5eb22428fc70072c896
C1008 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\scan_sole_held241.txt | 2b9cd730f007c8284cb91129b97cbacf6119414a1e0a470520adf7639f28af08
C1009 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\premises_sole_held241.tsv | b9d5eae96f79d71da8a80e563178b5c02d13c3e70152b0dc8d13691b1c64b9f9
C1010 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\calls_sole_held241.tsv | 509d9f9316ae353635ccfa734fc5b3329a5a4fd05904473132d4662d60591ec2
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C910 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MAIN_HELD_20261227.json | 83a2eaa53ac094ca50d633d8158d7ae23d3a830ccdeb61818f5a2c828cfb10cb
C920 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C921 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log_cl447_s15.py | f899ef3f25e8886589de4f9c46bcf314e0f6d0c2ed6e34c6cc74233a57cec5bc
C927 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MAIN_HELD_PC_20261227.md | c2d4233600cc3721425a7e8ed8fbd7b070cb1cf146f61e134d0e5b8109fb22b7
C942 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MAIN_HELD_PC_CUSTODY_20261227.md | 53ed20a56eb4de24d92f85c5bc4c9f5d313834550df036e2f014cd8c3073ac69
C952 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\request_held.sh | 72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3
C959 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_held.py | e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6
C960 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\PLAN_HELD_PC.md | b09b9f009c67126dd97523fa942a9cd5c4859c24fa5d5db7ad8f2ee86b3dd9fd
C963 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\check_held.txt | 959e8f8673d0299e4a7b828ab7d0cbf835f28b8ee0f175f0c37e5182095c027a
C967 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\HANDOFF_HELD_PC_r2.md | 8f4ff8aa67a3e618c5e5c4705903edc862b2c15da09bacc9c2dd7806a48e78fb
C968 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\CLAIMS_HANDOFF_HELD_PC_r2.txt | 609452de04fae88d7b9e632f54be3947c9492a8bc7d2e232516ac6e4f0016744
C973 | sha | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\once\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C974 | sha | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\once\stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C975 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12742_10.4.42.241\meta.json | a2291849977945a09815dc1810597c851c7c5c1b1092ee064649e082ddffca1a
C976 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12742_10.4.42.241\request.txt | 11647a1e68e84e39e0ba84df4f4175b3bf2edcfee31007848baa2d32c2d284d3
C998 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_MAIN_HELD_241_20261227_r4.md | 207a6bf70fabe15d4d3fe39292e9ab27f6eaa55433156a2191c81fa2001fc6a0
C999 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_MAIN_HELD_241_20261227_r4.txt | 97b96c47f3c124b648f96bf46ee58c6b128ff781bc0586944c7fe64a7c0168d0
```
