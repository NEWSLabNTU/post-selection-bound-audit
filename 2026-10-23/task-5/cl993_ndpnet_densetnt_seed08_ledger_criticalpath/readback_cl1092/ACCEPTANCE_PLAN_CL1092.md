# 验收计划 CL1092 第 3 节：06、07 写完后的第一窗口读回

对应放行：GATE_CL1092_…_r2.md，摘要 9a0a33fcad1b42f1f8729f273f3c3493222a8ea4f3c3f2b9139a91a850bf73ef。只读两次，06 一次、07 一次，先 06 后 07。

做法：`scripts/readback0607_final_01.sh` 由 08 写完后那次的脚本生成，Python 部分只改三行（库路径、加 immutable=1、脚本名），在打开库那一行以后逐字节相同。前后各列一次目录、取一次字节数与修改时间。

| 性质 | 怎么核 | 预期值从哪里来 | 应判不过的单处改动 |
|---|---|---|---|
| R1 检查项与 08 那次相同 | 原来的 `dense07_concurrency/tools/check_readback.py` 不改，逐颗跑；`check_final.py` 比检查项名单、要求全过、行数 962 | 名单取自 CHECK_READBACK_FINAL_02.txt；962 取自放行第 3 节 | 少一项检查；行数 961 |
| R2 只读且不可变 | 脚本里 `mode=ro&immutable=1` 恰好一处、会写的命令 0 行；读回前后目录清单相同（不比上一级目录那行） | 放行第 3 节；清单取自同一次运行的读回之前 | 读回后多一个文件 |
| R3 库没有变 | 读回前、读回后、摘要表三者相同 | LEDGER_DIGESTS_CL1091.tsv | 修改时间差 1 纳秒 |
| R4 库与回执是同一颗 | 从库里读出的元数据逐字段等于回执（回执去掉行数、字节数、整库摘要三项） | receipts_cl1091/receipts/ 下的原件 | 检查点摘要改一位 |

- 权重摘要的预期值：06 取完成回执 `dense06_terminal_sample/formal_20261006.complete.json`，07 取 `records/transfer07/source_transfer07.json`，与 12-07 两次读回所用的相同。
- 任何一条不过：停下报，不重试。06 不过则不跑 07。
- 每次运行后先跑 `check_readback.py`；两颗都跑完后跑 `tools/run_checks.sh`。
- 局限：只读第一个窗口；元数据和回执由同一个程序写出，R4 能发现配错库，不能发现程序自己写错。
