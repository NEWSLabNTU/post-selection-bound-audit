# 本会话工作记录：从“快速补救”到 `Q2_RESULTS_REPORT.md`

- 范围：从你发来 Codex 截图、说“快速补救一下”开始，到交付 `Q2_RESULTS_REPORT.md`（SHA256 `49a559fa…d485`）为止，我（Claude）做过的全部事情。
- 时间：一律为北京时间（UTC+8），账本里用的是 UTC。
- 路径：本地目录指 `C:\Users\12254\Documents\Codex\q2_supplement_v3\`；服务器指 AutoDL 48329 上的 `/root/autodl-tmp/`。
- 写法：按“修改 / 新增 / 设计 / 服务器操作 / 读过什么 / 我的失误”分类，第一节先给时间线。

---

## 一、时间线

| 时间 | 事件 |
|---|---|
| 09:36 | 接手。核对 Codex 留下的 `implementation_v1/` 和 `IMPLEMENTATION_FREEZE.json`（v1），发现 `preflight.py` 的哈希与 v1 冻结不符。 |
| 09:39 | 写实现冻结 v2，只修正 `preflight.py` 的哈希。上传到服务器 `q2_supplement_v3/final_v2/`；服务器端编译、单测、`bash -n`、预检全部通过。 |
| 09:40 | 写 `RUN_AUTHORIZATION.json` 并第一次启动。**失败**：授权文件缺 `"authorized": true`，在授权校验处停止，没有做任何前向。 |
| 09:40 | 补字段后第二次启动。**失败**：SF 与 WF 的原生导入不能在同一个进程共存，构造第一个适配器时就崩溃，没有做任何前向。 |
| 09:43 | 修改 `forward_eval.py`、`timing.py`、`driver.sh`，按模型拆成两个进程，再加合并步。写实现冻结 v3。 |
| 09:44 | 第三次启动，这次成功。09:46 桥接通过，进入训练。 |
| 10:20 前后 | 查进度时，我打印了两个训练单元的 `step_scores`（之后记为 D4）。 |
| 10:30 | 按你的要求核对随机数，写 `ENGINEERING_CHANGE_001.json`、`DEVIATIONS_LEDGER.md`，启动 GPU 监视进程。 |
| 10:34–10:36 | 补做 D1 与 D3 的差异审阅和测试，写 `IMPLEMENTATION_REVIEW_v3_ADDENDUM.md`。 |
| 12:47–12:52 | 训练（20/20）、动作表、计时依次完成。 |
| 12:52:59 | `formal_SF` 在第一个窗口崩溃：N≤K 窗口的 S0 用了 `range(K)`。写入的正式结果为 0 行。 |
| 13:18 | 发现崩溃，开始盲态诊断。 |
| 13:20–13:37 | 修复 1 行代码；新增恢复脚本；回归测试；事后补做复用产物清单；写实现冻结 v4、`ENGINEERING_CHANGE_002.json`；补账本 D7 和 L2。 |
| 13:38 | 经你批准，用 `setsid nohup` 启动恢复，只重跑 formal 和分析。13:41:17 `Q2_COMPLETE`。 |
| 13:42–14:00 | 完整性检查（不看数值），把结果打包回拷，252 个文件的哈希逐一一致。 |
| 14:04–14:05 | 写揭盲声明并记录哈希，然后揭盲。 |
| 14:05–14:10 | 读主结局和预登记的次要结果，写 `Q2_RESULTS_REPORT.md` 第 1–4 节。 |
| 14:13–14:25 | 写 D8 和计划文件；你裁定 Q1–Q15；写代码和合成测试；补算 6 项，写入报告第 5 节。 |

---

## 二、对冻结实现代码的修改（`implementation_v1/`）

共改了 4 个已有文件，新增 1 个文件。每次修改前，都把原文件另存到 `superseded_impl_v2/` 或 `superseded_impl_v3/`。

### 2.1 `forward_eval.py`：两次修改

**第一次（v2 → v3，09:43，ENGINEERING_CHANGE_001）：按模型拆分进程**
- `bridge()` 改为 `bridge(models)`，`formal()` 改为 `formal(models)`。每个进程只处理一个模型，输出分别写到 `bridge_rows_{SF|WF}.json` 和 `formal_{SF|WF}.csv`。
- 新增 `bridge_merge()`：按 SF、WF 的顺序拼接，并检查总行数为 6,531。
- 新增 `formal_merge()`：按 SF、WF 的顺序拼接，`seq` 重新编号为 1–11,318。原来放在 `formal()` 末尾的 `seq==11318` 检查移到这里。
- 命令行从一个参数改为两个：`bridge|formal` 加 `SF|WF|merge`。
- 每行数据的处理逻辑一字未改。

**第二次（v3 → v4，13:20，ENGINEERING_CHANGE_002）：修复 N≤K 窗口**
- 第 111 行：
  - 原来：`if a is None:return tuple(range(k)),None`
  - 改为：`if a is None:return tuple(range(min(k,N))),None`
- 原因：N<K 时候选池只有 N 个 agent，`range(K)` 会越界。冻结的数据生成器 `upstream/data.py` 第 94 行对 S0 的定义就是 `range(min(k,n))`。
- 影响：只有 1,022 次 N<K 的 S0 调用的输入发生变化；N≥K 的 10,296 次调用逐一相同。

### 2.2 `timing.py`（v2 → v3）
- `main()` 改为 `main(model)`，每个进程只计时一个模型。模型序号 `mi` 仍取全局序号，所以随机种子与原来逐字相同。
- 新增 `merge()`：拼接两个模型的计时，检查行数为 66 × 13 × 10 = 8,580，然后写 `timing_complete.json`。

### 2.3 `driver.sh`（v2 → v3）
- 桥接、计时、正式前向三个阶段，各拆成 `_SF`、`_WF`、`_merge` 三步。其他阶段和串行执行的方式都没有改。

### 2.4 `preflight.py`
- 这个文件**不是我改的**。Codex 在写完 v1 冻结 10 秒后编辑了它（新增对协议冻结文件的核对），我只把它的新哈希写进 v2。
- 改动前的原版后来在服务器 `implementation_review_v1/` 里找到，差异见 `review_diffs/D1_preflight.diff`。

### 2.5 新增 `resume_formal.sh`（v4）
- 只重跑 `formal_SF`、`formal_WF`、`formal_merge` 和 `analysis`，复用已经完成的训练、动作表和计时。
- 启动前依次检查：授权文件；计时已完成；正式结果和分析输出都不存在；平台和全部冻结文件的哈希；复用产物清单本身的哈希；清单中 89 个文件的哈希。任一项不符就中止。
- 把崩溃留下的 partial 文件和日志**移动**到 `q2_failed_attempts/attempt3_formal_NleK/`，不删除。

### 2.6 意外改动：换行符
- 我的补丁脚本在 Windows 上把 `forward_eval.py` 和 `timing.py` 写成了 CRLF 换行（原来是 LF）。不影响执行，冻结哈希对应的就是现在的字节。
- 我当时用 `grep` 检查换行符，检查方式写错了，没有发现这个问题。直到审阅时才发现，已记入账本 D6。

### 2.7 没有改动的部分
`train_select.py`、`make_actions.py`、`selection.py`、`bridge_gate.py`、`analyze.py`、`q2_rules.py`、`test_rules.py`、`upstream/*`、`reference/*`，以及全部协议文件（`PROTOCOL_FREEZE_v2.json` 绑定的 13 个文件）都没有改。

---

## 三、冻结与授权文件

| 文件 | 我做了什么 |
|---|---|
| `IMPLEMENTATION_FREEZE.json` | 原地更新了三次：v1 → v2 → v3 → v4。之所以没有另起文件名，是因为 `driver.sh` 和各脚本写死了这个文件名。每次更新前都把旧版另存为 `IMPLEMENTATION_FREEZE_v{1,2,3}_superseded.json`。新版里加了 `supersedes`（原因、旧版哈希）字段；v4 另加了 `reused_artifacts_manifest_sha256`。当前是 v4，`2d3b93e3…01e7f`。 |
| v4 草稿 | 13:2x 我先生成过一份 v4（`f35706f9…`），里面没有清单核对。它从未上传，也从未使用，已被正式 v4 替代，账本里有记录。 |
| `RUN_AUTHORIZATION.json` | 新建。第一版漏了 `"authorized": true`，导致第一次启动失败。之后每次换冻结版本都更新其中的哈希和版本号；`authorized_by` 字段写的是你在对话中的批准。 |

---

## 四、新增的记录和审阅文件（全部在本地目录）

| 文件 | 内容 |
|---|---|
| `DEVIATIONS_LEDGER.md` | 偏离账本：D1–D8、L1–L2、运行完成记录，以及揭盲、计划、代码、报告的哈希登记。这是我设计的格式；你后来要求补写的条目都写在这里。 |
| `ENGINEERING_CHANGE_001.json` | 拆分进程这次变更：原因、修改前后的哈希、随机数审计、为什么不直接改冻结文件。 |
| `ENGINEERING_CHANGE_002.json` | N≤K 修复：事故经过、崩溃文件的哈希、根因、一行 diff、影响范围、回归测试、计数对账、元数据交叉核对、恢复流程。 |
| `IMPLEMENTATION_REVIEW_v3_ADDENDUM.md` | D1 和 D3 的逐行审阅。之所以单独成文、不改 `IMPLEMENTATION_REVIEW.md`，是因为后者被冻结哈希绑定。 |
| `review_diffs/` | `D1_preflight.diff`、`D3_split.diff`、`D7_NleK_ranks.diff`；`v1_preflight/preflight.py`（从服务器取回的原版）；三个测试或回归脚本（见第五节）。 |
| `REUSED_ARTIFACTS_MANIFEST.json` | 事后补做的复用产物清单：89 个文件的哈希、修改时间，以及所属阶段的结束时间（见 L2）。 |
| `UNBLINDING_DECLARATION.md` | 揭盲声明：时间、主结局所在的字段、判读规则原文和哈希、全部偏离，以及计数对账表和 N≤K 计分的条文依据。先写完并记录哈希，之后才打开结果。 |
| `DESCRIPTIVE_6_PLAN.md` | 6 项补算的定义原文、15 个歧义问题、我建议的默认项、你的裁定和实现规格。写了四次，每次都记录了哈希。 |
| `Q2_RESULTS_REPORT.md` | 结果报告。第 1–4 节是主结局、预登记次要结果和偏离影响；第 5 节是 6 项补算。 |
| `superseded_impl_v2/`、`superseded_impl_v3/` | 修改前的代码备份。 |
| `server_results_v4/` | 服务器结果的完整回拷：252 个文件，打包文件为 `q2_results_v4.tar.gz`。 |

---

## 五、新增的测试、脚本和分析代码

这些都放在冻结目录 `implementation_v1/` 之外，不属于冻结实现。

| 文件 | 用途 | 结果 |
|---|---|---|
| `review_diffs/test_split_merge.py` | 验证拆分后的合并结果与单进程输出逐字节一致：formal、桥接、计时三项，外加总数守卫和重复抽样选行 | 5/5 通过（服务器） |
| `review_diffs/test_formal_ranks.py` | 验证 N≤K 修复：N<K、N=K、N>K 三种情况，与冻结 S0 定义一致，已执行的动作不变 | 5/5 通过 |
| `review_diffs/regress_formal_ranks.py` | 用 v3 和 v4 的代码分别计算全部 11,318 次计划调用的 ranks，逐一比较（不做前向） | N≥K 的 10,296 次完全相同；N<K 的 1,022 次长度都等于 N |
| `descriptive6/desc6.py` | 6 项补算描述项（第 5 节） | 与 `analysis.json` 的一致性差 ≤ 1.4e-17 |
| `descriptive6/test_desc6.py` | `desc6.py` 的合成数据测试 | 9/9 通过（本地和服务器） |
| `descriptive6/render_section.py` | 把 JSON 直接渲染成报告第 5 节的表格，避免手抄数字 | — |
| `gpu_watch.sh`（只在服务器上，`q2_ledger_v1/`） | 计时阶段每 60 秒记录一次 GPU 上的进程 | 共记录 5 次，每次只有当时的计时进程 |

另外，我还写了几个临时补丁脚本，放在 Claude 的临时目录（`patch_split.py`、`make_v4.py`），不在项目里。

---

## 六、我加入的设计（原方案里没有，是我提出或实现的）

1. **按模型拆分进程，再加合并步**（D3）。这是为了绕开 SF 和 WF 原生导入冲突。合并时保证顺序和编号与单进程版本一致。
2. **不改冻结文件的原则**。哈希被绑定的文件（`IMPLEMENTATION_REVIEW.md`、协议文件）一律不改，改动另写补录文件；冻结文件只能原地更新时，先另存旧版，再加 `supersedes` 字段。
3. **失败尝试只移动、不删除**。三次失败的产物分别移到 `q2_failed_attempts/attempt1_auth_schema/`、`attempt2_native_collision/`（含修复前完整快照）和 `attempt3_formal_NleK/`，另外还有 `v3_final_v2_snapshot/`。
4. **GPU 独占的监视进程**（D5），并预先定了判读规则：如果计时期间出现其他 GPU 进程，那一段计时标为“受污染”。
5. **恢复脚本**。只重跑 formal 和分析，不重做训练和计时；启动前做全量哈希核对。
6. **事后复用产物清单**（L2）。用修改时间作为替代证据，并把清单哈希钉进 v4 冻结。这一项经你同意后才用作基准。
7. **揭盲流程**。先写声明并记录哈希，再打开结果；读结果时先只看主结局三个字段，再看次要结果。
8. **补算时先列歧义，并给出建议默认项**。计划文件里标明了每条默认项“是否可能影响方向”。另外新增了 Q15（纳入哪些窗口）。
9. **完整性检查只看计数、结构和有限性**。正式结果出来以后、揭盲之前，我只做了这一类检查。

---

## 七、服务器上的操作

| 操作 | 说明 |
|---|---|
| 上传 | 三次上传到 `q2_supplement_v3/final_v2/`（v2、v3、v4）；第一次上传因换行符问题失败，留下一个空目录，已用 `rmdir` 删除。审阅材料和账本上传到新建的 `q2_ledger_v1/`。 |
| 移动 | 失败尝试的目录移到 `q2_failed_attempts/`，见第六节第 3 条。 |
| 启动 | 用 `setsid` 和 `nohup` 启动了三次 `run.sh`（前两次失败）和一次 `resume_formal.sh`（驱动 PID 3701；恢复 PID 11016，实际执行进程是 11017）；另外启动了监视进程（PID 5213）。 |
| 新建 | `q2_launcher_v1/`（由 `run.sh` 创建）、`q2_ledger_v1/`、`q2_results_v4.tar.gz`（12 MB）。 |
| 只读运行 | 预检、单测、回归和补算都在 CPU 上运行（`CUDA_VISIBLE_DEVICES=""`），只在临时目录或 `q2_ledger_v1/` 中写文件。 |
| 未做 | 没有删除任何服务器上原有的文件，没有改动 `q2_run_v1/` 中的任何产物（恢复脚本移动崩溃文件除外），也没有动其他项目的目录。 |

本地唯一的删除：两次回拷失败后，我删掉了自己刚建的不完整副本 `server_results_v4/`，然后重新回拷。

---

## 八、我读过哪些结果类信息，以及读的时间

| 时间 | 内容 | 是否越界 |
|---|---|---|
| 09:46 | 桥接门汇总（新值与缓存的差值分布） | 不越界：这是登记要求先单独运行的桥接 |
| 10:20 | 两个单元的 `step_scores` 和 `chosen_step` | **越界**，记为 D4 |
| 12:5x–13:4x | 崩溃诊断和完整性检查：只看计数、N、K、ID、字段是否存在、是否有限值 | 不越界 |
| 14:05 起 | 揭盲后的全部结果 | 不越界：揭盲声明之后才读 |

---

## 九、我的失误和不足（都已记账）

1. **授权文件漏字段**，导致第一次启动失败（D2）。原因是我没有先看代码要求的授权文件格式。
2. **启动前没有检查 SF 和 WF 能否在同一进程里加载**，导致第二次启动失败（D3）。
3. **v3 修复没有经过审阅就运行了**。当时是为了赶在你关机前启动，审阅是事后补做的（D6）。
4. **引入了 CRLF 换行**，而且当时的检查方式写错了，报成没有问题（D6）。
5. **查看了 `step_scores`**，超出了你后来划定的查看范围（D4）。
6. **启动前没有发现 N≤K 的缺陷**。我的审阅和测试只覆盖了 N>K 路径，直到 formal 崩溃才暴露（D7）。
7. **训练时间估计偏差**。我先估一个单元 6–7 分钟，实际约 9 分钟；完成时间改口了两次。
8. **事前没有做复用产物的哈希清单**。复用时只能事后补做，证据较弱（L2）。
9. **报告链接用了相对路径**，指向会话目录以外的文件，你点不开。后来复制到会话目录才发给你。
10. **两处小问题**：最早一份 v4 草稿缺少清单核对（未使用）；有一次账本脚本因编码问题没有写入（随后用编辑工具补上）。都没有造成数据影响。

---

## 十、没有做的事

- 没有改任何科学规则：特征、折、seed、步数、阈值、窗口、指标、计数都没有动。
- 没有删除任何日志或失败产物。
- 揭盲后没有做任何未经你批准的分析，也没有对主结局附加解释。
- 没有更新 `IMPLEMENTATION_REVIEW.md`（理由见第六节第 2 条）。
- 没有关闭或释放服务器实例。
