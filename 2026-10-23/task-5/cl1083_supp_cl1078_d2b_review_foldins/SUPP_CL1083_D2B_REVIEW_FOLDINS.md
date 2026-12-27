# 补充 CL1083：D2-B 正式读取前，复审意见并入补演，新增 F-9、F-10，F-6、F-7 各补一条 [C01]

Tier 1 - 判错的代价是开发标签表的一次读取作废或要重读；恢复途径：本件放行的都是无标签的核对与替身演练，可以重做，不打开真实标签表 [N01]。
Action: run [C02]

写于 2026-12-13 12:28，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：Wayformer nuPlan 线，正在按把关 CL1078 做 F-1 至 F-8 的会话 [C03]。
转发即可执行第 2 节。本件不含读真实标签的任何授权 [N01]。把关 CL1078 其余各条照旧，本件只增补 [C03]。

## 0 结论

- 读取前的跨家族复审回来了，总评是先修订，两项必须项 [C01]。我对着代码逐条核过，两项都成立，采纳 [N01]。
- 容差一条：复审认为没有依据放宽，我同意，判据不动，F-5 照做 [C01][N01]。
- 你指出的两处文字，以代码为准 [N01]：入口的键是 17 个，其中 16 个现算，表头摘要沿用拟合授权 [C04]；拟合配置记的是解释器版本，F-3 比版本，解释器路径另由 F-7 的外层记录留下 [C05]。把关 CL1078 不改字节，以本句为准 [N01]。

## 1 两项必须项，我核到的代码事实

1. **拟合来源没有锚。** 入口把 13 份拟合产物的摘要拿去对配置 [C06]，配置由 F-1 在现场现算，所以一份在拟合之后被换过、但自身前后一致的参照件能通过，要到读了标签、比点值时才发现 [N01]。拟合自己在结束前写过一份产物清单 [C07]，现有检查没有用它 [N01]。演练准备脚本核了运行包清单 [C08]，没有核拟合产物 [N01]。
2. **报告器的聚合从哪里来没有报过。** 报告器从上一级的 core 模块导入聚合与组件 [C09]，入口点名核对的三个模块里列的是 variants_v12 下的 core [C10]。两个文件的字节都在运行包清点之内，但上一级那个文件是什么，没有人报过 [N01]。
3. **同一份授权能跑第二次。** 入口对输出目录只查是否已存在 [C11]，对预留只核快照里的字节段 [C12]，不看预留写的用途和目录 [N01]。换一个新目录，同一份授权可以再通过一次 [N01]。
4. **返回码 2 分不出读前读后。** 参照件解析失败返回 2 [C13]，标签入口失败也返回 2 [C14]。意图记录在调用标签入口之前写下 [C15]；第一个数组打开之后、读取之前才打印标记 [C16][C17]。

## 2 现在做（都不需要标签；与 F-1 至 F-8 一起交）

期望值由你的验收计划从代码或原始输出读出，我只写性质 [N02]。

| 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
|---|---|---|---|
| F-9 | F-1 生成正式配置之前，把参照件、六份动作、六份选择共 13 份文件的现算摘要，逐项对拟合输出目录里那份产物清单的记载；再报这份清单自己的摘要与修改时刻、拟合退出记录的返回码与时刻；13 份文件的修改时刻都不晚于拟合退出 [C18] | 读标签之前就知道参照件和动作是那一次拟合写的 [C07] | 在替身目录里保留均值块、改一个系统的一个有限点值，这项核对在配置生成前判不过 [C18] |
| F-10 | 报三样：上一级 core 模块文件的路径、摘要与行数；它与 variants_v12 下的 core 是什么关系（转接还是独立实现），贴出导入聚合与组件的那几行；`jdump` 定义所在的文件与行 [C18] | 知道比点值时两边用的是不是同一套聚合 [C09][C10] | 无 [N02] |
| F-6 补 | 入口的根路径是写死的常数 [C19]，单换参数走不到替身根。做法：外层另起一个新解释器，先导入入口模块、把五个根常数换成替身根，再调用；入口字节不变。替身表、替身参照件、假快照都放在替身根里，不回落到真实路径。负例加一种：外层摘要都对，只把解锁里的切片顺序放错 [C18] | 正式分支各行在 D2 自己的调用里走过，且替身不会碰到真实表 [C20] | 切片顺序放错那一种在数组打开前被拒 [C18] |
| F-7 补 | 外层一次性脚本再做四件事：① 启动前在 D2 根下用排他方式建一个以授权摘要命名的占用文件，已存在就不启动；② 记下外层完整命令、解释器的实际路径、两路日志的路径；③ 返回码非零时也落盘；④ 合成模式的那次试跑走启动脚本的正式那一行，不走计时包装 [C18] | 同一份授权不会并行或无意中跑第二次；出事之后分得清停在哪里 [C11][C13][C14] | 占用文件已存在时再起一次，脚本在调用入口前退出 [C18] |

F-6 做不到不改字节就走到的行，照旧列出来即可 [N01]。

## 3 重试规则（我定的，写进放行件；你现在不用做什么）

取代走查里“停在标签模块读数组之前就可以用同一份授权重起”的那一条 [C21][N01]。新规则只看落盘的文件 [N01]：

1. 输出目录里没有意图记录：没有读。工程原因修好后，可用同一份授权、放行件里写明的第二个目录名重起一次，报我即可 [N01]。
2. 有意图记录：一律停下报我，不自行重起 [N01]。我看停止原因和标准输出里有没有打开标记，再定这次读取算不算用掉；判为没有读的，重起也要我书面放行 [N01]。
3. 有意图记录而没有停止文件，或进程被杀、原因不明：按已读处理 [N01]。

放行件会写明可用的两个输出目录名，访问记录的预留条目里也写这两个名字 [N01]。

## 4 要交的（并入 CL1078 第 4 节的交付）

1. 验收计划里加 F-9、F-10、F-6 补、F-7 补四行，摘要记在第一次运行之前 [C18]。
2. F-9 的 13 行对照表与拟合产物清单的摘要；F-10 的三样 [N01]。
3. 自行修复清单 [N01]。

**不做** [N01]：不读、不列 `labels` 目录，包括表头文件；不写真实的授权、解锁、访问记录；不改冻结包、入口和科学代码；不删任何东西；不动别的线的进程。工程问题自己修了接着做，次数不限，逐次列出 [N01]。

交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C22]。

## 5 我读了什么

- 全文：复审报告；入口；日序列程序第 61 至 150 行；标签模块的开表函数；演练准备脚本第 1 至 80 行；拟合流水线写参照件与产物清单的两段 [C01][N01]。
- 没读：复审包里没有收的上一级 core 模块、`jdump` 的定义、拟合的实际配置与产物清单；241 我没有连 [N01]。
- 复审是负责人直接交给 Codex 做的，没有走派发 CL1079 写的接口调用；复审方与我不同家族，这一点满足。复审的会话是不是写 D2 代码的那个会话，我没有核 [N01]。

SUPERSEDED-OK prepare_d2_b_host_synthetic_cl1075_r2.py 演练报告绑定的就是这一版

```access
READ   | pc  | T5\cl1083_supp_cl1078_d2b_review_foldins
READ   | pc  | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch
READ   | pc  | T5\cl1079_wf_d2b_formal_read_review_gpt\review
READ   | pc  | T5\wayformer_posttraining_ports\policy31
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_postfit_cl1025
FORBID | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/labels
```

```claims
C01 | sha | T5\cl1079_wf_d2b_formal_read_review_gpt\review\REVIEW_WF_D2B_FORMAL_READ_GPT.md | 6a32d4dc3b016a3f3a65d7374822749b72434f3e37513728f447ed6b203369e8
C02 | exec | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_chain_cl1044.py | 483f58cbee2b65a88a74d4a609858ad3035d23c22ca6829b7dbe48c5db8caa08
C03 | sha | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\GATE_CL1078_D2B_REHEARSAL_ACCEPT_AND_FORMAL_PREP_r2.md | 42b3bea393fec91956fdb7ff54158aad1c68db42ceaced09c9703562c54413e7
C04 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 20 | contains "KEYS=('reference','stat_inference','delta_lock','features/MANIFEST.json','label/HEADER.json')+tuple("
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\run_pipeline_r4.py | 139 | contains "'numpy': np.__version__"
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 96 | contains "checked(path,conf['files'][role],role)"
C07 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\run_pipeline_r4.py | 282 | contains "with open(os.path.join(a.out, 'MANIFEST.json'), 'w', encoding='utf-8') as f:"
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1075_r2.py | 25 | contains "checked(mf,RUNTIME_MANIFEST_SHA,'runtime manifest')"
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\report_r4.py | 13 | contains "from ..core import (K, METRICS, SYSTEMS, agg3, components, fsum_mean, quantile7, window_values)"
C10 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 19 | contains "MODULES=('policy31.variants_v12.core','policy31.cl1012_r1.labels_r4','policy31.cl1012_r1.report_r4')"
C11 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 58 | contains "if Path(a.out).exists():raise FileExistsError"
C12 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 122 | contains "if len(b)!=n or hashlib.sha256(b).hexdigest()!=res['record_sha256']:"
C13 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries_b.py | 118 | contains "return stop(2, 'pre-open reference/stats: ' + str(exc))"
C14 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries_b.py | 127 | contains "return stop(2, 'label boundary failed: '"
C15 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries_b.py | 119 | contains "mark_preopen(a, 'wayformer_d2_b')"
C16 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | 135 | contains "with open(p, 'rb') as src:"
C17 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | 137 | contains "WF31_ACTUAL_FIT_TABLE_OPEN"
C18 | plan | CL1083.F-9:F-10
C19 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 11 | contains "HOME=Path('/home/thsxw/cl788')"
C20 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 108 | contains "D2-B needs new, explicit owner authority and reservation"
C21 | sha | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\WALK_WF_D2B_FORMAL_20261213.md | 7b3d38cd60ef7eaf9298f406b0285a5c61d84c32b2dc7d410ec5e0bd45f3dd75
C22 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的把关结论、决定、要求、范围与阅读说明
N02 | nonacceptance | 此句说明性质的用途或分工，不是验收条目
```
