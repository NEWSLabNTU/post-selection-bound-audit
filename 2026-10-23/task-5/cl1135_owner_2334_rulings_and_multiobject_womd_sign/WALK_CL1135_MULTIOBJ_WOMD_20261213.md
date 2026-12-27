# 走查表 CL1135：AutoBot 多对象 WOMD 正式运行（那一次 WOMD 标签访问），按真实次序逐步走 [C01]

Tier 3 - 判错的代价：WOMD 评估标签为这项分析追加的那一次访问花在中途失败的程序上，不能重读；恢复途径：本表不批准任何运行，表里标“没有演练”的步骤先补，补完我再按摘要批准 [N01]。
Action: none

写于 2026-12-13 23:43，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

**结论：现在不批准起跑。** 挡住的是第 0、5、6 步，补法见同目录的派发 CL1135 [N01]。

路径简写：`P` = `T5\cl1005_multi_object_autobot_dev\womd_port`；`R` = `T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr` [N01]。

## 1 我读了什么

- 交付全文 [C01]；241 占卡读数报告全文 [C02]；设计页、派发 CL1020-29、补充 CL1020-33 全文 [C03][C04][C05]。
- 冻结包 v4 的九个运行文件里读了全文的：`wmo_label.py`、`wmo_gate.py`、`wmo_pool.py`、`wmo_common.py`、`wmo_child.py`、`wmo_sandbox.sh`、`wmo_core.py` [N01]。它们的摘要与正式配置里绑定的逐个相同，我在本机重算过 [C06][N01]。
- 登记读取程序的 `provider.py`、`environment.py` 全文，`arms.py`、`seed_main.py` 的导入与扫描次序 [C07][C08][N01]。
- 预检脚本全文及其结果与日志 [C09][C10]；演练驱动 `rehearse.py` 全文 [N01]。
- **没读：** `cl1005_core.py`、`wmo_free.py`（纯计算与无标签阶段）；演练的各份结果 JSON 原文；241 上的 `env.sh`（内容出自部署模板，我读的是模板）；取标签程序加载的 `window_candidates_stage0_v2.py` 与 UniTraj 源码，本机位置我没有查 [N01]。
- **未核：** 我读的 `R` 是本机的 dev35 候选副本，它与 241 上部署的那一份是否逐字节相同，我没有核；正式配置绑定的是 241 那一份的整树摘要 [C06][N01]。

## 2 逐步表

| 步 | 做什么（进程、位置） | 留给下一步的状态 | 这里会怎样失败 | 失败的代价 | 演练过没有 |
|---|---|---|---|---|---|
| 0 | 起跑：交付里只有命令草稿，没有脚本 [C11] | 环境变量、nice、运行目录 | 命令敲错；卡上空闲显存不够；放行文件三样没备齐 | 访问没用掉 | **没有演练**：起跑脚本不存在 [N01] |
| 1 | 标签进程：环境检查、代码摘要、放行文件 [C12][C13] | 进程设为不可转储 | 任何一项不符 | 退出 3，访问没用掉；同一目录不能再用 | 演练过：放行两例、预检的环境项 [C10][N01] |
| 2 | 标签进程：读三颗账本、登记产物、特征、随机删除，建抽样矩阵 [C14] | **模块表里已有打分用的模块**（`analysis_core`、`adapters`、`features`、各 cl24x 核心）[C15][C16] | 摘要或次序不符 | 退出 3，访问没用掉 | 演练过：完整一遍用的是真实账本 [C01] |
| 3 | 起前向子进程（GPU0，沙箱内），热身比对账本 [C17][C18] | 子进程占住显存 | 显存不足：同一命令失败超过上限就换 CPU [C19] | 访问没用掉；换到 CPU 后会照常往下走 | 演练过：完整一遍、换 CPU 一例 [N01] |
| 4 | 写服务器侧开始行并读回 [C20] | 开始行在日志里 | 写不进去 | 退出 3，访问没用掉 | 演练过：两例 [N01] |
| 5 | 写访问记录，随后加载取标签用的原生代码 [C21][C22][C23] | **从写访问记录起，访问已用掉** | 加载失败（模块重名、路径次序） | 退出 4，没有结果，不能重读 | **没有按真实次序演练**，见第 3 节 [N01] |
| 6 | 扫 5,867 个场景：读文件、核摘要、核身份、取有效位；可替换窗口走原生预处理 [C24] | 真值在内存 | 摘要不符、原生输出形状不符、任何异常 | 退出 4，没有结果 | **原生预处理没有在本进程里跑过真实场景**：预检用假数据集顶替了它 [C25]。执行方说同一段代码同一环境在 12-06 的登记读取里跑通过，我没有核 [C26] |
| 7 | 合格名单对登记名单；重拟合；第二项检查（S(F0) 与 k = 1 臂逐位相同）[C27][C28] | 各颗的选择 | 任一项不同 | 退出 4，没有结果 | 演练过（合成标签）：通过一例，改错参数一例，四种符号接反各一例 [N01] |
| 8 | 主分析前向与评分，写主结果 [C29] | 主结果已落盘 | 子进程失败会重试，都不行才停 | 退出 4；写出之前失败则没有结果 | 演练过：子进程崩一次、全部失败 [N01] |
| 9 | 描述性各臂，写描述结果 | — | 同上 | 退出 4，主结果保留 | 演练过 [N01] |
| 10 | 写结束记录与服务器侧结束行 [C30][C31] | — | 结束行写不进去 | 结果已在盘上；退出码不是 0、3、4 里的任何一个，开始行没有配对的结束行 | 没有演练这一种；运行目录在 /home，交付报可用 1.7 TB [C01] |

## 3 第 5 步为什么挡住

- 正式运行里，打分模块在第 2 步就进了模块表 [C15][C16]；取标签程序在第 5 步才被导入，而且是在访问记录写完之后 [C21][C22][C23]。
- 预检确实真跑了取标签程序的加载，但那时打分模块还没有加载；打分是在它之后才跑的 [C32][C33]。次序与正式运行相反 [N01]。
- 12-06 的登记读取也不是这个次序：那边打分模块在扫描之后才导入 [C07][C08]。
- 所以“打分模块已在，再加载取标签程序”这一步没有任何一次运行走过 [N01]。若有模块重名，取标签程序会在访问用掉之后报加载失败 [C34]。这与 11-22 那次差点废掉五次访问的毛病是同一类 [N01]。
- 补法不用标签：照正式次序把模块加载到第 4 步，再跑同一个加载函数 [N01]。

## 4 等待、共用资源、重来规则

- **等待：** 子进程每个请求最长等 300 秒，启动最长等 900 秒 [C35]。预检那次与别人同卡，热身 50 窗三颗用了约 6 分半 [C10]，离 300 秒一请求还远 [N01]。超时的后果是重启子进程，不是丢访问 [C19]。
- **卡：** GPU0 上有别的账号的任务，23:02 与 23:07 两次读数空闲 28,410 与 28,138 MiB；本运行的子进程实测 4.4 GiB，起跑门 8,192 MiB [C36][C37]。负责人 23:34 定：不必等卡完全空，显存够就行 [C38]。代码自己不看空闲显存，这道门要由起跑脚本来设 [N01]。
- **开标签后显存被挤爆：** 子进程重试，同一命令失败超过上限换 CPU 算完，不重开标签 [C19]。代价是时间：交付估计全在 CPU 上约 6 小时 [C01]。数值上 CPU 与 GPU 的前向有差，交付的独立复算在 100 窗上测到最大 0.0102 mm [C01]。
- **盘：** 环境检查只在第 1 步看一次 `/mnt/evo` 是否不少于 70 GB [C39]。23:07 剩 196 GiB，我们自己 GPU1 上的 Wayformer 链还要写约 71 GiB [C40]。运行目录在 /home，不在这块盘上 [C12]。
- **重来规则：** 停在第 1 到 4 步，访问没用掉，要换新的运行目录、新的放行文件、新的开始行才能再起 [C01]。停在第 5 步及以后，访问用掉，不重启、不重读 [C04]。

## 5 判定

- 不批准。第 0 步要有脚本并由我按摘要批准；第 5 步要按真实次序补一次无标签的演练；第 6 步要么用非评估集的真实场景补演练，要么把残余写明交负责人定 [N01]。
- 其余各步我没有发现挡住的问题 [N01]。

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C02 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\REPORT_CL1121_GPU_OCCUPANCY_241.md | 561217a27cac1b0f4c802a7d5a8bac5babb6374c64c86aa12e758978ef0c89e3
C03 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C04 | sha | T5\cl1020_mtr_resume_release\DISPATCH_CL1020_29_AUTOBOT_WOMD_MULTI_OBJECT.md | 0f1d2bbe085856b65e01a57750c13d737bd4744c94f98781e4715b4f72dc0e52
C05 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_33_MULTIOBJ_WOMD_CHECK_LAYOUT.md | d014b0df629f3f0621752ed437bd9cf6d0f047546dfba16358ba693e4e6f609c
C06 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | 109 | contains "import analysis_core as ANC"
C08 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 191 | contains "prov.scan(seed, prenative)"
C09 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\preflight\preflight_real.py | cd97be3b2f379d61e3a0af067c737b619bf02e815ef434b2d6fb4703b00e7e25
C10 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\preflight_v4_a\PREFLIGHT.json | 8f4486fde97c0956f1595d969147c872e74098fb6a47bb11335357f945c7e815
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 198 | contains "启动命令草稿"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 112 | contains "ENV.establish(cfg, R.root)"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 114 | contains "G.verify_release(a.release, a.release_sha, a.config_sha, R.root, a.shared_line)"
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 116 | contains "I = U.Inputs(cfg"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 108 | contains "import wmo_core as W"
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_core.py | 10 | contains "import analysis_core as AC"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 168 | contains "warmup(pool, I, cfg)"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_sandbox.sh | 48 | contains "CUDA_VISIBLE_DEVICES"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 100 | contains "self.at, self.restarts = self.at + 1, 0"
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | 64 | contains "U.append_line(cfg['access_log'], start_record)"
C21 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 282 | contains "consume_attempt(self.run_dir, seed"
C22 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 284 | contains "self._prepare()"
C23 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 252 | contains "import window_candidates_stage0_v2 as ST"
C24 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 310 | contains "self._dataset.process(self._dataset.preprocess(scene))"
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\preflight\preflight_real.py | 130 | contains "PV.RealProvider._prepare = lambda self: (FakeDataset(), None)"
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 163 | contains "同一段代码、同一个 Python 环境在 12-06 的登记读取里跑通过"
C27 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 183 | contains "eligible scenes differ from the registered final list"
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 204 | contains "S(F0) does not reproduce the registered values"
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 261 | contains "RESULTS_MAIN.json"
C30 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 363 | contains "'DONE.json' if rc == 0 else 'STOP.json'"
C31 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 365 | contains "event='closed'"
C32 | line | T5\cl1005_multi_object_autobot_dev\womd_port\preflight\preflight_real.py | 90 | contains "PV.RealProvider._prepare(p)"
C33 | line | T5\cl1005_multi_object_autobot_dev\womd_port\preflight\preflight_real.py | 158 | contains "LB.main("
C34 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 273 | contains "native dataset or annotation proto could not be prepared"
C35 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 29 | contains "reply_timeout=300.0, start_timeout=900.0"
C36 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\REPORT_CL1121_GPU_OCCUPANCY_241.md | 11 | contains "GPU0 空闲 28,410 与 28,138 MiB"
C37 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 237 | contains "子进程实测 4.4 GiB，建议起跑门用 8,192 MiB"
C38 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\USER_INSTRUCTION_20261213_2334_FOUR_RULINGS.md | 5 | contains "不必等241 GPU0完全空闲，剩余显存够就行"
C39 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\environment.py | 97 | contains "_free(EVO) < EVO_RESERVE"
C40 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\REPORT_CL1121_GPU_OCCUPANCY_241.md | 69 | contains "还要写约 71 GiB"
N01 | nocode | 统筹的判定、阅读范围、未核事项与对代码行为的归纳；代码行为的依据在同行或上文的 C 标签里
```
