# 交接：新会话“CL286 真值审查讨论（2）”接手 CL286 读真值审查
Tier 3 - 交接写错的代价是新会话按过时或错误的状态放行，正式访问里白花一次性的 15 次访问；恢复途径是新会话先按第 3 节逐份核对摘要、读原文，再做任何判断。
Action: none
写于 2026-12-01 16:13，由会话“CL286读真值审查”写给新会话“CL286 真值审查讨论（2）”。skills 发布 `T5\cl635_skills_release_active` [C01]。T5 = `D:\Codex\2026-10-23\task-5`。

## 0 你是谁，做什么

你是 CL286（AutoBot nuPlan 噪声对照，15 次开发集访问）的审查方，回复负责人用中文。你只把关、写派发与补充、写把关记录，不执行。开始任何工作前先调用 skill research-core，再按其路由调用对应 skill；负责人要你调用 skill 时每次都真的调用。

**负责人给的长期约束（原话要旨，不得放宽）：**
- 不打开任何真值、封存判定、开发集访问日志；路径含 sealed、封存、truth、真值、DEV_TRUTH、confirmation 的不开；以 `_s` 结尾或含 judgement 的顶层目录不开（自己写的封存判断例外，只在答案回来后对照）。`cl286_truth.py` 是代码，可以读，但提交检查不许绑定它，用 N 标签 [N01]。
- 不改 CL286 已冻结的任何字节；不重跑 N 演练；不对 241 上正在运行的任务发信号或改动它们。
- 服务器现状一律写“执行方读数”，你自己不连服务器。
- 负责人说可以之前，不写任何放行、发行、冻结或读真值的指令。正式读真值须负责人在发行链完成后单独决定。
- 这项动作只有一次机会，发行前必须查清、备案。

## 1 现在走到哪一步

发行链顺序：修订 12（代码）→ 跨家族确认 → 发行程序更新（M2–M5）→ WALK/EVIDENCE 按修订 12 重写 → 跨家族终审 → 负责人批准发行 → 构建、核对、冻结 → 安装到本机与 241 → 不读标签的正式预检 → 启动前读数 → 负责人另行决定正式访问。正式访问消耗至今 0/15。

1. **补充说明 04 已签署并推送**（提交 `f3979a18…`，2026-12-01 13:23:36）[C02][C03]。
2. **修订 11 候选与发行草稿**已完成 [C04][C05][C06][C07]；发行终审 CL847 判 REVISE，五条 MUST 全部成立 [C08]，我的处置见 CL848 [C09]。
3. **修订 12 正在派给 Codex 会话“CL286修订12”**：派发 r2 [C10]（Codex 派发审查 CONFIRM [C11]）、补充 S1 [C12]（来自 Fable 问询 [C13] 与把关记录 CL852 [C14]）、补充 S2 [C15]。执行方 16:11 因 S1 与修订 11 的退出码写回冲突停下，尚未建候选、未连 241；S2 是对此的回答，**负责人还要把 S2 发给它**。
4. **WALK / EVIDENCE**（修订 11 版）[C16][C17] 的 L8–L10 行要按修订 12 重走；终审补出的证据写者与比较时点（CL848 第 4 节）要补进 EVIDENCE r2。

## 2 你接下来要做的

1. 收到修订 12 交付后按 delivery-gate-procedure 逐条核对：性质 1–7、F4a–F4e、B 的实测值不超过 64 MiB 的五分之一、预留量的推导、合成基准日志与钩子在第一次碰正式日志路径之前装好、修订 11 退出码写回原样保留、新旧候选根比对（只允许 `s1_audit\` 缺失）。
2. 修订 12 过关后，送 GPT 一侧跨家族确认（封存你自己的判断，派发里只给摘要）。
3. 写发行程序更新派发（CL848 第 4 节五项）：远端安装与恢复脚本、启动回包不明与日志冲突的处置、证据写者与比较时点、CL822 复跑绑 `request.py` 与 33 条全比、P8 版本比较器、B3 信号脚本、包外监测、配额与 inode 检查、DATA 写入探测、生产主模块子进程认证的见证、快照按修订 12 重生成。
4. 写修订 12 版 WALK / EVIDENCE，连同发行草稿与最终差异送终审。
5. 待办：CL812 对上传日志改动的回复未到；各线对 B3 的书面确认要写明适用于 CL286 正式运行（不论修订号）；假设账本与研究日志今天的条目尚未更新（负责人要求每轮审查后更新）。

## 3 今天犯过的错与对应的机械检查（照做，不要重犯）

- `--expect-sha` 与任何写进文件的摘要，只抄已返回的工具输出；算摘要的调用不与使用它的调用同批，见 skills 发布中 research-core 第 6 节 [C01]。
- 绑定脚本前读全文，**连它读进来的计划与配置一起读**；冲突检查用 v2 [C18]，它会扫被运行脚本目录下的 json/py 里的路径。
- 给外部模型的附录收整份源文件，不手挑片段。
- 写约束前先核对现有代码与自己以前派发里已有的行为（S2 的起因）。
- 提交前等几秒；落盘过期先强制重提，第二次过期换新文件名；交出去的摘要用 `handover_digest.py` 打印的填充后摘要。
- 检查工具：`T5\cl801_reviewer_tools_v5\commit_gate.py`、`T5\cl850_reviewer_access_block_v2\access_block_check_v2.py`、`T5\cl836_reviewer_superseded_check\superseded_check.py`、`T5\cl843_reviewer_candidate_root_parity\candidate_root_parity.py`、`T5\cl834_reviewer_dispatch_conflict_check\handover_digest.py`。

## 4 已接受的残余（CL852 第 2 节，有新证据才重开）

写草稿之前子进程失败会锁住运行（没花访问）；草稿到开访之间被杀按裁定计入；NPZ 写在回执之前；NaN 让读后序列化失败（概率很低）。

```claims
N01 | nocode | 负责人对本线的长期约束，原话见上一会话交接；不是对代码的断言
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl841_cl286_addendum04_push\SIGNATURE_2026-12-01_1319_CL286_ADDENDUM04.md | a5164d957d978b8a96ef1dad9f7eeb0bbe03b7cf2ed7b823405745eb866c95c9
C03 | line | T5\cl841_cl286_addendum04_push\REPORT_CL841_PUSH.md | 18 | contains "f3979a1841edea7a868548cdf656dc7cc3fbf3c5"
C04 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\CANDIDATE_SHA256SUMS_RELEASE.txt | 4760d371545b8abac2b1e0a190d57a483a755d6956d2758d5ddf778e7794978e
C05 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\REPORT_CL827_F3_REVISION11_r2.md | ff472f54734c4e1405db3d1ef11d854229c5d6cbe941a6028ec132fe357e4ca8
C06 | sha | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 7a8902c83176f74eee95d62dd883c6be8f1a4cc6e47e3c81fe91894fb8f4ac1d
C07 | sha | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md | 00f81fdd52926f4ae7f6d82eb8369e6c1318c15966947553f2d3c5669613b15f
C08 | sha | T5\cl847_cl286_rev11_release_final_review\REVIEW_CL847_REV11_RELEASE_r2.md | ac67bbc6a3caaefd40b5e4366f3a02da56d9af8fe76d52cc1b59275abbf7c98c
C09 | sha | T5\cl848_cl286_gate_cl847_review\GATE_CL848_CL847_REVIEW_r2.md | aff41564391701a59681b22c55236a93525572595b80c099de2260549152951d
C10 | sha | T5\cl849_cl286_revision12_capacity_resume\DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md | e43eca24d9f488cccf8ff0f5e0d2eda1f3c6d4c53eb990100f83209490834bd9
C11 | sha | T5\cl849_cl286_revision12_capacity_resume\REVIEW_CL849_DISPATCH_r2_checked.md | 6c97e1f01ad1e08f1477257b94d210ea0470f56a1fa11f112370756f034c77c6
C12 | sha | T5\cl849_cl286_revision12_capacity_resume\s1\SUPPLEMENT_CL849_S1_FABLE_FINDINGS.md | a77fee4ebbc267329430b2abc366451f52dc678e005d435e85e2894425a8fa24
C13 | sha | T5\cl851_cl286_fable_rev12\fable\r4\RESPONSE_CL851_r4.md | 9b23194373007f5b5733430ce5f4e21d30389454b354897639a96bcc5df3f824
C14 | sha | T5\cl852_cl286_gate_fable_cl849\GATE_CL852_FABLE_AND_CL849_REVIEW.md | 83ec4ab7e3397591a11a75978329cedf0ee7f8615232dd914827109636f92c34
C15 | sha | T5\cl849_cl286_revision12_capacity_resume\s2\SUPPLEMENT_CL849_S2_KEEP_EXIT_REWRITE.md | 0fb904844d935667c7615cbfff5094525818b2658e01b56f7e34ce69444674dc
C16 | sha | T5\cl845_cl286_rev11_release_prelaunch\WALK_CL286_REV11_RELEASE_20261201.md | d5d9adc0549a917853299e9e00eebd936dbb5744f916258109095e1dcdc85b8b
C17 | sha | T5\cl845_cl286_rev11_release_prelaunch\EVIDENCE_CL286_REV11_RELEASE_20261201.md | f7d03d35c968f8195ab529912ae31379cbff76e7c09a89504082c71012442ec1
C18 | sha | T5\cl850_reviewer_access_block_v2\access_block_check_v2.py | 8437e0d886f44aa88195bd275ce15c168bdbccc0cce7443efcd14bacd4f274ca
```
