# CL650 把关记录兼派发 r2（取代同目录被拒收的未带 r2 的草稿）：M_Y 放行与启动读数的把关 [C02][C05]，以及两项已登记的只读比对

级别 1 - 写错的代价是带着一处未发现的两臂差异把 M_Y 训完两天；恢复途径是比对所读的文件都由运行长期保存，随时可以重读重判，在任何打分之前都来得及。
Action: read-only
写于 2026-11-27 11:50，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 SSH 3039 号读数 [C02] 的会话。输入：预查、放行与启动各次读数的原始输出 [C02][C03][C04][C05]；放行稿 r3 [C06]；两份服务器端只读脚本 [C07][C08] 与两份本机判定器 [C09][C10]。写入目标：本文件与回执；你的比对输出与判定输出存到本机。下游：M_Y 训完后的打分决定。可能的花费：两次只读连接，各读几十行日志与两个约 6 MB 的状态文件，优先级已由脚本自己降到最低，对正在训练的 M_Y 的影响可忽略。

## 1 放行与启动：接受（以下均为执行方读数，我读了原始输出）

| 项 | 读数 | 依据 |
|---|---|---|
| 预查 | 返回 0；四个目标目录不存在；看守程序在等 my 的放行；v3 三份初始记录的摘要与 11-25 读数相同；卡上无本账户进程；`/home` 可用约 4.38 TB | [C03] |
| 放行行 | 写入的字节摘要等于我独立生成的预期行 [C11] | [C04] |
| 真实入口的停止（缺口 C 的最后一项） | smoke 跑到 73 步后，看守程序 11:04:54 向入口及其 4 个工作进程发终止信号，11:04:59 向作业发信号，11:05:04 记录剩余进程为空 | [C05] |
| smoke 结果 | 峰值 10254 MiB，步时中位 0.426 秒，判为通过 | [C05] |
| 正式 M_Y | 11:05:18 启动脚本返回 0，11:07:18 记 `arm_launched`，看守程序写 `watch_end` 后退出 | [C05] |
| 首批记录 | M_Y 的初始参数摘要与 v3 的相同（b8b01e0d… 开头，两次读数里的完整值由脚本比对相等），状态文件摘要也相同；首个前向在第 1 轮全局步 0，与批次开始时一致 | [C02][C12] |

负责人 11-27 10:29 同意以 b2 本身作为真实入口停止的首次现场实例；该实例十秒内停净。到此 11-24 走查列的 A、B、C 三个缺口都已由真实运行关闭。看守程序已退出，此后 M_Y 是否训完以作业自己的终态文件为准。

## 2 请做的两项比对（工具都是 11-24 已登记并复审过的，不改一个字节）

甲、smoke 对正式首 64 行：把 [C07] 发送一次，输出存本机，用 [C09] 判定。
乙、两臂初始记录：把 [C08] 发送一次，输出存本机，用 [C10] 判定。

接受条件：两份判定器各自以 `ALL_HOLD` 结束（退出码 0）。报告里给出两份原始输出与两份判定输出的路径与摘要，以及乙里 I1 至 I9 与 X1 各项的 SUMMARY 行。

- 判定为 `NOT_ALL_HOLD`：立即停下原样报告，不重跑、不换方法、不改判定器；不停止 M_Y（是否停由负责人定）。按负责人 11-23 的规则，在他裁定之前两臂都不打分。
- 判定为 `INCOMPLETE`：报告判定器给出的原因；属于“行数还不够”的可稍后重发一次，其余原因停下报告。
- 发送前请用日志包装器自己的规则离线过一遍这两份脚本（我已过，均不命中）；若发送工具另有要求，属工程问题，你自己处理并记一笔，前提是脚本字节不变。

本文件不放行任何 dev 打分，不放行任何受保护标签的读取。

## 3 我读了什么

- 全文读：3031、3032、3039 三次读数的输出；3037、3038 的看守程序事件段。
- 两份服务器端脚本：读了文件头的说明，并对全文做了写操作、进程操作与包装器禁词的定向检查，三类均无命中；没有逐行读比对逻辑。两份判定器：读了说明段（规则与状态定义）。这四份工具在 11-24 的启动包里已有三份复审记录与排演用例，本次不改动。
- 没有核：241 上的当前状态，以及两臂初始记录除参数摘要与状态文件摘要以外的逐项内容，后者正是乙要比对的。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3039_10.4.42.241\stdout.txt | 24ca4c540b84cdfa8da264ea13fe16bc5b7fed6148d7c3188a38785036c64a8c
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3031_10.4.42.241\stdout.txt | d587cb367c4bdb85b9292355663cda5fc4be56b57fbf9c7580243a4094b43dbc
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3032_10.4.42.241\stdout.txt | 47c05473923e1e7e6132e7034fe68966c59545f2e4194c71e544c80cf384e03a
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3038_10.4.42.241\stdout.txt | cb4ecce21516e58d3f52e63fb3f82b3d5dd9abe32c75184b97e7e31bb1fd945f
C06 | sha | T5\cl648_cl417_my_release_r3\RELEASE_CL417_MY_20261127_r3.md | 416beb6f14060d444b9eb65a47c6f1dde93054524ea14101472081883aa95d8d
C07 | exec | T5\cl417_exposure_retraining\checks\20261123_cl612\script\cmp_smoke_cl612_241.sh | d7a272705519bc033d948c81a6153621e52d82a35e9d429b3e17794e66c39972
C08 | exec | T5\cl417_exposure_retraining\checks\20261123_cl612\script\read_init_records_cl612_r3_241.sh | 9ea6ec72adddfdad8aaebd1d85b76a51b5e87ad60b5f8a98ea11b4e9631252e0
C09 | exec | T5\cl417_exposure_retraining\checks\20261123_cl612\compare\judge_smoke_cl612_r2.py | 53f5e4d0c4d9a75bafb6d67dc9716bc473d195dd4d2c5bbd24201fc98a8d5775
C10 | exec | T5\cl417_exposure_retraining\checks\20261123_cl613\compare\judge_init_records_cl612_r3.py | 3adcb225ee8bb42edb91ed86bbd490839ba83a60bcda86d5686480625421c638
C11 | sha | T5\cl647_cl417_my_release\EXPECTED_RELEASE_LINE_MY.txt | 998b622d0ae8442a01824705865928c835305c9c1ad3224a5a6777b334276279
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\2937_10.4.42.241\stdout.txt | 54d4887ddb04669faf7f633afb58bd2ecb40f09776a44ed2283fe2cd290a9aca
```
