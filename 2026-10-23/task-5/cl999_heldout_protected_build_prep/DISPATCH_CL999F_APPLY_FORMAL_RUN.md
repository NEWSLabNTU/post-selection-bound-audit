# CL999F 派发：留出集 7b 无标签套用的正式运行（r3 驱动，241，CPU），跑到封存，只读公开摘要

Tier 3 - 判错的代价是正式封存包不是登记的那一份，或把封存之后的结果当成可以重跑；恢复途径：封存清单写出之前的失败换新根重跑，私有内容不读；封存清单写出之后不再起任何尝试。
Action: seal apply_heldout_r3.py [C01]
写于 2026-12-08 12:38，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\supp04\REPORT_CL999A_SUPP04.md` [C02]。本派发要等三件事都齐了才发出：GPT 侧跨模型族审的意见已处理（本版已按终审修订，逐条处理见 RESPONSE_GPT_APPLY_FORMAL [C09]）；补充分析计划已带时间戳交出；统筹把关放行。配套 WALK 与 EVIDENCE 在同目录 [C03][C04]。[N01]

## 0 绑定

- 驱动 `W/code_r3/apply_heldout_r3.py` 93d83f37 [C01]，载入器 04643ffd [C05]，代码根 35 个文件按 r3 内嵌表核对 [C06]。[N01]
- 配置 `W/inputs/config_ho7b_real.json` 8f09ae6d [C07]：输入模式 heldout、交接物模式 real、许可切分 ho7b。配置里列的 16 个文件，摘要都以配置为准。[N01]
- 不改驱动、载入器、配置、禁用片段表或任何已绑模块。[N01]

## 1 做什么

1. **启动前核对（只读）：** [N01]
   - 驱动本身的摘要等于 93d83f37（驱动运行时只记录自身摘要、不比对，所以由你在启动前比）[C10]；其余 34 个文件按 r3 内嵌表；配置摘要等于 8f09ae6d；[N01]
   - 新私有根 `W/private_ho7b_a1` 不存在，且不在 `W/inputs` 之内；[N01]
   - 拒读探针 `W/inputs/denied_probe_cl999a.txt` 存在，且在隔离之前可读（读到 /dev/null，不打印内容）；[N01]
   - 记下 241 与 PC 两边时钟、可用空间、GPU 占用（只看，不碰别人的进程）。[N01]
2. **启动：** 照 r2 演练的启动脚本 [C11]：[N01]
   - 独占新建私有根及其 `runtime/` 子目录，都 0700（读取隔离要求两者事先存在 [C12]）；[N01]
   - `TMPDIR` 与 `HOME` 指向 `runtime/`，`CUDA_VISIBLE_DEVICES` 置空；[N01]
   - 在 `strace -f -qq -yy -e trace=open,openat,openat2` 下运行，轨迹写进私有根；[N01]
   - `setsid` 分离，标准输入、输出、错误都接 `/dev/null`，`python -I -B W/code_r3/apply_heldout_r3.py <配置> <配置摘要全值> <私有根>`；[N01]
   - 包装脚本把驱动退出码写到私有根之外的 `W/run_a1.exit`（换根时同名递增）。记进程号与启动时刻。只用 CPU。[N01]
3. **等待：** 启动后读一次，确认进程在跑，然后不必守着。按 WALK 的估计约 40 分钟后读结束记录；这只是按开发集演练时长推的估计 [C03]。以退出码文件确认进程结束；超时、根不可读、没有退出码文件都不算结束。[N01]
4. **结束读数：** 只读 `PUBLIC.json`（退出状态、合并位、覆盖计数）与退出码文件。登记的封存根里，各文件只算摘要，不打开；对 strace 轨迹用脚本只打印禁用片段的计数，不打印路径。[N01]

## 2 尝试规则（与 WALK 第 3 节相同）

- **作废，可修后重跑：**进程已结束，没有 `seal_manifest.json`，traceback 中 `run` 函数那一帧在 r3 第 648 行施用策略之前 [C13]。判断只看 `apply_error.txt` 里异常的类名、`run` 那一帧的行号与抛出帧的文件和行号，不读、不打印消息正文。修工程问题，换新根重跑；作废的根不列入摘要清单，设为 000 留档。[N01]
- **作废，不重跑：**没有 `seal_manifest.json`，`run` 那一帧在第 648 行或之后 [C13]。停下报告类名与帧位置。[N01]
- **含糊：**`seal_manifest.json` 在，但 `PUBLIC.json` 不在、不可解析，或退出状态为 3。停下，不重跑，不接标签。[N01]
- **登记的封存：**`seal_manifest.json` 与 `PUBLIC.json` 都在，退出状态 0 或 2。退出 0：完成。退出 2：按登记停下报告，不接标签，不看明细 [C08]；报告里不写“S 有出手”这句推断，因为退出 2 也可能来自核对的输入失败 [C14]。[N01]
- 登记的封存之后，不再起任何尝试。[N01]

## 3 报告只写这些

- 启动前核对的结果；每次尝试的私有根、进程号、启动与结束时刻（两边时钟）、退出状态。[N01]
- `PUBLIC.json` 的三项；退出码文件的内容；`seal_manifest.json` 的摘要与字节数；登记的封存根内各文件的摘要清单（作废的根不列）；轨迹里禁用片段的计数。[N01]
- 不打印动作、分数、参数、位移明细或任何窗口级内容。[N01]
- 交回后停下。下一步归我：封存清单摘要随下次推送加时间戳，再写留出接标签的 WALK。[N01]

## 4 停下的情形

- 启动前核对任一项不符；需要改已绑代码或配置；合并位失败；或出现本派发没写到的情况。停下报告，不改检查让它通过。[N01]
- 不懂的地方停下问，不猜。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl999_ho7b_decision
READ   | 241 | /home/thsxw/cl131/policy_real_cl231/runs/own/final
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/private_ho7b_a1
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/private_ho7b_a2
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/run_a1.exit
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/run_a2.exit
```

SUPERSEDED-OK apply_heldout_r2.py 正式运行用的是 r3，r2 只作差异基准

```claims
C01 | exec | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\REPORT_CL999A_SUPP04.md | 8e24c86dde8e2f4eeaeb92fbbedd2dd9363ff13f0e44b71dd7aa9380ceca204f
C03 | output | T5\cl999_heldout_protected_build_prep\WALK_CL999_APPLY_FORMAL_20261208.md | regex ^# WALK | exactly 1
C04 | output | T5\cl999_heldout_protected_build_prep\EVIDENCE_CL999_APPLY_FORMAL_20261208.md | regex ^# EVIDENCE | exactly 1
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300
C06 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\REPORT_CL999A_SUPP04.md | regex 34 个绑定文件逐个对上 r3 内嵌的摘要表 | exactly 1
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\config\config_ho7b_real.json | 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6
C08 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "失败时停下报告，不接标签，不展示明细"
C09 | output | T5\cl999_heldout_protected_build_prep\RESPONSE_GPT_APPLY_FORMAL.md | regex ^# | exactly 1
C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 202 | contains "observed[DRIVER_NAME] = sha_file(Path(root) / DRIVER_NAME)"
C11 | line | T5\cl999_heldout_protected_build_prep\exec_glue\launch\r2_d_start_241.sh | 18 | contains "strace -f -qq -yy -e trace=open,openat,openat2"
C12 | line | T5\cl965_heldout7b_apply_entry\exec\read_isolation_retry.py | 47 | contains "path_fd = os.open(path, os.O_CLOEXEC"
C13 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 648 | contains "policies, displacements = apply_system("
C14 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\prelabel.py | 108 | contains "body = {'checks': {'input_failure': str(exc)}}"
N01 | nocode | binding, steps, attempt rule, report contents and stop conditions of the formal apply run
```
