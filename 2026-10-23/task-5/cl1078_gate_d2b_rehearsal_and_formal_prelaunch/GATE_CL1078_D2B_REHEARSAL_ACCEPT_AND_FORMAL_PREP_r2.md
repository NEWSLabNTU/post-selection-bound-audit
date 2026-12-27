# 把关与派发 CL1078：D2-B 的 241 合成演练接受；正式读取先不放行，读取前还差四项无标签的补演，现在一次做完 [C01]

Tier 1 - 判错的代价是带着没走过的行去读开发标签表，那一次读作废或要重读；恢复途径：本件只放行无标签的脚本编写与替身演练，都可以重做，不打开真实标签表 [N01]。
Action: run [C02]

本件取代同一文件夹里没有 r2 后缀的那一份（过门被拒，未发出）[N01]。
写于 2026-12-13 12:09，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1075_D2B_241_REHEARSAL_r3.md` 的会话（Wayformer nuPlan 线）[C01]。
转发即可执行第 3 节。本件不含读真实标签的任何授权 [N01]。

## 0 结论

- **演练接受** [C01]。空跑和合成整链在 241 上都通过，冻结包与判据没有动 [C05][C11]。
- **正式读取现在不放行** [N01]。我按读取前的规矩写了实跑走查、证据清单和设计页 [C13][C14][C15]。走查找到四处在读取前要补，都不需要标签，见第 2 节 [C13]。
- 第 3 节把这四处一次交给你，做完不用回来问，接着做下一项 [N01]。
- 同时我备跨家族复审的包。你的回报和复审意见都回来之后，我写正式放行，交负责人签字 [N01]。

## 1 演练报告逐项核过（对 SSH 原始输出）

| 项 | 出处 | 结果 |
|---|---|---|
| 报告、回执、原始输出的摘要 | 报告摘要与来信相符 [C01]；回执末行通过 [C03]；原始输出摘要我自己算过 [C04] | 相符 [N01] |
| 空跑没有开标签 | 原始输出第 97 行 [C05] | 是 [N01] |
| 运行包模块清点 | 第 86 行，39 对 39，差集为空 [C06] | 相符 [N01] |
| 窗口数取自特征表 | 第 90 行，2915 对 2915 [C07] | 相符；第一次用错了单位，是你自己的外层检查，改后重跑，接受 [N01] |
| 六份动作重建 | 六行，各 2915 行 [C09] | 相符 [N01] |
| 合成整链 | stderr：合成表打开，报告器完成，日序列与 F1 都返回 0 [C10][C11] | 通过 [N01] |
| 分段耗时 | 第 147 行 [C08] | 与报告的表相符；整链 35 秒 [N01] |
| 导入缺口的修法 | 外层准备脚本第 60 行把上一级的特征模块登记到同级名下，只为合成生成器用；冻结包没有改 [C16] | 接受。正式读取不调用合成生成器，用不到这一行 [N01] |

没有读：第一次尝试的记录（SSH 7274）；两份差异文件 [N01]。

## 2 这次演练没有证明的（走查的结论）

1. **正式配置的生成脚本和正式的外层一次性脚本还没有写** [N01]。
2. **正式那条路在 241 上没有走过** [C13]：
   - 启动脚本对合成模式走的是第 12 行的计时包装，正式走第 14 行 [C18][C19]；
   - 计时包装把入口换成了同进程调用，正式是子进程 [C20]；
   - 入口里只有正式模式才走的授权、快照、预留、解锁各行 [C21]；
   - 演练是前台 SSH，正式要脱离会话 [N01]。
   这些都在打开标签之前，失败不花读取，但会再停一轮 [N01]。
3. **正式参照件的解析没有走过** [C22]。演练用的是准备脚本算出的合成参照件 [N01]。
4. **内部检查对重尾标签的浮点余量没有量过** [C13]。入口拿独立聚合去对报告器的点值，容差 1e-9 [C24]；独立聚合用普通浮点求和，报告器用精确求和 [C25][C26]。演练的标签是噪声型 [C17]。这一处排在读取之后，不过就会花掉读取；前三处不会 [N01]。

已经有依据、不用补的两处 [N01]：
- 标签入口里只有真实表才走的行：拟合在这张表上走过，同一份运行包清单，同一个解释器 [C27][C31][C32][C29][C30]。
- 报告器对这些动作和这张表的调用：拟合写 P7 时做过 [C28]。

## 3 现在做（都不需要标签；一口气做完；工程问题自己修）

期望值由你的验收计划从代码或原始输出读出，我只写性质 [N02]。

| 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
|---|---|---|---|
| F-1 | 正式配置由脚本在 241 上生成：模式为 formal，键集合与入口要求的相同；17 份无标签输入的摘要现算；表头摘要取拟合授权里的常数，不打开 `labels` [C37] | 正式那次不现场手写配置 [N02] | 改掉一份动作的摘要，入口在打开前拒绝 [C37] |
| F-2 | 空跑里把正式参照件解析一遍：16 个点、全部有限；只打印个数，不打印数值 [C37] | 参照件的问题不留到正式那次才暴露 [C22] | 删掉一个点的副本，解析在打开前停下 [C37] |
| F-3 | 空跑里比两样：拟合 `CONFIG.json` 记的解释器与 numpy 版本、特征清单摘要，对 D2 这边的 [C37] | 切片绑定要对数组重新序列化后算摘要，依赖 numpy 版本 [C27][C34] | 无 [N02] |
| F-4 | 子进程布局走一遍：用启动脚本第 14 行那条命令的同样环境，直接起启动链，合成模式，标签用重尾型 [C37] | 正式的进程布局；重尾下的浮点余量 [C19][C40] | 无 [N02] |
| F-5 | 报两个数：噪声型那次（已有的输出）和重尾型这次，`internal_check.json` 里两列差值各自的最大值 [C37] | 我据此判断 1e-9 的余量够不够 [C24] | 无 [N02] |
| F-6 | 正式分支在替身根上走一遍：入口和包里各文件字节不变，只在外层换根；替身表用合成数值、真实表的格式；授权、快照、预留、解锁都用替身 [C37] | 入口第 106 至 133 行与真实表的打开路径在 D2 自己的调用里走过 [C21][C27] | 授权摘要不符；解锁点名另一张表；预留字节段不符；环境变量里有解锁。四种都在数组打开前被拒 [C37] |
| F-7 | 正式的外层一次性脚本写好不跑：脱离会话；stdout、stderr、返回码落在 D2 根下；启动前打印卡表、负载、内存、/home、线程数、nice [C37] | SSH 断线不带走进程；未预期异常的回溯留得下来 [C14] | 用合成模式起一次，断开 SSH，进程照常结束，三个文件都在 [C37] |
| F-8 | F1 单独续做那一支在 241 上走一次，用替身日表 [C37] | 读取之后 F1 出错不必再读 [C41] | 无 [N02] |

说明 [N01]：
- F-6 里替身表带真实表的标记而数值是合成的。根目录名要以 standin 开头，里面放一个说明文件，写明数值不来自任何账本。
- F-6 做不到不改字节就走到的行，列出来即可，不要为此改入口。
- F-5 的数字拿到我再定，这里不写门槛。
- 正式配置生成后，把它的字节取回 PC，报摘要。授权文件要绑这个摘要，由我来写。

**不做** [N01]：不读、不列 `labels` 目录，包括表头文件；不写真实的授权、解锁、访问记录；不起占卡的进程；不改冻结包、入口和科学代码；不删任何东西；不动别的线的进程。

**工程问题** [N01]：路径、目录、环境、你自己的外层脚本和检查的毛病，自己修了接着做，次数不限，逐次列出。停下来报的只有：要改包里文件或判据；要碰 `labels`；写到访问块以外；原因说不清。

## 4 要交的

1. 验收计划（上表每条一行；摘要记在第一次运行之前）[C37]。
2. 正式配置的字节与摘要；配置生成脚本；正式外层脚本草稿；各自的摘要 [N01]。
3. 正式那次的完整命令行草稿，路径都填实，只留授权、快照、解锁三处 [N01]。
4. F-2、F-3、F-5 的原始输出行 [N01]。
5. 自行修复清单 [N01]。

交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C36]。把关 CL1075 其余各条照旧 [C35]。

## 5 我读了什么

- 全文：报告；SSH 7275 的 stdout、stderr、元数据；入口、日序列程序、比较器、公共库、F1、启动链、启动脚本、计时包装、演练准备脚本；冻结包的标签模块与报告器；拟合放行件与它的授权、解锁 [C01][C04][N01]。
- 部分：`core.py` 第 56 至 305 行；`run_pipeline_r4.py` 第 130 至 310 行 [C26][C28]。
- 没读：`stat_inference.py`；SSH 7274；`core.py` 其余部分。241 我没有连 [N01]。

SUPERSEDED-OK REPORT_CL1075_D2B_241_REHEARSAL_r3.md 来信点名这一版
SUPERSEDED-OK RUN_ONCE_CL1075_HOST_CPU_STAGE_r2.sh 报告绑定的就是这一版
SUPERSEDED-OK prepare_d2_b_host_synthetic_cl1075_r2.py 报告绑定的就是这一版
SUPERSEDED-OK run_d2_b_cl1044_r2.sh 已部署的就是这一版
SUPERSEDED-OK wrap_fit_241_r2.sh 拟合放行绑定的就是这一版

```access
READ   | pc  | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch
READ   | pc  | T5\cl1075_release_d2b_241_closure_and_dryrun
READ   | pc  | T5\cl1019_wf31_fit_release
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
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1075_D2B_241_REHEARSAL_r3.md | 0371e1b8c48c08fed07d0b3aba6697daf4ad51c6974c518cbc09c023086b266d
C02 | exec | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_chain_cl1044.py | 483f58cbee2b65a88a74d4a609858ad3035d23c22ca6829b7dbe48c5db8caa08
C03 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CLAIMS_REPORT_CL1075_D2B_241_REHEARSAL_r3.txt | regex ^RESULT: PASS$ | exactly 1
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | 0483ffdc2ea260aba7f66d8afd0c169af11a614a17c0b9196e64d467bf164cf9
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | 97 | contains "CL1075_DRY_PASS no label table opened"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | 86 | contains "CL1075_DRY_INVENTORY expected 39 observed 39 difference []"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | 90 | contains "expected CSV windows 2915 observed 2915"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | 147 | contains "CL1044_STAGE_SECONDS"
C09 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | regex ^CL1075_DRY_ACTION_REBUILD \S+ expected row count 2915 observed 2915$ | exactly 6
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stderr.txt | 2 | contains "label table opened (synthetic=True)"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stderr.txt | 5 | contains "[d2_f1] done rc=0"
C13 | sha | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\WALK_WF_D2B_FORMAL_20261213.md | 7b3d38cd60ef7eaf9298f406b0285a5c61d84c32b2dc7d410ec5e0bd45f3dd75
C14 | sha | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\EVIDENCE_WF_D2B_FORMAL_20261213.md | b72563998a694a6e8f6c1b985cb6beb59bd4e341c5540664a1af84ccfa576fb9
C15 | sha | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\DESIGN_WF_D2B_20261213.md | 48dc33b210ec447378ba7a9b8c3510b6c0eeafaa2073ca305ef05cc79b701262
C16 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1075_r2.py | 60 | contains "sys.modules['policy31.cl1012_r1.features_v1']=feature_module"
C17 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1075_r2.py | 114 | contains "LB.make_synthetic(str(FEATURES),str(lab),'noise',966)"
C18 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_cl1044_r2.sh | 12 | contains "timed_d2_b_host_cl1044.py"
C19 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_cl1044_r2.sh | 14 | contains "run_d2_b_chain_cl1044.py"
C20 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\timed_d2_b_host_cl1044.py | 36 | contains "return b.main(command[3:])"
C21 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 108 | contains "D2-B needs new, explicit owner authority and reservation"
C22 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries_b.py | 113 | contains "ref = CMP.reference_points(load_json(a.reference))"
C24 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries_b.py | 154 | contains "'diff_indep_agg_vs_value': abs(iv - v)"
C25 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_lib.py | 111 | contains "np.add.at(rec_sum, dev.rec, values)"
C26 | line | T5\wayformer_posttraining_ports\policy31\variants_v12\core.py | 199 | contains "rec_val[r] = fsum_mean(kept)"
C27 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | 154 | contains "_check_slice_binding(header, out, unlock)"
C28 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\run_pipeline_r4.py | 199 | contains "R, comp = rep.policy(s, acts, name, fam)"
C29 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\wrap_fit_241_r2.sh | 6 | contains "unitraj_cu128/bin/python -B -m policy31.cl1012_r1.stage_wrapper_r2 fit"
C30 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\RUN_ONCE_CL1075_HOST_CPU_STAGE_r2.sh | 7 | contains "unitraj_cu128/bin/python"
C31 | line | T5\cl1019_wf31_fit_release\AUTHORITY_CL1019_WF31_FIT.json | 1 | contains "cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49"
C32 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1075_r2.py | 7 | contains "cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49"
C34 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\run_pipeline_r4.py | 139 | contains "'numpy': np.__version__"
C35 | sha | T5\cl1075_release_d2b_241_closure_and_dryrun\GATE_CL1075_D2B_241_CLOSURE_AND_DRYRUN.md | d9c0e70235aee1eb22c802f857f49c83618042396fab22366cadcbaac6895cd6
C36 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C37 | plan | CL1078.F-1:F-8
C40 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | 31 | contains "KINDS = {'noise': 1, 'planted': 2, 'heavy': 3}"
C41 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_cl1044_r2.sh | 9 | contains "d2_f1.py"
N01 | nocode | 统筹的把关结论、决定、要求、范围与阅读说明
N02 | nonacceptance | 此句说明性质的用途或分工，不是验收条目
```
