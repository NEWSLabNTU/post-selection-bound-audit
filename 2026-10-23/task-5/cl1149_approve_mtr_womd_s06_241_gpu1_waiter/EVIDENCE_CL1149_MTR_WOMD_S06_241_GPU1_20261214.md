# 证据清单 CL1149：MTR WOMD 06 在 241 GPU1 这一段，事后要用到的东西由谁留下

Tier 2 - 判错的代价：事后核不了这一段是在哪张卡、哪个环境、哪份包上算的；恢复途径：重算 [N01]。
Action: none

写于 2026-12-14 00:44，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。依据交付所绑的字节 [C01]。

| 谁要用 | 证据 | 谁写、何时 | 只在何时存在 | 状态 |
|---|---|---|---|---|
| 起跑时装的是批准的那一份 | 包清单摘要的字面量核对与逐文件核对 | `arm_241.sh` 挂上时 [C02]；`run_241.sh` 起跑时逐文件再核 [C13] | 挂上那一刻的输出 | 由执行方的连接记录留下；`run_241.sh` 不再比清单自身的摘要，我接受 [N01] |
| 为什么在那一刻起跑 | 每次查看的读数与结论 | 等待程序 [C32] | 运行中 | 运行自己留下 |
| 起跑后真的起来了 | 进程号、日志第一行、起跑前后卡上进程 | 等待程序 [C12] | 起跑后三分钟内 | 运行自己留下 |
| 与 06 正式账本可比（补充 01 的 H-1、H-2、H-3） | 两张 32 窗核对回执与判定文件，随账本存放并进它的摘要表 | 队列程序 [C33] | 开算前 | 运行自己留下 |
| 每个零幅段开算时回执仍有效 | 每段一份再判文件 | 队列程序 [C20] | 每段开算前 | 运行自己留下 |
| 同卡有没有别人、占多少 | 每 300 秒一行 | 队列程序 [C31] | 运行中 | 运行自己留下 |
| 参考窗来自主证书 | 32 窗、11,603 个动作与账本摘要 | 准备阶段 [C35] | 已有 | 已留下 |
| 入口程序是 06 正式账本用的那一份 | 入口程序摘要核对 | 准备阶段 [C36] | 已有 | 已留下 |

没有“取不到”的行 [N01]。产物现在只在 241 一处，进 NAS 的事另定 [N01]。

```claims
C01 | sha | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\DELIVERY_CL1138_S06_LEG_241_GPU1_20261214.md | 17a79df5de27ea0cce3f3a9cb45f22d82fb7dd258e5ead39bc1a76d272613dd2
C02 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\arm_241.sh | 4 | contains "PKG_SHA=18d3688d77e924d3abe215ecb510ce9fcacf4c9a5af24b386dbe3d288dd2cf82"
C03 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\arm_241.sh | 7 | contains "PREFLIGHT_OK seed 20261006"
C04 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 88 | contains "the Wayformer 07 chain is not over"
C05 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 90 | contains "a program of the Wayformer 07 chain is still alive"
C06 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 91 | contains "< self.NEED_MIB"
C07 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 93 | contains "< self.NEED_BYTES"
C08 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 86 | contains "refused: exists already"
C09 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 125 | contains "over = time.monotonic() - self.t0 >= self.LIMIT_S"
C10 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 138 | contains "if self.held == 2:"
C11 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 84 | contains "a reading failed"
C12 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 116 | contains "W_NOT_CONFIRMED"
C13 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\run_241.sh | 8 | contains "sha256sum -c --quiet --strict PACKAGE_SHA256.txt"
C14 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\run_241.sh | 9 | contains "RUN_REFUSED the run folder exists"
C15 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\run_241.sh | 11 | contains "zero_queue.py 241 CONFIG_241.json"
C16 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | 202 | contains "it is not repeated"
C17 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | 217 | contains "this host may not compute"
C18 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | 100 | contains "self.free_mib() >= 12288"
C19 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | 95 | contains "did not let the next step start"
C20 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | 266 | contains "the check of this card comes before every segment"
C21 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | 187 | contains "verification failed"
C22 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\host_check.py | 98 | contains "changed after the check"
C23 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\host_check.py | 93 | contains "the bitwise check of this host does not cover this run"
C24 | line | D:\Codex\2026-10-23\task-5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 234 | contains "status='completed'"
C25 | line | D:\Codex\2026-10-23\task-5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 200 | contains "return 7"
C26 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 16 | contains "REHEARSE_WAIT ALL_PASS 13 of 13"
C27 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 12 | contains "W_READ_BACK pid 3103287 alive True"
C28 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 44 | contains "STAND_IN_END"
C29 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\conf\CONFIG_241.json | 10 | contains "250000000000"
C30 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\conf\CONFIG_241.json | 11 | contains "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"
C31 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | 310 | contains "gpu_samples.jsonl"
C32 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 121 | contains "wait_decisions.jsonl"
C33 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | 225 | contains "travel with the ledger and are in its SHA256SUMS"
C34 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | 282 | contains "os.rename(work, final)"
C35 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 33 | contains "REF_OK seed 06 actions 11603"
C36 | line | D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\prepare_tree.py | 59 | contains "entry program digest"
N01 | nocode | 统筹的判断、范围说明、未演练项与欠项
```