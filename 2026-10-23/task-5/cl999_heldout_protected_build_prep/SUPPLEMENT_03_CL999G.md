# CL999G 补充 03：放行开发集正对照；按负责人 20:42 裁定，由你在 cl149 开发集访问日志只追加第 83 条 [C03]

Tier 1 - 判错的代价是开发集访问没记或记错；恢复途径：开发集读取只出相同与不同的计数，日志只追加，错了另记更正。
Action: run d_01_dev_control_241_bound.sh [C01]
写于 2026-12-08 20:43，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\cl999g\REPORT_CL999G_SUPP02.md` [C02]。[N01]

## 1 日志授权（负责人裁定）

- 文件 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`，只追加一条，即第 83 条，不得写其他内容 [C03]。[N01]
- 用途 `ho7b_reader_dev_control`；登记摘要 dffb3fe8 [C04]；格式照第 81、82 条：先写 reserved_before_open，再运行，结束后写 closed，带裁定记录的摘要 [C03]。本裁定记录的摘要见 [C05]。[N01]
- 追加前先核：现最后一条是第 82 条 [C03]。不是就停，不写。[N01]

## 2 运行

- 先核脚本摘要 [C01]，不符即停。运行一次，只报相同与不同的计数，以及开发集两个字段的形状、dtype 与窗数，不报任何值、键或路径 [C06]。[N01]
- 任何一窗不同、读取被拒或异常退出：照实记 closed，交回，停下，不重跑 [C06]。[N01]
- 交回：计数、结构元数据、strace 里绑定开发集 H5 与留出构建根各自的打开次数（留出须为 0）、日志第 83 条两段写入后的文件摘要。交回后停下，由统筹再核 [C03]。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
WRITE  | pc  | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl999_ho7b_decision
READ   | 241 | /home/thsxw/cl131/formal_s20261007/cache_v2
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
WRITE  | 241 | /home/thsxw/cl999_glue_rehearsal/join_build
```

```claims
C01 | exec | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\d_01_dev_control_241_bound.sh | 19f627426d9051cbd5f6393927a8efbd3b76aba84f80c9b586d8567058426464
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\REPORT_CL999G_SUPP02.md | ec839db57f1cc0caaa6ffd6bd9991674cd692408915a8495208be209bbcd4741
C03 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_2042.txt | 2 | contains "由「留出套用连接」写，只追加一条，即第 83 条（现最后一条是第 82 条），不得写其他内容"
C04 | sha | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_1803.txt | dffb3fe8560b894dd9c6ccd89d581bae7a0475cbe0f020da2c8d6fd0e8afac8c
C05 | sha | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_2042.txt | e89b2b1c499f760a691c8a83da66c021a791a67d5f5fe18bba59ebedce1e0638
C06 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_1803.txt | 2 | contains "只报相同/不同计数"
N01 | nocode | release of the dev control run and the owner-authorised single log entry
```
