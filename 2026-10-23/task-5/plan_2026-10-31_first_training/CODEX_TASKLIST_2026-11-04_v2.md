# 两天任务手册（2026-11-04 14:15 起，审查方不在期间）

用法：按顺序做。每步写了「谁做」「派发原文」「你核什么」「什么情况停下等审查方」。服务器操作仍是一次批准一次 SSH，不重试、不发信号、不清理，状态不明就停。

## 每次派发都先贴这段【工作要求】
> 1. 只改、只建本条列出的文件；不重构、不加依赖、不加未列出的测试、不写占位代码。
> 2. 代码短而直接；出错就抛出，写清哪条记录、哪个字段。
> 3. 不确定就停：写出问题与证据（文件＋行号），不自选方案继续。
> 4. 报告里凡写「已验证」，注明是真实环境还是替身／夹具。
> 5. 除非本条明确是已批准的服务器步骤，否则不连接服务器、不读真实数据。交付后停止。

---

## 第 1 步（你本人，现在）：核两份交付
派发一（正式参数与申请 v2）：
- 自己重算 SHA 清单（PowerShell：`Get-FileHash <文件> -Algorithm SHA256`）。
- 申请 v2 配置表逐项对照：workers 2、run_wait_s 1814400、阶段 autobot_training、formal_stage_cap 17179869184、预占 4 GiB（含日志 1,280 MiB）、共卡 continue_disclose、F10 null、F8③ 无内存硬限、seed 20261006、batch 128、lr 0.00075 不缩放、medium、32-true、max_epochs 100、train_shuffle false、drop_last false。
- /proc 核对写的是「WSL 真实 /proc」，`/proc/<pid>/stat` 解析通过。
- 停下等审查方的情况：/proc 核对发现问题；配置表与上面不一致且原因说不清。
派发二（评估入口字段报告）：
- 每条结论有文件＋行号；有「未确认」清单；目录里没有代码。
- 先不派第二段，看第 4 步。

## 第 2 步（你本人）：签门 3，批准正式启动
- 签门 3：在 `GATES_SIGNOFF_RECORD_v1.md` 同目录新建 `GATE3_SIGNOFF_<日期>.md`，写一句你的签结原话，并贴申请 v2 的文件名与 SHA。
- 启动派发原文（把尖括号换成申请 v2 里的实际值）：
> 批准 CL v0.99：正式训练启动。按 `cl99_formal\FORMAL_RUN_APPLICATION_v2.md`（SHA-256 <申请 SHA>），启动 stdin <stdin SHA>，交付清单 <清单 SHA>。先核绑定、跑本机列示（不带 --confirmed）；列示干净后由我确认现场（无其他 SSH 会话、VPN 已连），再用 `--confirmed "<申请里写的批准行，逐字>"` 发一次。仅一次启动 SSH，不重试、不重连、不发信号、不清理；状态不明就停。启动后只报告，不做任何后续服务器操作。
- 你核什么：启动报告里账本核算 ≤ 16 GiB、卡空闲、作业 PID 与开始时间、stderr 为空。

## 第 3 步（你本人批准，Codex 执行）：状态读取节奏
派发原文（每次一样，只改编号）：
> 批准 CL v0.99：正式训练状态读取（第 <N> 次）。按申请 v2，状态 stdin <状态 stdin SHA>。仅一次 SSH，只读，不重试、不发信号、不清理；读到什么报什么。请在报告里给出：是否在等卡／已开跑；已完成 epoch 数；第一个 epoch 的总时长、批次间耗时占比、主机内存峰值、显存峰值；共卡情况与采样失败数；账本已计费；终态（若有）。
建议时机：
- 第 1 次：启动后约 1 小时。目的：确认进入训练（有第一步记录）或仍在等卡。
- 第 2 次：第一个 epoch 预计结束后（若开跑，约 3–6 小时后）。**这是最重要的一次**：真实 epoch 时长就从这里来。
- 之后：每天早晚各一次，不要更勤。
停下等审查方的情况（只读、不处置）：
- 终态为 failed／stopped_*，或报告出现 OOM、非零退出、HELD；
- 第一个 epoch 超过 8 小时（[推断] 100 epoch 将超过 4 周，需要重新评估数据读取）——训练照跑，不发停止请求，等审查方；
- 共卡导致大量 affected_epochs——照跑（continue_disclose），只记录。
- 任何情况下都不要自己发停止请求：停止请求是另批的服务器写入。

## 第 4 步（Codex，本地，与第 3 步并行）：评估入口第二段
前提：你已读过 FIELD_MAP_REPORT.md。若「未确认」清单里有字段名、形状、坐标或 checkpoint 加载方式，先不派这一步，等审查方。
派发原文（未确认项为空或只剩不影响实现的项时）：
> 【工作要求见上】按 `cl101_eval_entry\FIELD_MAP_REPORT.md`（SHA <报告 SHA>）实现评估入口，只建以下文件：`cl101_eval_entry\eval_entry.py`、`cl101_eval_entry\tests\test_eval_entry.py`、`cl101_eval_entry\REPORT_CL_v1_03.md`（≤100 行）、`cl101_eval_entry\FINAL_SHA_CL_v1_03.txt`。功能只有：(1) 按路径＋完整 SHA 加载 checkpoint，SHA 不符即停；(2) 按报告的字段映射，从 H5 记录构建评分器输入，调用 `cl100_f3_scorer\ego_scorer.py` 的 `score()`（资格模块用 `load_eligibility(path)` 传入，不写死路径）；(3) 确定性重复前向检查：同一输入前向两次，轨迹最大差 ≤1e-5 m、模态分数差 ≤1e-6、Top-1 槽位相同，否则停；(4) 输出一个 JSON 结果文件。不改评分器、不改训练入口、不写 bootstrap 以外的统计。测试只写这 7 条，夹具全部合成：①checkpoint SHA 不符即停；②字段映射：合成 H5 记录→评分器输入的形状与单位正确；③覆盖缺口条目原样传给评分器；④两次前向相同→通过；⑤两次前向差 2e-5 m→停；⑥Top-1 槽位不同→停；⑦端到端：替身模型＋2 条合成记录得到评分器结果。不连接服务器，不读真实数据。交付后停止。
你核什么：只有这 4 个文件；测试正好 7 条；没有写死路径（搜 `D:\` 和 `/mnt/`）；SHA 自算一致。

## 第 5 步（可选，你本人）：组会进度（英文两三行）
- Data identity frozen and full-epoch pipeline verified (T8 checkpoint read-back, order replay); DataLoader workers benchmarked on the server, 2 workers selected.
- Formal AutoBot training adapted (controlled stop, three terminal states) and started; evaluation scorer and reference predictors implemented.
- Next: measure real epoch time, then evaluation entry and minimum-usability check.
（若第 2 步还没启动，把第二条的 “and started” 去掉。）

## 不要在审查方不在时做的事
- 不发停止请求、不恢复训练、不改账本、不重开 WK、不读 dev 结果、不冻结 Δ 数值、不做 D2。
- 不让同一个 Codex 会话既写工具又审工具。

## 审查方回来后补
- 复核第 1、4 步交付；读正式运行的第一个 epoch 数据；研究日志 §85；记忆更新。
