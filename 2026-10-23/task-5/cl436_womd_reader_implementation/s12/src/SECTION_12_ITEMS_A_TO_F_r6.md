## 5 CL549 第 5 节要的六项（第 6 版；都只是提议：没有实现、没有运行、没有改 dev33）

取代第 1 版（`e1b35d981c506143b010c3732088fc6dd0bbc5ed08bb880c106ba85a6016a45b`，未交付）：只读复审驳倒了其中的前提 P、C 的登记与续跑、D 与 F 对规格第 503 行的不一致读法（`s12\records\A03_review_*.txt`）。行号指 dev33；未写目录的模块在 `womdr/` 下。

第 4 版取代第 3 版（`e6e25c521fbc97bd2dd3a093061a10832c3409ed61149c62c27621b2c26080e0`，未交付）：只加 CL559（`73e1323498d738247abe6e4633852c318580984da6e85c4228bc921cfd7fabcd`）要的四点与它第 2 节要的推理，新段落都标了“CL559”；其余逐字不变。CL559 引的两份审查方记录（CL553、CL554）里标“推断”的，我核过的写在各段；没有要反驳的。

第 5 版取代第 4 版（`f80be5e21588d86feeee3e212c485f4d4c9f82bc6013e1efb44d76c27a694556`，未交付）：按 CL567（`3a9ba98a6a2ddbb825ef2292e7e74487978fa9bb1c72d5e6a06a9aee3ab2c886`）改三处，除标题里的版本号外其余逐字不变：C 段“全部导入”一句改成闭包的说法；导入核对里 joint 子进程的顺序补上 `joint_main.py:274, 285`；D 段“唯一的重启用例”一句改成提到 `attempt_consumed` 的两处。joint 的导入行按 CL567 第 4 条用语法树列出（`s12\records\L01_ast_imports_joint_main.txt`）。

第 6 版取代第 5 版（`0824a02ec7bd9d54a3e2878e043b6361e24193af3fa3f85b309894b06424f328`，未交付）：按 CL567 第 1 节第 3 条准许的只读对抗审查改正（工作流 `wf_961812c4-951`，五名审查者各配一名反驳核验者；范围 `S44`：468 次调用，越界 0；证据 `S45`：617 条里 616 条逐字相符；记录 `s12\records\A04_review_*.txt`）。采用的每一处事实由 `S47`（268 项，失败 0）从文件重新推出。改动在“先看这五条”与 A、C、D 三段；B、E、F 不变。CL567 批准的那一句保留，只把“包内模块”限定为 `womdr` 里的 14 个：`frozen/cl172_analysis.py` 也是成员，它会改搜索路径。

### 先看这五条

1. **D 与 F 必须用同一种读法，分界是第一次读取。** 第 503 行第 1 句（读取之前的失败只是挡住这一次进入）与第 2 句（哪些失败终止整次运行）是两回事；第 2 句里的 wrapper 指 CL168、CL176 两个包装器阶段（规格第 41、455、486 行用这个词；第 61、243 行描述这两步并引包装器移植规格 W），它们的非零返回是入口 joint 一步的返回码 3、5、7；种子的登记停止（返回码 4）不是包装器返回。所以按我的读法：**第一次读取之前**被拒的启动不终止运行，D(b) 之后可以照常启动；**第 1 颗已读之后**被拒，补充说明 04 第 559 行“中途失败即停”与第 503 行“No resumed seed”不许再启动。所以 **D(b) 自己关不上你点名的阻断项**：要三件齐全，D(b)、读取之前的规格修订、另一份续跑启动器。
2. 阻断项里“容量不足”这一类有一条不需要再启动的路：让进程在环境检查处等而不退。它不产生非零返回，也就没有“续跑”。只提，不画草图（你没有要），由你与用户定要不要。
3. D 若被采纳，A 必须在重建之后做；在 dev33 上做的 A 不能沿用。
4. A 要先有几件还不存在的东西，各按 SHA 另批：演练放行构造器、合成真值生成器、核对脚本（运行前核真值文件与受保护位置，运行后取残差），以及启动器 C 的演练副本（含进程外内存记录与第 3b 步的导入核对 `import_walk.py`）。
5. **CL559 的四点在 A、C、D。** C 加导入核对，种子与 joint 各一遍。S1 的启动前核对 T3 第 2 版已经在做，我只把它从“启动前一次”改成每个进程之前都跑。A 加合成真值的量级、帧数、有限值，以及进程外的内存记录。D 单列：现行“访问之前被拒也作废”没有任何测试，另列七个新用例。

### A 真实无标签输入上的全链演练

**你在第 3 节的读法是对的。** 两次正式规模运行用合成队列：`s12\tests\m_config33.py:15-17` 只把队列配置换上绑定代码的路径；真实账本只被 `s11\tests\m_layout.py:15-22` 读过索引与动作标识，用来定规模。

**做什么。** 用启动器 C 的演练副本，以 `--mode standin` 经生产入口依次起三颗种子与 joint：真实无标签输入，合成真值，一次性运行根，正式环境，一份只绑定该运行根的演练放行（否则放行核对、清单核对、放行记录三步都不走）。

| 项 | 内容 |
|---|---|
| 输入 | 缓存、stage-0、排除表、折、历史与 S0 特征、三颗原账本、CL250 三份对照回执、CL429 表、两波噪声及其闸回执、人群回执、stage-A 标记、补充说明 04 正文、`bound_code` 与两个核目录。只有一部分真实路径在包里（`standin/harness_supp.py:23-61, 275-278`），其余须点名 |
| 配置 | 等于正式配置，只差一张签过的封闭清单：`standin_truth`、运行根及随之必须不同的位置。`chunk`、`budget`、`stages`、`workers` 与正式相同 |
| 演练放行 | 现成的构造器不能用：它把 `formal_root` 整个放进无标签根（`standin/cohort.py:994-997`），与受保护位置重叠即被拒（`release.py:146-148`）；它还要只有合成队列才有的 `noise._root30`（`standin/cohort.py:907`）。无标签根只能是窄目录或证据副本，30 组总根取自真实封条 |
| 真值文件 | `ids`、`valid` (5867,30)、`gt` float64 (5867,30,2)、`has_gt`、三个标注数组，放在独立目录。有效位全为 1；9 个原生排除 `has_gt` 为假、`gt` 为 NaN。于是 C = 5,858、F = 9（上限 58） |
| 受保护位置 | `protected_roots` 写入转换目录与标注文件所在目录。**它不拦打开**（只用于 `release.py:74-84`，T3 另做审计）：运行前由脚本解析配置里每个路径与 `DONE_inputs_shared` 列出的每个文件（`preflight.py:225-226`），有一个落在受保护位置即停 |

**合成真值请你定。** 两种都会走到全部三对的 CL168、CL176（含并列即停）与 N2 的 CL168，与过闸无关。

- **甲（建议）：** 每个有缓存的场景按写定的规则取三颗之一的 S0 Top-1，加写定种子与尺度的噪声。目的是走到依赖过闸的几步（第 11 项、step 1a 的入向、合并读法、S1 站点均值）。代价：产物里的分数是三颗预测之间的差异，是真值之前就存在的预测侧信息。演练只报返回码、状态、类别、计数、字节、峰值与清单重算；任何得分、读法都不打印、不读，产物不出 241。
- **乙：** 常速度外推加噪声（历史不足时的退路先写定）。不含预测侧信息，依赖过闸的几步很可能走不到。

**运行前写定：** 四个返回码 0；三颗 `complete`；普查 5,867、5,858、9；每颗一条 ACCESS 且 `provider = synthetic`、真实提供者计数 0；四个 S1 文件 `complete`；清单重算差异 0；`context` 全长等于缓存的 `n_occ`；没有第 10 项完整性停止。任一不符即停，不重跑。三颗过闸是覆盖条件，不是通过条件：不足三颗时把没走到的步骤报成“未覆盖”。B 的暴露数不为 0 时先裁定再做 A。

**合成真值：量级、30 帧、有限值（CL559 第 3 点）。** 读取之后会因数值停下的，CL559 点名了五处（下表前五行）；审查另查到四处（后四行），共九处；另有两处只让 S1 失败（R29）。阈值都比舍入误差大很多个数量级。对舍入误差随量级变化的那几处，只有真值的坐标与误差量级接近真实时，演练才算在真实条件下走过它们；有两类比较两边是逐位相同的运算，残差总是 0，与量级无关（表中注明）。

| 停下处 | 比较什么 | 容差 | 演练之后能否读到实际残差 |
|---|---|---|---|
| `wrappers.py:60-63` | 存下的 D 与 J0−J | 1e-9 mm（`wrappers.py:24`） | 能：每颗的最大值进 `pair/*_cl168/RUN_CHECKS.json`（`wrappers.py:61, 168, 288`；`joint_main.py:332`）。但两边是同一组 float64 的同一个减法：种子算 `D = J0 - J`（`cl131/scoring.py:99`），以 `repr` 写出、可逐位读回（`writers.py:200`；`joint_main.py:119`），joint 再做同一减法（`wrappers.py:59-60`），所以残差总是 0，与量级无关（推断） |
| `step1a.py:110-115` | 两条路径在前 2,000 次抽样上的比值与分子 | 1e-9（`step1a.py:26`） | 能：真实规模下 `prefix_check` 保留 `max_abs_ratio_diff` 与 `max_abs_numerator_diff`（`step1a.py:112, 151`），写进 `joint/INTEGRITY.json`（`joint_main.py:281`）；只在 n ≤ 4 时删成 `draws` 与 `defined_state_equal`（`step1a.py:206-211`；`common.py:34`）。只有来源与目标两颗都过闸的方向才有（`step1a.py:140`） |
| `readings.py:188, 198-205` | W1 = W2 + W4，按场景、点值、抽样三处 | 1e-9 mm | 能：三个数进 `joint/READINGS.json`（`readings.py:201-203`；`joint_main.py:293`）。只在至少两颗过闸时运行（`readings.py:107`） |
| `frozen/statistics_core.py:54` | 同一随机流两条路径的均值 | 1e-9（`assert`） | 不能：只有过与不过；开了优化就被去掉（R10） |
| `cl131/scoring.py:112, 120, 124-125` | 分解残差与 T6 残差 | 1e-6 mm（`cl131/scoring.py:28`） | 不能：`dec_max` 不进任何记录（`cl131/scoring.py:112`）；`T6_max_abs_mm` 只在给这一窗打分时的内存字典里（`cl131/scoring.py:130`），读取器只留六个字段（`scoring.py:98-99`；`seed_main.py:297`），`residual` 还是写出时禁用的字段名（`writers.py:45`） |
| `wrappers.py:93-94, 98-99` | CL168 的 H、J(S0)、Hdel 与种子的窗口表 | 1e-9 mm（`wrappers.py:22`） | 进 `pair/*_cl168/RUN_CHECKS.json`（`wrappers.py:91-92, 97, 288`）；两边取自同一组存下的值，残差总是 0（推断） |
| `wrappers.py:279-281` | CL168 与种子 T1 表的核对、自比、自删、自身 Spearman（`wrappers.py:292-323`） | 1e-9 与 1e-12（`wrappers.py:22-23`） | 能：进同一文件的 `reconciliation`（`wrappers.py:288`；`joint_main.py:332`） |
| `wrappers.py:465-474` | CL176：四个方向的五项和与封存的 CL168 T3、恒等式 mu+alpha+beta+resid = total（`wrappers.py:416`）、dH、R2 与 B7 | 1e-9 mm | 能：进 `pair/*_cl176/RUN_CHECKS.json`（`wrappers.py:475`；`joint_main.py:253, 332`）。三对都会走到（`joint_main.py:237`），随量级变 |
| `scoring.py:55-56` | 存下的概率之和为 1 | 1e-6 | 不能；与真值无关 |

要求真值是 30 帧、全为有限值的，不是容差，最先拦住的是合成提供者（`provider.py:157-158`：有 `has_gt`、(30,2)、全有限，否则以 `native_path` 停下）与种子扫描（`seed_main.py:175-176, 180-181`：有效位 (30,) 布尔、`gt` (30,2)）。之后还有 `cl298/cl298_core.py:163-164`（误差数组为 (n,30,2) 且有限）、`projection_sign.py:179-180`（S1 的目标有限）与 S1 核心的 `frozen/cl485_core.py:125-126`；后两处只让 S1 失败。real 模式下真实提供者另有自己的有限值停下（`provider.py:322-323`）。

做法，甲、乙都适用：

1. **坐标取自真实的无标签数据，不自造尺度。** 甲取三颗之一存下的 S0 Top-1 轨迹的前 30 帧、前 2 维（与 S1 取轨迹的方式相同：`projection_sign.py:176`）；乙取缓存历史做常速度外推。两者的坐标量级都等于读取器给真实预测打分时的量级。换入增益是同一真值下 S0 与换入后两条存下的轨迹的 ADE 之差（`frozen/cl172_analysis.py:165, 170`）；三角不等式只给它一个上界（两条轨迹的平均距离），实际大小还取决于真值落在哪里。纠正臂的增益不同：它是 1000·(mean|e| − mean|e − c|)，e = Y0 − y（`arms.py:106-107`；`cl298/cl244_core.py:19`；`cl298/cl298_core.py:174`）；在甲之下，对取作基底的那颗，e 就是负的噪声。所以噪声尺度直接决定 W 恒等式（`readings.py:177-205`）所检的那些量的大小，也就决定那一处的舍入残差。以上是推断，没有算过。
2. **噪声尺度在运行前写定，并写明出处。** 不看真值，我没有能给出“真实误差量级”的数据源。可选的有两种：(i) 写明的物理尺度，例如 3 秒末端几米；(ii) 训练侧场景上常速度外推的误差，这要另批用训练侧标签做这件事。由你定。噪声用写定种子的生成器，每个场景各用一条子流。
3. **运行之前由核对脚本核真值文件本身：**
   - 形状 (5867,30,2)、`float64`；
   - 有 `has_gt` 的场景 60 个数全为有限值，有效位全为 1；
   - 9 个原生排除为 NaN，且 `has_gt` 为假；
   - 每个场景的 `gt` 与所取轨迹之差的最大绝对值落在写定的上下界之间。下界是为了防止噪声为 0 时容差形同未测。

   只打印这几项过与不过。
4. **运行之后**，由核对脚本从演练产物取已落盘、且随量级变化的残差：W 恒等式的三个数（`joint/READINGS.json`）、step 1a 的两个前缀差（`joint/INTEGRITY.json`）、CL168 与 T1 表的核对和 CL176 的五项和与恒等式（`pair/*/RUN_CHECKS.json`）。每个都与它的容差并列。D−(J0−J) 与 CL168 对窗口表的两处两边逐位相同，只报它们是否为 0。`statistics_core`、`cl131/scoring.py` 与 `scoring.py:55-56` 没有落盘的残差，只能报“未停下”。W 恒等式与 step 1a 只在过闸时运行（`readings.py:107`；`step1a.py:140`）：闸不过时报“未覆盖”，不报“未停下”。这些是数值核对的余量，不是得分。是否另报 J 的数量级（10 的几次方，不报数值）须你定：在甲之下，它是预测侧信息。

盖不住：这些停下处在真实真值下的余量；真实真值里的 NaN 与无效帧（合成真值的有效位全为 1）。

**在真实规模上记录常驻内存，对照 12 GiB（CL559 第 3 点）。** 冻结核的上限是 `RSS_LIMIT_GB = 12.0`（`cl298/cl298_core.py:36`）。它读 `/proc/self/status` 的 VmRSS，按 kB/1048576 换算（`cl298/cl298_core.py:50-58`），即 12,884,901,888 字节。读不到读数时放行（`cl298/cl298_core.py:64`）。各检查点的读数在写出之前被删掉（`arms.py:151`）。

演练本身就是真实规模：三颗原账本、5,867 个窗口、正式配置的 `chunk` 与 `workers`。记录不改读取器，也不像 T2 那样在入口外再包一层（`m_timed.py`），而是由启动器 C 的演练副本在进程之外做：

1. 每个子进程用 `os.wait4` 收回，记 `ru_maxrss`（Linux 上单位是 kB），即这个进程整个生命期的峰值常驻内存；
2. 另起一个只读的采样线程，每 N 秒读一次 `/proc/<pid>/status` 的 VmRSS 与 VmHWM，N 写在签过的记录里。采样写到运行根之外的新文件，每行只有时间、进程号与两个数；
3. 报告每个进程的峰值、采样最大值，以及与 12,884,901,888 的差。全进程峰值低于上限时，arms 各检查点读到的同一进程 VmRSS 也在上限之下，但只到内核计数误差为止：误差大小未知，已有一次采样值比 VmHWM 与 maxrss 都高 2,318,336 字节（更正 01 C2）。高于上限也不证明 arms 一定停下：检查只在固定的 35 + ⌊n_rep/500⌋ 处读数（更正 01 已记）。

盖不住：真实提供者与真实标注占的内存（演练用合成提供者，还另持有合成真值数组，见更正 01 第 3 节最后一条）；随真值变化的规模，例如过不过闸决定走哪条分支。哪些规模随真值而变，我没有逐一读出。

**关上：** 没有一条能说全。**在前提 P 下降低：** R5a、R5d、R8、R12、R13b 中与 standin 共用的步骤、R18 中无条件取用的部分、R29 的前四个条件、R30（在写定的量级下）；另给 R6 一个真实预测下、进程外量得的全进程峰值。

**盖不住：** 真实提供者、真实标注、评估场景上的原生路径；只在 real 走的 `seed_main.py:105-106, 163-164`、`receipts.py:548`、`release.py:78-83`；真实放行本身；真实提供者改变后的导入搜索路径；由真值选出的分支与其中的字面句；资格不足的场景；演练之后的改动与瞬时失败。

### B 不看真值的并列暴露计数

**设计。** `count_tie_exposure.py`，每颗一个进程，只读三颗原账本：

1. 先核索引与每个分片的摘要，核 `top1` 等于 `probs` 第一个最大值的位置。
2. 对每个换入动作取存下的 Top-1 轨迹 `traj[a][top1[a]]`，(30, 2)。
3. 每颗、每窗报三个对数：**逐字节相同**（你要的数）；**数值相等**（另含只差正负零的）；**暴露**，即数值相等且不等于 S0 的 Top-1。最后一个才是保证会在“它是正的最大值”时并列的一类，A 的闸用它。
4. 逐窗表只写在 241 的新文件，键只有种子与 `superset_index`；标准输出只有每颗合计。不碰真值、标注与噪声账本。
5. 先在四个合成用例上跑通：相同的一对；只差正负零的一对；与 S0 相同的一对；只差一位的一对。脚本按 SHA 另批。

**这样一对在它是正的最大值时，`oracle176` 一定报并列吗？读代码：是。**

| 步 | 代码 | 为什么相等会传下去 |
|---|---|---|
| Top-1 的位置 | `preflight.py:131-132`；`scorer/ego_scorer.py:117` | 预检与打分器都取第一个最大值 |
| ADE | `cl131/scoring.py:74-75, 91`；`scorer/ego_scorer.py:95-98, 107, 118` | 只由这条轨迹、同一真值、同一掩码决定 |
| 落盘 | `scoring.py:33, 112`；`seed_main.py:307` | 同一个 float64 |
| 增益 | `frozen/cl172_analysis.py:165, 170` | `J[0] − J[换入]`，相等仍相等 |
| 并列 | `wrappers.py:329-332, 357-362, 421-422` | 命中不少于 2 个即计，随后停整个 joint，该种子过不过闸都一样 |

这是确定性浮点运算下的推断，没有执行。与 S0 相同的对增益为 0，永远不是正的最大值。

**关上：** 无，只把一种来源在读取之前量出来。**留下：** 不同轨迹恰好同一 ADE（要真值）；暴露的对也未必是最大值。所以计数既不证明会停，也不证明不会停；怎么处置由用户在读取之前定（规格第 61、243 行）。

### C 启动器

一个只用标准库的 Python 文件。正式与演练各一份、各一个永不覆盖的路径 `launch_read_<读取编号>.py`，只差记录的路径与 SHA 两个常量。**没有命令行参数。** 登记与锁的路径是脚本正文里两份共同的常量，在所有运行根之外。

签过的记录写定：用途与模式；配置、放行的路径与摘要（放行摘要只取自这里）；运行根、`task_root`、`TMPDIR`；解释器；包的全部成员与摘要（部署目录里若有 `code.tar` 也列入）；三颗种子全部无标签输入的清单与摘要；原生文件与库版本；搜索路径各目录；环境记录的路径与摘要（环境只以它为准，见下文 PYTHONPATH 一段）；T3 的路径、摘要与命令行；四个进程的命令行。

首条命令 `nvidia-smi`。启动之前先 `sha256sum -c` 核该文件批准过的摘要，然后：

```
setsid nohup nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/cl436_womd_reader/launch/launch_read_<读取编号>.py > /home/thsxw/cl436_womd_reader/launch/<读取编号>.<时刻>.out 2>&1 < /dev/null &
```

四个进程，工作目录是包根，环境只有白名单：

```
PY -B -m womdr.entry --config CFG --mode MODE --root RUN --release REL --release-sha REL_SHA seed 20261006
PY -B -m womdr.entry --config CFG --mode MODE --root RUN --release REL --release-sha REL_SHA seed 20261007
PY -B -m womdr.entry --config CFG --mode MODE --root RUN --release REL --release-sha REL_SHA seed 20261008
PY -B -m womdr.entry --config CFG --mode MODE --root RUN joint
```

| 步 | 做什么 | 不成立时 |
|---|---|---|
| 1 | 登记追加一行“被调用”并 fsync，早于任何检查 | 退出（此前的失败最多留下 `.out`） |
| 2 | 取独占锁。real 模式时：登记里已有这次评估的任何一次 real “将启动”，不论读取编号与运行根，一律拒绝 | 记录并退出 |
| 3 | 按记录逐项核摘要；搜索路径由一个与子进程同命令行旗标、同目录、同环境的探测进程给出；预算在这台机器上永远满足不了的也在此拒绝 | 记录并退出 |
| 3b | 导入核对（见下）：种子与 joint 各起一个探测子进程，按真实顺序把访问之后第一次发生的导入走一遍（清单见下），核每个模块实际载入的文件与摘要 | 记录并退出 |
| 4 | 在同一环境与目录里跑 T3 第 2 版：S1 的启动前核对（见下） | 记录并退出 |
| 5 | 先等容量够，**再**独占新建运行根并核其为空 | 记录并退出 |
| 6 | 每个进程之前重核第 3、3b、4 步与容量。运行根只许有：前几颗 `complete` 的状态、同一放行的记录、前几颗各一条 ACCESS、前几颗清单里的文件与三个共享文件。不许有 `STOP.json` 或后面种子的任何文件 | 容量不足就等并记录；其它即停 |
| 7 | 起进程之前先追加并 fsync “将启动：模式、读取编号、种子、运行根”，之后追加进程号。子进程继承锁，另成会话，输入为空，输出写到运行根之外的新文件。不设时限与地址空间上限 | — |
| 8 | 记返回码或终止信号、类别、该种子的状态与 ACCESS 条数、峰值常驻内存。成功须同时成立：返回码 0；`complete`；种子清单或 joint 清单重算差异 0；种子恰有一条 ACCESS | **第一个不成立即停：不起下一个，不重试** |
| 9 | 报 S1 状态；报 `joint/INTEGRITY.json` 的 `integrity_stop` 与 `original_implicated` | 有任何一项即报“完成但挂起”，不报成功 |

**须你与用户定的两处：**

- 启动前对真值源与标注文件只做存在与读权限检查（R5b）：按规格第 43、49、503 行的字面，这已是访问记录之前对受保护路径的查找。**未裁定之前不做。** 读取器自己在 real 模式下已经这样做了一处：构造提供者时就查标注文件是否存在（`provider.py:229, 247`），访问记录要到之后的扫描才写（`provider.py:282`）。裁定须同时涵盖它。
- 容量等待没有上限。第 1 颗已读之后谁有权结束等待，要先写下来。

**导入与绑定核对（第 3b 步；CL559 第 1 点）。** dev33 里的事实：

- **种子进程里有一批核模块在访问之后才第一次导入。** `item12.py:46-48` 导入 `cl240_core`、`cl247_core`、`cl253_core`。`arms.py:62-70` 导入 `adapters`、`analysis_core`、`cl240_core`、`cl243_core`、`cl259_core`、`cl298_core`、`stand_in`、`cl162.core`、`features`。`stand_in` 在模块顶部再导入 `cl244_run`、`prepare_womd` 等（`cl298/stand_in.py:10-25`），`cl244_run` 导入时又把自己的目录插到搜索路径最前（`cl298/cl244_run.py:28-29`）。其中五个在访问之前已经载入：预检的 `preflight.py:139-140` 由 `seed_main.py:131` 调用，早于第 136 行的挂钩准备，它导入 `adapters` 与 `features`；`adapters` 在模块顶部又导入 `cl162.core`、`cl240_core`、`cl243_core`（`cl298/adapters.py:14-16`）。所以真正在访问之后第一次载入的是 `cl247_core`、`cl253_core`、`analysis_core`、`cl259_core`、`cl298_core`、`stand_in` 及其带进来的模块。另有一个包内模块：噪声挂钩里的 `from .wrappers import spearman168`（`noise.py:432`）是种子进程第一次载入 `womdr.wrappers` 的地方（`womdr` 里只有 `item11`、`joint_main`、`noise` 导入它，前两个只在 joint 里：`S47`）；它是包内相对导入，不受搜索路径影响，字节在第 162 行的代码树核对里。
- **这些导入发生时，搜索路径已经被改过。** `bound_modules` 只由 `seed_main.py:113` 调用：它先经 `seed_main.py:43` 让 `cl131/scoring.py:36-37` 把 `scorer_dir` 放到最前（已在搜索路径里时不放），再在 `seed_main.py:44` 放 `frozen_dir`；随后载入的 `statistics_core` 导入 `cl172_analysis`（`frozen/statistics_core.py:4`），后者在模块顶部把自己的目录（同一个 frozen 目录）再插到最前（`frozen/cl172_analysis.py:24-25`）。real 模式下，提供者再放进 stage-0 代码目录与标注 proto 目录（`provider.py:251, 268`），stage-0 模块导入时又放进 UniTraj 根与 MetaDrive（`window_candidates_stage0_v2.py:22, 24`），real 模式共四个目录，与缺口表 R1 相同。所以访问之后的 `import cl298_core` 一类语句载入哪个文件，取决于以上每个目录里有没有同名文件。
- **清单核对只管到字节，管不到解析。** `release.py:315-338` 由 `seed_main.py:162` 调用：它把部署目录里全部 `.py`、`.md`、`.json` 的摘要与清单逐项比较（`release.py:287-294, 323-328`），再核那一刻已载入的包外模块（`release.py:329-332`）。所以访问之后才导入的包内文件，字节在第 162 行已经核过。核不到的是：这些导入实际解析到哪个文件（上一条的同名文件），第 162 行之后才第一次载入的包外模块，以及核过之后的改动。
- **joint 进程不核放行与清单（R2），但也改搜索路径。** joint 不导入 `seed_main`：joint 进程导入的 `womdr` 包内模块（静态闭包 14 个，S41 的 J 项）里没有 `seed_main` 与 `provider`，也没有一处碰 `sys.path`，所以 `seed_main.py:44` 轮不到 joint。但 `joint_main.py:236` 导入的 `frozen/cl172_analysis.py` 也是成员，它在模块顶部把自己的目录插到搜索路径最前（`frozen/cl172_analysis.py:24-25`；14 个模块里只有第 236 行导入它，`S47`）。所以只有第 236 行这一次导入完全由启动时的 `PYTHONPATH` 与工作目录决定；其后 `readings.py:83` 的 `cl253_core` 与 `load_core()` 里的 `cl485_core` 都先找这个目录。第 236 行在 `joint/THRESHOLDS.json` 写出（第 229 行）之后。T3 已有一个用例显示：`PYTHONPATH` 里没有 `<包>/frozen` 时，seed 子进程照常通过，因为 `bound_modules` 补上了；launch 子进程则失败（`s11\tests\expect11.py:33-39`）。

审查方记录（CL554 第 3 节）这一段，我现在有两处要反驳：第 39 行说 `cl162` 在访问之后才导入，实际在预检里经 `adapters` 已经载入（`cl298/adapters.py:14`）；第 41 行说 joint 进程一处也不经过改搜索路径的代码，那只对 `womdr` 的三处成立，joint 经 `frozen/cl172_analysis.py:25` 改了搜索路径。第 5 版及以前写的“没有要反驳的”是错的；S41 停止报告里“不受影响的结论”一条也错了，见更正 02。

**做法。** 新写一个只用标准库的探测脚本 `import_walk.py`。C 在第 3b 步用它起两个子进程，解释器、`-B`、工作目录、环境都与四个正式进程相同；环境由 C 以 `env=` 明确给出，不继承会话。

和 T3 第 2 版一样，脚本把两个提供者构造函数、`select_provider`、`consume_attempt` 换成拒绝并计数，计数须为 0。审计钩子按位置判：受保护位置一律拒绝；允许位置之外的打开一律计数，须为 0（做法同 `s12\preaccess\s1_prepare_check_r2.py:52-86`）。T3 的受保护位置只取自配置（第 52-54 行）；导入核对还要加上读取器从放行文件取的受保护位置，即定位器所在目录与标注文件所在目录（`release.py:74-84`）。real 模式第 6 步的允许位置要在签过的记录里另列：stage-0 代码目录、UniTraj 根、MetaDrive、scenarionet 所在环境（stage-0 模块导入时会读 `window_candidates_stage0_v2.py:28, 42` 那两个文件）与 proto 目录；proto 目录与读取器一样取自放行文件（`provider.py:245-246`）。不读真值，不写任何文件。

- **seed 子进程，按种子进程的真实顺序走：**
  1. `from womdr import seed_main`；
  2. `hooks.default_hooks(cfg)`，四个阶段全开；
  3. `seed_main.bound_modules(cfg)`；
  4. `preflight.py:139-140` 的两个导入；
  5. S1 的 `load_core()`；
  6. 只在 real 模式：按 `provider.py:251-252, 268-269` 的顺序插入两个目录，导入 stage-0 模块与 proto 模块，**不构造数据集**。proto 目录若落在受保护位置之内，审计钩子会拒绝；这时停下报告，不绕开；
  7. 按挂钩运行的顺序（`hooks.py:24-38`：item12、S1、arms、noise）执行 `item12.py:46-48`、`arms.py:62-70` 与 `noise.py:422, 432` 的导入语句。
- **joint 子进程：** `from womdr import joint_main`，再按真实顺序执行：`joint_main.py:218, 236, 274, 285, 289` 的导入；`readings.py:83` 的导入（真实 joint 里它在 `assemble` 之内，`joint_main.py:290`，只在至少两颗过闸时运行）；`joint_main.py:308` 的导入；一次 `projection_sign_joint.load_core()`。
- **每一步之后**，比较 `sys.modules` 前后的差。每个新载入的模块记下模块名、`__file__` 的真实路径、SHA-256，以及那一刻的 `sys.path`。
- **期望表写在签过的记录里，seed 与 joint 各一张。** 每个子进程载入的模块必须与自己那张表逐项相同：包内模块解析到包内，摘要等于成员表（`dev33.tar.sha256` 那样的表）；包外模块的路径与摘要等于表里的值。两张表不同：seed 经 `adapters` 载入包外的 `cl162.core` 与 `cl162.features_v1`（`cl298/adapters.py:14`），joint 的静态导入闭包里没有 `cl162`（`S47`）。对最终代码清单，与 `release.py:330-332` 相同的比较是单向的：每个载入的包外文件都在 `files` 里且摘要相同，清单里多出的项不报。多一个、少一个、路径或摘要不同、`sys.path` 与记录不同：C 记录并退出，什么都不起。
- **标准输出只打一行 JSON：** 两个子进程各自是否通过、比较了几个模块、不符的模块名。只有模块名，不打印数据路径。

**做不到的：**
- 探测进程与真正的种子进程是两个进程，核与用之间的时间差留着（前提 P）。
- 只走导入语句，不走这些模块在访问之后的其它代码。
- 若某个模块顶部有读文件的代码，审计钩子只能拦受保护位置、数出其它文件，不能证明真实进程里读的是同一份。
- 与 `match_manifest` 一样，`site-packages`、`dist-packages` 与 `sys.prefix` 之下的模块不算摘要（`release.py:277-284, 304-308`），其中有 stage-0 模块按文件路径从另一个环境载入的 `scenarionet`（`window_candidates_stage0_v2.py:27-32`）与扩展模块。这些只看得到版本与路径；字节只到签过的记录里原生文件清单点名的为止（R1、R10）。

读取器里的改法是 R5d 改代码一栏：全部提前到清单核对之前导入。它也只是部分：joint 没有清单核对（R2），real 模式提供者的导入仍在核对之后（R1）。不在这次范围。

**PYTHONPATH 由谁设、写在哪、怎样进放行记录。**

- **由谁设：** 现在只有测试脚本设它（`s12\remote\master33.sh` 第 19 行，四个目录：包根、`cl298`、`frozen`、`policy_pipeline_v1_2_cl224/supp01/code`）。正式读取时由 C 设：值只写在下面那份环境记录里，C 以 `env=` 明确传给每个子进程，含第 3 步探测、T3 与导入核对的子进程，不从会话继承。
- **写在哪个文件：** 我建议另写一份“环境记录”：解释器的路径与摘要、全部环境变量、工作目录。环境只以这一份为准：签过的启动记录不另列白名单，只引用它的路径与摘要，第 3 步按它核。白名单须含 `environment.py:67-89` 要求的全部：`OMP_NUM_THREADS`、`MKL_NUM_THREADS`、`OPENBLAS_NUM_THREADS` 都是 1（`environment.py:20, 67`），`CUDA_VISIBLE_DEVICES` 为空（第 69 行），`TMPDIR` 在 `task_root` 之内且存在（第 82-84 行），`PYTHONDONTWRITEBYTECODE=1`（第 88 行）；另加 `PYTHONPATH`、`PYTHONNOUSERSITE=1`，不得有 `PYTHONOPTIMIZE`。
- **怎样进放行记录：** 读取器写的 `run/RELEASE.json` 没有这一项（它的键是 `release.py:250-253` 的摘要加 `recorded_by_seed`，`seed_main.py:82`），读取器也不核搜索路径。最终代码清单只按真实路径绑定第 162 行那一刻已载入的包外文件（`release.py:297-312, 329-332`）。不改代码能做的是：把环境记录的摘要写进放行文件（`--release` 指向的那份）里一个读取器不读的键。放行文件的摘要由 `release.py:135` 核过，并作为 `release_sha256` 写进 `run/RELEASE.json`，于是从运行记录能追到 `PYTHONPATH`。但读取器自己不核它；要读取器核，就是 R3 一类的代码改动。这里没有循环引用：环境记录不引用放行，放行引用环境记录，启动记录引用两者。这条线只连到种子：joint 的命令行没有 `--release`，入口调用 `run_joint` 时也不带放行（`entry.py:69`）；joint 只经 C 与环境记录相连。

**S1 的启动前核对（第 4 步；CL559 第 2 点）。** 事实照你写的：`hooks.py:28-32` 导入失败时换成替代品；`projection_sign.py:218-222` 的 `prepare` 接住 `load_core()` 的失败，种子照常读真值；`projection_sign_joint.py:121-125` 里一颗可判读种子的 S1 失败就使站点读法为空。种子一侧的失败隔离是登记补充第 190 行与修订 01 r3 第 40 行规定的；一颗可判读种子失败就使站点读法为空，是修订 01 r3 第 37 行（第 282 项）规定的。读取器不改。

T3 第 2 版（`s12\preaccess\s1_prepare_check_r2.py`，`2dc8d5fefc28e6e2819c0adf73b165476090bd4dec5bb3f72b2d7df9cd9500aa`，等你按 SHA 批准）已经在做这件事，C 第 4 步就是跑它：

| 你要的 | T3 第 2 版里在哪 |
|---|---|
| 正式环境 | 只在说明里要求用正式环境运行（第 7 行）。代码只核配置摘要、工作目录是包根、不写字节码（第 147-150 行；`-B` 或 `PYTHONDONTWRITEBYTECODE=1` 都能满足），不核解释器、`PYTHONPATH` 与变量；子进程用同一解释器加 `-B`，不传 `env=`，继承父进程的环境（第 153、156 行）。正式环境只能靠 C 以 `env=` 给出 |
| `hooks.py:28-32` 的导入 | launch 与 seed 子进程调用 `hooks.default_hooks(...)`，要求拿到的是包里的 `ProjectionSignHook`，不是替代品（第 103-106 行） |
| 实际运行 `load_core()` | 对三颗各调一次 `hook.prepare`，也就是 `load_core()`，要求返回核心、没有失败类别（第 109-112、126-127 行）。seed 子进程先调 `bound_modules`（第 107-108 行）；joint 子进程直接调 `load_core()` 与 `wording()`（第 91-96 行） |
| 不过就不启动 | 任一子进程不过，返回码就是 1（第 128-131、163-166 行）；C 第 4 步记录并退出，这时运行根还没建 |

**我只改 C：T3 从“启动前一次”改成每个进程之前都跑（第 6 步）。** 理由是 S1 的 `prepare` 由每颗种子各自做，三颗之间文件若被换掉，只有逐颗再核才看得到。dev33 上 T3 演练的全部用例一共用了约 5 秒（第 2 部分 `t3` 一步，03:38:41 至 03:38:46，`s12\records\POLL_20261123_093829.txt`）。

T3 不做的：只开 S1 一个阶段（第 103 行），其它阶段的导入归第 3b 步；不跑环境与放行检查；它与种子进程之间仍有时间差；它的 joint 子进程只导入 `joint_main`、不执行第 236 行（第 88-96 行），所以调 `load_core()` 时的搜索路径与真实 joint 不同，这一点由第 3b 步的 joint 子进程补上。

**不续跑。** 起过进程之后的任何继续都要另一份单独审的续跑启动器、新签的记录与裁定，并须与被拒那次的配置、模式、代码、放行逐项相同。只换一份记录做不到：运行根已经存在。

**关上（只管经它的启动）：** R5c、R20、R24、R28 的“无声”一面。**降低：** R1–R4、R5d、R9、R10、R12、R13a 中容量与顺序两类、R16、R21–R23。**留下：** 直接调用入口、改登记；第 1 步之前的失败没有记录；核与用之间的时间差；被杀、断电。

### D 窄改动（只是草图）

草图第 2 版：`s12\src\SKETCH_D_dev33_not_applied_r2.diff`（`19f352043a4cc7a87f7893a17a1a4396d97800f66fe07b13ef4888ae294f1c25`）。成员：`seed_main.py`、`writers.py`、`release.py`、`joint_main.py`、`entry.py`；另须改 `standin/harness.py` 的预期（未画）。只核过锚点各一处、改后能解析；没有应用、没有运行。

- **(a)** 第 1 颗在别的种子已有状态或 ACCESS 时拒绝。它只是“新运行根”的一部分：不查残留的放行记录、停止记录与产物。
- **(b)** 第一次写状态开始之前的停止不写状态、不写 `STOP.json`；类别上标准输出，返回码不变。从那次写开始一切照旧（结果不明也算已记）。
- **(c)** 运行根里有非 standin 写下的放行记录时拒绝 standin，**种子与 joint 都拒**，不写任何文件，类别 `standin_in_released_root`。为此放行记录加一个 `mode` 键；没有这个键即拒绝。只对先后启动成立，重叠启动需要锁（R22）。

**(b) 丢掉的记录：** 经 C 的启动只剩返回码、类别、状态（阶段没有：`entry.py:72-73` 不打印）；不经 C 的误启动一条持久记录都没有；而且返回码与类别分不清“没记”与“已消耗”。若用户认为第 503 行要求读取器自己留记录，就得另加一份不消耗种子的尝试记录，那已超出你要的 (b)。

**(b) 不管 joint：** 提前误启动的 joint 仍写下独占的 `STOP.json`，它会吞掉以后真正失败的记录（`writers.py:232-235`），也会让 C 第 6 步停下。现行代码下提前误启动的第 2、3 颗也一样（类别 `seed_order`，`writers.py:134, 233`），会吞掉第 1 颗以后的失败记录；(b) 对种子去掉了这一点，对 joint 没有。

**改变的替身预期：**

| # | 位置 | 改成什么 |
|---|---|---|
| 1 | `standin/harness.py:379-383` | 不再有 `STOP.json`；类别从标准输出取，另查没有状态 |
| 2 | `standin/harness.py:385-389` | 同上；阶段不再可比 |
| 3 | `standin/harness.py:452-455` | 同上 |
| 4 | `standin/harness.py:456` | 换一个第 111 行以后停下的用例 |
| 5 | `s12\tests\t33_check.py:491-499, 540-543` | `order_branch`、`env_branch`、`refusal_entry` 没有状态文件，从运行根表里消失 |
| 6 | `run/RELEASE.json` | 多一个 `mode` 键；现有两处检查只取别的键（`standin/harness_s02.py:484-486`、`standin/harness_supp.py:162-167`） |
| 7 | 第一个停下的是第 1 或第 2 颗的各队列 | `STATUS.json` 里后面几颗不再有 `stopped`。现有检查不比它，须新加一项 |
| 8 | `s12\tests\t33_check.py:243-248`、`t33_expect.py:95-96` | 新检查名与运行根须版本化；对存档 dev29、dev32 的预检要保留旧预期，否则序列停在预检 |

须新增：误启动第 2 颗之后第 1 颗照常完成；带别颗记录时拒绝第 1 颗且不写；(c) 对种子与 joint 各一例；第一次写状态前后各一例被杀。“被拒之后在同一运行根再启动并完成”一例还要先裁定规格第 460 行。测试文件里我没有读全的（边界、计数、参照各脚本）不在这张表的保证之内。

**现行行为没有测试（CL559 第 4 点）。** 我按你的检索复核了 `standin/` 下的 18 个文件（`S41`）：

- `standin` 里提到 `attempt_consumed` 的只有两处：已完成的种子再启动被拒，状态不变（`standin/harness.py:368-378`）；提供者层面，同一运行根里已有 ACCESS 之后，新建的提供者被拒（`standin/rehearse_real.py:345-350`）。两处都不是访问之前被拒之后的再启动。
- 访问之前被拒的用例有四个，各用一个新运行根：顺序、环境、joint（`standin/harness.py:379-393`）与不带放行的 real 启动 `refusal_entry`（`standin/harness.py:446-455`）。它们查返回码与类别，有的还查阶段与没有 ACCESS；之后都不在同一运行根里再启动。
- 没有一处断言 `STATUS.json` 里某颗种子的状态是 `stopped`、`access` 或 `preflight`。`standin/` 里出现这些字样的地方，是返回码映射的输入（`standin/harness.py:396-400`）、停止记录的 `stage`（`standin/harness.py:622, 650`）与 `standin/real_preaccess.py:102, 134`。读 `STATUS.json` 的有：`standin/harness.py:369, 372, 376`（查 `complete`、ACCESS 条数与逐字节不变）、`standin/harness_s02.py:472-481`（查 `complete` 与 ACCESS 条数），以及改写清单摘要的 `standin/harness_more.py:318-323`。
- 我自己的测试（`s12\tests\t33_check.py:491-500`）只列各运行根里 `complete` 的种子，同样不比 `stopped`。

所以：访问之前被拒会留下 `STATUS.json`，这一点替身测试执行过，并由 `s12\tests\t33_check.py:494, 540-543` 按文件在不在与存档 dev29 比较；但没有测试断言那颗种子的状态是 `stopped`，也没有测试在同一运行根再启动它。“在同一运行根里永远做不成”是读代码读出来的（`seed_main.py:63-64, 111, 326-336`），没有测试执行过。

**新用例：访问之前停下 → 记下什么 → 能否再启动。** 都在替身模式、一次性运行根里做。预期按 D 是否采纳分两列。“能否再启动”在第 1 颗已读之后的预期，要等对第 503 行的裁定；未裁定之前只写代码行为。N1–N3 的“采纳 D 之后”一列（被拒之后在同一运行根再启动并完成）还要等对规格第 460 行的裁定（上面“须新增”一段）。

| # | 情形 | dev33 现行（先补，用来钉住现行行为） | 采纳 D 之后 |
|---|---|---|---|
| N1 | 第 1 颗因环境被拒（例如 `OMP_NUM_THREADS=2`），同一运行根再以正确环境启动第 1 颗 | 第一次：返回码 4，第 1 颗 `stopped`，`run/STOP.json` 类别 `environment`，没有 ACCESS。第二次：返回码 4，类别 `attempt_consumed`，`STATUS.json` 逐字节不变 | 第一次：返回码 4，类别在标准输出，没有 `STATUS.json`、`STOP.json`、ACCESS。第二次：完成，恰有一条 ACCESS |
| N2 | 第 1 颗因放行被拒（摘要不符），同一运行根再带正确放行启动 | 同 N1，第一次的类别是 `release_refused` | 同 N1 |
| N3 | 第 1 颗尚未开始时第 2 颗被提前启动，之后按顺序启动第 1、2、3 颗 | 第 2 颗 `stopped`（`seed_order`）。第 1 颗照常完成并读真值。第 2 颗再启动被拒（`attempt_consumed`），joint 做不成 | 第 2 颗不留状态；三颗与 joint 依次完成 |
| N4 | 第 1 颗完成（已读）之后，第 2 颗因环境被拒，再以正确环境启动第 2 颗 | 第 2 颗 `stopped`，再启动被拒；第 3 颗因顺序被拒；joint 做不成 | 代码上第 2 颗不留状态，再启动能完成。**这样做许不许须先裁定**（我的读法是不许，见下一段）。裁定为不许时，这个用例改成“C 不再启动、报告停下”，归 C 的演练测，不归读取器测 |
| N5 | 第 1 颗完成之后，第 3 颗被提前启动，再按顺序启动第 2、3 颗 | 第 3 颗 `stopped`；第 2 颗照常读真值；第 3 颗再启动被拒 | 第 3 颗不留状态；许不许同 N4 |
| N6 | 第 1 颗在第一次写状态之后、ACCESS 之前停下（例如回执不过），同一运行根再启动 | `stopped`，再启动被拒 | 不变：D(b) 只管第一次写状态之前。这就是 R13b |
| N7 | N1–N5 与 N8–N10 各自做完之后，运行根里留下什么 | 列出文件与 `STATUS.json` 全文（替身数据，可以打印） | 同左，另断言：被拒于第一次写状态之前的那次启动，没有在 `run/STATUS.json` 里留下该颗的条目，也没有写 `run/STOP.json`。`STATUS.json` 本身仍在：同一运行根后来完成的启动或已完成的第 1 颗会写它（`seed_main.py:111, 324`） |
| N8 | 第 1 颗完成之后，第 2 颗（另一例：前两颗都已完成，第 3 颗）在第一次写状态之后、ACCESS 之前停下（例如回执不过，`seed_main.py:138` 起），同一运行根再启动 | `stopped`，再启动被拒（`attempt_consumed`）；后面的种子因顺序被拒；joint 做不成。现有队列 `receipt_mismatch`（第 2 颗）、`control_fail`（第 3 颗）记下这种停下，但不再启动（`standin/harness.py:641`） | 不变：D(b) 只管第一次写状态之前。这是 R13b 对第 2、3 颗的情形 |
| N9 | 第 1 颗完成之后，第 2 颗因放行被拒（`verify_release`，`seed_main.py:105-108`，在第一次写状态之前），再带正确放行启动 | 同 N4，类别 `release_refused` | 同 N4。另一例：第 2 颗在清单阶段被拒（`release.py:319-337`，在第一次写状态之后），采纳 D 之后仍消耗该颗，同 N8 |
| N10 | 第 1、2 颗都完成之后，第 3 颗因环境被拒，再以正确环境启动第 3 颗 | 第 3 颗 `stopped`，再启动被拒；joint 做不成 | 同 N4，许不许须先裁定 |

N1–N10 只用合成数据。“现行”一列在 dev33 上就能执行，用来把现行行为变成测过的。“采纳 D 之后”一列要在重建后的包上做（本节开头第 3 条）。它们与上面第 1–8 项预期变更的关系：第 4 项要换的用例由 N6 充当。第 7 项要新加的比较不能由 N7 代替：它要对现有的停止分支队列（第一个停下的是第 1 或第 2 颗，例如 `standin/harness.py:496` 的 `gate_fail`；不论前面结果总起三颗，`standin/harness.py:60`）另加一项 `run/STATUS.json` 的比较；现有的 `statuses` 读的是 `INPUT_STATUS.json`（`standin/harness.py:76`）。N7 只看新运行根。

**它碰到的条文（原文由脚本取出）。** 你点名的七处：

规格第 12 行：

> 4. **Preflight and failure.** “真值运行只做一次；中途失败即停，不改代码重跑。” (A:559). Exhaust every label-free check before enabling a real source. An attempted real opening consumes the access.

规格第 43 行：

> 7. **Reader release, before seed 1.** The launch verifies (i) three completed trainings and final epoch-100 checkpoint identities, (ii) the approved, timestamped and pushed scientific freeze and governing specifications, (iii) each signed P/T/U/K/R/V/pseudo-truth/seal pass and resolved R investigations for all three, (iv) launch-time producer pins, all three ten-set seals and signed 30-set root verified to leaf, (v) signed final code/dependency/input/table/feature manifests and prospective freeze, (vi) successful full-entry stand-in, independent recomputation within its stated scope, and integrated production scorer equivalence, and (vii) actual release for this separate read, fresh run state and no prior attempted access for this seed. Record verification before real lookup. Any absent, stale, unsigned required receipt or mismatch blocks startup. A:553–559,564,573–574; Z:11; W:134; X:70; Y:28. A declared missing input during a completed run never waives a pre-read seal.

规格第 49 行：

> 1. Use the released bytes in registered seed order. Durably log seed, time, source identity and purpose before the first real lookup/open, including annotation lookup. On a failed log, stop before opening. Authenticate source bytes during their single scan. Inspect the SDC scoring-frame validity bits in this scan. Keep the anchor transform and scoring coordinates in seed RAM only for the eligible cached survivors identified in step 2. No two-pass reload for eligibility, CV, oracle, tuning, noise, profile or wrapper descriptions.

规格第 503 行：

> A pre-read failure blocks the real entry before any protected lookup. A failed opening, read, unexpected numerical/identity/serialization failure or nonzero wrapper return ends the real run. Close the provider, withhold dependent completion markers, record only safe status/provenance. No resumed seed, code change, second opening or repaired run supplies an interpretation. A usable process can return a failed usability gate; that is a registered result. A mathematical NA, reasoned whole-input absence or inapplicable reading follows its registered dependency rule, without filling zeros. Record attempts and state before lookup, including a failed first opening (A:557–559,574; Z:11; W:83,134).

补充说明 04 第 559 行：

> 6. 真值运行只做一次；中途失败即停，不改代码重跑。

补充说明 04 第 574 行：

> 5. 最终放行读取器（读取器放行）：要求三颗种子都训完、本补充说明已打时间戳、封存与闸的回执齐全并签收、整合打分程序与替身等价。之后每颗种子读一次真值；运行失败即停。

补充 03 第 39 行：

> 7. **重启时先查重**（复核判断 6）。已完成的种子被重复启动时，现在可能先走环境或放行检查，把 complete 改成 stopped。把"本种子已有记录"的判断放到最前面，命中即返回，不改任何已有文件。

我另外查到的：

补充说明 04 第 233 行：

> - 一次读取：诊断只用存下的键与标量，不重读真值，修复后的重跑不进任何判读。

补充说明 04 第 646 行：

> - 不在 WOMD 上做任何调整后重跑：第 13–15 项只算一次。

规格第 41 行：

> 5. Verify integrated reader/provider/aggregation/writer and CL168/176 bindings, final schema and path permissions, expected computation/IO capacity and approved resource budget under W:130 and Z:7–11. Identify real-access record location and fresh task-owned outputs. Verify policy against spills, temporary output and failure serializers. Check reviewed CL307 conditional verdict, the stand-in result including both wrappers and independent step 1a, the shared-matrix prefix and production scorer equivalence. Exercise the integer/ID and numeric invariants on stand-ins only. Resolve any Open disposition required for the actual schema/logic before pinning it.

规格第 445 行：

> | run/RELEASE.json, run/ACCESS_<seed>.jsonl, run/STATUS.json | K/L, signed-manifest digests, run/seed identity, intended source and purpose, time and status; no returned labels | Controller and auditor on 241; commit access entry before lookup; publish only counts/status/hashes |

规格第 456 行：

> | joint/RESULTS.csv, READINGS.json, FORECASTS.csv, SHA256SUMS.txt, DONE; on failure run/STOP.json | G/K/L. Registered aggregates with units, levels, support and counts, statuses and authorized literal text; two forecast lists keyed separately; dependency-cleared failure report. Safe metadata only before release. Never promote failed staging. | Aggregate export/reviewer only after reconciliation (or expressly allowed, flagged incomplete reporting). Fine-grained files and D stay on 241 |

规格第 460 行：

> Use **one pre-freeze invocation of the production entry** with a synthetic provider selected before construction or resolution of any real label, annotation or source locator. A suite of named synthetic cohorts/branch records in that invocation exercises mutually exclusive successful and stopping paths in isolated contexts. A stop ends its synthetic case. Observe its returned state from the harness; do not turn a real stop into a branch that resumes scoring. Do not run the real provider as a test. W:119–128; A:553,594–596,604–608.

规格第 14 行：

> 6. **Stand-in and freeze.** “第 9–15 项的全部代码（含 C-train 的偏差表、N6 与各描述臂、调参与打分，以及第 9、10 项第 1a 步的取数与跨种子查表；F0 特征与折表已有）在不读评估真值的核对上通过，用替身真值把读取真值的那个入口从头到尾干跑一次，然后冻结并取 SHA。” (A:553). The normal entry, including the joint consumer, must pass its end-to-end stand-in before its bytes are frozen.

| 条文 | (a)、(b)、(c) 与它的关系 |
|---|---|
| 12、49 | 不碰：第一次写状态之前没有受保护的打开，ACCESS 的写法不动 |
| 43 | (a) 落实 “fresh run state” 的一部分 |
| 503、559、574、233、646 | **冲突，须先裁定四问：** 第 1 颗已读之后，访问之前的非零返回是否终止整次运行；再启动是否是 “resumed seed”；是否是修复后的重跑、两次之间允许改什么；尝试记在哪里。**我的读法（与 F 相同）：第一次读取之前不受这些限制；第 1 颗已读之后前三问都读成不许** |
| 41、445、456 | (b) 去掉第一次写状态之前的失败在运行根里的两种记录，须与第 503 行一并裁定 |
| 460、14 | 新用例与重建：须在最终字节上重做一次端到端替身 |
| 补充 03 | 不违反：查重仍是第一步，命中原样返回 |
| 补充 02 第 10 项（代码注释所引，我没有读原文） | (b) 收窄“每次失败都有记录” |

**D 与 F 共用的读法：原文与推理（CL559 第 2 节）。** 规格第 503 行与补充说明 04 第 559 行的原文见上面照录的两段。我的推理分三步。

1. **第 503 行。**
   - 第 1 句 “A pre-read failure blocks the real entry before any protected lookup.” 只说读取之前的失败挡住这一次进入，没说它终止整次运行。
   - 但规格第 7 行把 “the real entry” 用于整次真实读取：“A:553–574 governs the real entry, including its unsuccessful paths.” 照这一用法，第 1 句的 “blocks the real entry” 也可以读成挡住整次真实读取；上一句的“这一次进入”是我加的词。这一点两种读法都要掂量。
   - 第 2 句列举终止整次运行的失败：打开失败、读取失败、意外的数值、身份或序列化失败、包装器的非零返回。读取之前被拒不在其中。这里的 “wrapper” 指 CL168、CL176 两个包装器阶段：规格第 41、455、486 行用这个词，第 61、243 行描述这两步并引包装器移植规格 W（第 588 行）。它们的非零返回就是入口 joint 一步的返回码 3、5、7（`entry.py:11-12`）；种子的登记停止是返回码 4，不在其中。
   - 第 4 句 “No resumed seed, code change, second opening or repaired run supplies an interpretation.”
   - 最后一句 “Record attempts and state before lookup, including a failed first opening” 只要求记下，没说记下之后不能再启动。
2. **第 12、43 行。** 规格第 12 行在引用补充说明 04 第 559 行之后，紧接着把它落实为 “An attempted real opening consumes the access.”：消耗读取的是尝试打开。第 43 行 (vii) 要求的是 “no prior attempted access for this seed”。
3. **补充说明 04 第 559 行：** “真值运行只做一次；中途失败即停，不改代码重跑。”

**我的读法：**
- **第一次读取之前**（三颗都没有 ACCESS），被拒的启动没有花掉任何读取。第 503 行第 1 句只挡住这一次进入；第 12、43 行的条件（没有尝试过的打开）仍然成立；“真值运行”还没开始，谈不上“中途”。所以 D(b) 之后照常再启动，不违反现文。
- **第 1 颗已读之后**，我把“真值运行”读成三颗种子与 joint 合起来的一次运行，因为第 559 行与第 574 行（“之后每颗种子读一次真值；运行失败即停”）同在补充说明 04 第 8 节“先后顺序”（第 551–575 行）：第 559 行是它的第 6 项，第 574 行是它第 9 项“先后次序”（第 565 行起）的第 5 步，即读取器放行。规格把两行分别引在第 12 行 “Preflight and failure” 与第 13 行 “Release” 之下，所以同在一节只是较弱的依据。这时第 2、3 颗被拒，是这次运行中途的失败，应“即停”；再启动它，属于第 503 行第 4 句的 “resumed seed” 一类。所以我取不许。

**最强的反方，我驳不倒：**
- 第 12 行恰好是规格对第 559 行的落实，它把消耗读取限定为“尝试打开”。第 503 行第 1、2 句把“挡住”与“终止”分得很清楚，读取之前被拒明确只算“挡住”。照这样读，第 2、3 颗在打开之前被拒，该颗的读取没有花掉；“中途失败”指第 2 句列举的那些失败；再启动不违反现文。
- “不改代码重跑”的限定词是“改代码”，同一代码、同一配置的再启动不在它的字面之内。
- “resumed” 通常指接着做一个做了一半的种子，而被拒的种子一行都没有做。

**我仍取不许，理由只有一条：** 第 559 行的“只做一次”“即停”没有给读取之前的拒绝留例外；第 1 颗读过之后再启动第 2 颗，就是在同一次真值运行里出现了对同一颗的第二次启动。这是推断，条文没有明说。

若要在同一运行根里再启动被拒的种子，两种读法下代码都要 D(b)。照我的读法、不修订规格时，第一次读取之前还有另一条路：换新运行根、重出放行（R7 的操作规则）；这时 D(b) 只是把“第 1 颗已读之后不再启动”从读取器挪到 C 来管。区别在于：照反方读，不需要修订规格，只需要一份允许并记录这第二次启动的续跑启动器（或在 C 里允许并记录）；照我的读法，还要在读取之前修订规格。容量一类改为等待的那条路，两种读法下都不需要再启动。由用户定。

**R13-13 的十一项，在有了 (a)、(b)、A、C 之后还多买到什么：**

| # | 项 | 还多买到 | 代价或条件 |
|---|---|---|---|
| 1 | 分开访问前、访问后两种状态 | 第 111 行至 ACCESS 之间的停止可以重来，确定性的也一样 | 需第 3–6 项；再读风险；第 503 行 |
| 2 | 锁与单调状态 | 不经 C 的重叠启动；使 (c) 不受竞争 | 较小 |
| 3 | `access` 状态挪到 ACCESS 落盘之后 | 第 1 项的前提 | 动访问边界 |
| 4 | 放行记录幂等 | 第 1 项的前提 | 较小 |
| 5 | 每次再启动绑定同一配置、模式、代码、放行 | **实质：** (b) 之后被拒的第 1 颗不留任何东西，换了配置再启动查不出。允许再启动就必须有它 | 较小 |
| 6 | 每次尝试各一份停止记录 | 被拒的 joint 不再吞掉以后的失败记录；第 1 项的前提 | 改写出允许表 |
| 7 | 不读的收尾、joint 重来 | R13c、R17 的一部分 | 第 503 行；F |
| 8 | 第一次 ACCESS 之前三颗全检 | **实质：** 按真实放行核第 2、3 颗（例如 30 组总根里各自的摘要：`release.py:234-241`、`noise.py:216-220`）。A 用的是演练放行，C 不做预检 | 也可用一份读取前脚本做，不改读取器 |
| 9 | “没记”与“已消耗”的标志 | (b) 需要它，否则分不清 | 改标准输出 |
| 10 | 各边界被杀再启动的测试 | (b) 本身需要一部分 | 测试时间 |
| 11 | 新代码清单与放行证据 | (a)、(b) 本身需要 | 重建、最终字节上的全套替身与核对、新冻结证据；dev33 的正式规模读数能否沿用须裁定 |

**关上：** R16（就第一次读取之前种子的误启动而言；之后发生的须裁定）；R9 中已有真实放行记录的一段（先后启动时）。**部分：** R13a、R7 的前一段：只去掉代码里的阻挡；照我的读法，续跑还要修订与另一份启动器，照反方读，只要一份允许并记录再启动的启动器。**留下：** R13b、R13c、joint 的误启动。

### E 运行根离开共享盘

**三颗种子与 joint 的产物总字节数：等两次正式规模运行写完**，取 `SIZES_dev32_formal.json` 与 `SIZES_dev33_formal.json` 的 `total`，另列各颗、S1 与宿主。现在没有读数。

**现行代码下能否把运行根、`task_root`、`TMPDIR` 都放在 241 的 `/home`：能，条件如下。**

| 条件 | 代码 |
|---|---|
| `task_root` 是绝对路径；运行根与 `TMPDIR` 解析之后都在其内、都在 `/home` 那个设备上（符号链接到 `/mnt/evo` 会恢复 70 GB 留底） | `environment.py:24, 33-40, 79-82` |
| `TMPDIR` 存在且可写（否则回落 `/tmp` 而被拒） | `environment.py:82-87` |
| 每个进程启动时 `/home` 空闲减 `disk_bytes` 不少于 1 GB；每次写出留 1 GB | `environment.py:95`；`writers.py:105-113` |
| **`/mnt/evo` 仍须有 70 GB 空闲**，与运行根放哪无关 | `environment.py:97-98` |
| 放行与两份凭据写的是这个运行根 | `release.py:139, 223-225`；`provider.py:225` |
| 输入留在原处：`formal_root` 只约束 stage-0、排除表与 stage-A 所列文件，分片各受自己目录约束 | `inputs.py:28-32, 64, 94`；`preflight.py:226` |

读取器自己据以行事的硬路径只有 `environment.py:19`（被导入的核模块里另有两处，未见入口走到：`cl298/adapters.py:25`、`cl298/prepare_womd.py:57`，只读代码）。两次正式规模运行的这三个位置已经都在 `/home/thsxw/cl436_womd_reader` 之下；241 上 `/home` 与 `/mnt/evo` 是两个挂载（`s12\records\SSH_s11_r10_wait_formal_cohort.txt`）。

**关上：** 读取之后因 `/mnt/evo` 被写满而失败的写出。**留下：** 启动时的 70 GB 检查（R13a）；输入仍在 `/mnt/evo`；`/home` 自身。

### F joint 在逐字节副本上重来，是否合于规格第 503 行

**我的读法：按现文不合；其中一种情形文字没有明说。**

| 情形 | 读法 | 决定它的行 |
|---|---|---|
| 确定性失败，或修复、改码、调整之后重来 | **明确不许** | 503 第 2、4 句；补充说明 04 第 233、559、646 行；规格 61（CL176 正并列须为 0，CL168 的并列按规则取定、不停）与 243（“failed handoff stops”） |
| 外部终止，同一代码、同一字节 | 没有明文例外；**我取不许** | 503 “ends the real run”；559“只做一次”；646“只算一次”；456 “Never promote failed staging” |

**最强的反方：** 三处中文禁令（233、559、646）都带着“修复”“改代码”“调整”的限定；逐字节相同、因外部被杀而重来的 joint 三者都没有，也不读真值，不是种子，也未必属于第 503 行第 2 句列举的失败。把它叫做 “repaired run” 是我的推断。我不采用，因为文字没有给出例外，而“只算一次”与“终止这次运行”是无条件的。

**代码并不执行这一读法：** joint 在写出 `THRESHOLDS.json` 之前失败，原地再启动就能完成并返回 0（`joint_main.py:168-176, 229`），不需要副本。现在只有 C 的不重试管着它。用户的裁定须同时涵盖原地与副本两种。

**若用户要留例外，须在读取之前修订规格：** 先写明什么证据算外部终止（终止信号及来源；内存不足是否除外）与谁来定；副本除 `run/STATUS.json`、`seed/`、`shared/`（`joint_main.py:45-56, 80, 101-102`）外，一并带上放行记录与三条 ACCESS，按摘要绑到原运行；副本运行根写进签过的记录；同一代码与配置；原运行根与每次尝试都留着。不修订时，现文里唯一可查的退路是第 456 行须明示许可的“带标记的不完整报告”。

**关上：** 无。**留下：** R17。
