# CL849 派发（r2，取代 r1；r1 未执行，作废）：CL286 修订 12——容量线拒绝不再终结运行，读完的访问留得住
Tier 1 - 写错的代价是：正式运行里一次容量拒绝让已花的访问作废、剩下的访问跑不了，或者改动越出这一处；恢复途径是只在新候选目录改、在 241 上用合成真值演练，修订 11 候选一字节不动，改后做跨家族确认。
Action: run [CL827 演练驱动 c827_go\p14_small_native_cl562.py 的新副本，见第 3 节] [C03]
写于 2026-12-01 15:30，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。依据：发行终审 CL847 的 M1 [C02] 与我的把关记录 CL848 第 2 节 [C04]。r2 照 Codex 对 r1 的派发审查改两处 [N09]：演练不再复制正式访问日志，改用本地合成基准日志；性质 2 分开写上限 B 的计量范围与低容量期间允许的记账写入，F4b 要求在 A3 开访前验到 A2 的编号与持久应答。

**收件：** 交付了 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\REPORT_CL827_F3_REVISION11_r2.md` 的 Codex 会话（“CL286修订11”）[C05]；那个会话不在了，就由负责人新开 Codex 会话接手，会话名“CL286修订12”。

**发送条件：** 负责人发送本文件，即批准：在新目录建修订 12 候选；在本机跑测试；在 241 上用新的远端根跑第 3 节的合成演练。不批准构建发行包、冻结、安装、正式预检或任何开发集访问 [N01]。

**子代理：** 可以用。代理的结论由你保存的脚本重新得出、印出观察值与判据值后才能进入交付；交付附代理工具调用的范围记录 [N02]。

## 1 这项工作支撑的论文内容

登记的 15 次开发集访问要一次走完，中断后能接续，每次访问的记录与实际一致 [C06]。修订 11 里，运行目录或 DATA 所在的 `/home` 低于 1 TB 容量线时会抛错，整个运行记为 failed，而接续不接受 failed [N03]。这有两个后果：开访之前被拒，前面已花的访问照算，剩下的访问跑不了；读完之后续跑文件写不成，这一次访问也白花 [N03]。1 TB 线本身不改 [C07]。

## 2 第 A 部分：修订 12

**基线：** 修订 11 候选的整个任务根 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\`，清单 [C08]。**新候选根：** 同级的 `amendment04_revision12_candidate\`，目前不存在 [N04]；已存在就停。新根要包含旧根下 `amendment04\` 与 `amendment04_authority\` 的全部文件（发行构建从这两处取源），交付时用 [C09] 的工具比对新旧两根：除你改的文件外逐字节相同；旧根下的 `s1_audit\` 是修订 11 的交付记录，不复制，它的文件在输出里列为缺失是预期的，其余任何缺失都要停下 [N07]。修订 11 候选一字节不改。

**范围：** 只改 `cl286_truth.py`，外加为它新增的测试。控制端、角色、运行时、预检、分析、配置一字节不变；若你认为非改别处不可，停下报告，不要改 [N05]。

**要的性质（科学约束：访问记录与实际一致；登记计算、15 次的次序与访问次数、两条容量线的数值一律不变）[N05]：**
- **性质 1（开访前的容量拒绝可以接续）：** 一个新角色开访之前，运行目录或 DATA 所在文件系统低于容量线而被拒，运行停在现有接续路径接受的终态；被拒角色没有任何开访证据（草稿、打开标记、actual、interrupted 都没有）；已完成角色的回执与应答原样保留。终态要如实写明是容量拒绝，不得借用别的原因。容量恢复、负责人同意接续之后：已完成的前缀照原样恢复，不重开；第一个没用过的角色恰好打开一次；15 个角色照登记次序与计数走完。同一运行里拒绝两次，也要能这样走完。接续时恢复已完成角色，不得因容量线被挡在前面。依据终审第 3 节与 CL848 第 2 节 [C02][C04]。
- **性质 2（读完的访问留得住，有上限）：** 一个角色读完之后，若容量线判定不过，这个角色**必需的**续跑记录仍然写下：B 只计子进程写的三份——DATA 下的续跑载荷、工作目录里指向它的引用、该角色的 `actual.json`，三者总字节不超过上限 B。B 由你取全规模合成载荷（8 个份额乘全部窗）实测最大值的两倍，测法与数值写进验收计划；B 作为常量写在 `cl286_truth.py` 里，旁边注明出处。写下之后该角色照常记 completed，随后的记账写入照常进行、不受容量线限制、不计入 B：日志层的回执信封、远端应答文件、`acknowledged.json`、心跳、终态记录与停止报告（修订 11 里这些写入本来就不判容量线 [N08]）。桌面把该角色追加进日志并持久应答之后，运行才在下一个角色开访之前按性质 1 停下。文件系统真的写不进去（如 ENOSPC、权限、fsync 失败）时，照旧记 stopped，不放宽。逐次收益 NPZ 照旧受容量线约束，写不成记 `not_written` [N06]。
- **性质 3（不回归）：** 容量充足的一切路径，与修订 11 的结果逐字节相同；修订 11 的单元测试与本机回归矩阵照原判据通过。

**必须失败的情形（写进验收计划，运行前记下计划摘要）：**
- 性质 1：同一序列放到修订 11 字节上跑，必须以不能接续的终态结束。把一个 stopped 的 actual 当作 completed 恢复，你的检查必须失败。打开标记不完整、开访次数不明的角色，必须仍然不能自动接续。
- 性质 2：载荷超过 B 时，你的检查必须让该角色记 stopped；文件系统写不进时也必须记 stopped。
- 性质 3：修订 11 的全部单元判例照原判据。

## 3 第 A 部分的演练（241，合成真值，真实次序）

另建 CL827 演练程序 `c827_go` 的副本 [C03][C10]。**日志：** 原程序的计划文件 `p14_small_payload_cl562\PLAN.json` 第 9 行的 `formal_log` 指向正式访问日志，驱动第 46 行会把它全文复制成本地副本，第 51、93、96 行还算它的摘要 [C14][C15]；这一轮不许打开正式日志（见文末 FORBID）。你的副本改成：在本机根内由你自己生成一份合成基准日志，代替复制正式日志；它的版式照真实日志的已知结构——有编号的条目，最后一个编号条目之后还有几个不带编号的标题 [C16]；追加、对账、重复访问的检查都照原样保留。运行前用审计钩子证明驱动不打开正式日志路径（读写都算），钩子的拒绝必须能触发一次，作为必须失败的情形写进验收计划。其余照原程序：换成修订 12 候选，用一个没用过的远端根与足够短的本机根；启动前用控制端自己的路径检查，算首次启动与接续两种情形，原始输出存档。容量不足只在测试外壳里模拟（例如外壳对容量读数打补丁），候选代码里不留任何测试开关。三种情形：

- **F4a：** A1、A2 完成并应答之后，A3 开访前容量不足。判据：终态为容量拒绝且可接续；A3 没有任何开访证据；接续后 A1、A2 走恢复分支、各只派生一次，A3 恰好打开一次，15 个角色、6 次 CL168 全部完成，报告与发布记录存在 [C02][C04]。
- **F4b：** A2 读完之后容量判定不过。判据：A2 的三份续跑记录写下且不超过 B，A2 记 completed；**在 A3 开访之前**，本地日志副本里已有 A2 的编号条目，远端 A2 的应答文件与 `acknowledged.json` 都已持久；运行在 A3 之前停在可接续的终态，A3 没有任何开访证据；接续后同 F4a 走完 [C02][C04][N09]。
- **F4c：** 一次接续之后，在 B 或 C 角色之前再拒绝一次。判据：再次停在可接续终态；第二次接续后走完，每个角色在整个运行里只派生一次。

修订 11 上的必须失败情形，要在 F4a 的接续那一步失败。

**另一项（不读标签的见证）：** 正式运行里，远端父进程以 `cl286_truth.py` 为主模块，子进程的认证走“主模块”这条路，而演练用的是外壳的入口文件 [C02]。请设计一个不改候选代码、不读开发集的见证：以 `cl286_truth.py` 为主模块启动，至少派生一个角色子进程，并让它通过认证。做不到就停下说明原因，不要改候选代码。

判据在运行前写进验收计划。远端只写本任务的新根；先跑 `nvidia-smi`；nice 19；不动他人进程。

## 4 交付与停止

交付：
- 新候选根与摘要清单；相对修订 11 的完整差异；新旧两根的比对输出；
- 验收计划及其摘要的记录时间；B 的测法与数值；
- 单元测试、本机回归与演练的原始输出（观察值与判据值并列）；
- 工具调用范围记录；英文报告与它的提交检查回执。

交付后停下。

停止的情形：
- 差异越出范围；
- 任一测试或演练与验收计划不符（保存首次原始输出，不改判据、不重跑）；
- 读取范围按 CL822 补充 S2 的性质划定 [C11]，碰到其禁止类别的文件就停；
- 不明白时停下来问，不要猜。

## 5 核对纪律

附 `D:\Codex\2026-10-23\task-5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C12] 中 `---` 以下全文。

```access
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision11_candidate
READ   | pc | T5\cl286_noise_controls_execution\c827_go
READ   | pc | T5\cl286_noise_controls_execution\cl827_unit_s1
READ   | pc | T5\cl286_noise_controls_execution\cl827_matrix_s1
READ   | pc | T5\cl848_cl286_gate_cl847_review
READ   | pc | T5\cl847_cl286_rev11_release_final_review
READ   | pc | T5\cl843_reviewer_candidate_root_parity
WRITE  | pc | T5\cl286_noise_controls_execution\amendment04_revision12_candidate
WRITE  | pc | T5\cl286_noise_controls_execution\c849
WRITE  | 241 | /home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01
RUN    | pc | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py
FORBID | pc | T5\cl149_seed2_usability_gate
NAMED-OK | pc | cl286_noise_controls_execution/c827_go/p14_small_payload_cl562/PLAN.json:9   # 源副本不运行；r2 要求副本改用合成基准日志 [C14]
NAMED-OK | 241 | cl286_noise_controls_execution/c827_go/p14_small_payload_cl562/candidate/config.json:3   # 候选配置的生产路径；p14_prepare_remote.py:14 改为用例根下的路径 [C17]
NAMED-OK | 241 | cl286_noise_controls_execution/c827_go/p14_small_payload_cl562/production_config.json:3   # 同上 [C17]
FORBID | pc | T5\cl846s_cl286_rev11_release_judgement
FORBID | 241 | /home/thsxw/cl131/cl286_noise_controls_execution/truth_run_01
```

```claims
N01 | nocode | 发送即批准的范围
N02 | nocode | 子代理规则，依负责人 11-23 01:24 的裁定
N03 | nocode | 修订 11 cl286_truth.py：第 1000、1011 行容量不足抛错；第 439 行把这类异常记为 failed；第 327-329 行接续只接受三种终态；第 104-105 行读后续跑文件写前再判容量线。审查方 14:30-15:15 在设备上打印过；文件名含受保护词，提交检查不允许绑定
N04 | nocode | 审查方 15:18 在设备上列目录，amendment04_revision12_candidate 与 c849 均不存在
N05 | nocode | 本派发规定的范围、性质与判据，依据 CL847 的 M1 与 CL848 第 2 节，不是对现有代码的断言
N06 | nocode | 性质 2 是审查方对自己写的容量线（规格补充 01）的放宽，范围限于一次已花访问的必需记录；负责人可以否决，否决时删去性质 2
N09 | nocode | Codex 对 r1 的派发审查意见，负责人 2026-12-01 15:27 转来，没有单独文件
N08 | nocode | 修订 11 cl286_truth.py：第 29-59 行原子写入不判容量；第 474-477 行回执信封、第 585 行应答文件、第 1041 行 acknowledged.json、第 422 行心跳都经这一写入；审查方 15:35 在设备上打印过；文件名含受保护词，不能绑定
N07 | nocode | 审查方 15:20 在设备上列修订 11 候选根，顶层目录为 amendment04、amendment04_authority、s1_audit；比对工具对旧根每个顶层目录逐文件比较，缺失即退出 1
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl847_cl286_rev11_release_final_review\REVIEW_CL847_REV11_RELEASE_r2.md | ac67bbc6a3caaefd40b5e4366f3a02da56d9af8fe76d52cc1b59275abbf7c98c
C03 | exec | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py | 181bdd7404dcdc2af11e38e90a988732a468fc9c88312fc9014f7925c8dd549a
C04 | sha | T5\cl848_cl286_gate_cl847_review\GATE_CL848_CL847_REVIEW_r2.md | aff41564391701a59681b22c55236a93525572595b80c099de2260549152951d
C05 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\REPORT_CL827_F3_REVISION11_r2.md | ff472f54734c4e1405db3d1ef11d854229c5d6cbe941a6028ec132fe357e4ca8
C06 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 139 | contains "共 **3+12=15 次**"
C07 | line | T5\cl286_noise_controls_execution\SUPPLEMENT_01_SPEC_CL286_v0_3.md | 16 | contains "可用空间低于 1 TB 即停下报告"
C08 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\CANDIDATE_SHA256SUMS_RELEASE.txt | 4760d371545b8abac2b1e0a190d57a483a755d6956d2758d5ddf778e7794978e
C09 | sha | T5\cl843_reviewer_candidate_root_parity\candidate_root_parity.py | 16b6a732a35b6cb1a2581fc519ce02c881a08c0389c847461fcc618bfdddfa10
C10 | sha | T5\cl286_noise_controls_execution\c827_go\ACCEPTANCE.md | 3f75e9033b49eb8a008930b220fc07db878ddbaa209d08fe3ac555bbcfa206fd
C11 | sha | T5\cl822_cl286_revision10_child_exit\s2\SUPPLEMENT_CL822_S2_READ_SCOPE_BY_PROPERTY.md | 78d5e9449698aa5dce51f653c86c9dbdc013113377f6535059c1fb2b6acfe783
C12 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C14 | line | T5\cl286_noise_controls_execution\c827_go\p14_small_payload_cl562\PLAN.json | 9 | contains "formal_log"
C15 | line | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py | 46 | contains "with log.open('xb') as f:f.write(formal.read_bytes())"
C17 | line | T5\cl286_noise_controls_execution\c827_go\p14_small_payload_cl562\p14_prepare_remote.py | 14 | contains "cfg['paths']['run']=str(case/'truth_run_01')"
C16 | line | T5\cl531_cl286_full_read\WALK_CL286_20261122_v2.md | 47 | contains "末条编号 46，其后 4 个不带编号的标题"
```
