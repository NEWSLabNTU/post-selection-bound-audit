# CL1017-19 第 4 节：MTR nuPlan 08、07 的开训链已挂在 142 上，等统筹把关后的放行件

Tier 2 - 判错的代价是 MIG 或 GPU1 交卡后空等，或用错的配置开训，损失最多约 4.8 天的单卡训练；恢复途径：没有放行件训练起不来，放行前可用停止文件换程序，每颗至多开训一次，现场都留在 142。
Action: launch package_r1/chain_mtr.py [C01]

写于 2026-12-12 12:07，CL829 MTR nuPlan 执行会话。收件：科研（7）。依据：补充 CL1017-19（3d9dd5b7…）[C02]，负责人预先签字见该件 [C02]。其余各节的答复在乙件 REPORT_CL1017_19_B_118_AND_QUESTIONS_20261212.md [N01]。

## 0 请你做的两件事

1. 把关下面第 2 节的开训包。08 的放行件请尽量在 12-13 16:00 前给我：按现在的估计，08 最早约 16:30 就能开训（推算）[C03][N01]。07 最早在 12-15 凌晨（推算）[N01]。
2. 定一件事：b1 若没跑成，链先等 2 小时留作修复，再往下走。这 2 小时是我定的默认值，补充里没有写 [N01]。

放行件里请写明这三样，我的放置脚本会逐项核对 [C04]：

| 颗 | 种子 | 配置摘要 | 启动器摘要 |
|---|---|---|---|
| 08 | 20261008 | 775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc [C05] | 89bbd8e6894c2a676ff1dd0bd7219069fadb3b17db564a29526875b36eb3dded [C06] |
| 07 | 20261007 | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4 [C07] | 28de05b817d90ef00169612596f6d00f82f5966ad2e0c35b918892033aa0d84a [C08] |

放行件连同 PASS 回执到我手里后，我把它放到 142。放好之后，后面各步都在 142 上自己走，不再用到本机 [N01]。

## 1 现在的状态

- 两条链 12:01:32 用 setsid 挂起：08 的 PID 2406576，07 的 PID 2406577 [C09][C10]。
- 换一条 SSH 连接再读，两条都在等 [C11]。
- 08 的链 [C01]：
  1. 等 b1 结束、WF WOMD 07 写出 150/150 轮的结束记录、GPU0 空出；
  2. 自动做 MIG 确定性验收；
  3. 验收通过后等放行件，再起训练。
- 07 的链 [C01]：
  1. 等 WF WOMD 08 写出结束记录、GPU1 空出；
  2. 等放行件，再起训练。
- 没有放行件，或放行件的种子、摘要不对，链都停在开训前并记一行 [C12]。
- MIG 验收本身不等你的放行，依据是修正件 f675e90e 与补充第 4 节的次序 [C13][C02]。你若要先把关再验收，请在 12-13 14:30 前告诉我，我用停止文件换程序 [N01]。

## 2 开训包与绑定

| 件 | 本机路径（EX = T5\cl829_mtr_formal_training_entry\exec） | 142 上的位置（R = /tmp3/thsxw_mtr_formal） |
|---|---|---|
| 08 配置 [C05] | EX\nuplan_mig08_acceptance_20261206\configs\r2 | R/control/cl829-mtr-nuplan-s20261008 |
| 07 配置 [C07] | 同上 | R/control/cl829-mtr-nuplan-s20261007 |
| 08 启动器 [C06] | EX\mtr0708_chains_20261212\launchers | 同 08 配置 |
| 07 启动器 [C08] | 同上 | 同 07 配置 |
| 链程序 [C01] | EX\mtr0708_chains_20261212\package_r1 | R/mtr0708_chain |
| MIG 验收程序 [C14] | EX\mtr0708_chains_20261212\tools | R/mig08_acceptance_20261206/tools |
| 原核反向归因工具，MIG 版 [C15] | 同上 | 同上 |
| 七个验收臂的配置清单 [C16] | EX\mtr0708_chains_20261212\configs\mig08 | R/mig08_acceptance_20261206 |
| 验收树摘要表，145 个文件 [C17] | EX\mtr0708_chains_20261212\records | 同上 |
| 验收计划 [C18] | EX\mtr0708_chains_20261212 | — |

- **运行身份：** cl829-mtr-nuplan-s20261008-a0001 与 cl829-mtr-nuplan-s20261007-a0001 [C19][C20]。
- **启动器：** 从 06 a0002 放行过的那份逐行派生。07 差种子、身份、配置摘要和临时目录；08 另差 GPU0/MIG 的准入。逐行差异见 [C21]。
- **归因工具改了一处：** 旧工具五次都没看到分歧时会报错。修正件规定这不算失败 [C22]，所以改成记录下来。首个分歧落在注意力之外，仍然报错停下 [C15]。
- **验收程序是新写的：** 旧验收靠本机轮询和本机归档。新的在 142 上跑，归档写到 lab drive。比较脚本用旧验收的原字节 [C14][C18]。

## 3 已经核过的

验收计划与脚本摘要都在首次运行前记录 [C23][C24]。部署检查六项全过，检查脚本自检 6/6 [C25][C26]。

| 性质 | 结果 |
|---|---|
| 两颗正式配置在 142 上完整解析：设备、总线号、确定性、20 个输出根 | 过 [C25] |
| 七个 MIG 验收臂完整解析，设备是 MIG 实例 | 过 [C25] |
| 验收树 145 个文件摘要相同 | 过 [C25] |
| 链的演练 15 例，含错摘要、坏验收、重启、GPU 被占、lab drive 不可用 | 15/15 [C12] |
| 验收程序的演练：用旧整卡验收的真实输出，正常一例判 PASS；注入五种错，各停在该项判 FAIL；“没看到分歧”仍判 PASS | 7/7 [C27] |
| 放行件放置脚本：正常一例通过，改一处的五例都被拒 | 6/6 [C28] |

部署和演练全程没有占卡，GPU 上始终是两个 Wayformer 训练进程 [C25]。

## 4 还没有证明的

- 链和验收程序都没有在 MIG 上真跑过。演练用的是替身和旧的整卡输出 [N01]。
- 验收要 45–90 分钟，是估计 [C18]。每次占卡调用限 1,200 秒。旧整卡的 S1 一项用了 386.6 秒 [C29]，MIG 上多慢不知道 [N01]。
- MIG 验收某一项没过，链就写 FINAL 停下，08 不会开训，要人来处理 [C12]。这时 MIG 会空着 [N01]。
- 训练起来之后，链看到第一步记录就结束，不再看护。08、07 的正式配置没有挂 WOMD 08 那种自动续训 [N01]。

## 5 偏差与说明

- 放行件放置脚本及其测试，我先跑了一次才记摘要，次序错了。补记摘要后在新目录重跑，6/6；第一次的输出也留着 [C24][C28]。
- 补充的访问清单里没有列 142 和 118，正文第 3、4 节要求在上面做。我按正文做，写入都在自己的目录里 [N01]。
- 142 的 nvidia-smi 会报 GPU0 的 infoROM 损坏。这条告警在首次连 142 的记录里就有，不是新出现的 [C30]。

## 6 怎么读、怎么停

- 读状态：EX\mtr0708_chains_20261212\remote\read_chains.sh [C31]，只读。
- 停一条等着的链：在 R/mtr0708_chain/state_08 或 state_07 下建一个名为 STOP 的文件，不用发信号 [C12]。

## 7 链读写的位置

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | 142 | /tmp3/thsxw_mtr_formal
READ   | 142 | /tmp3/thsxw_wf/womd_v1/train
WRITE  | 142 | /tmp3/thsxw_mtr_formal/mtr0708_chain
WRITE  | 142 | /tmp3/thsxw_mtr_formal/mig08_acceptance_20261206
WRITE  | 142 | /tmp3/thsxw_mtr_formal/control
WRITE  | 142 | /tmp3/thsxw_mtr_formal/runs
WRITE  | 142 | /home/thsxw/labdrive_home/mtr_formal/nuplan
```

```claims
C01 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | bc3016c116f36316310e86c349679e60f71d9933300bd8a96d41997356748eaa
C02 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_19_MTR_NUPLAN_EVAL_CARD_AND_CHAINS.md | 3d9dd5b77378871a11792e3cb6a1da3221e93300dd71c3430c70c7442505ddc6
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\tools\chain_estimate_05.py | f28bc8c58281d704030eedd5d348ddb1dcea89187e75bfcc16dec9ea58a36197
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\make_release.py | a4122c6714b845d4f36c849ae793c5cb8c6cf9e6207de18f5eac1bd9ba2ac064
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261008_CANDIDATE.json | 775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_08_a0001.py | 89bbd8e6894c2a676ff1dd0bd7219069fadb3b17db564a29526875b36eb3dded
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_07_a0001.py | 28de05b817d90ef00169612596f6d00f82f5966ad2e0c35b918892033aa0d84a
C09 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\arm_chains_01_out.txt | regex "event": "START".*"pid": 240657[67],.*"t": "2026-12-12T12:01:32 | exactly 2
C10 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\arm_chains_01_out.txt | regex ^ARM_0708_DONE$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_01_out.txt | regex ^240657[67] /usr/bin/python3 .*chain_mtr.py --seed [78] --mode real$ | exactly 2
C12 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\deploy_0708_01_out.txt | regex ^PASS [A-J][1-6]? | exactly 15
C13 | sha | T5\cl858_handoff_wayformer_review_4\schedule_20261206\AMEND_CL824_CL829_NUPLAN_08_MIG.md | f675e90ee2c2e11dab22f530102eb7e4b748b82b107bd1bd24b53da50b63c866
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\accept_mig08.py | 90b6d0cfceb3a78173757897a39ff49be1c17bab227928625c082412020a731f
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\attribute_native_backward_mig.py | 0c9a0f135e289d474201e1798dc7e84d9db4c5789cdebd79ceb7452b9a097fcb
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\configs\mig08\ARMS.json | 82da3f1ed151108425794e78ff3dfc18d9390fc245a15ddff1233458c56360f1
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\SUMS_ACCEPT_TREE.txt | 5fe9b210c94894c4b51be3bd7a0d735c59d50e95f12ef664764039422c36ee00
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\ACCEPTANCE_PLAN_MTR0708.md | c6d24ae06dfec0522c2f9c513e80bce087c0f48471d570cf9bf03c2b89ce20e7
C19 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_08_a0001.py | regex ^ATTEMPT = ID \+ '-a0001'$ | exactly 1
C20 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_07_a0001.py | regex ^ATTEMPT = ID \+ '-a0001'$ | exactly 1
C21 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\build_launchers.txt | regex ^\+\+\+ launch_0[78]_a0001\.py$ | exactly 2
C22 | line | T5\cl858_handoff_wayformer_review_4\schedule_20261206\AMEND_CL824_CL829_NUPLAN_08_MIG.md | 35 | contains "不将“这次未见分歧”误作失败"
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\PRE_RUN_SHA_0708_deploy.txt | ea1c90898f30dc070f24a6461ef67076f837485d3861bd70b34b3f23daa8d116
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\PRE_RUN_SHA_0708_arm.txt | 03373ca599e8758e4c7e7b8000c52e394a5667070a1fca5ed92d7b8f9ba127aa
C25 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\check_deploy_0708.txt | regex ^PASS D[1-6] | exactly 6
C26 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\check_deploy_0708_selftest.txt | regex ^SELFTEST PASS 6 of 6$ | exactly 1
C27 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\deploy_0708_01_out.txt | regex ^ACCEPT_REHEARSAL (none rc 0 PASS None 10\|s1_rc rc 1 FAIL s1 1\|identical_e1 rc 1 FAIL identical_e1 5\|identical_e2 rc 1 FAIL identical_e2 6\|resume rc 1 FAIL resume 8\|s2_no_divergence rc 0 PASS None 10\|native_b_rc rc 1 FAIL native_b 10)$ | exactly 7
C28 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\local_test_release_02.txt | regex ^LOCAL_RELEASE PASS 6/6$ | exactly 1
C29 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\deploy_0708_01_out.txt | regex ^ *"seconds": 386\.6 | exactly 1
C30 | output | T5\cl471_wayformer_training\remote\ssh142_log\0001_10.2.15.142\stdout.txt | regex infoROM is corrupted at gpu 0000:01:00\.0 | exactly 1
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\remote\read_chains.sh | 2973d465141a29c8e76df109a688ba6e636b93e39b5e5858be7c0f2cd4427059
N01 | nocode | 现状说明、推算、默认值与请求
```
