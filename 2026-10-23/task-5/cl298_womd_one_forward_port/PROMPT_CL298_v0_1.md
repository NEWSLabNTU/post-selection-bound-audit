# CL298 v0.1　给 Claude Code 的执行简报（随送审规格）

你负责把一次前向臂接入 CL279 的分析核心，交付可复核的实现、nuPlan dev 回测与 WOMD 替身干跑报告。范围限于同目录 `SPEC_CL298_v0_1.md` 的 A、B、C。不要使用 workflow skill、子代理或多代理编排。先看复审核记；若后续有书面裁定，把裁定及 SHA 记入冻结记录，未决定义不得自行填补。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:7,11–17,23,32–50；SPEC_CL298_v0_1.md:1–7）

**读取顺序**　任务目录为 `D:\Codex\2026-10-23\task-5\cl298_womd_one_forward_port\`。按表核对本次文件，并核对绑定清单内全部完整文件及标明范围的视图。任一不符立即停，写明路径、预期摘要和实际摘要。CL259/CL290 的旧结果只用作 B 的独立参照；准备与计时阶段只按既有清单核实绑定，不看真实结果行。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:19–37,54；SPEC_CL298_v0_1.md:5–24,71–91,119–127）

| 文件 | SHA-256 |
|---|---|
| SPEC_CL298_v0_1.md | `287e9a6273f7feda3076fa704bed1a74db8040d86ad8b39b3d69ceda88d1ad46` |
| BOUND_FILES_CL298.txt | `f3206f07ae8bd6d4c29625fda59d4028a4a70b38d0e986db4ad8c038a626d29b` |
| NOTES_FOR_REVIEWER_CL298.md | `fd3c2c29c466318059834b05195447830f0528ecdc6009dfda73b48134753572` |

1. **服务器。** 仅连接 241，用密钥 SSH 加 `-o BatchMode=yes`。首条远端命令必须是 `nvidia-smi`。VPN 需要时 `rasdial NEWSLAB442` 只试一次。用 CPU，长作业脱离 SSH 后以 `nice -n 19` 运行。不要使用 sudo、删除任何已有服务器文件，也不要终止或修改任何其他用户的进程，尤其是 `nvidia-cuda-mps-server`。只在 `/home/thsxw/cl131/` 下本任务全新目录写代码、配置、临时文件、缓存、日志及结果；先核实位置没有旧文件。保留 `/mnt/evo` 和全部旧任务目录原状。实际目录和环境记入冻结记录。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:49；SPEC_CL298_v0_1.md:129–138；REPORT_CL290_PART1.md:157–161）
2. **A，复用已有计算。** 从 CL279 的适配器、`analysis_core.score_errors` 及其既有 C/CG/S(F0) 入手，只接 N1–N6、S_donor、M1、M2、N6-1se。依规格 §2–4 逐个调用原函数；需要从驱动移出的闭包保留原表达式、括号、折批次、dtype、索引与加法顺序。分别提供 N4 的原生模态、按 K 的 P10 层、N6 选中行和内留出增量。供体用同 P3 的可替换窗，nuPlan 原样调 first_donor；WOMD 的日索引一对一表示 scenario_id，只将异日换为异场景。M2 用供体在同一 a、α* 下的预测与受体的层；M1/M2 不调参。N6-1se 固定 α*、κ*，只按选中设置的逐单位样本 SE 改门。禁止接入与任务无关的臂或让逐窗评分函数取得本窗标签。（SPEC_CL298_v0_1.md:26–69；cl259_run.py:103–106,343–360,459–526；cl290_run.py:443–470,777–803；WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:74–86）
3. **真值前停线。** 先做规格 §7 中的无真值测试和合成预演。用实际无标签规模及一颗种子、一个外折的合成计时估出全任务墙钟和峰值 RSS；记录估法、数据规模、耗时、线程与内存。估计超过 8 小时或 12 GB 即停报，不启动 B，不擅自改实现、删网格或减工作量。读标签前冻结实现、配置、合成核对与输入绑定；须从 CL290 已交付 SHA 清单核对三份真实逐窗参照。运行时若超线也停。计时端不用 H5Truth、check_split、真实标签表或参考结果行。（SPEC_CL298_v0_1.md:112–127；SUPPLEMENT_01_CL290_PART1.md:15,21–22；cl290_run.py:103–107；DISPATCH_CODEX_WRITE_SPEC_CL298.md:47–50）
4. **B，单次真实 dev 回测。** 先在本机追加一条 `DEV_TRUTH_ACCESS_LOG.md`，在追加当下依末条顺延编号；服务器放本次条目副本。三颗种子分别经原 `check_split("dev","scoring",unlock)`；每颗只建一个 H5Truth，每个窗只 get 一次，前 30 帧有效，仅 dev ego xy。补记实际 gate、起止、逐种子读数及退出情况。按 ID、种子、折对齐，逐列核对 CL259 的 N1–N6、S_donor 与 CL290 的 M1/M2；列名在规格 §5 实列。总收益用已解析 float64 的 `numpy.array_equal`，开关按整数，完整 chosen 按键精确相等（含无穷阈值的符号）。M1/M2 继承 N6 的选择。真实 nuPlan 禁算 N6-1se；其回测仅限 §7 的手算与条件恒等式。任何失败只记差异与访问事实，不改码重跑。不要写真值坐标、逐帧误差/残差、窗口数≤4 的组分位数。（SPEC_CL298_v0_1.md:65–91,112–127；DISPATCH_CODEX_WRITE_SPEC_CL298.md:14,17,34,42,44,47；adapters.py:131–158）
5. **C，只用 STAND-IN。** 用 20261006、20261007 共用的历史缓存（未来段已清零）和各自的既有账本，按 CL279 从历史 CV 生成同一替身真值，用其合成外表走 C-train。不得读取、列出任何 WOMD 评估标签，不得写或部署能读取这些标签的代码。跑所有指定臂；W1=S−C-eval，W2=S−N6，W3=C-train−S0，W4=N6−C-eval。四终点都用 98.75% 场景带，共用 2,000 组索引，先同场景配对、种子平均，再重抽，固定 Δ_W；仅平均终点判状态。描述配对依规格及已确认的描述带水平。范围内的有限性、零扩展、重复运行、折号重命名核对按 §7。所有干跑文件名、表头、JSON、日志与报告均标明 **STAND-IN，仅验证流程，无科学含义**。（SPEC_CL298_v0_1.md:93–117；stand_in.py:78–101,155–190,216–234；DISPATCH_CODEX_WRITE_SPEC_CL298.md:15,46,50）
6. **交付。** 按规格 §9 在任务目录交执行包、冻结记录、闭集核对、访问记录补记、执行报告与 SHA 清单；逐窗文件留在 241 的任务新目录。列清 B 各种子逐列、逐折核对，以及 C 的四终点和规定描述配对；只回报授权的字段。回复给出报告路径、完整 SHA-256、通过或停止的具体位置。任何绑定、权限、输入、数值定义或运行结果有疑，停报并保留现场。（SPEC_CL298_v0_1.md:129–138；DISPATCH_CODEX_WRITE_SPEC_CL298.md:34,47–55）
