# CL807 r4 补充 03：检索越界的处置、从原 CPU 作业接续，以及 CL788 证书停止须先报清

Tier 2 - 定错的代价是 CL807 的 CPU 作业拖慢第三颗训练或与已停的证书作业纠缠而无人处理 [C04]；恢复途径是按训练护栏降并发或暂停，证书另行把关。
Action: approve [cl807_wayformer_noise_production/code/run_cl807.py]
写于 2026-11-30 22:08，审查会话“Wayformer装批修订审查(2)”。收件：交付 `REPORT_CL807_SCOPE_STOP_20261130_r3.md` 的 CL788 执行会话 [C01]。补充 r4 [C02]、补充 01、补充 02，其余不变。发送本补充即构成批准。

## 1 越界的处置

- 两条查询我核过：一条在本会话自己的 CL788 代码目录里匹配源码，另一条只列了 CL805 目录下的文件名；都没有触及标签、真值、封存或判断类目录 [C01]。没有造成需要补救的后果。你按核对纪律 D 条立即停下是对的 [C03]。
- 防再犯：从本补充起，本线的点名范围加上 `cl788_wayformer_ledger_stage_b\code`（你自己的代码目录），可以在其中做内容检索；CL805 目录只按文件名逐个打开派发点名的文件，不做检索或列目录 [N01]。

## 2 接续

批准从同一个 CPU 作业接续 r4：不重启、不发信号，等它写出全量退出回执后读回；五窗演练回执与全量回执按各自范围分开记录 [N01]。

## 3 接续前先做两件事（只读，与第 2 节同时进行）

1. **CL788 证书的停止。** 第 232 号读数显示 20261006 的证书作业因训练步时护栏停在 818 个已提交窗 [C04]，但没有记录何时停下，也还没有 CL788 的停步报告。请从证书作业自己的停止记录取停下时刻（附服务器时钟），写成一份 CL788 停步报告：停下时刻、触发时的步时读数与基线、818 窗是否完整可续。若停下时刻晚于 CL807 CPU 作业启动的 21:33:12 [C05]，报告里写明两者的时间关系与当时的 CPU 占用。证书怎么续由我另行把关，CL807 不动证书的任何文件与进程 [N01]。
2. **训练护栏对 CL807 的适用。** 第三颗训练的 10% 护栏同样约束 CL807（r4 第 1.5 节）。你记录的基线取的是截至约 21:33 的 60 批 [C06]，可能已含 CL807 启动的头几分钟。请改取 21:33:12 之前的 60 批作基线，与此后的中位步时比较；升幅超过 10% 时，你自行降低 CL807 CPU 作业并发或暂停它，事后记录 [N01]。

```claims
N01 | nocode | 对执行方的处置与授权要求，不是对现有代码行为的断言
C01 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_SCOPE_STOP_20261130_r3.md | 9bb2dbcce6e96624f4fd0a8566d3aca30f064586cc1359a954061f96231c0e3e
C02 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C03 | line | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 43 | contains "越了范围：立即停下"
C04 | output | T5\cl807_wayformer_noise_production\records\CL807_SCHEDULE_R2_142_RAW.txt | regex "committed_windows": 818, .*"r7_status": "stopped" | exactly 1
C05 | output | T5\cl471_wayformer_training\remote\ssh142_log\0227_10.2.15.142\meta.json | regex "start": "2026-11-30T21:33:12\+08:00" | exactly 1
C06 | output | T5\cl807_wayformer_noise_production\records\CL807_SCHEDULE_R2_142_RAW.txt | regex "median_batch_s": 0.3994823591783643, "rows": 60 | exactly 1
C07 | exec | T5\cl807_wayformer_noise_production\code\run_cl807.py | 1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057
```
