# CL848 把关记录（r2；无 r2 的一份落盘过期，作废）：CL847 发行终审（REVISE，五条 MUST）的逐条核对与处置
Tier 3 - 判断错了的代价是：带着能让已花访问作废的缺陷进入冻结，或者为不影响访问的事再改一轮代码；恢复途径是修订 12 只改一处、在 241 上合成演练、改后跨家族确认，发行批准与冻结仍由负责人另行决定。
Action: none
写于 2026-12-01 15:18，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。对象：终审报告 [C02]；我的 WALK、EVIDENCE [C03][C04]；封存判断 [C05]。`cl286_truth.py` 的行号我都在设备上打印过，文件名含受保护词，用 [N01] 标注。

## 0 结论

**终审的五条 MUST 我都核过，全部成立；其中三处是我写错或写过头的地方。** 处置：
- **M1（F1）在发行批准之前解决：出修订 12。** 性质 1 采用终审的端到端写法；性质 2 我原来写错了，改为“有上限的完成写入”，理由见第 2 节。派发见 CL849。
- **M2–M5 在安装或启动之前解决**，不挡修订 12；写进修订 12 确认之后的发行程序更新（第 4 节列项）。
- **我自己的三处错误：** A 角色续跑文件不是“几 KB”（约 9 MB 量级，第 2 节）；F2 写成“任何字节”过头了，终审给的边界对；WALK 说预检 h 走过生产主模块，不准。
- **终审报告的提交检查停在 REFUSE**，四处只是标签位置。建议你授权它只挪这四处标签、重跑检查，不改正文。

## 1 核对表（项目｜出处｜结果）

| # | 终审的说法 | 我核的出处 | 结果 |
|---|---|---|---|
| 1 | 开访前容量拒绝让运行 failed，且接续拒绝 failed | truth 1000、1011、439、327–329 [N01] | 成立 |
| 2 | 接续时，每角色前的容量判定排在“识别已完成角色”之前 | truth 1011 在 1013–1015 之前 [N01] | 成立：容量不足时连恢复已完成角色都过不去 |
| 3 | 读后续跑文件写不成：先发回执，再 failed；若先遇应答超时，终态是 ack_timeout，但未完成的 actual 仍挡住接续 | truth 104–109、322–326、1030–1043 [N01] | 成立 |
| 4 | A 角色续跑载荷不是几 KB | 角色 199–236：8 个份额 × 全部窗（含不可替换窗）每窗一条记录 [C06]；truth 25–26 以缩进 JSON 写出 [N01] | 成立。我按真实字段形态估算，一份约 9.4 MB【推，容器内估算】；B/C 角色载荷为空记录，确实很小 |
| 5 | 我写的性质 2（读后写入不受容量线限制）与现行容量规则冲突 | 规格补充 01 第 16 行“低于 1 TB 即停下报告” [C07]；修订 08 派发第 57、68 行“两条容量线不改” [C08][C09]；修订 09 派发第 72 行“约简结果落盘失败时 stopped，预期不变” [C10] | 成立 |
| 6 | 没有站得住的启动余量 | — | 同意：别人在一个角色时长内的净占用没有上界 |
| 7 | M2 远端安装与恢复程序缺 | 草稿“后续部署核对”一节只写核对 [C11] | 成立，与我 WALK 的 R5 相同 |
| 8 | M3 启动回包丢失时不能断定没花；控制端遇冲突即退出，不是继续轮询 | 控制端 595–598、609–610 [C12][C13]；646–649 重新抛出 [C14] | 成立。我 WALK L11 写“此后每次轮询都报错”不准：第一次就退出，之后每次 attach 报错 |
| 9 | F2 的边界：从合法编号标题开始的追加不破坏上一条的复核；不编号的尾巴才破坏 | 控制端 65（段起点只认编号标题）、69（段终点）[C15][C16]；条目以换行加编号标题开头（54）[C17] | 成立。我写“任何字节”过头。实际只有 CL286 给条目编号，其他线的条目都不编号，所以对现行各线结论不变 |
| 10 | 终止之后不能接续是有条件的 | 同上；failed 或 stopped 的运行本来就不能接续 [N01] | 成立，改成有条件的写法 |
| 11 | M4 补充说明 04 没有签署与推送凭证 | 签署记录 [C18]；推送报告：提交 `f3979a18…`，时间 2026-12-01 13:23:36（UTC+08:00）[C19] | **凭证存在，是我的包没给**。启动派发里绑定这两份 |
| 12 | B2 的比较应在正式预检里做 | 修订 08 派发第 60 行 [C20] | 成立。我 EVIDENCE 表 14 号只写了控制端的 `access_start.json`，漏了这一处 |
| 13 | M5 CL822 复跑要绑实际可执行文件，判据是退出码 0 与 33 条全部相同 | `request.py` 第 57 行的字面量与 `plan.json` 的 seeds 相等（我在设备上逐项比对）；存档 33 行，全部 observed 等于 expected；当时 rc 0；计划写明 nice 19、`python -I -B -` [C21][C22][C23] | 成立 |
| 14 | 预检的生产检查漏了运行目录那一项 | 预检 443–446 只查 split、解释器、分析模块 [C24] | 成立。我 WALK L6 写“同形式检查”不准 |
| 15 | 预检 h 没有走“生产主模块”这条路 | 预检 572 行按模块名导入 `run_role` [C25] | 成立。我 WALK 说预检 h 走过生产主模块，不准 |
| 16 | 预检 g 没探 DATA 下续跑与逐次收益两个生产目的地 | 预检 301–305 [C26] | 成立 |
| 17 | 草稿里构建与核对两条命令之间没有检查退出码；第 165、564 行仍引用“原第 40–41 行” | 草稿 146–147、165、564 [C27][C28][C29] | 成立，SHOULD |
| 18 | 核对器只打印汇总，拿不出逐成员表 | 核对器第 71 行 [C30] | 成立；EVIDENCE 表 5 号本就由我的脚本承担 |
| 19 | 预检时日志变化只能说明有人写，不能说明是谁 | 控制端 366–367 [C31] | 成立 |

## 2 M1 的处置（修订 12）

- **性质 1（采纳终审写法）：** 新角色开访前，运行目录或 DATA 所在文件系统低于容量线而被拒，运行停在现有接续路径接受的终态；被拒角色没有任何开访证据；已完成角色的回执、应答原样保留。容量恢复、负责人同意接续之后，已完成的前缀照原样恢复，第一个没用过的角色恰好打开一次，15 次照登记次序与计数走完。同一运行里拒绝两次也要能走完。终态要如实写明原因，不能借用别的终态名，依据终审第 3 节 [N02][C02]。
- **性质 2（改写）：** 原来的“读后写入不受容量线限制”撤回，理由见核对表第 5 项。新写法：角色读完之后，若容量线判定不过，**必需的**续跑载荷、引用与回执仍写下，但总量不超过一个上限 B；写完后，运行在下一个角色之前按性质 1 停下。B 由执行方用全规模合成载荷的实测最大值的两倍定，写进验收计划。文件系统真的写不进（ENOSPC 等）时仍判 stopped，不放宽。逐次收益 NPZ 仍受容量线约束，写不成照旧记 `not_written` [N02]。
- **我为什么自己定性质 2：** 1 TB 线是我在规格补充 01 里写的共享盘让路线 [C07]；负责人 11-18 的裁定只说产物写到机械盘 [C32]。为一次已经花掉的访问写下约 10 MB 再停下，不影响别的用户，也符合那条线“停下报告”的本意。你不同意就告诉我，改回“读后写不成即 stopped”，只删性质 2 这一段。
- **代价：** 一轮代码加 241 上一次原生合成演练，约一天。

## 3 封存判断与结果对照

| 问题 | 封存的数 | 实际 |
|---|---|---|
| 走查出新的 MUST | 0.35 | 发生（M2、M3） |
| 证据清单有漏行 | 0.40 | 发生（M4、M5） |
| F1 成立 | 0.90 | 成立 |
| 建议改代码 | 0.60 | 是 |
| F2 成立 | 0.90 | 成立，但给了边界 |
| B3 条文必须改 | 0.25 | 没有 |
| F3 / F4 / F5 被接受 | 0.80 / 0.55 / 0.90 | 均为 SHOULD，接受并补细节 |
| 草稿与代码有实际不一致 | 0.30 | 没有，只有两处 SHOULD |
| 总判断 REVISE | 0.75 | REVISE |

## 4 修订 12 确认之后的发行程序更新（M2–M5 与 SHOULD，一次派发）

1. M2：远端安装与恢复脚本。先全部守卫，再暂存、写原状态与日志，逐项替换，失败可恢复；成功与恢复两种结局都在规范根上逐项核对，含四个根文件、核对器与两份 T8 依据。
2. M3：启动程序写明：启动回包不明时绝不重发；保持 RUNNING；用同一身份 attach 对账；以远端证据认定花了几次。日志冲突时保留全部字节，保持 RUNNING，交负责人处置。
3. M4：按终审第 2 节逐条补证据的写者、时点与比较对象。B2 在正式预检里比较，启动时再按 B3 现读。补充说明 04 绑定签署记录与推送报告 [C18][C19]。
4. M5：CL822 复跑绑 `request.py` 与 `plan.json`，同时保留函数文件的绑定；判据为 rc 0 且 33 条逐项相同，顺序、类型、条数都算。
5. SHOULD：构建后先查退出码再核对；改正两处过时的行号引用；预检时段请各线协调不写；P8 超时时保留首个异常与半截目录；读 ENDED 的一方拒绝缺失或无法识别的 reason；DATA 两个生产目的地做写入探测；生产主模块的子进程认证找一个不读标签的见证。

```claims
N01 | nocode | cl286_truth.py（修订 11 候选，摘要 eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed）所引各行，审查方 14:30-15:15 在设备上打印过；文件名含受保护词，提交检查不允许绑定
N02 | nocode | 修订 12 要的性质，是审查方给执行方的规定，不是对现有代码的断言
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl847_cl286_rev11_release_final_review\REVIEW_CL847_REV11_RELEASE.md | 4009b4ed526ea8f92a6ed7676004917d48e9f1a17df9fe7e7cd00d082a402a10
C03 | sha | T5\cl845_cl286_rev11_release_prelaunch\WALK_CL286_REV11_RELEASE_20261201.md | d5d9adc0549a917853299e9e00eebd936dbb5744f916258109095e1dcdc85b8b
C04 | sha | T5\cl845_cl286_rev11_release_prelaunch\EVIDENCE_CL286_REV11_RELEASE_20261201.md | f7d03d35c968f8195ab529912ae31379cbff76e7c09a89504082c71012442ec1
C05 | sha | T5\cl846s_cl286_rev11_release_judgement\JUDGEMENT_CL847_REV11_RELEASE_REVIEW_r2.md | fe1a69ccc8da937b69da0f709db329286e8c608d4f77fc7c7e061c750c9ac3f7
C06 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_roles.py | 234 | contains "results[method, ai].append(dict(reduced, window_id=wid"
C07 | line | T5\cl286_noise_controls_execution\SUPPLEMENT_01_SPEC_CL286_v0_3.md | 16 | contains "可用空间低于 1 TB 即停下报告"
C08 | line | T5\cl519_cl286_rev08\PROMPT_CL286_AMENDMENT_04_REVISION_08.md | 57 | contains "1 TB 线不动"
C09 | line | T5\cl519_cl286_rev08\PROMPT_CL286_AMENDMENT_04_REVISION_08.md | 68 | contains "两条容量线：不改"
C10 | line | T5\cl535_cl286_revision09\PROMPT_CL286_REVISION_09_RAW_GAINS.md | 72 | contains "约简结果落盘失败时"
C11 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 594 | contains "后续派发如获准部署"
C12 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 597 | contains "The launch may already have happened"
C13 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 610 | contains "requested launch did not publish its launch record"
C14 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 649 | contains "raise"
C15 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 65 | contains "starts = list(re.finditer("
C16 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 69 | contains "end = starts[index + 1].start()"
C17 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 54 | contains "return (f"
C18 | sha | T5\cl841_cl286_addendum04_push\SIGNATURE_2026-12-01_1319_CL286_ADDENDUM04.md | a5164d957d978b8a96ef1dad9f7eeb0bbe03b7cf2ed7b823405745eb866c95c9
C19 | line | T5\cl841_cl286_addendum04_push\REPORT_CL841_PUSH.md | 18 | contains "f3979a1841edea7a868548cdf656dc7cc3fbf3c5"
C20 | line | T5\cl519_cl286_rev08\PROMPT_CL286_AMENDMENT_04_REVISION_08.md | 60 | contains "放行前的正式预检里"
C21 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\request.py | d04bde26f669113b99db0f30aa906198552885dd70a160cc88cb9c127ba2ba39
C22 | line | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\plan.json | 30 | contains "nice 19, python -I -B -"
C23 | output | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\stdout.txt | regex "observed" | exactly 33
C24 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_preflight.py | 444 | contains "if cfg['split'] != 'dev'"
C25 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_preflight.py | 572 | contains "from cl286_truth import run_role"
C26 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_preflight.py | 301 | contains "paths = [roles.paths['run']]"
C27 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 147 | contains "verify_release_revision01.py"
C28 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 165 | contains "原第 40–41 行"
C29 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 564 | contains "与第 41 行"
C30 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\verify_release_revision01.py | 71 | contains "print(json.dumps(dict(passed=True"
C31 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 367 | contains "preflight changed authoritative access log"
C32 | line | T5\cl286_noise_controls_execution\SUPPLEMENT_01_SPEC_CL286_v0_3.md | 9 | contains "用户裁定（2026-11-18 19:56，原文）"
```
