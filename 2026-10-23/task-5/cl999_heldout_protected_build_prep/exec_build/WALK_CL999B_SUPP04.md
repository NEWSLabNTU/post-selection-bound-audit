# CL999B 走查表增补（补充 04）：写入器上限改由参数给出

Tier 1 - 判错的代价是正式受保护构建依据的走查表与实际要跑的代码不符；恢复途径：本表只描述代码，正式构建还没开始，照所列文件与记录重核即可。[N01]
Action: none
写于 2026-12-07 12:58，执行会话「留出H5前提」。依据补充 04 [C01]。本表接在 `WALK_CL999B_SUPP03.md` [C02] 之后，原表和补充 02、03 的增补都不改。下面只写本轮改动的步，其余步照旧，只是行号换成新版作业的。[N01]

本轮代码 [N01]：
- 241 作业 `prod\pb241_job_v4_r2.sh` [C03]，发送时进载荷用的名字仍是 `pb241_job.sh`；
- 计划生成 `prod\pb_make_plan_v2.py` [C04]；
- 比对小工具 `prod\pb_plan_compare.py` [C05]；
- 启动模板没改。

演练根是 241 `cl999_build_rehearsal/r4`，数据从 243 `v4` 拉取。243 没有改动。[N01]

| 步 | 跑什么（文件:行） | 主机与进程 | 读 | 留下的状态 | 能在哪里失败 | 失败时丢什么 | 能否续跑 | 演练走到了吗 |
|---|---|---|---|---|---|---|---|---|
| W1 | 作业读上限 `pb241_job_v4_r2.sh:38`，`LIMIT=${PB_LIMIT_BYTES:?}`；plan 段 `:84-86` 调 v2 并带 `--limit-bytes "$LIMIT"` [C06][C07] | 241，作业 bash 与 python | 环境变量 PB_LIMIT_BYTES、rows、scene_sums、CL133 计划 | `inputs/plan/manifest.json`、`plan_a.json`、`plan_b.json`，两份计划的 limit_bytes 都是给定值 | 变量没设，bash 不进入任何段就退出；参数不是正整数，v2 退出 2，不写任何输出 [C08] | 无 | 是 | 走了（#6234）：plan_a 991f3d27 [C09]，limit_bytes 80000000000 [C10] |
| W2 | 两遍构建 `pb241_job_v4_r2.sh:108` → `run_cl133_b1.py:124-126` 把 plan 的 limit_bytes 同时当作逻辑、H5、预留三项上限交给 E 包的 `Quota` [C11] | 241，python（nice 19，只用 CPU） | plan_a 或 plan_b、55 个场景 | `h5/`、`h5_b/` | 超上限时，Quota.check 在写入之前抛 RuntimeError [C12][C13]；构建程序接住异常，回执写 FAIL，退出 1 [C14] | 这一遍的输出目录作废，要换新根重来 | 否：输出目录已存在就停 | 走了：两遍 rc 0，0.h5 相同，1033df33 [C15] |
| W3 | 对照 P3、P4、P5、N17–N21，`pb241_job_v4_r2.sh:208-221` [C16][C17] | 241，作业 bash | `$N/plan` 下的临时计划、r3 的 manifest（只读） | `run/controls.out` | — | 无 | 是 | 走了：16 项全过 [C18] |

预留只是一个比较上限，不占盘 [N01]：
- `Quota.check` 把输出目录里已分配的字节数（`st_blocks × 512`）[C19] 加上这次写入的增量（按 4 KiB 取整），与 reservation_bytes 比 [C13]；
- E 包里没有 fallocate 一类的调用 [C20]。

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999B.md | e7cd26c302584549e52ae9353fa91260e568f52aa637d00a1eb866ac294c845a
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_build\WALK_CL999B_SUPP03.md | 8988cdb3e9c4d90caa78f99f12265d7f181943caa6b27f5d425166bb145023f5
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 770767f127398c93ce6d3b7a460e146ee6aedf0977642e2aafaa645a708ae908
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_make_plan_v2.py | c998d7c4900bb32054a6ab736c41a3b5d7d8a634908c97590ff9df60a72880ca
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_plan_compare.py | ccf89ffd772c04f757363adc3b2d10d4627c8a20e9d90b01550987df905ae1da
C06 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 38 | contains "LIMIT=${PB_LIMIT_BYTES:?}"
C07 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 86 | contains "--limit-bytes "
C08 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_make_plan_v2.py | 21 | contains "args[6] != '--limit-bytes'"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 118 | contains "991f3d27d46ef8ef68320437141d7da7f6bdc6f09ce9cfb30e6185ddb3b6e2d5"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 170 | contains "plan_a and plan_b limit_bytes = 80000000000, PASS"
C11 | line | T5\cl133_dev_to_241_and_783\deploy\code\run_cl133_b1.py | 125 | contains "'reservation_bytes': plan['limit_bytes']"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6230_10.4.42.241\stdout.txt | 101 | contains "logical/auxiliary ceiling reached"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6230_10.4.42.241\stdout.txt | 107 | contains "if current + rounded_growth > self.limits['reservation_bytes']:"
C14 | line | T5\cl133_dev_to_241_and_783\deploy\code\run_cl133_b1.py | 154 | contains "receipt.update(status='FAIL'"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 148 | contains "BYTES 0.h5: SAME; size 468014321 / 468014321; sha 1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 208 | contains "CONTROL P3_plan_v2_40e9_equals_v1"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 221 | contains "negp N21_plan_limit_no_value"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6234_10.4.42.241\stdout.txt | 178 | contains "controls PASS 16 FAIL 0"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6232_10.4.42.241\stdout.txt | 18 | contains "blocks * 512"
C20 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6230_10.4.42.241\stdout.txt | regex fallocate | exactly 0
N01 | nocode | executor walk table addendum: changed steps, hosts, reads, state, failure points, resume and rehearsal coverage
```
