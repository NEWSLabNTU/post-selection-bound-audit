# WALK_PLANTED_SIGNAL_20261128：植入信号对照真实运行的逐步走查（冻结补充说明 05 之前）

级别 3 - 写错的代价是冻结的条文在真实运行时走不通，或某一步失败时用掉已读的真实收益；恢复途径是运行派发与 v1.3 冻结记录之前补齐本表标“未写”“未演练”的各行，本表不批准任何运行。
Action: none
写于 2026-11-28 19:38，审查方，skills 发布 `T5\cl635_skills_release_active`。走查的对象：补充说明 05 草稿 v0.4 [C01] 规定的运行，按真实次序。继承的步骤读的是流程代码 v1.2 的本机副本 [C02][C03][C04]；v1.3 还没有写，新步骤在“演练”一栏写“未写”。

| 步骤 | 输入 | 留给下一步的状态 | 这里能失败的方式 | 失败的后果 | 演练 |
|---|---|---|---|---|---|
| 0a 阶段 0 脚本（241，v1.3 新写） | 特征表（x_oi、x_o、windows_index、eval_windows），cache_v2 的槽位与候选对象编号 [C05]；无标签 | 各 A 与 a_k、门的计数、符号平衡、历史公式大小、两族替身保持率，写入任务目录 | 某条阶梯 A 不是正的有限数；对象编号缺失 | 无花费；该阶梯不跑或第二族判为不可行 | 未写 |
| 0b 审查方推导第二族可行与否，负责人签字 | 0a 的输出 | 签字记录（解锁要点名它） | 推导不出一条线 | 无花费；第二族按不可行处理 | 未写 |
| 0c 签发解锁文件 | 首轮真实表表头 SHA（`851b774a…`，执行方在 241 上读回）、补充说明 05 冻结版 SHA、v1.3 冻结记录 SHA、0b 的签字记录 | 解锁文件 | 任一摘要不符 | 无花费；重签 | 未写（v1.1 的解锁格式只点名表头 [C06]） |
| 1 每一组的进程入口（v1.3 的派生入口；继承 `run_pipeline.py`） | 命令行；`--out` 新目录 | 新输出目录（已存在即报错，`run_pipeline.py:109` [C12]） | 目录已存在 | 无花费 | v1.2 已在真实运行里走过 |
| 2 读特征表 `C.Dev`（`run_pipeline.py:115` [C13]） | 特征表与清单摘要 | 内存里的开发集结构 | 摘要不符 | 无花费 | 走过 |
| 3 读真实收益表（`labels.open_label_table`，`run_pipeline.py:117` [C14]；`labels.py:110` [C22] 起） | 真实表与解锁文件 | **真实收益已读：一次访问** | 解锁或摘要不符（在读数组之前拒绝，`labels.py:121` [C23]） | 拒绝在花费之前 | v1.1/v1.2 的真实运行走过；新解锁格式未写 |
| 4 在内存里派生标签（v1.3 新写：置换、植入、门、符号、第二族键） | 第 3 步的数组、阶段 0 的 a_k、种子表 | 派生数组；不写盘、不带合成标记 | 形状、有限性、映射检查失败 | 已花一次访问，没有读数：同一抽次可按登记 P2 第 6 条记原因重跑 | 未写 |
| 5 显式 Δ（`run_pipeline.py:125` [C15] 起） | `--delta 3.1852250056378315` | Δ | 传成 `synthetic` | 已花访问；读数无效，记原因重跑 | 走过 |
| 6 嵌套拟合，每个系统（`run_pipeline.py:152` [C17]；`core.py` 的 `nested`） | 派生标签用于训练、内层选择与外折打分 | 动作与选择文件（`run_pipeline.py:160` [C18] 起） | `FitStopped` 记入失败（`run_pipeline.py:169` [C19]）；其他异常使进程退出 | `FitStopped`：该组照报不完整；其他异常：本组无输出，同一抽次记原因重跑 | 走过（v1.2）；派生标签进入打分的一路未写 |
| 7 报告与清单（`run_pipeline.py:176` [C20] 起，计时在 `run_pipeline.py:304` [C21]） | 动作、派生标签 | report_P7、MANIFEST、计时文件（计时在 `--out` 之外） | 磁盘满 | 本组无完整输出；记原因重跑 | 走过 |
| 8 访问记录 | 每组一条，写在本机的开发集真值访问日志（路径见 ENVIRONMENT） | 日志新行 | 其他任务同时追加 | 记录次序乱；不丢访问 | 运行派发写定由谁、何时写 |
| 9 阶段 1 的恒等核对 | 恒等组的动作与选择文件；首轮已存的同名文件（本机已有 [C08]） | 核对结果 | 不符 | 按恒等规则改用恒等值，照实披露；不停 | 未写 |
| 10 B 的决定 | 第 1 阶段实际经过的墙钟、名义工作量 [C09] | B = 19 或 9 | 计时缺失 | 无花费；按 19 | 未写 |
| 11 阶段 2 各组 | 同第 1 至第 8 步 | 同上 | 同上 | 同上 | 同上 |
| 12 驱动算 M 与 L₁，排定阶段 3 | 阶段 1、2 的 report_P7（机器读，人不读） | 阶段 3 的组清单与选择记录 | 有组不完整 | 该阶梯不排复核；照报 | 未写 |
| 13 阶段 3 各组（含第二族阶梯核对） | 同第 1 至第 8 步 | 同上 | 同上 | 同上 | 同上 |
| 14 读数（全部，一次） | 全部输出 | 第 4 节的读数 | 分析脚本出错 | 不花访问；修脚本重跑分析，不重跑组 | 未写 |
| 15 条件性后续的判定与运行 | 第 14 步的真实对零档 U | 第二族 B 次零档 | 同第 1 至第 8 步 | 同上 | 未写 |

## 要点

- **花费在第 3 步。** 第 3 步之后的一切失败都已用掉一次访问。所以第 4、6、7 步的失败处置（同一抽次记原因重跑、结果文件不读）要在运行派发里写成规则；补充说明 v0.4 只禁止“补跑另一抽次”与删去失败系统，不禁止同一抽次因工程原因重跑。
- **等待**：本运行没有登记的等待；组与组之间由驱动串接或并排，驱动断开后能从下一组续跑是运行派发的要求。
- **共享资源**：241 的 CPU、两张卡上的其他任务；首轮运行时 GPU1 上有别的训练与他人进程 [C10]。磁盘：约 70 组、每组约 59 MB [C11]，空余由执行方第 1 步读回。访问日志：本机文件，其他会话也会追加。
- **替身与真实配置的差别**：v1.2 的变体测试只换训练目标；本对照的派生标签同时进入打分，这一路没有任何演练。
- **结论**：补充说明 05 的科学条文可以冻结；运行不批准。阻挡运行的是第 0a、0b、0c、4、6（派生标签进入打分）、9、10、12、14、15 各行，都要在 v1.3 冻结记录与运行派发里写出并在合成表上演练，按真实次序、经生产代码路径。

```claims
C01 | sha | T5\cl734_cl733_final_check_gate_and_design_r6\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_4.md | 3a24dc87dc20191a7aa54c92bc9062544ddb0d8f53b93fcf691044181168daf4
C02 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\labels.py | 8aaa2dfda3d182893436c723b9e345fd3f47d3e5b37fcc00920267e2732cae22
C03 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 421fc9a43e2658855bbfb7191db5412120a56a1cbde82f604fc672d8b2f22a8e
C04 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60
C05 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\features_v1.py | 352 | contains "slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids']"
C06 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\labels.py | 53 | contains "label_header_sha256"
C08 | count | T5\cl231_policy_stage_real_run\results\runs\own\actions\P_del_s20261006.csv | 1
C09 | output | T5\cl709_planted_signal_answers_gate\cost_levels_cl709_run1.txt | regex G_DIRECT_SET_SECONDS=4097 P_DEL_SET_SECONDS=1608 | exactly 1
C10 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 62 | contains "本账号的 WOMD 训练 pid 1108797"
C11 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 66 | contains "`own` 59.0 MB"
C12 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 109 | contains "os.makedirs(a.out, exist_ok=False)"
C13 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 115 | contains "dev = C.Dev(a.features)"
C14 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 117 | contains "LB.open_label_table(a.labels, a.features)"
C15 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 125 | contains "if a.delta == 'synthetic':"
C16 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 144 | contains "'CONFIG.json'"
C17 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 152 | contains "C.nested(dev, lab, s, p, cfg, fitlog)"
C18 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 160 | contains "write_actions(os.path.join(a.out, 'actions'"
C19 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 169 | contains "except C.FitStopped as exc:"
C20 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 176 | contains "report = {'delta_mm': delta"
C21 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 304 | contains "with open(a.timing, 'w'"
C22 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\labels.py | 110 | contains "def open_label_table(path, feat_dir, real_unlock=None):"
C23 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\labels.py | 121 | contains "_check_real_unlock(hashlib.sha256(header_bytes).hexdigest(), real_unlock)"
```
