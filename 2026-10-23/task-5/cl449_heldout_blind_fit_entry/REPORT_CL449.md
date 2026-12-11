# CL449 回报：留出集读取前的盲终拟合入口（替身标签全程跑通；含补充 01、02，冻结候选 v5）

执行方 Claude Code，2026-11-21（UTC+08:00）。派发 `PROMPT_CL449_heldout_blind_fit_entry.md`（`d618606a…`，本机重算相符）。规格 `SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md`（`032201e7…`）、裁定 `RULINGS_2026-11-21_0008…`（`e0eae715…`）与 `RULINGS_2026-11-21_0049…`（`2b6b0194…`）均本机重算相符。按派发要求未使用 workflow、子代理或多代理编排。

## 00. 补充 02（2026-11-21，冻结候选 v5）

派发 `cl459_push57_and_cl449_supplement/PROMPT_CL449_SUPPLEMENT_02.md`（`cf00f3e0…`），审阅 `cl458_final_reviews_2/REVIEW_FINAL_DIFF_CL449.md`（`63c14489…`），两者本机重算相符，审阅全文已读。仍未读任何 dev 真值，未构造真值读取器；未用 workflow、子代理或多代理编排；冻结核心未改（25 个文件仍与登记 SHA 相同）。下面第 0–11 节是 v4 及以前的回报；凡与本节不同处，以本节与 v5 为准。

**冻结候选 v5（尚未冻结，等审阅会话做“逐条是否解决”的复核）：**
- 可执行清单摘要 `8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2`（38 个文件，新增 `cl449/realbind.py`）；
- 部署包 `deploy/deploy_cl449_v5.tar` `52553eaa91a64e4eb1689e73c222f79c93073ec626e86b4ae7c00e9927d1630b`（48 个文件）；
- 逐文件 SHA：`deploy/SHA256SUMS_deploy_v5.txt`（`31888eb5…`）。

241 上跑证据的是部署目录 `v5r2`，其可执行文件与 v5 逐字节相同。最终包与 `v5r2` 只差两个测试工具文件：`tests/obs_driver.py`（F14b 的期望）和 `tests/strace_classify.py`（分类器补漏），见下文“过程中发现并修正的问题”。

**9 条逐条：**9 条全部落实；没有一条与规格或裁定冲突，因此没有不落实的条目。

| 条 | 落实（v5 文件:行） | 覆盖它的证据 |
|---|---|---|
| 1 B 锁持有到回执定案 | `supervisor.py:262–271`：supervisor 在任何恢复动作之前取系统锁，同一个打开的锁描述符经 `pass_fds` 交给 worker，两个进程任一存活都保持排他，直到回执定案。<br>`supervisor.py:272–282`：在锁下恢复——本系统已提交的 SUCCESS 即为定案（哪怕封存物缺失）；回执存在但不可解析（不确定）即停；其余残留不读即删，删除必须成功。<br>`realbind.py`：真实模式只认每系统一个规范运行根（`/home/thsxw/cl131/cl449_blindfit/real_fit/s<system>`）。 | T：`test_receipt_states`。<br>夹具 F14a/F14b：F14a 的 worker 在 91 s 的时刻链接、退出；F14b 在 98.4 s 启动时被锁拒绝；F14a 在 119.7 s 提交。<br>夹具 F12、F18b：已有 SUCCESS 后再启动，被拒；F18b 的 SUCCESS 回执已提交，但封存物仍留在 private。 |
| 2 B 不留可读的半成品 | `worker.py:334–352`：数值字节写入私有 pending 目录里的无名文件（`O_TMPFILE`），经描述符回读核对，`fchmod 000` 后才在约定时刻链接成 `HANDOFF.bin`。<br>`seal.py:291–316`：描述符写与回读。<br>恢复删除必须成功：`supervisor.py:118–127,279–280`。 | 夹具 F08：写到一半被杀，残留不可读——以启动身份按声明的名字逐个尝试打开，全部失败；整个运行根中，除回执和空的锁文件外没有可读或可列的东西；之后 F08b 成功。<br>T：`test_unnamed_handoff_linked_with_permission_removed`。 |
| 3 B 发布时刻与完成时间、失败位置无关 | 固定时刻 t_k = 启动 + `publish_delay_s` + k·`publish_period_s`。<br>`worker.py:342–344`：worker 在 t_k 链接。<br>`supervisor.py:325–362`：supervisor 在同一时刻提交；失败在不早于 worker 结束的第一个时刻发布；回执 `receipt_utc` 写约定时刻，不写墙钟用时。<br>回执与 SEAL.json 用无名文件 + 链接一次成名，不存在临时文件名（`supervisor.py:98–115`）。<br>封存物在回执提交之后才离开 private（`supervisor.py:356–363`）。<br>构造真值读取器之前的 REFUSED 仍立即发布。 | 夹具 F16：迟完成被移到下一个时刻。<br>全部非 REFUSED 夹具：`receipt_utc` 落在时刻网格上，回执在该时刻后 6 s 内出现。<br>F17：提交前 supervisor 被杀，无回执、无公开残留，F17b 成功。<br>F18：回执提交后被杀，SUCCESS 成立。<br>F13：链接后被杀，pending 被不读删除，F13b 成功。 |
| 4 B 回执摘要绑定实际用的绑定 | `supervisor.py:240–259`：绑定只读一次，先校验（真实模式对 `realbind` 的固定身份与规范根）再跟随任何输入路径；同一份字节以无名描述符交给 worker，worker 核对其 SHA（`worker.py:135–143,202`）。<br>代码身份只在与绑定的代码表相等时输出；量不出或不等即 REFUSED，代码摘要为 null（`receipt.py` 的预先声明编码）。<br>输入摘要只在等于绑定值时输出，否则为 null 并 REFUSED（`supervisor.py:283–292`）。 | T：`test_release_gate_before_truth`（快照摘要不符即拒）。<br>夹具 F11：不合规的真实绑定被拒，代码、绑定、输入摘要全为 null。<br>夹具 F12、F14b、F18b：拒绝发生在输入哈希之前，输入摘要为 null。 |
| 5 C 非有限真值坐标与不用的删除行 | `worker.py:146–167` `truth_pass`：先查掩码与形状，再在调用评分器之前显式检查前 30 帧 xy 是否有限，非有限即走定型的非有限停止，回执标志为 1。<br>`inputs.py:198–203`：账本数值检查只覆盖 S0 与合法替换行。 | T：`test_real_reader_positive_and_nan`（写出器形态的 H5，有效掩码内含 NaN）。<br>T：`test_nonfinite_rows_used_refused_unused_accepted`。<br>夹具 F15：写出器形态的目标含 NaN，结果 FAILED、标志 1。<br>替身里有一个不用的删除行为非有限，全部成功夹具都接受了它。 |
| 6 C 缓存实际字节与物理 ID | `inputs.py:139–152`：逐窗核对元数据（经 `load_window` 核 SHA）与 NPZ 字节的 SHA，以及元数据的 window / status / N / L（`L = max(N−14, 0)`）。<br>`inputs.py:169–176`：sidecar 的 slot 与候选 ID 等于元数据（含 null 填充），动作键逐个等于写出器自己的 `semantics.enumerate_actions`。 | T：`test_cache_payload_and_identity_tamper_refused`，三种篡改全部被拒：NPZ 改一个字节；元数据换一个物理 slot ID 并一致地重建索引；sidecar 换一份同长、已排序的不同候选表。 |
| 7 D 可观测性与演练的判定依赖每个输出 | `tests/obs_driver.py`：回执与独立的封闭字节模板比较（不调用生产写出器）；SEAL 记录逐字段核对；交接物摘要对独立读出的替身字节；以启动身份遍历整个运行根并按名尝试打开；核对进程与 fd 覆盖；核对夹具集合、结果类别与长度是否齐全；任何不符都使退出码非零。<br>`remote/s_rehearsal_compare.template.sh`：两张回执的完整键集，SEAL 的稳定字段与启动号、日期分开核对，不符即失败。 | 夹具 25/25 判定通过（F14 对在修正期望后重跑）。<br>演练比较退出码 0。 |
| 8 D 测生产入口 | `fitcore.py`（`fold_fit` 钩子）、`pdiff.py`（`pdiff_input` 钩子）只用于观察。 | T：`test_fold_training_fields_ignore_excluded_labels_at_production_boundary`——走生产的 `fold_scores` / `final_refit`。<br>T：`test_tied_scores_through_production_grid`——走真实网格，U 与率对手算。<br>T：`test_pdiff_input_tensor_initial_bytes_and_draws_independent`——20 列对夹具原值、标准化对独立公式、更新前初始参数字节对独立构造的网络、恰 3 批抽样对独立的均匀数与 CDF、恰 3,000 次更新。 |
| 9 D 可达性证据补全 | `tests/static_audit.py`：盘点全部部署的 Python 模块；`__main__` 启动守卫作为根；每个输出调用点必须落在声明的类别中，否则失败。<br>`tests/strace_audit.py`：经启动包装跟踪，另跟踪真实读取器分支。<br>`tests/strace_classify.py`：合并拆分的记录；跟踪 clone / dup2 后的 fd，核对每次 Python exec 时 fd 0–2 指向 `/dev/null`；exec、链接与重命名的端点必须精确；未声明或未解析即失败。<br>包装（`launch/blindfit_launch.sh:5–13`）：stderr 一开始就指向 `/dev/null`；准备失败只输出固定的一行 `refused`，退出码 2。<br>主机崩溃日志在 SIGSEGV 夹具前后各查一次。 | 静态审计：0 个未分类的调用点，禁止调用 0，可执行模块全部盘点到。<br>strace（入口经包装、读取器分支）：0 违规、0 未解析、0 未解析行。<br>夹具 F20：坏参数只输出 `refused`、退出码 2，不建任何文件。<br>F19：SIGSEGV 之后 `/var/crash` 没有新条目；`core_pattern` 交给 apport，而 `/var/log/apport.log` 本账号不可读。 |

**替身中的真实写出器形态清单**（生成器 `tests/standin_data.py` 的 `WRITER_SHAPES`，每项都有独立参照核对其处置）：

| 写出器 | 形态 | 入口的处置 |
|---|---|---|
| `cache_build` | 非可替换窗口的 slot ID 在 n_valid 之后用 null 填充 | sidecar 必须与元数据一致，null 照样比较 |
| `cache_build` | 只有 S0 的窗口（N=0：没有删除行，也没有替换行） | 动作枚举只含 S0 |
| `cache_build` | `L = max(N−14, 0)`；候选 ID 按 UTF-8 字节序排序 | 与元数据、评估表交叉核对 |
| `cache_build` | 逐窗元数据 JSON 与 NPZ，两者都在 `WINDOWS.jsonl` 里登记 SHA | 两者的 SHA 都核对 |
| `cache_build` | 头部的 H5 SHA 可为 null | 替身里为 null；真实头部里有该值，真实模式拿它对绑定的 H5 SHA |
| `cache_build` | `no_h5_record` / `t1_fail` 状态（不是评估窗口） | 每个评估窗口都必须是 cached，否则拒绝 |
| `cache_build`、`ledger` | 索引文件里追加的修复行（重复键） | 行数必须等于不同键的个数，否则拒绝 |
| `model_adapter`、`ledger` | FP32 输出不保证有限 | 只要求 S0 与合法替换行有限 |
| `features_v1` | 不可用的 H_cv 几何写成 NaN；非可替换行的 widx 为 −1 | PC.Dev 照常处理，二者都不进 F0 |
| 折表写出器 | 非 ASCII 的“未认证”分层键 | 折规则在分层内照常 |
| 折表写出器 | 只有一个录制的日 | 进 agg3 与权重的手算 |
| CL133 H5 写出器 | `center_gt_trajs` 为 (60, 4) float32（x y vx vy），掩码为 0/1，被掩帧为 0 | 查形状与掩码，前 30 帧 xy 有限才调评分器 |
| CL133 H5 写出器 | 有效掩码内出现 NaN | 定型的非有限停止，标志 1 |

**241 上的结果**（证据包 `evidence/evidence_v5r2.tgz` `79956958…`，可执行清单 `8bc12a07…`）：
- **单元测试 32/32 通过**（两个模块；h5py 真实读取器、POSIX 的 supervisor 与 worker 测试都在 241 上跑了）。
- **静态审计**：worker 可达 135 个函数、46 个调用点，supervisor 24 个函数、33 个调用点；未分类 0，禁止调用 0。
- **strace**：入口（经包装）与读取器两次跟踪均 0 违规、0 未解析、0 未解析行；两次 Python exec 时 fd 0–2 都指向 `/dev/null`。
- **可观测性夹具 25/25 通过**；选中结果涵盖有限、S 为 −∞、两臂 +∞ 弃权、N6-1se 未定义；成功夹具的交接物长度全部相同。
- **确定性演练（三个系统各两次，真实无标签输入 + 替身标签，时刻 60 s / 60 s）**：严格比较退出码 0；每系统两次都是 SUCCESS，交接物逐字节相同，键集相同，只有启动号与日期不同，SEAL 稳定字段相同。

| 系统 | 交接物 SHA-256（R1 = R2） | 长度 |
|---|---|---|
| 20261006 | `1a0ce68f8111168d6f81e186dca30cedec85f96781e47a19b99f015330f92cd3` | 236,889 |
| 20261007 | `1d71dd0b50946a5588f1e7783f525eb8fa9981344cee7f30392521f8b416cdcc` | 236,889 |
| 20261008 | `d7b043dff99c3931ad195d19ed33c1c0367f11410a0ab5cfd3a02467b1ebd1ee` | 236,889 |

**过程中发现并修正的问题（都不改数值）：**
1. **`EXDEV`（v5 首次部署）：**Python 的 `os.link` 在默认参数下调用 `link()`，对 `/proc/self/fd` 魔法链接失败。改为传入 `O_PATH` 目录描述符，走 `linkat(AT_SYMLINK_FOLLOW)`。对 0300 目录的目录 fsync 改为尽力而为；文件数据在成名之前已经 fsync。有缺陷的 v5 证据链被我停掉（只发 SIGTERM 给自己的进程），重新部署为 `v5r2`。
2. **strace 分类器漏项：**包装里的 `mkdir -p` 与库内的 `uname` 不在允许的 exec 名单里；`linkat` 以目录描述符给出的目的地、`mkdir -p` 的相对路径没有解析。修好后对同一份记录重新分类，结果见上。
3. **F14b 的期望写错：**驱动在 F14a 提交之后才判 F14b，此时 sealed 下理应有 F14a 的封存物。改正期望后，F14 对在同一代码的副本（清单相同）上重跑，通过。
4. **演练比较脚本：**整数与字符串键混用，`sort_keys` 报错，导致退出码 1；判定本身全部通过。改正后重跑，退出码 0。

**残余与规程：**
- **SUCCESS 已提交、封存物仍在 private：**若 supervisor 在“回执提交”与“pending → sealed 重命名”之间被杀（F18），SUCCESS 照样是定案，封存物留在 `private/pending_s<system>`。回收是一个人工步骤：在锁下把它改名为 `sealed/s<system>`，不读内容。这是审阅第 1 条“提交的 SUCCESS 即使缺封存物也是定案”的直接结果。
- **主机崩溃日志：**SIGSEGV 之后 `/var/crash` 没有新条目，但 apport 自己的日志本账号读不到，apport 记了什么无法从本账号确认。按 O2 只能在规程里写明。
- **真实运行建议的时刻参数：**`publish_delay_s` 10,800、`publish_period_s` 1,800、`max_runtime_s` 28,800；运行根为规范根；回执只在时刻网格上出现。

**SSH：**补充 02 用了 ssh_log #1047–#1154（与并行会话共用编号）。

## 0. 补充 01（2026-11-21，冻结候选 v4）

派发 `cl451_cl449_supplement/PROMPT_CL449_SUPPLEMENT_01.md`（`44133ccb…`，本机重算相符）。仍未读任何 dev 真值，未构造真值读取器，未用 workflow、子代理或多代理编排。下面第 1–11 节是原回报（v3），仍有效；凡与本节不同处，以本节与 v4 为准。

**冻结候选 v4（尚未冻结，等最终差异审阅）：**
- 代码清单摘要 `142d8a41f51e035b96a4a95950637a52e58c0f8073d6a90f62271e44e69dcf1e`（37 个可执行文件）；
- 部署包 `deploy/deploy_cl449_v4.tar` `495bc8f68a8c84705c3a9d28ab1bab3f39c714f4e00df319dbe9919bee930ffb`（45 个文件）；
- 逐文件 SHA：`deploy/SHA256SUMS_deploy_v4.txt`（`03439b8f…`）。

相对 v3，可执行文件只改了 `cl449/worker.py`（v4 `96dc7872…`）。冻结核心、supervisor、receipt、wire、fitcore、pdiff、seal、inputs、truth 均未动。

**对第 9 节的处置与落实：**

| 第 9 节 | 处置 | 落实 |
|---|---|---|
| 1 套用 / 分析代码哈希 | 在 7b 放行绑定里另行绑定，不进交接物 | 交接物身份记录仍写拟合入口自己的版本与哈希，保留“由无标签套用入口另行绑定”一句，另加一行 `apply_and_analysis_code: bound separately in the 7b release binding (CL449 supplement 01, item 1); not part of this fit`（只改解释元数据，交接物摘要因此与 v3 不同） |
| 2 封存时间戳在摘要外 | 照现做法 | 不变 |
| 3、4、5 | 接受 | 不变 |
| 8 重命名与去权限的次序 | 改代码 | 见下 |
| 9–15 | 接受；第 11 条 ctx 交叉核对不加 | 不变 |

**第 8 条的改动（`worker.py`）：**
1. **新次序：**
   1. 写 `SEAL.json`；
   2. 最后一次回读核对字节的摘要；
   3. `HANDOFF.bin`、`SEAL.json` 置 000，staging 目录置 0300（无读权限；保留写与进入，因为把目录移到另一个父目录要改写它的 `..`）；
   4. `rename(staging → sealed)`；
   5. sealed 目录置 000。

   strace 原始记录里的实际顺序：`chmod HANDOFF.bin 000` → `chmod SEAL.json 000` → `chmod staging 0300` → `rename` → `chmod sealed 000`（`evidence/evidence_v4/strace/strace.txt` 第 4450–4455 行）。sealed 下因此从不出现可读的内容。
2. **残余窗口：**只剩“重命名之后、SUCCESS 记录发出之前”被信号杀死。按处置写入入口的启动检查：sealed 目录存在时，只有当本运行根的 public 下有本系统的 SUCCESS 回执，才视为已封存并拒绝再次启动；否则视为未封存，不读、直接删除，再从头拟合。检查只读各回执的 `status` 与 `system` 两个字段。
3. **受控异常的处理：**重命名之后如果出现受控异常，worker 在退出前当场删除自己的 sealed 目录（它的回执不会是 SUCCESS）。
4. **另加一把锁（工程补充）：**每个系统、每个运行根一把排他锁（`private/lock_s<system>`，`flock` 非阻塞）。启动检查会删除未封存的残留，若没有锁，第二次并发启动会删掉第一次启动正在用的 staging；有了锁，第二次启动直接以 REFUSED 退出，不碰任何东西。
5. **规程补一条：**回执不是 SUCCESS（包括没有回执）的启动，其目录一律按未封存处理；下次启动由入口删除，人员不打开、不复制。

**证据（v4，241）：**
- **单元测试 23/23 通过**（`evidence/evidence_v4/unittest.log`）。新增两项：
  - `test_success_receipt_rule_and_lock`：FAILED / REFUSED / 他系统 SUCCESS / 无回执都不算，本系统 SUCCESS 才算；同一把锁第二次获取被拒。
  - `test_nonsuccess_sealed_dir_deleted_unread_then_resealed`：运行根里预置一个 000 权限、内容为陈旧字节的 sealed 目录和一张 FAILED 回执，入口在进程内完整跑一遍。它把陈旧目录删掉、重新封存，新封存的两个文件权限为 000，字节摘要等于新交接物的摘要；之后写入一张 SUCCESS 回执，再次启动在动任何东西之前被拒，封存目录保留。
- **可观测性夹具 17/17 通过**（原 13 个 + 4 个新的；`evidence/evidence_v4/fixtures/`、`fixtures_rerun/`）：

| 夹具 | 状态 | 回执时刻 − 启动 (s) | 要点 |
|---|---|---|---|
| F13 重命名后立即被杀（SIGKILL） | FAILED | 93.9 | sealed 下留有 `s20261006`（残余窗口）；回执与其他失败夹具同一模板，非有限标志 null |
| F13b 同一运行根重启 | SUCCESS | 93.6 | 0.51 s 时残留 sealed 目录被删除，92.8 s 重新出现；新封存的 `SEAL.json` 启动号为 F13b 自己的 |
| F14a 第一次启动 | SUCCESS | 94.7 | 与 F14b 同时在跑，正常完成 |
| F14b 并发的第二次启动 | REFUSED | 0.04 | 被锁拒绝，1 s 内出回执；F14a 的 staging 未受影响 |
| F08 / F08b（重跑） | FAILED / SUCCESS | 90.9 / 91.8 | 见下 |

**F08b 首轮的超时：**F08b 首轮回执在 102.7 s，超过 90 s 延迟加 8 s 余量。原因是我同时在跑演练，机器负载使这次拟合本身超过了 90 s 填充；发布按设计取约定时刻与自然结束中较晚的一个，所以是晚而不是早，不泄露结果，也不是代码缺陷。为使夹具确实展示填充效果，在演练结束、机器空闲后原样重跑 F08 / F08b，两项全部通过。其余 15 个首轮即通过。

**打开的替身封存物：**8 个成功夹具的交接物长度都是 236,889 字节，目录与两个文件权限都是 000，回执摘要等于文件摘要。选中结果与 v3 相同：有限门槛、S 为 −∞、两臂 +∞、N6-1se 未定义。
- **静态与动态可达性：**
  - worker 入口可达 126 个函数、45 个输出调用点（新增的锁与回执读取归“私有 / 输入”），supervisor 15 个函数、14 个调用点，禁止名单命中 0；
  - strace 未声明 0 项（`evidence/STRACE_CLASSIFIED_v4.json`）。
- **确定性演练（v4，真实无标签输入 + 替身标签，三个系统各启动两次）：**两次的交接物逐字节相同；回执只有 `launch_id`、`receipt_utc` 不同，状态均为 SUCCESS。证据：`evidence/evidence_v4/REHEARSAL_COMPARE.json`、`queue.log`；证据包 `evidence_v4.tgz` `51f1722a…`。

| 系统 | 绑定 | 交接物 SHA-256（R1 = R2） | R1 / R2 用时 |
|---|---|---|---|
| 20261006 | `84ef9d87…` | `bccba79f57014f9dcc33e9970bfa9c23e580280f5bc6e5d281f63ddba6cb5541` | 29.0 / 25.5 min |
| 20261007 | `f5640576…` | `002ed84b4d86fd18ae896aad9c8d54a4f098cce237af68ffcb27d57d2dae12c7` | 22.0 / 1.5 min |
| 20261008 | `3df2508d…` | `8dbead7c50b1f2a7b750cd063d6c1fb22e098f8c92709a2014b1ed5c55a41ea7` | 20.5 / 1.8 min |

两次 R2 很快，是因为紧跟 R1，12 GB 的 ledger 全在页缓存里。它们都是完整的成功启动：回执 SUCCESS，`n6_1se_m` 40，回退 0，摘要与 R1 逐位相同。v4 摘要与 v3 不同，原因只是身份元数据多了上面那一行。全部启动用最低的普通 I/O 优先级（`ionice -c2 -n7`），没有用 idle 类。

**SSH：**补充 01 用了 ssh_log #962–#999（与并行会话共用编号）。

## 1. 结论

1. **已实现**规格“To write”第 1 项（盲拟合进程 + 定型回执写出器），以及第 3 项中属于拟合入口的替身证据。冻结候选：
   - 代码清单摘要 `8e9aba89292e8dd81d796512dee942dfc7493a98acad8fd67664732ce1b21a24`（37 个可执行文件，含捆绑的冻结核心与启动包装）；
   - 部署包 `deploy/deploy_cl449_v3.tar` `7484bebced21445326da03ce8e2194265625c5169ec409c7d3884cd9da40b880`（45 个文件，逐文件 SHA 见 `deploy/SHA256SUMS_deploy_v3.txt`）。

   尚未冻结，等最终差异审阅。
2. **没有读任何 dev 真值、逐窗或逐日结果表、动作标签表或留出数据。** 未构造任何真值读取器；dev H5 与三个 unlock 文件从未打开；不需要在 `DEV_TRUTH_ACCESS_LOG.md` 追加条目。替身标签全部由 `cl449/truth.py` 合成。
3. **入口在缺少放行文件时、于构造真值读取器之前拒绝：**
   - 单元测试 `test_real_mode_without_release_refuses_before_truth`（241）：`check_split`、`H5Truth`、`RealTruth` 调用 0 次，阶段仍为 pre；
   - 夹具 F11 经真实启动包装返回 REFUSED，1 s 内出回执。
4. **确定性演练通过。** 同一份 v3 代码、真实无标签输入、同一绑定、替身标签（族 A、种子 1），三个系统各启动两次（R1、R2）。两次封存的交接物逐字节相同；两张回执只有 `launch_id`、`receipt_utc` 两个字段不同。
5. **规格第 8 节属于拟合入口的各行全部通过**（第 3 节表）。可观测性 13 个夹具在 v3 上全部逐字节通过：
   - 成功：有限门槛、选中 −∞、选中 +∞ 弃权、N6-1se 未定义、库告警；
   - 失败：受控失败、库异常、写到一半被杀 + 重启、非有限、超时被杀；
   - 两种拒绝。
6. **静态可达性：**
   - worker 入口可达 124 个函数、41 个输出调用点；supervisor 入口 15 个函数、14 个调用点。全部归入“私有封存物”“定型回执”或声明过的非输出类。
   - 旧驱动、Reporter、`train` / `predict` / `nested` / `final_policy` 不可达。
   - strace 动态审计 0 项未声明。
7. **冻结核心零修改。** 捆绑的 25 个冻结文件与 241 上部署原件 `cmp` 逐字节相同，SHA 与规格源登记一致（`evidence/FROZEN_CMP_241.txt`）。
8. **过程中修过一个自己代码的缺陷（v2 → v3）。** supervisor 把启动时刻截断到整秒，失败回执最多可能比约定的发布时刻早 1 s（v2 夹具 F08 / F09 / F10 发现）。改为向上取整后，v3 全部通过；确定性演练在 v3 上做。
9. **停下报告的事项：无。** 规格与冻结文本 / 代码无冲突，没有会改变封存数值的空缺，冻结核心无需改动。未解决事项见第 9 节；其中 9.1（交接物身份要求的 apply / analysis 代码哈希此时尚不存在）需要审查方在真实拟合前定先后。
10. **本回报与回复中没有任何由真实 dev 标签算出的数。** 出现的数只有无标签计数、哈希、替身标签上的数。

## 2. 规格第 2、5 节逐步 → 实现 → 替身证据

“模块”指 `code/cl449/` 下的文件；冻结核心按原名（`K9` = `cl259_core`，`PC` = 部署的 CL224 v1.2 `cl162/core.py`）。证据列里 `T:` 是 `tests/test_cl449.py` 的测试名，`F:` 是可观测性夹具，`R:` 是真实输入上的确定性演练。

| 规格条目 | 实现（模块 · 函数 → 调用的冻结函数） | 替身证据 |
|---|---|---|
| 1 输入与身份：ledger HEADER / LEDGER.jsonl、cache HEADER / WINDOWS.jsonl、features MANIFEST 与实际打开的 7 个文件、folds.csv，逐项 SHA；ckpt 文件名与 SHA 对 ledger 头的 model 身份；tools_sha256 三方一致；cache 头字节哈希与 ledger 内嵌的规范 JSON 哈希分开比 | `inputs.LabelFree.__init__`；`tests/make_binding.py` 写绑定前逐项比对规格第 1 节的值 | R（三系统各两次，全部通过才进入真值阶段）；T:`test_fold_rule_counts_and_refusal` |
| 1 折：分层内按 `SHA256('selector-fold-v1|'+vehicle_day)` 排序、0–4 循环；与评估表一致；登记的 P:51 计数 | `inputs.check_folds`、`inputs.fold_counts`；绑定的 `expected_fold_counts` 不符即拒绝 | T:`test_real_registered_fold_counts`（241 上真实无标签表：天 10/9/9/7/5，录制 47/34/27/23/15，窗口 940/680/540/455/300，可替换 685/592/475/441/262）；T:`test_recording_cannot_straddle_days` |
| 2.1 公共索引：S0 概率 float64 首个最大、前 30 点 xy；E = Y₀ − y；30 个评分帧全有效否则停；S0 与交换行按槽 1–14、候选 ID UTF-8 字节序核对；非可替换窗口留在分母里 | 无标签部分 `inputs.LabelFree`（`C.top1_xy`、`Q.s0_summary`、每个分片 `L.load_shard` 验 SHA、动作键顺序与 `index_oi` 逐行相等、候选 ID 字节序、S0 唯一且居首、非可替换窗口无交换）；真值部分 `worker.run`（每窗一次 get，`E = Y0 − y`，掩码不全有效即停） | R；F01–F05 |
| 2.1 原生 J（P_diff 目标）：`scoring.py` 的 S0 路径 → `ego_scorer.multimodal_metrics`：首个最大模态、float64 二维欧氏距离、`1000·fsum/30` | `worker.run` 中 `ES.multimodal_metrics(TS0[k], PS0[k], gt, m30)['top1_ade']`，`ES` 由 `SC.load_ego_scorer` 按 SHA 载入 | R |
| 2.2 校准表 C[B]：支持集 = 折在 B 外的可替换窗口；P10 九个等窗口权线性十分位、`searchsorted(right)`；P3 切点 0.5 / 5、等号入上层；同支持集逐时刻逐坐标中位数；`build_prior` 只取切点 / 层 / 占用，三级均值不用 | `fitcore.Calib`（`P.build_prior` ×2、`Q.stratum_median`） | T:`test_handcheck_median_cuts_axis_ridge`（手算十分位、等号入上层、P3 边界、中位数） |
| 2.2 回退与计数：P10 查不到用 P3；每个系统按实际查过的不同（表键，窗口）对各计一次，重复使用不重计，不额外探查；两级都空在赋值之前停 | `fitcore.Lookups.get`（memo；`misses`；双空 → `FitStop`，memo 不写入） | T:`test_forced_p10_fallback_and_double_empty_stop`（强制 P10 空层：计 1 次、再查不重计、值 = 手算 P3 中位数；双空即停且未赋值；无支持集即停） |
| 2.3 第 k 折：K={k}；训练行 h（折 j≠k）的残差 E − C[K∪{j}]，评估行 E − C[K]（`resid_key`）；岭在 K 外可替换行上按公共索引顺序拟合（mu、ddof=0 sd、keep、safe_sd、ybar、β）；N6 轴与幅度在同一批行上、按 K 的 P10 切点分组 | `fitcore.FitData.residuals`（`Z.resid_key`）、`fitcore.ridge`（`Q.Ridge`）、`fitcore.fold_scores`（`K9.n6_fit`、`K9.n6_lookup`） | T:`test_labels_of_excluded_folds_do_not_move_fitted_fields`（只改被排除折的标签：C[{k}]、C[{k,j}]、岭、评估行的 r̂、N6 轴逐位不变；C[{j}]、C[∅] 与评估行的实现贡献随之改变）；T:`test_handcheck_median_cuts_axis_ridge`（SVD 轴、符号、尺度、幅度、岭闭式解与常数列） |
| 2.4 N6：p = ⟨r̂,V⟩（float64）；占用层、p 有限且非零、得分 |p| 有限且严格大于 τ；次正规 p 保留；±0 弃权；修正 (κb/1000)·sign(p)·V；`corr_gain` | `fitcore.n6_gate`（`K9.n6_corr` 之后加有限合取，再 `K9.gate_nan`），`Q.corr_gain` | T:`test_n6_gate_signed_zero_subnormal_nonfinite_missing_axis` |
| 2.5 S：同一 α 网格，λ ∈ 8 值；先验 λr̂、`pick_dhat(..., (None,))` 账本顺序首个最大；选择期的实现增量用伪目标 Y₀ − R[K,w]（`window_realized`） | `fitcore.fold_scores` 的 S 循环（`K9.prior_stack`、`K9.pick_dhat`、`K9.window_realized`） | T:`test_s_first_best_swap_and_strict_gate` |
| 2.6 合并后选：每个设置把五折留出得分各取一次；12 行门槛（+∞、ρ 十档的 7 型分位、ρ=1 → −∞、0）；单元素、无有限得分 → 全 +∞；重复门槛保留原行号；`agg3` 全部评估窗口；420 / 480 行；容差 10⁻⁶；N6：小 κ、大 α、低率、小行号；S：小 λ、大 α、低率、小行号 | `fitcore.pooled_table`（`Z.grid_candidates` → `PC.grid_thresholds`、`PC.agg3`，keep = 全部窗口）、`fitcore.select`（`K9.select_step` / `K9.select_s`） | T:`test_grid_singleton_empty_duplicates`、T:`test_selection_tolerance_and_tie_orders`；F02（S 选中 −∞）、F03（两臂选中 +∞ 弃权行） |
| 2.7 N6-1se：选中行的同一份零扩展窗口增量；录制均值、日均值（fsum）、按日序号升序的连续 float64 向量；m≥2 时 `float(np.std(ddof=1)/sqrt(m))`；同 (α*,κ*) 的 12 行里 U ≥ U*−SE（等号入选、不加容差，U* 取选中行自己的），再取最低率、最小行号；m<2 记未定义 | `fitcore.n6_1se`（先用 `PC.agg3` 重算选中行增量并要求与表中 U 逐位相等，再取 `day_values`） | T:`test_n6_1se_hand_cases`（m=1 未定义；m=2：SE=1，恰等于 U*−SE 的行入选、低一个 ulp 的行落选；零方差 SE=0）；F04（经入口走未定义分支） |
| 2.7 M1 / M2 | 只记引用：`m1.ref_n6_*`、`m2.ref_n6_*` = 选中 N6 行的行号与 τ | T:`test_two_alpha_bindings_and_inheritance` |
| 2.8 K=∅ 终拟合：C[∅] 用 40 天全部可替换行；残差行 E − C[{j}]；N6、S 各按自己的 α* 重拟岭，N6 轴在全 dev P10 切点下；τ 与行号原样移交，不在 dev 上跑终模型 | `fitcore.final_refit`；τ、行号只从私有候选表取 | T:`test_labels_of_excluded_folds_do_not_move_fitted_fields`（C[∅] 随所有折变化）；终残差的查表全部命中 2.3 时的 {j} 查表（计数不增） |
| 5 P_diff 行与列：可替换窗口按 UTF-8 窗口 ID 排序；F0 前 20 列（18 个 CTX + N/100 + L/100） | `worker.run`：`X20 = F0[:, :20]`；`inputs.LabelFree.f0_names` | T:`test_rows_columns_weights_mask` |
| 5 权重：1/(该日评估录制数 × 该录制评估窗口数)，分母在全部评估窗口上算，保留行一次 fsum 归一；总和为 0 即停 | `pdiff.shares`（`dev.win_share`） | T:`test_agg3_and_pdiff_shares_by_hand`（含一个不可替换的零窗口） |
| 5 标准化：整表加权总体均值与 SD、SD<10⁻⁶ 掩码、截断 ±10、掩码列置 0、FP32 | `PC.Standardizer.fit / transform` | T:`test_rows_columns_weights_mask`（常数列被掩码且变换后全 0） |
| 5 单次拟合：`derived_seed(s,5,5)=100s+55`；`stream_seeds` 两条独立流；`setup_torch`；`make_net` 在 CPU 上初始化后再上设备；每步 8,192 行有放回加权抽样；普通批 MSE；AdamW 常数参数；不裁剪；恰 3,000 次更新后取状态；无评估调用 | `pdiff.fit`（`PC.setup_torch`、`PC.make_net`、`PC.stream_seeds`、`PC.weighted_draw`；无 `train`、`predict`、`nested`、`final_policy`） | T:`test_streams_updates_no_evaluation_and_determinism`（种子 2026100655；前 3 批抽样与独立的 `PCG64(SeedSequence([seed,2]))` 逐位相同；`AdamW.step` 恰 3,000 次；`Module.eval` 0 次；两次拟合状态逐位相同、FP32） |

## 3. 规格第 8 节各行的通过证据（属于拟合入口的部分）

| 第 8 节行 | 证据 | 结果 |
|---|---|---|
| 人口与权重：折计数对登记数；一条录制不跨日 / 折；不等大录制与一个不可替换零窗口上手算 agg3 与 P_diff 归一份额 | T:`test_real_registered_fold_counts`（241 真实无标签表）；入口每次启动核对 `expected_fold_counts`（演练回执 `[[10,47,940,685],[9,34,680,592],[9,27,540,475],[7,23,455,441],[5,15,300,262]]`）；T:`test_recording_cannot_straddle_days`；T:`test_agg3_and_pdiff_shares_by_hand` | 通过 |
| 排除集与终态：只改被排除折的标签，拟合物不变（{k}、{k,j}、∅、{j}）；手算中位数、切点、主轴、岭；强制 P10 回退与双空即停 | T:`test_labels_of_excluded_folds_do_not_move_fitted_fields`；T:`test_handcheck_median_cuts_axis_ridge`；T:`test_forced_p10_fallback_and_double_empty_stop` | 通过 |
| 选择与序列化（项目见表下） | T:`test_s_first_best_swap_and_strict_gate`；T:`test_n6_gate_signed_zero_subnormal_nonfinite_missing_axis`；T:`test_grid_singleton_empty_duplicates`；T:`test_selection_tolerance_and_tie_orders`；T:`test_n6_1se_hand_cases`；T:`test_serialization_infinities_nulls_and_digest_scope`；T:`test_two_alpha_bindings_and_inheritance`；入口每次封存前在进程内回读核对（`seal.verify`） | 通过 |
| 单网络：字节序、20 列、整表加权与常数掩码、两条独立随机流、恰 3,000 次更新、单一最终状态、无评估调用 | T:`test_rows_columns_weights_mask`；T:`test_streams_updates_no_evaluation_and_determinism` | 通过（M1/M2 掩码、供体、配额、分位等属于套用入口，不在本任务） |
| 可观测性：成功、N6-1se 未定义、受控失败、库告警 / 异常、写到一半；每个可读字节、文件及长度对预先声明的期望；有限门槛与选中弃权夹具上的长度、存在性、发布时刻 | 第 5 节 | 13/13 通过 |

“选择与序列化”一行覆盖的项目：
- 首个最佳交换；严格门；±0；缺轴；次正规与非有限投影；单元素与空网格；重复门槛；10⁻⁶ 平手；两套 α；数值 τ 原样移交。
- N6-1se 在 m=1、m=2、零方差、恰等于 U*−SE 时的手算。
- 回读与实际选中行和拟合值比对；摘要覆盖二进制与解释元数据。

其中 `test_serialization_infinities_nulls_and_digest_scope` 具体验证：±∞ 原样移交；重复门槛保留不同行号；未定义记录的 null 字段；改一个元数据字节摘要即变；存错的 τ 被回读捉到。

全部 21 个单元测试本机通过，241 上 v1、v2、v3 三次通过（v3：`evidence/evidence_v3/unittest.log`，64 s）。

## 4. 确定性演练（真实无标签输入 + 替身标签，v3）

**绑定**由 `tests/make_binding.py` 写出。写之前逐项对照规格第 1 节的值，不符就不写：features MANIFEST、7 个实际打开的特征文件、folds.csv、cache 头字节 / WINDOWS / 规范 JSON、ledger 头与索引、ckpt 文件名与 SHA、tools_sha256。三个绑定：s20261006 `53d26d55…`、s20261007 `c62884ce…`、s20261008 `67abc13a…`（publish_delay 60 s、max_runtime 4 h、cuda:0）。逐个顺序启动，`nice 19` + `ionice -c2 -n7`。

| 系统 | R1 交接物 SHA-256（= R2） | 长度 | 回执里不同的字段 | R1 / R2 用时 |
|---|---|---|---|---|
| 20261006 | `ce4b9642df6a7c9213b3c638b4a17598964fa74ea950cec244fa9307ce51a605` | 236,889 | `launch_id`, `receipt_utc` | 38.0 / 28.6 min |
| 20261007 | `70e8b4c1ebde93057de793b9b07dc43a73c770dc9c59b765e80f183c47ca5381` | 236,889 | `launch_id`, `receipt_utc` | 34.5 / 7.4 min |
| 20261008 | `98f3716eed27c09cf5e9fa2d40cef057c92b0c6db97c1befcf45ef479be1afe6` | 236,889 | `launch_id`, `receipt_utc` | 11.2 / 9.0 min |

- **逐字节相同：**R1 与 R2 的交接物文件逐字节相同（打开的是替身封存物，只做字节比较），回执里的摘要等于文件摘要。
- **其余字段全同：**六张回执的状态均为 SUCCESS，`nonfinite_flag` 0，`p10_to_p3_fallbacks` 0，`n6_1se_m` 40，代码清单 `8e9aba89…`，输入摘要等于规格值。
- **这些值与标签无关：**回退次数 0、m=40 是在真实无标签结构上得到的。m 只取决于结构（40 天）；回退次数只取决于 v₀ 分布，也是无标签量。
- **用时差别**主要来自页缓存（R2 紧跟 R1）。

全部比较见 `evidence/evidence_v3/REHEARSAL_COMPARE.json`、`queue.log`。

## 5. 可观测性夹具（v3，`tests/obs_driver.py`）

**设置：**全部经实际启动包装 `launch/blindfit_launch.sh` 启动，合成替身输入（147 窗、15 天），publish_delay 90 s。期望在运行前写死在驱动里（`FIXTURES`）。

**记录：**驱动以操作者身份每 0.5 s 记录一次：
- public 树（文件名与长度）；
- sealed 根目录列表；
- 对 private 根的列表尝试；
- 命令行含本次启动号的进程，及其全部 fd 目标。

结束后保存包装的 stdout / stderr 字节、回执字节与全部时刻。

**回执比较：**按声明的状态、驱动独立计算的代码 / 绑定 / 输入摘要、绑定的折计数，重建期望回执，再逐字节比较。只有允许的字段取自回执本身，并经写出器类型检查：回退次数、m、交接物摘要、回执时刻。

| 夹具 | 状态 | 非有限标志 | 回执时刻 − 启动 (s) | 其余检查 |
|---|---|---|---|---|
| F01 有限门槛 | SUCCESS | 0 | 95.2 | 全部通过 |
| F02 S 选中 −∞ | SUCCESS | 0 | 93.8 | 全部通过 |
| F03 两臂选中 +∞（弃权行） | SUCCESS | 0 | 95.0 | 全部通过 |
| F04 N6-1se 未定义（m=1） | SUCCESS | 0 | 95.0 | 全部通过 |
| F05 库告警（print、warnings、numpy 除零、fd1 / fd2 直接写、logging） | SUCCESS | 0 | 94.8 | 全部通过 |
| F06 受控失败 | FAILED | null | 91.0 | 全部通过 |
| F07 库异常（`LinAlgError`，先发同上全部噪声） | FAILED | null | 91.1 | 全部通过 |
| F08 写到一半自杀（SIGKILL） | FAILED | null | 90.3 | 全部通过；未封存的 staging 按固定名存在 |
| F08b 同一运行根重启 | SUCCESS | 0 | 92.2 | 全部通过；staging 已被删除（未读），封存成功 |
| F09 非有限 | FAILED | 1 | 90.8 | 全部通过 |
| F10 超过 max_runtime 被 supervisor 杀 | FAILED | null | 91.0 | 全部通过 |
| F11 real 模式无放行文件 | REFUSED | null | 0.04 | 全部通过 |
| F12 已有封存物再启动 | REFUSED | null | 0.43 | 全部通过 |

**每个夹具都满足：**
- 包装 stdout 恰为 `launched <启动号>\n`，stderr 为空；
- supervisor 与 worker 的 fd 0/1/2 都指向 `/dev/null`（worker 另有 fd 3 = `/dev/null`、fd 4 = 管道）；
- private 根不可列出（PermissionError）；
- public 下除 `RECEIPT.json` 外，只出现过声明的临时名 `.RECEIPT.json.tmp`；
- 非拒绝状态的回执与封存目录都不早于 90 s 出现；失败夹具的 sealed 下为空；
- 回执逐字节等于期望。

回执长度只随启动号长度和允许字段变化（1,036–1,166 字节）。

**打开替身封存物的核对**（仅因是替身标签才做）：
- F01、F05、F08b：N6 τ 有限（行 7），S τ 有限（行 6）；
- F02：S τ = −∞（行 11）；
- F03：N6 与 S τ = +∞（行 1）；
- F04：N6-1se 未定义，m=1。

六个交接物长度都是 236,889 字节，目录与两个文件权限都是 000，回执摘要等于文件摘要。也就是说，结果的不同（有限 / ±∞ / 弃权 / 未定义）在进程外只体现在允许字段里。

## 6. 静态与动态可达性

工具：`tests/static_audit.py`、`tests/strace_audit.py`、`tests/strace_classify.py`。

**导入期副作用。**在全部 37 个可执行模块里，除 import / def / class / 文档串 / 字面量赋值 / assert / `__main__` 守卫以外的顶层语句只有两类：
- 常量构造：`frozenset`、`re.compile`、`np.arange`、`np.stack`、列表推导、`struct.calcsize`；
- worker / supervisor 的 `sys.path` 设置。

worker 与 supervisor 的输出重定向都在 `__main__` 守卫内，作为第一条语句执行。完整清单见 `evidence/evidence_v3/STATIC_AUDIT.json`。

**调用图。**从 `worker.main` 与 `supervisor.main` 出发，经各模块的导入别名解析；以参数传入的模块对象，按调用点固定的身份解析；触及的类，取其全部方法。worker 可达 124 个函数，其中冻结函数只有：
- `cl131`：`load_shard`、`_ledger_rows`、`cache_index`、`load_window`、`check_split`、`sha256_file`、`tools_sha256`、`load_ego_scorer`、`H5Truth`（仅 real 模式）；
- `cl162.core`：`Dev`、`agg3`、`grid_thresholds`、`quantile7`、`Standardizer`、`Config`、`setup_torch`、`make_net`、`derived_seed`、`stream_seeds`、`weighted_draw`；
- CL240–CL259 冻结核心里第 2 节点名的函数。

禁止名单命中 0 次（`load_env`、`Reporter`、`train`、`fit_and_score`、`nested`、`final_policy`、`predict`、`candidate_table`、`select_candidate`、`save_arrays`、`run_pipeline`、`score_ledger` 等）。

**输出调用点归类**（worker 41 个、supervisor 14 个）：

| 调用 | 去向 |
|---|---|
| 读：`open('rb'/'r')`、`h5py.File`（real 模式，只读） | 输入（绑定、放行、unlock、特征、折、ledger、cache 索引、H5） |
| `seal.write_file`、`os.makedirs(staging)`、`os.rename(staging→sealed)`、`os.chmod(...,0)`、`os.fsync` | 私有封存物 |
| `shutil.rmtree`、`os.makedirs(home/tmp)` | 私有（未封存残留不读即删；worker 的 HOME / TMPDIR） |
| `os.write(wfd, 记录)` | 定型回执（唯一跨进程的定长记录 → supervisor → `receipt.build`） |
| supervisor：`open('wb')` 临时名 + `os.rename` → `RECEIPT.json`；`os.mkdir(public/启动号)`、`makedirs(private, sealed)`、`chmod(private,0o300)`、`os.pipe`、`subprocess.Popen` | 定型回执 / 进程边界 |
| `print`、`warnings.warn`、`logging`、`os.write(1/2)`、`os.kill(self, SIGKILL)` | 只在替身夹具的 `noise()` / `partial_write` 钩子里；落到 `/dev/null` 或终止进程（F05 / F07 / F08 验证） |

**strace -f**：对象是实际的 supervisor + worker，跑一个替身成功夹具，结果见 `evidence/STRACE_CLASSIFIED_v3.json`。未声明 0 项。
- **写打开只到：**
  - private：staging 的两个文件；TMPDIR 里 Python tempdir 的写入探测文件（随即删除）；torch inductor 在 TMPDIR 建的空目录；
  - sealed：重命名与去权限；
  - public/启动号：临时名 → 回执；
  - `/dev/null` 与 NVIDIA 设备节点。
- **其余：**
  - CUDA/torch 运行时写线程名（`/proc/self/task/<tid>/comm`，不是文件）；
  - 套接字只有 AF_UNIX，无网络：CUDA 驱动探测 MPS 控制套接字 `/tmp/nvidia-mps/control`（不存在，ENOENT；没有启动或触碰 MPS 服务）；NSS 用户名查询（nscd 不存在；systemd userdb）；
  - execve 只有两次，都是绑定的解释器；
  - 没有 `.pyc` 写入（`-B`）。

## 7. 对冻结核心“零修改”的字节比较

记录：`evidence/FROZEN_CMP_241.txt`（ssh_log #916），25/25 IDENTICAL。

| 捆绑目录 | 文件数 | 对照的 241 部署原件 |
|---|---|---|
| `frozen/cl259/` | 8（cl240 / 243 / 244 / 245 / 247 / 248 / 253 / 259_core） | `cl259_dirprior/v1/` |
| `frozen/cl162v12/cl162/` | 3 | `policy_pipeline_v1_2_cl224/supp01/code/cl162/` |
| `frozen/cl131/cl131/` | 12 | `formal_s20261007/code/cl131/` |
| `frozen/scorer/` | 2 | `.../inputs/scorer/` |

- SHA 与规格源登记一致（`cl247_core.py` 不在规格登记里，与 CL259 冻结记录的 `4234d407…` 一致）。
- `cl131` 包的 `tools_sha256` = `914a27ae…`，与三个 ledger 头一致；入口每次启动都核对。
- 冻结的 `cl131/common.py` 本身是 CRLF 行尾，原样保留。

## 8. 建议绑定的运行环境

照历史 G_direct 正式运行的环境。它现在在 241 上可行，演练与夹具都在这个环境里做：

- **软件：**241，Python 3.10.22（`unitraj_cu128` 环境），numpy 2.2.6，torch 2.11.0+cu128，CUDA 12.8。
- **P_diff：**`cuda:0`（`CUDA_VISIBLE_DEVICES=0`，NVIDIA GeForce RTX 5090），`CUBLAS_WORKSPACE_CONFIG=:4096:8`，4 线程（OMP / MKL / OPENBLAS 同为 4），`setup_torch` 的确定性设置。GPU 虽挤，但 P_diff 网络很小，显存占用远小于 1 GB；演练期间 GPU0 利用率 97–100% 时也正常完成。
- **进程：**`nice 19`、`ionice -c2 -n7`，核心转储 0，umask 077；worker 的 HOME / TMPDIR 指向运行根下的私有目录。
- **真实拟合建议：**`publish_delay_s` = 10,800（3 h，是演练最长单次 38 min 的数倍，使发布时刻与结果无关）；`max_runtime_s` = 28,800（8 h）。三个系统按种子顺序各启动一次。

**封存边界如何满足 O2 裁定**（进程边界、封存后去读权限、摘要推送时间戳、不设账号隔离）：
- 拟合与核对在同一进程内完成；进程外只有回执（白名单字段）与退出状态。
- 封存目录与文件权限 000；private 根 0300（不可列出）。
- 交接物摘要写在回执里，供推送外部时间戳。

单账号主机上，这不能在操作系统层面阻止同一身份的人员打开，只能靠规程：留出读取前不 chmod、不列 private、运行期间不用 top / nvidia-smi / ps 观察 worker。CPU/GPU 活动与进程存在时刻在进程外可见，是这一安排的残余（见 9.6）。

## 9. 设计决定与未解决事项

**需要审查方定的：**

1. **交接物身份里的 apply / analysis 代码哈希。**规格第 3 节要求写入“version and hashes of fit, apply, analysis… code”，但套用入口（To write 第 2 项）与分析代码现在还不存在。如果真实拟合先于它们冻结，交接物就无法包含其哈希。两种选择：先冻结套用 / 分析代码，再做真实拟合；或在放行记录 / 7b 绑定里另行绑定。当前交接物写的是 `first_round_references: bound separately by the label-free apply entry`。
2. **封存时间戳放在摘要之外。**规格第 3 节把 seal timestamp 列在身份记录里；裁定又要求两次启动的“全部输出摘要逐位相同”。时间戳一旦放进被摘要的字节，就不可能逐位相同。现在的做法：
   - `HANDOFF.bin` 是被核对、被摘要的全部字节（含解释元数据），不含时间；
   - 同一封存目录里的 `SEAL.json` 记交接物摘要、入口版本、启动号与 UTC 封存时刻；
   - 回执带 `receipt_utc`。

   若审查方要求时间戳在摘要内，确定性演练就只能比较去掉时间后的内容。
3. **回执里白名单之外的字段：**`schema`、`entry_version`、`system`（三个常量）、`launch_id`（操作者给定）、`receipt_utc`（规格第 3 节要求“dated receipt”；发布时刻已对齐到约定的延迟）。若要严格只留派发第 4 条列出的字段，可以删掉。
4. **失败时的编码比规格允许的更严：**
   - REFUSED / FAILED 时，折计数、回退次数、m、交接物摘要、H5 摘要一律 null。不报部分值，避免由“哪些字段存在”推出失败阶段。
   - 非有限标志只在 worker 自己因非有限停下时为 1，其余失败一律 null，使“信号 / 被杀”与“受控异常”不可区分。
5. **REFUSED 与 FAILED 的区分。**REFUSED 只表示在构造任何真值读取器之前停下：没有读标签，回执立即发出、不延迟。真值阶段一旦开始（real 模式从 `check_split` 之前一步算起），任何停止都记 FAILED，并延迟到约定时刻发布。这一位信息是 O4 情形 (a)（未读标签前失败，重试即首次拟合）和访问记账所需。

**残余（已在规程里写明，不改数值）：**

6. **运行时信号在进程外可见：**worker / supervisor 的进程存在、CPU / GPU 利用率、线程名（固定库名）。受控失败时 worker 也睡到约定时刻才退出，但被信号杀死时无法延时。靠规程不观察。
7. **系统日志：**异常退出时，系统层面（apport）可能对 SIGSEGV 记日志。核心转储已关（RLIMIT_CORE=0）。演练与夹具中未出现。
8. **重命名与去权限之间被杀：**已按补充 01 处置（见第 0 节）。现在先去读权限再重命名；剩下的“重命名后、SUCCESS 记录前被杀”由启动检查处理：没有 SUCCESS 回执的 sealed 目录不读即删。

**其他工程决定（不改变任何封存数）：**

9. **N6-1se 未定义分支：**在成功的 nuPlan 拟合里不可能出现（m 恒为 40）。F04 用只在替身绑定里允许的钩子 `force_1se_undefined` 走这一分支，以比较可观测字节；real 绑定不允许任何夹具键。
10. **`x_oi.npy` 不打开、不哈希**（1.46 GB，本入口不用）。调用 `PC.Dev(verify=False, load_x=False)` 之前，逐个把它实际打开的 7 个文件对照 MANIFEST 与绑定核对。
11. **未做 ctx 交叉核对：**`cl245_run.features` 里有一项“特征表 ctx 速度 / 路程对 cache 重算”的核对，需读 2.2 GB cache 窗口文件，这里没有做。F0 数值直接取自哈希绑定的特征表，列与运算和冻结路径相同；CL245 / 253 / 259 已在同一组字节上做过该核对。审查方要求的话可以加，只会多一个停止条件。
12. **规格第 1 节的“Full recordings file SHA `8998cbaa…`”**只作为绑定字面量写入身份，不打开（不知道路径，属来源记录）。
13. **P_diff 训练表身份只含无标签部分：**窗口 ID 序列、归一权重、20 列输入的摘要。不含目标向量的摘要，避免交接物里出现由标签算出的东西。
14. **回退计数的范围**（启动前绑定）：
    - 每个系统对所有实际查过的不同（表键，窗口）对，各计一次 P10 未命中。
    - 表键为 {k}（第 k 折可替换评估窗口）与 {k,j}（第 j 折可替换训练窗口）。终拟合残差对 {j} 的查表全部是已有结果的复用。
    - 不可替换窗口不需查表，也不查。
    - 失败时报 null。
15. **真实模式的顺序：**放行文件 → unlock 哈希 → `check_split` → H5 字节哈希（在授权访问内）→ `H5Truth`。每窗一次 get（共 2,915 次），只读 `center_gt_trajs` / `center_gt_trajs_mask`。访问日志条目、O3 与 CL286 的协调、放行文件的签发，都是真实拟合派发的事，本任务未做。

## 10. 访问过的路径与声明

**241（读，全部无标签）：**
- `policy_pipeline_v1_0/features/`：MANIFEST、eval_windows、windows_index、index_oi、hcv_m_o、hcv_m_i、x_o、columns_v1_0。另外读过 `hcv_windows.csv` 开头 400 字节；`x_oi.npy` 只用 `ls` 看过大小。
- `formal_s2026100{6,7,8}/ledger/`：HEADER、LEDGER.jsonl、全部分片（勘察时只读了 s20261006 的 61 个分片的键）。
- `formal_s20261007/cache_v2/`：HEADER、WINDOWS.jsonl（另 `du`）。
- `policy_pipeline_v1_2_cl224/supp01/code/`：cl162 源文件、`inputs/folds.csv`、`inputs/scorer/*`。
- 比较用：`formal_s20261007/code/cl131/*`、`cl259_dirprior/v1/*`。
- `find` 列出过 `policy_features_v0_1/out/folds.csv` 的路径。

**241（写）：**只在 `/home/thsxw/cl131/cl449_blindfit/` 下（v1、v2、v3、tests_out、evidence_v2/v3、rehearsal_v3），以及单元测试的 `/tmp/cl449_test_*`。没有 kill 或改动任何别人的进程，没有用 sudo，没有碰 MPS 服务，没有复制大型数据集。

**本机：**读规格、裁定、冻结源文件；写只在 `cl449_heldout_blind_fit_entry/` 与 ssh_log 目录。

**SSH：**ssh_log #876–#955（与并行会话共用编号）。11-21 02:2x 起，241 连续 3 次连接超时（#936、#940、#943），按规则之后每小时至多试一次；10:46 恢复（#944）。期间 241 上分离运行的任务不受影响，均已完成。

**声明：**本任务没有读任何 dev 真值、逐窗或逐日结果、动作标签或留出数据；没有构造真值读取器；没有打开 dev H5 或任何 unlock 文件。

## 11. 文件

- `code/cl449/`：入口。
- `code/frozen/`：捆绑的冻结核心，逐字节原件。
- `code/launch/blindfit_launch.sh`：启动包装。
- `code/tests/`：单元测试、替身数据生成、可观测性驱动、静态 / strace 审计、绑定生成。
- `deploy/deploy_cl449_v3.tar`、`deploy/SHA256SUMS_deploy_v3.txt`：部署包与逐文件 SHA。
- `evidence/evidence_v3/`：241 证据包（`evidence_v3.tgz` `25581d18…`）；另有 `evidence/STRACE_CLASSIFIED_v3.json`、`evidence/FROZEN_CMP_241.txt`。
- `remote/`：发往 241 的全部脚本。
