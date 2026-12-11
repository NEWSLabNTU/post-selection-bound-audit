# CL819 派发（r2，取代无 r2 的一份；只换 B3 补充为 r2）：CL286 修订 09 的跨家族最终差异复审（代码全部差异、发行程序草稿、B3 补充、补充说明 04 冻结候选稿）
Tier 1 - 如果复审漏看，代价是有缺陷的代码进入发行冻结，再在正式访问里白花访问次数；恢复途径是发行批准前审查方逐条把关复审意见，冻结与访问前还有正式预检。本派发只读，不改任何文件，不连服务器。
Action: read-only
写于 2026-12-01 00:41，审查会话“CL286读真值审查”（Claude 一侧），skills 发布 `T5\cl635_skills_release_active` [C01]。

**收件：** 负责人新开的 Codex 会话，会话名“CL286修订09终审”。你是 GPT 一侧，用来查 Claude 一侧看不到的问题 [N01]。别的会话收到本文件：不执行，回复负责人即可。

**发送条件：** 负责人发送本文件，即批准下面的只读复审；不批准任何构建、冻结、安装、预检或访问 [N02]。

**子代理：** 可以用。代理的结论不直接用；每条进入复审意见的论断，要由你保存的脚本或你自己打印的原文行重新得出；交付附代理工具调用的范围记录（次数、工具、点名路径之外的调用）[N03]。

## 1 这项工作支撑的论文内容

噪声对照登记第 5 节的两组判读句（0.1 m 平移的等次数对照；N2 重测的 S、S′ 分支）[C02]。它们要靠 15 次开发集访问一次走完，且每一次都能向读者证明读了什么、读了几次 [C03]。复审要回答的是：这份代码与发行程序能不能做到。

## 2 复审对象（第 0 步用脚本核对摘要，不符就停）

**A. 代码差异：基线是最后一份签署冻结（修订 03）的部署包，候选是修订 09 r1。**

- 基线目录 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment03\`，清单 [C04]，冻结记录 [C05]。
- 候选目录 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\`。
- 逐文件全部差异，范围是 `cl286_analysis.py`、`cl286_constructed.py`、`cl286_controller.py` [C06]、`cl286_preflight.py` [C07]、`cl286_roles.py` [C08]、`cl286_runtime.py` [C09]、`config.json` [C10]、`vendor\cl168_cross.py` [C11]、`vendor\wrap_cl168.py` [C12]，以及 `cl286_truth.py`（两棵树各一份）[N04]。前两个文件与两个 vendor 文件和基线逐字节相同 [C13]，确认即可。
- 除第 5 节受保护路径外，**你可以打开文件名含 truth 的这两份代码文件**：`amendment03\cl286_truth.py` 与 `amendment04_revision09_candidate_r1\amendment04\cl286_truth.py`。它们是代码，不是标签数据 [N04]。
- 候选的发行构建器与核对器：`amendment04_revision09_candidate_r1\amendment04\tests\release_revision01.py`、`verify_release_revision01.py`（摘要在发行程序草稿正文里，由你核）。

**B. 发行程序草稿** `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md` [C14]，全文。

**C. B3 补充** `D:\Codex\2026-10-23\task-5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r2.md` [C41]，全文。

**D. 补充说明 04 冻结候选稿** `D:\Codex\2026-10-23\task-5\cl818_cl286_addendum04_freeze\NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_FREEZE_CANDIDATE.md` [C42]。只查它的定义与代码留下的文件是否对得上，不评它的科学取舍（那是负责人 11-23 已裁定的）[C15]。

## 3 管辖文本（判断每处差异是否有依据时只用这些；读不到就停下问，不要检索）

- 规格 v0.3 [C16] 与规格补充 01 [C17]；规格修订 01 [C18]。
- 冻结记录与修订 01–03 [C05][C19][C20][C21]。
- 修订 04 派发 [C22]；修订 04 各次修订的派发：修订 01 [C23]、修订 02 [C24]、修订 03 的确认派发 [C25]、修订 04 [C26] 及其补充 01 [C27]、修订 05 [C28]、修订 06 [C29] 及 ionice 补充 [C30]、修订 07 [C31]、修订 08 [C32]、修订 09 [C33]。
- 发行程序的前两版 [C34][C35]。
- 负责人的两份裁定：不确定访问计入 15 次 [C36]；逐次收益四项 [C15]。
- 合成全规模演练的有条件接收 [C37]（演练已经覆盖的部分记为已演练，不要求重做）。

## 4 要回答的问题（逐条作答；每条意见给两棵树的文件:行）

1. **差异的来由。** 每一处差异（按函数或配置键分组）对应哪份管辖文本的哪一条。找不到的列为“孤儿改动”，不推测用意。
2. **会白花一次访问的缺陷。** 有没有任何路径会：在一个角色里打开开发集文件两次；读计划之外的窗口；在访问回执落盘之后、结果可用之前崩溃而让这次访问作废；在访问之后才发现、本可在访问前发现的输入或绑定不符；把坐标、逐帧误差或窗口数很少的格子的分位数写进文件。
3. **登记的计算有没有被改动。** 幅度、随机流、动作枚举、打分、约简、带、判读规则、15 次的次序。任何改动都列出。
4. **演练没走过的生产分支。** 合成演练替换了角色构造器与远端入口，生产默认分支没有走过 [C38]；A1 对真实文件取整文件摘要的分支也被合成身份替代 [C39]。请逐行读这两处与它们的调用者，判断第一次在真实输入上运行时会不会出错。
5. **发行程序。** 构建、核对、安装、P8 启动留存、B2、新 B3 的每一步：路径与断言是否一致；任何一次性动作是否在失败时停下而不重复；有无会在中途留下半截状态而无法接续的步骤。
6. **B3 补充。** 信号的判定、文件格式、CL286 一侧的次序与结束条件，是否足以保证 CL286 运行期间没有别的程序打开开发集访问日志；有没有会让其他线无限期排队或无限期等待开访而没有出口的情形；开访前条目与读后条目的两种做法，是否覆盖了信号出现时正在进行中的访问。
7. **补充说明 04 与代码。** 候选代码写下的逐次收益文件，是否含有 D1–D5 所需的全部字段与次序（窗口 ID、每窗起点、抽取序号次序、方法、幅度、种子）；D3 所指的 `windows.csv` 的 `best_swap` 与 `actions.csv` 的 `o_slot` 是否在正式打分输出里 [N06]。
8. **缺的事实。** 列出你作答时缺、但本派发没给的事实或文件。

## 5 范围与禁止（科学约束与只读）

- 只读点名路径。不连接任何服务器。不运行候选代码的生产入口；为核对可以在临时目录里用你自己保存的脚本做语法树比较、摘要计算、文本检索。
- 受保护路径一律不打开：开发集访问日志 `cl149_seed2_usability_gate\` 下的日志文件；路径含 sealed、封存、真值、DEV_TRUTH、confirmation 的；以 `_s` 结尾或含 judgement 的顶层目录。第 2 节 A 点名的两份代码文件除外 [N04]。
- 不改任何文件；不写派发、补丁或修正版。意见只写在交付文件里。
- 停下来问的情形：管辖文本互相矛盾；一处差异的含义读不懂；需要点名之外的文件。不要猜，不要检索。

## 6 交付

在 `D:\Codex\2026-10-23\task-5\cl819_cl286_rev09_final_review\` 下新建：

1. `REVIEW_CL819_REV09_FINAL_DIFF.md`：逐条意见，每条写严重程度（MUST：不改就可能白花访问、改动登记计算或使访问记录不全；SHOULD；NOTE）、两棵树的文件:行、触发的具体情形、是否消耗访问；第 4 节八个问题逐一作答；孤儿改动表。
2. 第 0 步的摘要核对输出、你保存的脚本与它们的原始输出、工具调用范围记录。

交付后停下。

## 7 核对纪律

附 `D:\Codex\2026-10-23\task-5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C40] 中 `---` 以下全文，按其适用。

```claims
N01 | nocode | 收件安排
N02 | nocode | 发送即批准的范围说明
N03 | nocode | 子代理规则，依负责人 11-23 01:24 的裁定
N04 | nocode | 文件名含 truth 的两份代码文件，提交检查不允许绑定其路径；审查方本机已读过候选一份的相关段
N06 | nocode | 要复审方核对的问题，不是审查方对代码的断言
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 39 | contains "只有 0.1 m 的 S、S′ 进入第 2–5 支"
C03 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 139 | contains "共 **3+12=15 次**"
C04 | sha | T5\cl286_noise_controls_execution\amendment03\manifest.json | e7a219407712e831d46e2676911cbad2dd2745b276a1cf1f1791d1153de46a59
C05 | sha | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_03.md | a1b4f6f317690f84ae5310a38ba6941259b4c730e8e7fe93c6dc1a6219aa8843
C06 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_controller.py | c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af
C07 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_preflight.py | 86f7af12dd702d8e36fc1297f6316014d99afc8d2c9729dcbcca30509587be85
C08 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_roles.py | 84085bbd13eadcb9ff911062c9f6d4e8566a3af6fe1e720d6bf5935fd0557aed
C09 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_runtime.py | d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f
C10 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\config.json | 09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03
C11 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\vendor\cl168_cross.py | ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902
C12 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\vendor\wrap_cl168.py | 2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301
C13 | sha | T5\cl286_noise_controls_execution\amendment03\cl286_analysis.py | c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e
C14 | sha | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 880332177c1c29cf82dad426b1245116b253f1e4107dc7a2489c757863edaec0
C15 | sha | T5\cl536_rulings_0025\RULINGS_2026-11-23_0025_cl286_raw_gains.md | 0dbe4a6d439671f5e9300dc1905a75fb69419a8df20380f00372d2a17f12e02a
C16 | sha | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7
C17 | sha | T5\cl286_noise_controls_execution\SUPPLEMENT_01_SPEC_CL286_v0_3.md | 6092513594e001515dc0bb03710d27e150a491e5bee7b6973c0eaf7db34c197b
C18 | sha | T5\cl337_noise_addendum03\SPEC_CL286_AMENDMENT_01_v1_0.md | c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85
C19 | sha | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286.md | c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f
C20 | sha | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_01.md | 066ac17e6a83f55517d655ab6bb724f975a3737e37d03c5374c2f1311a053b2d
C21 | sha | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_02.md | 5711e3736cbe2147aa46e6e670109d6908621b516ea49e532d3331efe104b0e3
C22 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04_authority\PROMPT_CL286_AMENDMENT_04_DISPATCH.md | 25471634da884fe4c70f0f49064ea132630effa19a4a430a842a41abb9b8d798
C23 | sha | T5\cl391_cl286_amendment04_revision01\PROMPT_CL286_AMENDMENT_04_REVISION_01.md | 5e62261afb45e9017787e37c0d9709579cd7265a1fa736fd659e78569a3a8910
C24 | sha | T5\cl401_gate_v0_5_drafts_and_cl286_resolution\PROMPT_CL286_AMENDMENT_04_REVISION_02.md | 2902a0d5a53221b152ac141a37547820012aaf76e6d0f0a40b1e1febb5e50c68
C25 | sha | T5\cl412_gate_heldout_v0_7_cl286_revision03\DISPATCH_CODEX_CONFIRM_CL286_REVISION_03.md | 849e573eeb518ec80bdc7855b66dca041760b850958e7ecbb0d43437d4da9790
C26 | sha | T5\cl413_rulings_1635_freeze_heldout\PROMPT_CL286_AMENDMENT_04_REVISION_04.md | 9fac0222960aaf19049abe3d85e0680cde82f66f4bc629a121884b1143377f81
C27 | sha | T5\cl415_gate_push53_cl286_rev04_womd_v0_14\SUPPLEMENT_01_TO_PROMPT_CL286_REVISION_04.md | ca3e4b48b48f9f3dff8a9ad99a025df412dc13ad7c029771aa8c877ead481260
C28 | sha | T5\cl417_dispatches_1720\PROMPT_CL286_AMENDMENT_04_REVISION_05_SERVER_REHEARSAL.md | eb5337daf08ffbe5fe9522860fab177c66bc480e59097a796bbce373f194e1d0
C29 | sha | T5\cl422_cl417_evo_and_cl286_rev06\PROMPT_CL286_AMENDMENT_04_REVISION_06.md | 54cd5af4bd36c52f63583d70e3150978b16d5d1b7f345d0d07f2a75cac14d2f8
C30 | sha | T5\cl470_cl286_ionice\PROMPT_CL286_REV06_IONICE.md | 54dc553e7477f8182c98ace0b2acbe3984c825f320b2b58bad8bca64f21879aa
C31 | sha | T5\cl472_dispatches_2205\PROMPT_CL286_AMENDMENT_04_REVISION_07.md | 4e5a0c8e808554fa88ca4fed7ad98156bfb8d7b253a1e1a5217d9be34918df4f
C32 | sha | T5\cl519_cl286_rev08\PROMPT_CL286_AMENDMENT_04_REVISION_08.md | a1c92f1f542a3240c4b769c6d1ef4bb2e317ea8f7f85985812dfb881676bd040
C33 | sha | T5\cl535_cl286_revision09\PROMPT_CL286_REVISION_09_RAW_GAINS.md | 83f47164aa93e097071182351ad628b958df5820cbae848750c46b5b00dd3c13
C34 | sha | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04.md | 05d4738718707e20c6a970f765bc0d675d0bd2548565d0d9695fd2dd25b0866f
C35 | sha | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_08.md | 05431ec288beba4e5466e793a0f712bd48790caacf5ee735cd232859f9821bbc
C36 | sha | T5\cl402_gate_womd_v0_13\RULINGS_2026-11-20_1242_two_items.md | 27e1336ae54efd9d03b2960dc828640a4238e4af95837f875fc69b1b664b045a
C37 | sha | T5\GATE_CL286_N_FINAL_R1_CONDITIONAL.md | 689373874a2da66ca888a8219455d5e84316297813cef87f99ed4e3ef6c4f2c2
C38 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 86 | contains "N 不走"
C39 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_runtime.py | 162 | contains "synthetic_identity"
C41 | sha | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r2.md | b857738091e92c4d55177e32fb5922778530ca19b4a3bd6c2e55bd2d947a954c
C42 | sha | T5\cl818_cl286_addendum04_freeze\NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_FREEZE_CANDIDATE.md | 7d73b11d1b1d8052f4e80a6a4f6839973d83e2be9b9aa3c4620ab6137679f1e7
C40 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
