# 走查表 CL1163：MTR WOMD 08 的零幅段移到 241 GPU1，按真实次序逐步走 [C01]

Tier 2 - 判错的代价：占走 133、139 表里的段却没有算完，或 241 的卡在 06 之后空等；恢复途径：前向不读标签、可重算，占着的段可以退回表里，本表自己不批准任何运行 [N01]。
Action: none

写于 2026-12-14 01:45，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

我逐行读了 08 新写的每个文件：挂起脚本、准备脚本、建目录程序、模型装载脚本、起跑脚本、运行程序、等待程序、配置、取分片的两个程序、搬段程序、算式、占段程序、三台的读数脚本 [C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14]。包里其余 15 个文件与我按 CL1149 批准过的 06 那一版逐位相同，不重读 [C15][C16]。08 的前向工具与 06 的只差九行：种子、身份、配置与权重的摘要和文件名 [C17]。

| 步 | 什么在跑、在哪 | 输入 | 留给下一步的状态 | 这里会怎样失败 | 失败的后果 | 谁演练过 |
|---|---|---|---|---|---|---|
| 0 | PC 上取分片程序连一次 139，只读 [C10][C11] | 139 上 08 正式账本与 32 个分片 | PC 上 32 个分片与四个送件脚本 | 账本摘要不同、某片不同、不足 32 片 | 退出，什么都没送 | 本机替身 6 例 [C18]；真的 139 没有跑过 |
| 1 | 241：送包脚本 [C19] | 包 23 个文件 | 新目录 `s08` | `/home` 可用不足 400 GB、目录已在、摘要不符 [C20] | 停，没有起任何东西 | 06 的同一种送法在 241 上跑过 [C16] |
| 2 | 241：四个送件脚本，各 8 片 [C10] | 第 0 步的分片 | `ref_formal` | 解出后摘要不符 | 停 | 没有跑过 |
| 3 | 241：准备脚本起一个后台 CPU 作业，最低优先级 [C03] | 5,858 个输入分片、权重、配置、锚点、32 个分片 | `rt08`、装载记录、等待程序在 241 上的演练结果 | 任一摘要不符；模型装不起来 | 第 4 步拒绝挂，卡空等 | **这一步本身就是 241 上的演练**；演练用的会话名不与真的相同 [C21] |
| 4 | 241：挂起脚本把等待程序放进 tmux [C02] | 第 3 步的两行通过记录 [C22] | 会话 `mtr08_gpu1_wait` | 包摘要不符、通过记录缺、运行目录已在、会话已在 [C22][C23] | 没有挂上 | 没有跑过；06 的同形脚本跑过 [C16] |
| 5 | 241：等待程序每 60 秒看一次 [C08] | 06 的结束行、GPU1 空闲显存、`/home` 可用 | 无 | 06 以非零码结束即拒绝；从挂上起满 8 小时不再起 [C24][C25] | 不起跑，卡空着 | 本机替身 9 例 [C26]；241 上在第 3 步演练 |
| 6 | 241：起跑脚本核包摘要、建运行目录，运行程序先在本卡核 08 的 32 窗 [C06][C07] | 08 权重、32 个正式分片 | 核对回执 | 不逐位相同 [C27] | 结束；此时没有向 139 要过任何段 | 本机替身 9 例 [C28]；真模型在 241 上没有跑过 08 |
| 7 | 241 等段表，至多 3 小时；PC 上人工运行一次搬段程序 [C07][C12] | 三台的只读读数；算式 [C13] | 139 占段表里带 241 记号的占段文件；241 上的段表 | 没人运行搬段程序；241 不在等；139 上有停止标记或表换了 [C29][C30][C31] | 241 到时限结束、什么都没算；占到的段可退回 [C32] | 本机替身 24 例，含段被别的机器先领走 [C33] |
| 8 | 241：队列逐段算两臂，每段前再查卡、空间和本卡回执 [C15] | 占到的段 | 每段的输出、清单与回执 | 性质核对不过；卡被占满 6 小时；空间低于 250 GB 之上的需要量 [C34] | 241 停；**已占未算的段还占在 139 的表里** | 06 在 241 上用同一队列程序跑（此刻还没跑完）[C16] |
| 9 | 241：结束行写进日志 [C06] | 无 | GPU1 空出 | 无 | 无 | 本机替身 [C28] |

**等待：** 第 5 步 8 小时，从挂上算；第 7 步 3 小时，搬段程序在剩余不足 30 分钟时不再占段 [C25][C29]。等待开始时没有花掉什么 [N01]。

**共用资源：**
- `/home`：起跑要 400 GB，现在约 1,860 GB；每段前还查一次 [C35][C36]。与 `/mnt/evo` 无关 [C04]。
- GPU1：连续两次读数空闲不少于 12,288 MiB 才起每一步；别人的进程不动 [C15]。
- 139 的占段表：用排他建文件占段，已被领走的段跳过，不抢 [C14]。

**残余，写进批准件的条件：**
1. 第 7 步要人工触发。06 结束、241 写出核对通过之后 2.5 小时内没人运行搬段程序，卡就白等。
2. 第 5 步的 8 小时从挂上算。挂得太早，06 还没结束就到时限 [C25]。
3. 第 8 步中途停下时，退段程序拒绝退（它只在 241 一段都没领时才退）[C32]。剩下的段要报我再定。
4. 第 0、2、4 步在真机上是第一次。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\DELIVERY_CL1154_S08_EXTRA_CHECK_AND_MOVE_PACKAGE_20261214.md | abbd147d1096784d42155c8da1189f3189eb49480299a9228196b282ac754167
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\arm_241_s08.sh | 086e2cf6df26c6c7a2891547ccb2da6f41bce77a07eca92755178589e63930fe
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\send_3_prepare.sh | f535cffbf5ed21569cf1718060c71f03a5e92a88754623467391ee5c39f548bf
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\prepare_tree_s08.py | 0ceb0795bdc8a53ea5f3d793dc7575f9c04f13cc95990a658e6804be803ff66d
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\preflight_241_s08.sh | 72a37c6ca38cef1ec8932912f44008b8f91f5a3d48c624a2258994724857e71c
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\run_241_s08.sh | 14a2f38240cd7c1851bc48c4df1728ce624d9f0868696fc956a5b424913d9c58
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\s08_run.py | 8a79dea9eb0bd2b463cb50bbaf5f43b5cc35458844cd680ddbd8101aed7b7eb2
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\wait_241_s08.py | f60f26efacdd95e86d5fa2f057164942801d3116cd97620517fb9b9391adb384
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\CONFIG_241_S08.json | c80fb2982d5657abc9ff0d263f2e9b84c670bbd17fe6f8cb1b91e23c53b7af57
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\fetch_refs.py | dd2e8d73e6b685727303ddd5221f208b441e7ad771cc8002fda131d731216738
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\pick_refs_139.py | cb8de7ec8946b1a2dfa9949ead46472eff43ee17bfb6ce5fdb7e7ae30aad60b6
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_s08.py | b3eafad5e5536c3d34f29ffc8edcb6db736a746a7d94f2c82748b5d2c0bf9051
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_count.py | ed0d77d458036b4ed130d18b129bdbceb9455f2e767c89f4576849ddcd3c79ba
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\reserve_rows.py | 3a89a63f07deb5493865140c888651fac97fb7457ae04e5b94f2bec16e2b2017
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\zero_queue.py | 26c1cebcbd9641ba0bad8e48ed913ac78de1d4782b94d300529876edd1ec54c9
C16 | sha | T5\cl1149_approve_mtr_womd_s06_241_gpu1_waiter\APPROVAL_CL1149_MTR_WOMD_S06_241_GPU1_WAITER_AND_LAUNCHER.md | b9edfd40c0a4a2b1a4e3cc91162ca4d257ed40712074c0d4f642381cb63df0ba
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\tools08\zero_n2_s08.py | ea92c9486c0ae8ea4c74069764cb067f815d61559d9ad825c05bfd721220fcc2
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_FETCH_PC_01.txt | 7 | contains "TEST_FETCH_PC ALL_PASS 6 of 6"
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\send_1_package.sh | a23fdca3d13ea444c43ae49ede5555c66a9b295a5cb89ebfe331a7ead90e165b
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\send_1_package.sh | 4 | contains "-ge 400000000000"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\rehearse_wait_s08.py | 46 | contains "mtr08_rehearsal_"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\arm_241_s08.sh | 6 | contains "grep -q '^PREFLIGHT_OK seed 20261008'"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\arm_241_s08.sh | 7 | contains "tmux has-session -t"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\wait_241_s08.py | 84 | contains "refused: seed 06 ended with"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\wait_241_s08.py | 31 | contains "LIMIT_S = 28_800"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\REHEARSE_WAIT_S08_PC_01.txt | 10 | contains "REHEARSE_WAIT_S08 ALL_PASS 9 of 9"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\s08_run.py | 39 | contains "S08_CHECK_NOT_PASSED"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_S08_RUN_PC_02.txt | 10 | contains "TEST_S08_RUN_PC ALL_PASS 9 of 9"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_s08.py | 94 | contains "less than 30 min are left of the wait on 241"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_s08.py | 92 | contains "241 does not wait for rows"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\reserve_rows.py | 41 | contains "RESERVE_REFUSED STOP_ALL is written"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_s08.py | 121 | contains "nothing is given back"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_MOVE_PC_02.txt | 25 | contains "TEST_MOVE_PC ALL_PASS 24 of 24"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\zero_queue.py | 99 | contains "ZQ_SPACE_LOW"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\wait_241_s08.py | 29 | contains "NEED_BYTES = 400_000_000_000"
C36 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 4 | contains "/home      1859979694080"
N01 | nocode | 统筹的判定、阅读范围、未核事项与对代码行为的归纳；代码行为的依据在同行或上文的 C 标签里
```
