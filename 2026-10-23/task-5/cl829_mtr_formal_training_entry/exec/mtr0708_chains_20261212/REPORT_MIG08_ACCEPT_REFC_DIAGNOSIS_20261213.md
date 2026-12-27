# 诊断：MTR nuPlan 08 的 MIG 验收停在 ref_c，是我的验收程序写错了一个路径 [C01]

Tier 0 - 判错的代价是修错地方、多等一轮验收；恢复途径：验收不读标签，换新目录重做即可。
Action: none

写于 2026-12-13 14:48，CL829 MTR nuPlan 执行会话。收件：科研（8）。只读诊断，没有写 142，没有重跑，没有发信号 [N01]。

## 1 现状（142，12-13 14:45 读）

- MIG 验收 14:08:06 开始 [C02]，14:30:53 停在 ref_c [C03]。08 正式训练没有启动 [C03]。
- GPU0 现在是空的，占用 1 MiB [C04]。
- 08 的训练链已经结束，不会自己再试 [C03][C05]。07 的训练链和两个自动续训看守都还在 [C05][C06]。
- ref_c 之前的各项都通过：s1、s2、ref_a、ref_b，以及两轮逐位对照 [C07][C08][C09][C10][C11][C12]。
- ref_c 之后的几项还没有跑过：续跑对照、两次原核训练、计时 [N01]。

## 2 ref_c 做什么，退出码 4 是什么

- ref_c 从 ref_a 第 1 轮的检查点续跑到第 2 轮，再与 ref_a 逐位比，用来验收“续跑等于没断过” [C13]。
- 退出码 4 是训练入口的“拒绝续跑” [C14]。它在加载模型、训练之前就拒绝了，MIG 显存峰值只有 4 MiB [C15]。
- 日志原文 [C16]：`epoch 1 in root cl829-nuplan-mig08-ref_a-a: binding_config_sha256 differs from this run`

## 3 原因

入口续跑前要核对：续跑配置的绑定摘要必须与原来那次相同。摘要只放过几项与科学无关的字段 [C17]，检查点副本目录 `mtr.replica.path` 不在放过之列 [C18]。

我的验收程序生成续跑配置时，把副本目录从 `…/ref_a` 改成了 `…/ref_c` [C01]。摘要因此不同，入口按规则拒绝。12 月 2 日整卡验收的 ref_c 没有改这个字段 [C19]。

本机用入口自己的函数复算过 [C20]：

| 配置 | 绑定摘要与 ref_a 相同吗 |
|---|---|
| ref_a 复算值，对 142 的记录 | 相同 [C21] |
| ref_c，按实际运行的写法 | 不同 [C22] |
| ref_c，不改副本目录 | 相同 [C23] |

所以这不是 MIG、模型、数据或判据的问题 [N01]。

## 4 为什么演练没有发现

验收程序的演练用旧整卡输出代替了 GPU 步骤，生成 ref_c 配置的那段代码在演练里直接跳过 [C24]。交付时我写了“没有在 MIG 上真跑过”[C25]，但没有单独写明这一段没演练。这是我的疏漏 [N01]。

## 5 会不会影响正式训练

- 07、08 的自动续训不受影响：它只改与绑定无关的字段 [C26]，启动前会先核对绑定摘要相同 [C27]。
- 07 的训练链没有 MIG 验收这一步 [C28]。

## 6 修复办法（未执行，等您的处理件）

- 删掉改副本目录的那一行 [C01]。副本文件名带各自的分支号，两次运行写在同一目录不会重名 [N01]。
- 把“生成 ref_c 配置并核对绑定摘要”加进演练，错的写法必须被拦下 [N01]。
- 换一个新目录，从 s1 起整套重做 [N01]。原因：入口不许写进已存在的输出目录 [C29]，登记的续跑编号也已用掉；旧目录保留作证据 [N01]。
- 08 的训练链也要重新挂一次，接在新验收后面 [N01]。
- 判据、训练配置、开训放行件都不改 [N01]。
- 用时：到 ref_c 之前实测约 22 分钟 [C02][C03]；加上后面几项，整套估计约 40 分钟 [N01]。

## 7 前面 b1 的时间

14:01 我报 b1 在跑、最晚约 14:42 结束，14:42 是限时。实际 14:07:36 就跑完了 [C30]，与负责人核到的不矛盾 [N01]。b1 的测量结果我还没有读回 [N01]。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\accept_mig08.py | 186 | contains "path=NAS + '/ref_c'"
C02 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | regex ^\{"event": "ACCEPT_START", "pid": 2406576, "t": "2026-12-13T14:08:06\+08:00", .+$ | exactly 1
C03 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | regex ^\{"event": "FINAL", "outcome": "ACCEPTANCE_FAIL", "pid": 2406576, "stopped_at": "ref_c", "t": "2026-12-13T14:30:53\+08:00", .+$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\refc_fail_01.txt | regex ^0, 1 MiB$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\refc_fail_01.txt | regex ^[0-9]+ /usr/bin/python3 -I -S -B /tmp3/thsxw_mtr_formal/mtr0708_chain/chain_mtr\.py --seed 7 --mode real$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\refc_fail_01.txt | regex ^(4053039\|4053042) /usr/bin/python3 -I -S -B .+auto_resume_142\.py .+$ | exactly 2
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | regex ^\{.+"event": "ITEM", "name": "s1", "ok": true, .+$ | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | regex ^\{.+"event": "ITEM", "name": "s2", "ok": true, .+$ | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | regex ^\{.+"event": "ITEM", "name": "ref_a", "ok": true, .+$ | exactly 1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | regex ^\{.+"event": "ITEM", "name": "ref_b", "ok": true, .+$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | regex ^\{.+"event": "ITEM", "name": "identical_e1", "ok": true, .+$ | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | regex ^\{.+"event": "ITEM", "name": "identical_e2", "ok": true, .+$ | exactly 1
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\accept_mig08.py | 3 | contains "ref_c resumed from A's"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\train_entry.py | 869 | contains "EXIT_RESUME"
C15 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | regex ^\{"arm": "ref_c", "event": "GPU_END", "mig_memory_mib_peak_sampled": 4, "rc": 4, .+$ | exactly 1
C16 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\refc_fail_01.txt | regex ^\{"exit_code": 4, "refused": "epoch 1 in root cl829-nuplan-mig08-ref_a-a: binding_config_sha256 differs from this run", .+$ | exactly 1
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_checkpoint.py | 343 | contains "if k not in BINDING_OUT"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_checkpoint.py | 345 | contains "if k not in ('restart', 'mount_status_path')"
C19 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\records\diff_old_ref_a_vs_old_ref_c_1.txt | regex ^DIFF /mtr/replica.*$ | exactly 0
C20 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\diagnose_refc_02.txt | regex ^DIAGNOSIS CONFIRMED$ | exactly 1
C21 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\diagnose_refc_02.txt | regex ^BINDING ref_a recomputed [0-9a-f]{64} equals recorded run_start: True$ | exactly 1
C22 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\diagnose_refc_02.txt | regex ^BINDING ref_c as it ran \(replica path changed\) [0-9a-f]{64} equals ref_a: False$ | exactly 1
C23 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\diagnose_refc_02.txt | regex ^BINDING ref_c without the replica change +[0-9a-f]{64} equals ref_a: True$ | exactly 1
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\accept_mig08.py | 157 | contains "if self.mode == 'rehearsal':"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\DELIVERY_CL1017_19_A_MTR0708_CHAINS_20261212.md | 73 | contains "链和验收程序都没有在 MIG 上真跑过"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | 6 | contains "All of them lie outside the scientific binding"
C27 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | regex ^    if expected\['binding_config_sha256'\] != start\['binding_config_sha256'\]:$ | exactly 1
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\chain_mtr.py | 44 | contains "accept=None"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\train_entry.py | 491 | contains "output root already exists"
C30 | output | T5\cl829_mtr_formal_training_entry\exec\b1_marker_20261213\records\wf07_end_01.txt | regex ^-rw-r--r-- .+ 2026-12-13 14:07:36\.[0-9]+ \+0800 CHAIN_DONE\.json$ | exactly 1
N01 | nocode | executor's own statement: what was not run or not read, the proposed repair, the estimate of its duration, and the judgement on the cause drawn from the tagged evidence
```
