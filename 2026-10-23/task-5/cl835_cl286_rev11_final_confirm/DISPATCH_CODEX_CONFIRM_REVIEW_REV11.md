# CL835 派发：CL286 修订 11 的跨家族终审确认（修订 11 差异与其证据、B3 补充 r4、CL826 对上一轮意见的处置）[C02]
Tier 1 - 如果确认复审漏看，代价是有缺陷的访问记录处置进入发行冻结，在正式访问里白花访问次数；恢复途径是发行批准前审查方逐条把关，冻结与访问前还有正式预检。本派发只读，不改任何文件，不连服务器。
Action: read-only
写于 2026-12-01 12:48，审查会话“CL286读真值审查”（Claude 一侧），skills 发布 `T5\cl635_skills_release_active` [C01]。

**收件：** 交付了 `D:\Codex\2026-10-23\task-5\cl825_cl286_rev10_final_confirm\REVIEW_CL825_REV10_CONFIRM.md` 的 Codex 会话（会话名“CL286修订10终审确认”）[C02]；那个会话不在了，就由负责人新开 Codex 会话，会话名“CL286修订11终审确认”。你是 GPT 一侧 [N01]。别的会话收到本文件：不执行，回复负责人即可。

**发送条件：** 负责人发送本文件，即批准下面的只读复审；不批准任何构建、冻结、安装、预检或访问 [N02]。

**子代理：** 可以用。代理的结论由你保存的脚本或你自己打印的原文行重新得出后才能进入复审意见；交付附代理工具调用的范围记录 [N03]。

## 1 这项工作支撑的论文内容

与上一轮相同：15 次开发集访问要一次走完，中断后能接续，每次访问的记录与实际一致 [C03]。你上一轮（CL825）提出四条 MUST；审查方的处置见 CL826 [C04]：MUST 1 改代码（修订 11），MUST 3、MUST 4 改条文（B3 r4），MUST 2 驳回、降为 NOTE。这一轮只审下面三样，不重审修订 10 与修订 09 已审过的差异。

## 2 复审对象（第 0 步用脚本核对摘要，不符就停）

**A. 修订 11 的代码差异与证据。**
- 候选目录 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\`，清单 [C05]，相对修订 10 的差异 [C06]。请自己逐文件比摘要，确认相对修订 10 只有 `cl286_truth.py` 不同（三行），另新增 `tests\test_exit_evidence_revision11.py` [N04]。
- 派发与补充：CL827 r2 [C07]、S1 [C08]。
- 证据：
  - 本机单元测试的计划摘要与输出 [C09][C10]；
  - 本机回归汇总 [C11]；
  - 241 上 F3 的验收计划、运行前记录、结果与两代见证 [C12][C13][C14][C15]；
  - 执行方报告 [C16]。
- **你可以打开文件名含 truth 的代码文件**：修订 10 与修订 11 两棵树里的 `cl286_truth.py`；也可以打开上面证据所在目录（`amendment04_revision11_candidate\`、`cl827_unit_s1\`、`cl827_matrix_s1\`、`c827_go\`、`c827F3\`）及其子目录。其中名为 `truth_run_01` 等的子目录是合成演练的输出，不是开发集数据 [N04]。

**B. B3 补充 r4** `D:\Codex\2026-10-23\task-5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r4.md` [C17]，全文；与你上一轮审的 r3 对照 [C18]。

**C. CL826 对你上一轮意见的处置** [C04]，与你上一轮的报告 [C02] 对照。

## 3 管辖文本

上一轮派发列出的全部管辖文本照旧适用 [C19]；本轮新增 CL826、CL827 r2 及其 S1 [C04][C07][C08]。读不到就停下问，不要检索。

## 4 要回答的问题（逐条作答；每条意见给文件:行）

1. **修订 11 的改动。** 那三行是否实现 CL827 r2 的性质 2、3，且不违反性质 1、4。请逐一推演父进程在以下各时刻中断时，接续或对账看到的 `actual.json` 与已发布载荷是否一致：
   - 核对之后、写回之前；
   - 写回之后、发布之前；
   - 发布之后。
   并判断用 replace 方式覆盖子进程写下的那份文件，有没有让任何下游核对失效。
2. **证据能否证明性质。** F3 的第一代是否以允许接续的终态结束，第二代是否真的走了恢复分支，两代 A1 的载荷是否相同，A1 是否只派生一次；修订 10 的反例是否失败在同一处。另请评估：验收计划说明 F3 只在测试外壳里缩短了第一代 A2 的应答等待，这是否影响结论。
3. **B3 r4。** 是否解决了你上一轮的 MUST 3、MUST 4；还有没有会让其他线在 CL286 运行期间写日志、或无出口地排队的情形。
4. **CL826 的处置。** 对上一轮每条意见，审查方的处置与理由是否站得住。特别是两条：
   - MUST 2 被驳回：理由是原子写入、内容一致、接续时按摘要复核；
   - MUST 4 被判为 SHOULD：理由是只有一个写方、原子发布。
   不同意的，写出哪一步不成立、依据哪一行。
5. **缺的事实。** 列出你作答时缺、但本派发没给的事实或文件。

最后给一个总判断：CONFIRM（没有新的 MUST），或 REVISE（列出 MUST）。

## 5 范围与禁止（科学约束与只读）

- 只读第 2 节点名的路径与上一轮派发点名的路径。不连接任何服务器。不运行候选代码的生产入口；为核对可以在临时目录里用你自己保存的脚本做语法树比较、摘要计算、文本检索，也可以在临时目录里跑候选自带的单元测试。
- 受保护路径一律不打开：开发集访问日志 `cl149_seed2_usability_gate\` 下的日志文件；路径含 sealed、封存、真值、DEV_TRUTH、confirmation 的；以 `_s` 结尾或含 judgement 的顶层目录。第 2 节 A 点名的代码文件与合成演练目录除外 [N04]。
- 不改任何文件；不写派发、补丁或修正版。意见只写在交付文件里。
- 停下来问的情形：管辖文本互相矛盾；一处代码的含义读不懂；需要点名之外的文件。不要猜，不要检索。

## 6 交付

在 `D:\Codex\2026-10-23\task-5\cl835_cl286_rev11_final_confirm\` 下新建：

1. `REVIEW_CL835_REV11_CONFIRM.md`：逐条意见，每条写严重程度（MUST：不改就可能白花访问、改动登记计算或使访问记录不全；SHOULD；NOTE）、文件:行、触发的具体情形、是否消耗访问；第 4 节五个问题逐一作答；总判断。
2. 第 0 步的摘要核对输出、你保存的脚本与它们的原始输出、工具调用范围记录。

交付后停下。

## 7 核对纪律

附 `D:\Codex\2026-10-23\task-5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C20] 中 `---` 以下全文，按其适用。

```claims
N01 | nocode | 跨家族复审的分工，依负责人 11-06 与 11-21 的要求
N02 | nocode | 发送即批准的范围
N03 | nocode | 子代理规则，依负责人 11-23 01:24 的裁定
N04 | nocode | 本派发对复审方的读取范围规定；两棵树的 cl286_truth.py 与含 truth_run_01 的合成目录因路径含受保护词，提交检查不允许绑定。审查方 10:27 在设备上比过修订 10 与修订 11：只有 cl286_truth.py 不同（修订 11 的摘要 eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed），另新增一个测试文件；12:46 按新清单核对全部 18 个成员一致
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl825_cl286_rev10_final_confirm\REVIEW_CL825_REV10_CONFIRM.md | 7332b47b1d27368d37d0f3f71fc20c3a8444a1e8e0d0c475c464a57c31ec9339
C03 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 139 | contains "共 **3+12=15 次**"
C04 | sha | T5\cl826_cl286_gate_cl825_review\GATE_CL826_CL825_REVIEW.md | aaceeb3a3f420750503fe52a02fea29f2d7d0fcc02fc186947b90f8240e9ef6a
C05 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\CANDIDATE_SHA256SUMS_F3.txt | a9a80da3e2694ecd623d12e7eed050a5e5130e1f529041914580a2b6c1ef304e
C06 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\CANDIDATE.diff | 9b2e9be61d92a8d252d906b61a6b3e7dd87a42ba38fb8fedf299e8ee36788ebf
C07 | sha | T5\cl827_cl286_revision11_exit_evidence\DISPATCH_CL286_REVISION_11_EXIT_EVIDENCE_RESUME_r2.md | 154cc95c81ebc16f02d82a08b8594efc0328783ef794f50ff1e75a6768b1715c
C08 | sha | T5\cl827_cl286_revision11_exit_evidence\s1\SUPPLEMENT_CL827_S1_FIXTURE_FIX_RESUME.md | 6826a18fa2da5ce96b7602f7fb4fc714f328220952c526691f1ed77b3ce15de5
C09 | sha | T5\cl286_noise_controls_execution\cl827_unit_s1\pre_run_plan.sha256 | b5483fda0cabdcac4359696d55c798fd44826bd3eb0043a17188e9a21753db0b
C10 | sha | T5\cl286_noise_controls_execution\cl827_unit_s1\new_checks.stdout | e5cded8341f9a1321d9521006b93c8cf0afe5123363c7260ae428e502a340cb6
C11 | sha | T5\cl286_noise_controls_execution\cl827_matrix_s1\records\REGRESSION_SUMMARY.json | ae4f9d026788332153e32747cb7110a2678dff08e2c493ae3bdcc4617aa98406
C12 | sha | T5\cl286_noise_controls_execution\c827_go\ACCEPTANCE.md | 3f75e9033b49eb8a008930b220fc07db878ddbaa209d08fe3ac555bbcfa206fd
C13 | sha | T5\cl286_noise_controls_execution\c827_go\BEFORE_RUN.json | 2441df18bb44ea8be03753d01ad0c5c1ca927d195461ce325a5d3e03795b70c8
C14 | sha | T5\cl286_noise_controls_execution\c827F3\records\NATIVE_RESULT.json | b7971a81aa21bf315a8fd728c5b2ce3844c937ef519a1a3a708094c6bb8d844e
C15 | sha | T5\cl286_noise_controls_execution\c827F3\records\f3_witness_after.stdout.txt | c949384d7a24d79330a39de85a28cf995fd502287bce123e8e69b1ef31d2cfbd
C16 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\REPORT_CL827_F3_REVISION11_r2.md | ff472f54734c4e1405db3d1ef11d854229c5d6cbe941a6028ec132fe357e4ca8
C17 | sha | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r4.md | e463f6df2a3fdf7d10b099d92eaeee2e7c1c81c44806950394e28cf6ee2f2613
C18 | sha | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r3.md | 8a41345363333a9af3adf72b848b8b3cbdeb8155941f392f60636ac60e386ee8
C19 | sha | T5\cl825_cl286_rev10_final_confirm\DISPATCH_CODEX_CONFIRM_REVIEW_REV10.md | 00dca87c3b422590a14e57bc8247fb795c923c9659e13aab33382cbe930f0dee
C20 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
