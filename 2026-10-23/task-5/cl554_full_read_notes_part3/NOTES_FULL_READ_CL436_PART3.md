# CL554 审查方记录：CL436 dev33 全读，第三部分（接 `D:\Codex\2026-10-23\task-5\cl553_full_read_notes_part2\NOTES_FULL_READ_CL436_PART2.md`，`84c632cc3f4f48789207ecfae3e440adbc7d801342848c377a11cadf268884f6`）

写前读钟见账本条目。本文件是审查方自己的阅读记录，不是派发，不批准任何启动、冻结或改动。行号指 `D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\stage\dev33\` 下的文件；规格指 `D:\Codex\2026-10-23\task-5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md`（`6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`）。

## 0 方法

用户 02:15 的消息点了 deep-research。我开了五个只读子代理分读四块（替身测试两组、管辖文件、CL298 核心、打分核与统计核），文件先复制到云端工作区。每个子代理的记录都带文件行号与原文。下面只写我自己把引用行打印出来核对过的；没有核对的单列在第 6 节。
我的一处失误：投影符号四份管辖文件没有复制成功，子代理读的是别处的旧版，那部分不采用；我在设备上直接读了包里的冻结记录与实现规格全文，另两份只检索了关键词。

## 1 管辖条文（我自己打印的原文）

- 规格 12："An attempted real opening consumes the access."
- 规格 43 (vii)："actual release for this separate read, fresh run state and no prior attempted access for this seed"。
- 规格 49："Durably log seed, time, source identity and purpose before the first real lookup/open … On a failed log, stop before opening."
- 规格 61："CL176 requires zero positive ties even at L=1; CL168 deterministic tie breaking does not discharge that check."
- 规格 441："Layout is an implementation choice in this draft."
- 规格 456："Never promote failed staging."
- 规格 460："Use one pre-freeze invocation of the production entry with a synthetic provider … Do not run the real provider as a test."
- 规格 469：替身须测 "CL176's positive-tie stop"。
- 规格 503："A pre-read failure blocks the real entry before any protected lookup. A failed opening, read, unexpected numerical/identity/serialization failure or nonzero wrapper return ends the real run. … No resumed seed, code change, second opening or repaired run supplies an interpretation."
- 补充说明 04 第 233 行："诊断只用存下的键与标量，不重读真值，修复后的重跑不进任何判读。" 第 559 行："真值运行只做一次；中途失败即停，不改代码重跑。" 第 646 行："不在 WOMD 上做任何调整后重跑：第 13–15 项只算一次。"
- 投影符号登记补充第 190 行："A failure of this addendum's computation does not stop the host's registered endpoints. There is no re-read without a ruling." 读取器修订 01 r3 第 40 行：任何异常使该分析失败，"No second read"。
- 我的读法（推断）：条文区分“读之前的失败”（挡住入口）与“打开或读取失败”（结束运行）；消耗访问的是“尝试打开”。没有一句说被挡住的种子可否再启动；"fresh run state" 未定义。代码把访问前的停下也记成永久作废（`womdr\seed_main.py:326–337`），比条文字面严。“真实无标签输入加合成真值”的演练，条文既未允许也未禁止。joint 用同一份代码在已存产物上重新执行，条文没有说。

## 2 替身测试实际覆盖了什么（已核引用行）

- 整链（三颗种子再 joint，各为独立进程，经生产入口）只在合成数据上：`standin\harness.py:60–62`；规模 110、160、600 个场景。另一条在 `standin\dev_spine.py:41–55`，不断言返回码。
- 重启只测了“已完成的种子再启动被拒且状态不变”：`standin\harness.py:368–378`。没有“访问前被拒后再启动”的用例；整个 `standin` 目录没有一处对种子状态 stopped、access、preflight 的断言（我自己检索）。
- CL176 并列：一个合成用例，`standin\cohort.py:690–695` 造并列，`standin\harness.py:518, 581` 只预期 joint 以该类别停下。
- `standin\rehearse_real.py:1–11, 329–350`：真实提供者类在 WOMD 训练分片上、合成标注；不调用 `run_seed`，不建写出器；访问记录之后只测提供者层三种情况。
- `standin\real_preaccess.py:1–16`：真实规模无标签输入，到访问为止，不构造提供者；只第一波。
- `standin\cohort.py:576–581`：合成历史第 20 帧恒有效、形状恒为 (21,2)，所以 `scorer\reference_predictors.py:26–32` 的两个 ValueError 没有任何测试能走到。
- `standin\entry_counted.py`（带五种故障注入的入口）在包内没有调用方（我自己检索）。
- 结论（推断）：三种证据互不相交——替身整链（全合成、小规模、主流程全程）；真实预检（真实输入、到提供者之前）；提供者演练（训练分片、只有提供者层）。没有一次运行同时是真实无标签输入、真实规模、并走完访问之后的主流程。

## 3 读真值之后才第一次发生的导入与路径变化（已核）

- `womdr\arms.py:62–70`、`womdr\item12.py:46–48`：分析核心在钩子的 `run` 里才导入；`cl298\stand_in.py:13, 25` 在模块顶部再导入 `cl244_run`、`prepare_womd`；`cl298\cl244_run.py:28–29` 导入时把自己的目录插到搜索路径最前。
- `womdr\arms.py:69`：访问后导入包外的 `cl162`。设备上有 `D:\Codex\2026-10-23\task-5\cl162_policy_pipeline_code\code\cl162\core.py`（`44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca`，743 行）。我只读了 `grid_thresholds`（第 214–224 行）：恒返回 12 个格点，输入为空时也是，所以 `cl298\cl298_core.py:396–397` 的“行数不是 12”不会由它触发（推断，前提是该文件就是正式绑定的那一份；摘要是否等于正式绑定我没有核）。
- `womdr\provider.py:251, 268`：真实模式下在访问前把两个包外目录插到搜索路径最前。
- joint 进程里 `womdr\joint_main.py:236` 的 `import cl172_analysis`、`womdr\readings.py:83` 的 `import cl253_core` 是裸导入；整个 `womdr` 只有三处改搜索路径（`provider.py:251, 268`、`seed_main.py:44`），joint 进程一处也不经过。所以 joint 能否导入、导入的是哪一份，完全取决于启动时的 PYTHONPATH，而且 joint 不核这两个模块的摘要。第 236 行在 `joint/THRESHOLDS.json` 已写（第 229 行）之后。
- 含义（推断）：启动脚本的环境变量是承重的，它不在包里。启动脚本必须作为一次性脚本审过；启动前须按真实顺序、不带真值把种子进程与 joint 进程的全部导入走一遍，并核对每个模块实际加载的路径与摘要。

## 4 访问之后会让种子停下的其它点（已核）

- `cl298\cl298_core.py:36, 50–65`：常驻内存上限写死 12.0 GB，读不到读数时放行，超过即抛。
- `cl298\cl298_core.py:163–164`：真值误差数组非有限即 ValueError。`:393–394`：外层折单位数小于 2 即停。
- `frozen\statistics_core.py:54`：一条 `assert`，容差 1e-9，对每个 L≥32 的场景执行（经 `womdr\seed_main.py:243`）；断言失败会使种子停下。两边用同一随机流，只有舍入能触发（推断）。
- `cl131\scoring.py:124–125`：分解残差超过容差即抛 InvariantFailed。
- `frozen\statistics_core.py:7`：导入时改写另一个模块的常数（`C155.SEED_HEAD`）。

## 5 对 cl547 建议的影响

七条建议没有一条被推翻。要补四点：
1. 启动前检查须包括：正式环境实际导入并运行投影符号的 `load_core()`；按真实顺序导入第 3 节列的全部模块并核路径与摘要；joint 进程同样做一遍。
2. 整链演练的合成真值须与真实量级接近（三处 1e-9 容差与上面的断言才算测过），且须为有限值、30 帧。
3. 演练须在真实规模上记录常驻内存，对照 12 GB 上限。
4. 访问前被拒是否可再启动：条文未禁止；现有测试没有覆盖现行“永久作废”的行为，它是读出来的不是测出来的。

## 6 没有核对或没有读完的

- 子代理报告而我没有逐条核对的：规格与补充说明 04 之间 12 处不一致；34 条“须核对或记录”条款里哪些没有指明证据文件；规格第 163–433 行 271 行数量表的逐行内容；`real_preaccess.py` 跳过了哪些预检；`cl244_run.py:29` 之后没有受影响的导入；打分核里各处取最大值的并列规则清单；CL298 核心里只取决于最终名单的四个停下点中的两个。
- 我没有读完的：投影符号登记补充（198 行）与读取器修订 01 r3（154 行）只检索了关键词；`cl162\core.py` 只读了一个函数；规格第 41 行引用的资源预算出处（W:130、Z:7–11）没有读。
- 读不到的：UniTraj 基类构造函数（只在 241 上）；CL308 第二波回执（尚不存在）；正式启动脚本（尚不存在）。
