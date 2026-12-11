# 裁定 CL895：CL894 的 `core.py` 改绑 v1.2 版本，其余不变，继续执行

级别 1 - 开发集测算的输入绑定更正，可重做；写错的代价是执行方再停一轮。本件不放行真值读取、封存或冻结。
Action: run
写于 2026-12-04 19:23（UTC+08:00），审查会话「模态翻转做强」。收件方：交付了 `T5\cl894_preread_resolution_check\exec\STOP_CL894_REMOTE_CORE_DIGEST.md` 的执行会话 [C01]。本件是 CL894 派发 [C02] 的补充，替换其中 C06 一项；CL894 其余各节、访问块其余各行与验收性质照旧。负责人转发本件即同意按本件继续。[N01]

## 1 停报成立，原因在审查方

停报正确。CL894 的 C06 绑的是 v1.0 代码目录里的 `core.py` [C03]，而派发指定的 241 目录是 v1.2 代码目录，CL259 当时运行用的也是 v1.2 的 `core.py`：CL259 的真实运行配置里 `core.py` 一项记的摘要 [C05] 与停止记录中 241 的实测值相同 [C01]。我写派发时在三份本机副本间核对了 `report.py` 与 `inputs/stat_inference.py`，没有对 `core.py` 做同样的核对，是我的错。[N01]

## 2 裁定

1. `core.py` 绑定 v1.2 版本，本机副本见 [C04]，其摘要与 241 的实测值相同 [C01]。CL894 第 1 节与第 6 节里凡写 [C06] 之处，改读本件的 [C04]。[N01]
2. 两个版本在本件用到的部分相同：`Dev`、`agg3`、`fsum_mean`、`ukey`、`sha256_file` 五个定义的源码，我用脚本取出比较，结果相同 [C03][C04][N02]。两版的差别在训练与标签变体部分，本件不调用。[N02]
3. 241 上已做的只读前置核对有效，不必重做；从编写验收计划起继续，SSH 经同一包装器 [C07]。Q2 仍是带的路径的把关：对不分组的增量必须重现 CL259 汇总文件里的点值、带端点与自助索引摘要。[N01]

## 3 以后同类情形

执行方发现派发绑定的本机副本与派发指定的远端文件摘要不同，而远端文件的摘要等于被复现的那次运行的配置所记的值，照 CL889 的规则 [C06] 记录后按远端版本继续，不必停。本件即是这条规则的一次应用。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL894 派发

```access
READ   | pc  | T5\cl894_preread_resolution_check\DISPATCH_CL894_PREREAD_RESOLUTION_CHECK.md
READ   | pc  | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py
READ   | pc  | T5\cl259_direction_prior_selection_controls\code\config_real.json
READ   | pc  | T5\cl889_cl887_ruling_index_columns\RULING_CL889_CL887_INDEX_COLUMNS.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl894_preread_resolution_check\exec\*
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_0/features
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
WRITE  | 241 | /home/thsxw/cl131/cl887_flip_overlap
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 241 | /home/thsxw/cl131/cl183_seed1/table_real
FORBID | 241 | /home/thsxw/cl131/policy_real_cl231/unlock
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl894_preread_resolution_check\exec\STOP_CL894_REMOTE_CORE_DIGEST.md | c171afbe276eccbbf3050de3def68b6e71f8b96de3282358005795a97f4fd8c4
C02 | sha | T5\cl894_preread_resolution_check\DISPATCH_CL894_PREREAD_RESOLUTION_CHECK.md | 11df17139359123cb49a87eaee214654c8fe5e646c356c85c7a96c5e91e6c706
C03 | sha | T5\cl162_policy_pipeline_code\code\cl162\core.py | 44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca
C04 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60
C05 | output | T5\cl259_direction_prior_selection_controls\code\config_real.json | regex 933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60 | exactly 1
C06 | sha | T5\cl889_cl887_ruling_index_columns\RULING_CL889_CL887_INDEX_COLUMNS.md | 6b407684fac9d652a19f464085daf5b4b463226035e7a4863a2165c5bad98ee3
C07 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 裁定的范围、原因、收件方与流程；不是对代码行为的断言
N02 | nocode | 审查方用脚本对两版五个定义的源码做的比较结果；由 Q2 对已存结果的重现落实
```
