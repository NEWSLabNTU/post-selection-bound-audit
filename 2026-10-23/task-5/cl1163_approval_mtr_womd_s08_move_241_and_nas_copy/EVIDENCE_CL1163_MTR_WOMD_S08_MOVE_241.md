# 证据清单 CL1163：08 零幅段在 241 上算完之后还要用到、过后拿不回来的东西 [C01]

Tier 2 - 判错的代价：段算完了却缺一样核对要用的记录，要重算；恢复途径：前向不读标签、可重算，本表自己不批准任何运行 [N01]。
Action: none

写于 2026-12-14 01:45，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

| 编号 | 谁要它 | 证据是什么 | 哪里写出来 | 过了什么时候就没有 | 状态 |
|---|---|---|---|---|---|
| E-1 | 起段之前的同机核对，裁定 CL1154 第 2 节 [C15] | 241 GPU1 上 08 的 32 窗与正式账本逐位相同的回执及其摘要 | 运行程序写 `S08_CHECK_PASS` 行，带回执路径与摘要 [C02] | 起段之前那一刻的卡与环境 | 由运行留下 |
| E-2 | 每段开算时卡与环境仍是核过的那一个 | 每段前回执再对一次 | 队列程序，与 133、139 用的是同一份 [C03] | 每段开算那一刻 | 由运行留下 |
| E-3 | 起跑的是批准的那些字节 | 起跑脚本先核整包摘要，不符即拒绝 [C04] | 起跑脚本第 8 行 | 起跑那一刻 | 由运行留下 |
| E-4 | 起跑当时的卡 | 起跑前后 GPU1 上各进程的号、账号、显存；每次读数一行 | 等待程序的两行与 `wait_decisions.jsonl` [C05][C06] | 起跑那一刻 | 由运行留下 |
| E-5 | 段数是照算式定的，不是事后挑的 | 三台的读数原文、算式的输入行与每个 n 的两边、占到的段表 | 搬段程序把每次回答原样存进记录目录；算式打印输入与逐项 [C07][C08][C09] | 读数当时的进度 | 由运行留下 |
| E-6 | 08 的八段各由哪台算、没有重算也没有漏 | 139 占段表里每段的占段文件（记号、主机、时刻）；241 上每段的清单与回执 | 占段程序；队列程序 [C10][C03] | 无 | 由运行留下；汇总八段齐不齐是执行方回报里的一项 |
| E-7 | 送到 241 的 32 个分片就是 139 正式账本里的 | PC 上按 08 正式账本核过；241 解出后再核；四个送件脚本的摘要 | 取分片程序；送件脚本自带的核对 [C11] | 无 | 由运行留下；四个送件脚本的摘要执行方记进回执 |
| E-8 | NAS 上的副本与 241 上的相同 | 241 发出的清单与回执摘要；133 用自己的挂载整份读回的逐文件结果 | 拷贝程序写 `SENT.json`；读回写 `READ.jsonl` [C12][C13] | 无，可重读 | 由运行留下 |

**拿不到的：** 241 上各段的显存峰值，只有队列每 300 秒的采样 [C14]。不是核对要用的量 [N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\DELIVERY_CL1154_S08_EXTRA_CHECK_AND_MOVE_PACKAGE_20261214.md | abbd147d1096784d42155c8da1189f3189eb49480299a9228196b282ac754167
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\s08_run.py | 41 | contains "S08_CHECK_PASS"
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\zero_queue.py | 26c1cebcbd9641ba0bad8e48ed913ac78de1d4782b94d300529876edd1ec54c9
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\run_241_s08.sh | 8 | contains "RUN_REFUSED package digests"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\wait_241_s08.py | 98 | contains "W_GPU1_BEFORE"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\wait_241_s08.py | 117 | contains "wait_decisions.jsonl"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_s08.py | 50 | contains "write_bytes(out)"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_count.py | 95 | contains "FORMULA "
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_s08.py | 106 | contains "ROWS_S08.json"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\reserve_rows.py | 48 | contains "241 %s"
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\fetch_refs.py | dd2e8d73e6b685727303ddd5221f208b441e7ad771cc8002fda131d731216738
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\nas_copy.py | 84 | contains "Path(sent_path).write_text"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\nas_copy.py | 108 | contains "READBACK_PASS"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\CONFIG_241_S08.json | 35 | contains "sample_s"
C15 | line | T5\cl1154_ruling_mtr_womd_s08_extra_check_and_move_plan\RULING_CL1154_MTR_WOMD_S08_EXTRA_CHECK_AND_MOVE_PLAN.md | 32 | contains "241 上先做 08 的 32 窗零幅核对"
N01 | nocode | 统筹的判定、范围说明与未核事项；代码行为的依据在同行或上文的 C 标签里
```
