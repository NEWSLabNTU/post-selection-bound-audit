@@ITEMS I01 title
<<<OLD
## 5 CL549 第 5 节要的六项（第 5 版；
===NEW
## 5 CL549 第 5 节要的六项（第 6 版；
>>>END
@@ITEMS I02 supersede
<<<OLD
joint 的导入行按 CL567 第 4 条用语法树列出（`s12\records\L01_ast_imports_joint_main.txt`）。
===NEW
joint 的导入行按 CL567 第 4 条用语法树列出（`s12\records\L01_ast_imports_joint_main.txt`）。

第 6 版取代第 5 版（`0824a02ec7bd9d54a3e2878e043b6361e24193af3fa3f85b309894b06424f328`，未交付）：按 CL567 第 1 节第 3 条准许的只读对抗审查改正（工作流 `wf_961812c4-951`，五名审查者各配一名反驳核验者；范围 `S44`：468 次调用，越界 0；证据 `S45`：617 条里 616 条逐字相符；记录 `s12\records\A04_review_*.txt`）。采用的每一处事实由 `S47`（268 项，失败 0）从文件重新推出。改动在“先看这五条”与 A、C、D 三段；B、E、F 不变。CL567 批准的那一句保留，只把“包内模块”限定为 `womdr` 里的 14 个：`frozen/cl172_analysis.py` 也是成员，它会改搜索路径。
>>>END
@@ITEMS I03 wrapper-in-five
<<<OLD
第 2 句里的 wrapper 指 CL168、CL176（第 61、243 行），不是入口的返回码。
===NEW
第 2 句里的 wrapper 指 CL168、CL176 两个包装器阶段（规格第 41、455、486 行用这个词；第 61、243 行描述这两步并引包装器移植规格 W），它们的非零返回是入口 joint 一步的返回码 3、5、7；种子的登记停止（返回码 4）不是包装器返回。
>>>END
@@ITEMS I04 prerequisites
<<<OLD
4. A 要先有三件还不存在的脚本：演练放行构造器、合成真值生成器、事后核对脚本，各按 SHA 另批。
===NEW
4. A 要先有几件还不存在的东西，各按 SHA 另批：演练放行构造器、合成真值生成器、核对脚本（运行前核真值文件与受保护位置，运行后取残差），以及启动器 C 的演练副本（含进程外内存记录与第 3b 步的导入核对 `import_walk.py`）。
>>>END
@@ITEMS I05 numeric-premise
<<<OLD
读取之后会因数值停下的有五处。阈值都比舍入误差大很多个数量级，所以只有真值的坐标与误差量级接近真实时，演练才算在真实条件下走过它们。
===NEW
读取之后会因数值停下的，CL559 点名了五处（下表前五行）；审查另查到四处（后四行），共九处；另有两处只让 S1 失败（R29）。阈值都比舍入误差大很多个数量级。对舍入误差随量级变化的那几处，只有真值的坐标与误差量级接近真实时，演练才算在真实条件下走过它们；有两类比较两边是逐位相同的运算，残差总是 0，与量级无关（表中注明）。
>>>END
@@ITEMS I06 row-wrappers
<<<OLD
| `wrappers.py:60-63` | 存下的 D 与 J0−J | 1e-9 mm（`wrappers.py:24`） | 能：每颗的最大值进 `pair/*_cl168/RUN_CHECKS.json`（`wrappers.py:61, 168, 288`；`joint_main.py:332`） |
===NEW
| `wrappers.py:60-63` | 存下的 D 与 J0−J | 1e-9 mm（`wrappers.py:24`） | 能：每颗的最大值进 `pair/*_cl168/RUN_CHECKS.json`（`wrappers.py:61, 168, 288`；`joint_main.py:332`）。但两边是同一组 float64 的同一个减法：种子算 `D = J0 - J`（`cl131/scoring.py:99`），以 `repr` 写出、可逐位读回（`writers.py:200`；`joint_main.py:119`），joint 再做同一减法（`wrappers.py:59-60`），所以残差总是 0，与量级无关（推断） |
>>>END
@@ITEMS I07 row-step1a
<<<OLD
| `step1a.py:110-115` | 两条路径在前 2,000 次抽样上的比值与分子 | 1e-9（`step1a.py:26`） | 不能：写出之前只留 `draws` 与 `defined_state_equal`（`step1a.py:210-211`） |
===NEW
| `step1a.py:110-115` | 两条路径在前 2,000 次抽样上的比值与分子 | 1e-9（`step1a.py:26`） | 能：真实规模下 `prefix_check` 保留 `max_abs_ratio_diff` 与 `max_abs_numerator_diff`（`step1a.py:112, 151`），写进 `joint/INTEGRITY.json`（`joint_main.py:281`）；只在 n ≤ 4 时删成 `draws` 与 `defined_state_equal`（`step1a.py:206-211`；`common.py:34`）。只有来源与目标两颗都过闸的方向才有（`step1a.py:140`） |
>>>END
@@ITEMS I08 row-readings
<<<OLD
| `readings.py:188, 198-205` | W1 = W2 + W4，按场景、点值、抽样三处 | 1e-9 mm | 能：三个数进 `joint/READINGS.json`（`readings.py:201-203`；`joint_main.py:293`） |
===NEW
| `readings.py:188, 198-205` | W1 = W2 + W4，按场景、点值、抽样三处 | 1e-9 mm | 能：三个数进 `joint/READINGS.json`（`readings.py:201-203`；`joint_main.py:293`）。只在至少两颗过闸时运行（`readings.py:107`） |
>>>END
@@ITEMS I09 row-cl131-and-four-new
<<<OLD
| `cl131/scoring.py:112, 120, 124-125` | 分解残差与 T6 残差 | 1e-6 mm（`cl131/scoring.py:28`） | 只在逐窗的行里（`cl131/scoring.py:130`），留在 241 |
===NEW
| `cl131/scoring.py:112, 120, 124-125` | 分解残差与 T6 残差 | 1e-6 mm（`cl131/scoring.py:28`） | 不能：`dec_max` 不进任何记录（`cl131/scoring.py:112`）；`T6_max_abs_mm` 只在给这一窗打分时的内存字典里（`cl131/scoring.py:130`），读取器只留六个字段（`scoring.py:98-99`；`seed_main.py:297`），`residual` 还是写出时禁用的字段名（`writers.py:45`） |
| `wrappers.py:93-94, 98-99` | CL168 的 H、J(S0)、Hdel 与种子的窗口表 | 1e-9 mm（`wrappers.py:22`） | 进 `pair/*_cl168/RUN_CHECKS.json`（`wrappers.py:91-92, 97, 288`）；两边取自同一组存下的值，残差总是 0（推断） |
| `wrappers.py:279-281` | CL168 与种子 T1 表的核对、自比、自删、自身 Spearman（`wrappers.py:292-323`） | 1e-9 与 1e-12（`wrappers.py:22-23`） | 能：进同一文件的 `reconciliation`（`wrappers.py:288`；`joint_main.py:332`） |
| `wrappers.py:465-474` | CL176：四个方向的五项和与封存的 CL168 T3、恒等式 mu+alpha+beta+resid = total（`wrappers.py:416`）、dH、R2 与 B7 | 1e-9 mm | 能：进 `pair/*_cl176/RUN_CHECKS.json`（`wrappers.py:475`；`joint_main.py:253, 332`）。三对都会走到（`joint_main.py:237`），随量级变 |
| `scoring.py:55-56` | 存下的概率之和为 1 | 1e-6 | 不能；与真值无关 |
>>>END
@@ITEMS I10 finiteness
<<<OLD
另有两处要求真值是 30 帧、全为有限值，不是容差：`cl298/cl298_core.py:163-164`（误差数组为 (n,30,2) 且有限）与 `projection_sign.py:179-180`（S1 的目标有限）。
===NEW
要求真值是 30 帧、全为有限值的，不是容差，最先拦住的是合成提供者（`provider.py:157-158`：有 `has_gt`、(30,2)、全有限，否则以 `native_path` 停下）与种子扫描（`seed_main.py:175-176, 180-181`：有效位 (30,) 布尔、`gt` (30,2)）。之后还有 `cl298/cl298_core.py:163-164`（误差数组为 (n,30,2) 且有限）、`projection_sign.py:179-180`（S1 的目标有限）与 S1 核心的 `frozen/cl485_core.py:125-126`；后两处只让 S1 失败。real 模式下真实提供者另有自己的有限值停下（`provider.py:322-323`）。
>>>END
@@ITEMS I11 gain-magnitude
<<<OLD
增益是同一真值下 S0 与换入后两条存下的轨迹的 ADE 之差（`frozen/cl172_analysis.py:165, 170`），所以它的量级由真实预测的变化决定。噪声尺度只影响 J0 的量级和正增益有多少：这是推断，没有算过。
===NEW
换入增益是同一真值下 S0 与换入后两条存下的轨迹的 ADE 之差（`frozen/cl172_analysis.py:165, 170`）；三角不等式只给它一个上界（两条轨迹的平均距离），实际大小还取决于真值落在哪里。纠正臂的增益不同：它是 1000·(mean|e| − mean|e − c|)，e = Y0 − y（`arms.py:106-107`；`cl298/cl244_core.py:19`；`cl298/cl298_core.py:174`）；在甲之下，对取作基底的那颗，e 就是负的噪声。所以噪声尺度直接决定 W 恒等式（`readings.py:177-205`）所检的那些量的大小，也就决定那一处的舍入残差。以上是推断，没有算过。
>>>END
@@ITEMS I12 after-run
<<<OLD
由核对脚本从演练产物取两类已落盘的残差：D−(J0−J) 的最大值，W 恒等式的三个数。每个都与它的容差并列。`step1a` 与 `statistics_core` 两处没有落盘的残差，只能报“未停下”。
===NEW
由核对脚本从演练产物取已落盘、且随量级变化的残差：W 恒等式的三个数（`joint/READINGS.json`）、step 1a 的两个前缀差（`joint/INTEGRITY.json`）、CL168 与 T1 表的核对和 CL176 的五项和与恒等式（`pair/*/RUN_CHECKS.json`）。每个都与它的容差并列。D−(J0−J) 与 CL168 对窗口表的两处两边逐位相同，只报它们是否为 0。`statistics_core`、`cl131/scoring.py` 与 `scoring.py:55-56` 没有落盘的残差，只能报“未停下”。W 恒等式与 step 1a 只在过闸时运行（`readings.py:107`；`step1a.py:140`）：闸不过时报“未覆盖”，不报“未停下”。
>>>END
@@ITEMS I13 not-covered
<<<OLD
盖不住：这五处在真实真值下的余量；
===NEW
盖不住：这些停下处在真实真值下的余量；
>>>END
@@ITEMS I14 memory-bound
<<<OLD
全进程峰值低于上限时，arms 各检查点读到的同一进程 VmRSS 都不可能超过它。
===NEW
全进程峰值低于上限时，arms 各检查点读到的同一进程 VmRSS 也在上限之下，但只到内核计数误差为止：误差大小未知，已有一次采样值比 VmHWM 与 maxrss 都高 2,318,336 字节（更正 01 C2）。
>>>END
@@ITEMS I15 launch-record-env
<<<OLD
环境白名单（含 `PYTHONNOUSERSITE=1`，不得有 `PYTHONOPTIMIZE`）；
===NEW
环境记录的路径与摘要（环境只以它为准，见下文 PYTHONPATH 一段）；
>>>END
@@ITEMS I16 step-3b-row
<<<OLD
| 3b | 导入核对（见下）：种子与 joint 各起一个探测子进程，按真实顺序把全部导入走一遍，核每个模块实际载入的文件与摘要 | 记录并退出 |
===NEW
| 3b | 导入核对（见下）：种子与 joint 各起一个探测子进程，按真实顺序把访问之后第一次发生的导入走一遍（清单见下），核每个模块实际载入的文件与摘要 | 记录并退出 |
>>>END
@@ITEMS I17 r5b-existing
<<<OLD
这已是访问记录之前对受保护路径的查找。**未裁定之前不做。**
===NEW
这已是访问记录之前对受保护路径的查找。**未裁定之前不做。** 读取器自己在 real 模式下已经这样做了一处：构造提供者时就查标注文件是否存在（`provider.py:229, 247`），访问记录要到之后的扫描才写（`provider.py:282`）。裁定须同时涵盖它。
>>>END
@@ITEMS I18 five-loaded-before
<<<OLD
其中有三个在访问之前已经导入过：`adapters`、`features` 在预检里（`preflight.py:139-140`），`cl240_core` 在 S1 的 `prepare` 里经 `cl485_core` 导入（`projection_sign.py:38-40`）。
===NEW
其中五个在访问之前已经载入：预检的 `preflight.py:139-140` 由 `seed_main.py:131` 调用，早于第 136 行的挂钩准备，它导入 `adapters` 与 `features`；`adapters` 在模块顶部又导入 `cl162.core`、`cl240_core`、`cl243_core`（`cl298/adapters.py:14-16`）。所以真正在访问之后第一次载入的是 `cl247_core`、`cl253_core`、`analysis_core`、`cl259_core`、`cl298_core`、`stand_in` 及其带进来的模块。另有一个包内模块：噪声挂钩里的 `from .wrappers import spearman168`（`noise.py:432`）是种子进程第一次载入 `womdr.wrappers` 的地方（`womdr` 里只有 `item11`、`joint_main`、`noise` 导入它，前两个只在 joint 里：`S47`）；它是包内相对导入，不受搜索路径影响，字节在第 162 行的代码树核对里。
>>>END
@@ITEMS I19 search-path-changes
<<<OLD
- **这些导入发生时，搜索路径已经被改过。** `seed_main.py:44` 把 `frozen_dir` 放到最前；它只在 `bound_modules` 里，由 `seed_main.py:113` 调用。real 模式下，提供者再放进 stage-0 代码目录与标注 proto 目录（`provider.py:251, 268`），stage-0 模块导入时又放进 UniTraj 根（`window_candidates_stage0_v2.py:22`）。所以访问之后的 `import cl298_core` 一类语句载入哪个文件，取决于这几个目录里有没有同名文件。
===NEW
- **这些导入发生时，搜索路径已经被改过。** `bound_modules` 只由 `seed_main.py:113` 调用：它先经 `seed_main.py:43` 让 `cl131/scoring.py:36-37` 把 `scorer_dir` 放到最前（已在搜索路径里时不放），再在 `seed_main.py:44` 放 `frozen_dir`；随后载入的 `statistics_core` 导入 `cl172_analysis`（`frozen/statistics_core.py:4`），后者在模块顶部把自己的目录（同一个 frozen 目录）再插到最前（`frozen/cl172_analysis.py:24-25`）。real 模式下，提供者再放进 stage-0 代码目录与标注 proto 目录（`provider.py:251, 268`），stage-0 模块导入时又放进 UniTraj 根与 MetaDrive（`window_candidates_stage0_v2.py:22, 24`），real 模式共四个目录，与缺口表 R1 相同。所以访问之后的 `import cl298_core` 一类语句载入哪个文件，取决于以上每个目录里有没有同名文件。
>>>END
@@ITEMS I20 manifest-scope
<<<OLD
- **清单核对管不到它们。** `release.py:315-338` 由 `seed_main.py:162` 调用，只核那一刻已载入的包外模块；访问之后才导入的不在其中。
===NEW
- **清单核对只管到字节，管不到解析。** `release.py:315-338` 由 `seed_main.py:162` 调用：它把部署目录里全部 `.py`、`.md`、`.json` 的摘要与清单逐项比较（`release.py:287-294, 323-328`），再核那一刻已载入的包外模块（`release.py:329-332`）。所以访问之后才导入的包内文件，字节在第 162 行已经核过。核不到的是：这些导入实际解析到哪个文件（上一条的同名文件），第 162 行之后才第一次载入的包外模块，以及核过之后的改动。
>>>END
@@ITEMS I21 joint-search-path
<<<OLD
- **joint 进程不经过任何改搜索路径的代码，也不核放行与清单（R2）。** joint 不导入 `seed_main`：joint 进程导入的包内模块（静态闭包 14 个，S41 的 J 项）里没有 `seed_main` 与 `provider`，也没有一处碰 `sys.path`，所以 `seed_main.py:44` 轮不到 joint。`joint_main.py:236` 的 `cl172_analysis` 与 `readings.py:83` 的 `cl253_core` 按模块名直接导入，载入哪一份完全由启动时的 `PYTHONPATH` 决定；第 236 行在 `joint/THRESHOLDS.json` 写出（第 229 行）之后。
===NEW
- **joint 进程不核放行与清单（R2），但也改搜索路径。** joint 不导入 `seed_main`：joint 进程导入的 `womdr` 包内模块（静态闭包 14 个，S41 的 J 项）里没有 `seed_main` 与 `provider`，也没有一处碰 `sys.path`，所以 `seed_main.py:44` 轮不到 joint。但 `joint_main.py:236` 导入的 `frozen/cl172_analysis.py` 也是成员，它在模块顶部把自己的目录插到搜索路径最前（`frozen/cl172_analysis.py:24-25`；14 个模块里只有第 236 行导入它，`S47`）。所以只有第 236 行这一次导入完全由启动时的 `PYTHONPATH` 与工作目录决定；其后 `readings.py:83` 的 `cl253_core` 与 `load_core()` 里的 `cl485_core` 都先找这个目录。第 236 行在 `joint/THRESHOLDS.json` 写出（第 229 行）之后。
>>>END
@@ITEMS I22 cl554-rebuttal
<<<OLD
审查方记录（CL554 第 3 节）这一段我核过，没有要反驳的。
===NEW
审查方记录（CL554 第 3 节）这一段，我现在有两处要反驳：第 39 行说 `cl162` 在访问之后才导入，实际在预检里经 `adapters` 已经载入（`cl298/adapters.py:14`）；第 41 行说 joint 进程一处也不经过改搜索路径的代码，那只对 `womdr` 的三处成立，joint 经 `frozen/cl172_analysis.py:25` 改了搜索路径。第 5 版及以前写的“没有要反驳的”是错的；S41 停止报告里“不受影响的结论”一条也错了，见更正 02。
>>>END
@@ITEMS I23 audit-hook
<<<OLD
审计钩子拒绝打开任何受保护位置，其它非代码文件的打开次数须为 0（做法同 `s12\preaccess\s1_prepare_check_r2.py:62-86`）。不读真值，不写任何文件。
===NEW
审计钩子按位置判：受保护位置一律拒绝；允许位置之外的打开一律计数，须为 0（做法同 `s12\preaccess\s1_prepare_check_r2.py:52-86`）。T3 的受保护位置只取自配置（第 52-54 行）；导入核对还要加上读取器从放行文件取的受保护位置，即定位器所在目录与标注文件所在目录（`release.py:74-84`）。real 模式第 6 步的允许位置要在签过的记录里另列：stage-0 代码目录、UniTraj 根、MetaDrive、scenarionet 所在环境（stage-0 模块导入时会读 `window_candidates_stage0_v2.py:28, 42` 那两个文件）与 proto 目录；proto 目录与读取器一样取自放行文件（`provider.py:245-246`）。不读真值，不写任何文件。
>>>END
@@ITEMS I24 seed-walk-noise
<<<OLD
执行 `item12.py:46-48` 与 `arms.py:62-70` 的导入语句。
===NEW
执行 `item12.py:46-48`、`arms.py:62-70` 与 `noise.py:422, 432` 的导入语句。
>>>END
@@ITEMS I25 joint-walk-order
<<<OLD
- **joint 子进程：** `from womdr import joint_main`，再按 `joint_main.py:218, 236, 274, 285, 289, 308` 的顺序导入，并执行 `readings.py:83` 的那条导入与一次 `projection_sign_joint.load_core()`。
===NEW
- **joint 子进程：** `from womdr import joint_main`，再按真实顺序执行：`joint_main.py:218, 236, 274, 285, 289` 的导入；`readings.py:83` 的导入（真实 joint 里它在 `assemble` 之内，`joint_main.py:290`，只在至少两颗过闸时运行）；`joint_main.py:308` 的导入；一次 `projection_sign_joint.load_core()`。
>>>END
@@ITEMS I26 expectation-tables
<<<OLD
- **期望表写在签过的记录里。** 包内模块必须解析到包内，摘要等于成员表（`dev33.tar.sha256` 那样的表）。包外模块必须等于最终代码清单的 `files`，比较方法与 `release.py:326-332` 相同。多一个、少一个、路径或摘要不同、`sys.path` 与记录不同：C 记录并退出，什么都不起。
===NEW
- **期望表写在签过的记录里，seed 与 joint 各一张。** 每个子进程载入的模块必须与自己那张表逐项相同：包内模块解析到包内，摘要等于成员表（`dev33.tar.sha256` 那样的表）；包外模块的路径与摘要等于表里的值。两张表不同：seed 经 `adapters` 载入包外的 `cl162.core` 与 `cl162.features_v1`（`cl298/adapters.py:14`），joint 的静态导入闭包里没有 `cl162`（`S47`）。对最终代码清单，与 `release.py:330-332` 相同的比较是单向的：每个载入的包外文件都在 `files` 里且摘要相同，清单里多出的项不报。多一个、少一个、路径或摘要不同、`sys.path` 与记录不同：C 记录并退出，什么都不起。
>>>END
@@ITEMS I27 cannot-system-files
<<<OLD
- 若某个模块顶部有读文件的代码，审计钩子只能拦受保护位置、数出其它文件，不能证明真实进程里读的是同一份。
===NEW
- 若某个模块顶部有读文件的代码，审计钩子只能拦受保护位置、数出其它文件，不能证明真实进程里读的是同一份。
- 与 `match_manifest` 一样，`site-packages`、`dist-packages` 与 `sys.prefix` 之下的模块不算摘要（`release.py:277-284, 304-308`），其中有 stage-0 模块按文件路径从另一个环境载入的 `scenarionet`（`window_candidates_stage0_v2.py:27-32`）与扩展模块。这些只看得到版本与路径；字节只到签过的记录里原生文件清单点名的为止（R1、R10）。
>>>END
@@ITEMS I28 not-eradicate
<<<OLD
要在读取器里根除，就是 R5d 改代码一栏的做法：全部提前到清单核对之前导入。不在这次范围。
===NEW
读取器里的改法是 R5d 改代码一栏：全部提前到清单核对之前导入。它也只是部分：joint 没有清单核对（R2），real 模式提供者的导入仍在核对之后（R1）。不在这次范围。
>>>END
@@ITEMS I29 who-sets
<<<OLD
正式读取时由 C 设：值写在签过的记录里，C 以 `env=` 明确传给每个子进程，含 T3 与导入核对的子进程，不从会话继承。
===NEW
正式读取时由 C 设：值只写在下面那份环境记录里，C 以 `env=` 明确传给每个子进程，含第 3 步探测、T3 与导入核对的子进程，不从会话继承。
>>>END
@@ITEMS I30 which-file
<<<OLD
环境变量按白名单给出，含 `PYTHONPATH`、`PYTHONNOUSERSITE=1`、`PYTHONDONTWRITEBYTECODE=1`，不得有 `PYTHONOPTIMIZE`。签过的启动记录引用它的路径与摘要。
===NEW
环境只以这一份为准：签过的启动记录不另列白名单，只引用它的路径与摘要，第 3 步按它核。白名单须含 `environment.py:67-89` 要求的全部：`OMP_NUM_THREADS`、`MKL_NUM_THREADS`、`OPENBLAS_NUM_THREADS` 都是 1（`environment.py:20, 67`），`CUDA_VISIBLE_DEVICES` 为空（第 69 行），`TMPDIR` 在 `task_root` 之内且存在（第 82-84 行），`PYTHONDONTWRITEBYTECODE=1`（第 88 行）；另加 `PYTHONPATH`、`PYTHONNOUSERSITE=1`，不得有 `PYTHONOPTIMIZE`。
>>>END
@@ITEMS I31 release-keys
<<<OLD
读取器写的 `run/RELEASE.json` 没有这一项（它的全部键在 `release.py:250-253`），读取器也不核搜索路径。
===NEW
读取器写的 `run/RELEASE.json` 没有这一项（它的键是 `release.py:250-253` 的摘要加 `recorded_by_seed`，`seed_main.py:82`），读取器也不核搜索路径。
>>>END
@@ITEMS I32 release-trace-seeds-only
<<<OLD
这里没有循环引用：环境记录不引用放行，放行引用环境记录，启动记录引用两者。
===NEW
这里没有循环引用：环境记录不引用放行，放行引用环境记录，启动记录引用两者。这条线只连到种子：joint 的命令行没有 `--release`，入口调用 `run_joint` 时也不带放行（`entry.py:69`）；joint 只经 C 与环境记录相连。
>>>END
@@ITEMS I33 s1-citations
<<<OLD
这是登记补充第 190 行与修订 01 r3 第 40 行规定的，读取器不改。
===NEW
种子一侧的失败隔离是登记补充第 190 行与修订 01 r3 第 40 行规定的；一颗可判读种子失败就使站点读法为空，是修订 01 r3 第 37 行（第 282 项）规定的。读取器不改。
>>>END
@@ITEMS I34 t3-row-env
<<<OLD
| 正式环境 | 要求用正式启动的解释器、`PYTHONPATH` 与变量运行（第 7 行）；工作目录须是包根，须带 `-B`（第 149-150 行） |
===NEW
| 正式环境 | 只在说明里要求用正式环境运行（第 7 行）。代码只核配置摘要、工作目录是包根、不写字节码（第 147-150 行；`-B` 或 `PYTHONDONTWRITEBYTECODE=1` 都能满足），不核解释器、`PYTHONPATH` 与变量；子进程用同一解释器加 `-B`，不传 `env=`，继承父进程的环境（第 153、156 行）。正式环境只能靠 C 以 `env=` 给出 |
>>>END
@@ITEMS I35 t3-not
<<<OLD
不跑环境与放行检查；它与种子进程之间仍有时间差。
===NEW
不跑环境与放行检查；它与种子进程之间仍有时间差；它的 joint 子进程只导入 `joint_main`、不执行第 236 行（第 88-96 行），所以调 `load_core()` 时的搜索路径与真实 joint 不同，这一点由第 3b 步的 joint 子进程补上。
>>>END
@@ITEMS I36 b-and-seeds-stop
<<<OLD
它会吞掉以后真正失败的记录（`writers.py:232-235`），也会让 C 第 6 步停下。
===NEW
它会吞掉以后真正失败的记录（`writers.py:232-235`），也会让 C 第 6 步停下。现行代码下提前误启动的第 2、3 颗也一样（类别 `seed_order`，`writers.py:134, 233`），会吞掉第 1 颗以后的失败记录；(b) 对种子去掉了这一点，对 joint 没有。
>>>END
@@ITEMS I37 four-refusals
<<<OLD
- 访问之前被拒的三个用例（顺序、环境、joint）各用一个新运行根，只查停止记录的类别和没有 ACCESS（`standin/harness.py:379-392`）。之后都不在同一运行根里再启动。
===NEW
- 访问之前被拒的用例有四个，各用一个新运行根：顺序、环境、joint（`standin/harness.py:379-393`）与不带放行的 real 启动 `refusal_entry`（`standin/harness.py:446-455`）。它们查返回码与类别，有的还查阶段与没有 ACCESS；之后都不在同一运行根里再启动。
>>>END
@@ITEMS I38 status-reads
<<<OLD
出现这些字样的地方，是返回码映射的输入（`standin/harness.py:396-400`）和停止记录的 `stage`（`standin/harness.py:622, 650`）。读 `STATUS.json` 的三处：两处只查 `complete` 与 ACCESS 条数（`standin/harness.py:369-371`、`standin/harness_s02.py:472-481`），一处改写清单摘要（`standin/harness_more.py:318-323`）。
===NEW
`standin/` 里出现这些字样的地方，是返回码映射的输入（`standin/harness.py:396-400`）、停止记录的 `stage`（`standin/harness.py:622, 650`）与 `standin/real_preaccess.py:102, 134`。读 `STATUS.json` 的有：`standin/harness.py:369, 372, 376`（查 `complete`、ACCESS 条数与逐字节不变）、`standin/harness_s02.py:472-481`（查 `complete` 与 ACCESS 条数），以及改写清单摘要的 `standin/harness_more.py:318-323`。
>>>END
@@ITEMS I39 recorded-is-tested
<<<OLD
所以“访问之前被拒也记成已尝试，在同一运行根里永远做不成”是读代码读出来的（`seed_main.py:63-64, 111, 326-336`），没有任何测试执行过。
===NEW
所以：访问之前被拒会留下 `STATUS.json`，这一点替身测试执行过，并由 `s12\tests\t33_check.py:494, 540-543` 按文件在不在与存档 dev29 比较；但没有测试断言那颗种子的状态是 `stopped`，也没有测试在同一运行根再启动它。“在同一运行根里永远做不成”是读代码读出来的（`seed_main.py:63-64, 111, 326-336`），没有测试执行过。
>>>END
@@ITEMS I40 n-intro-460
<<<OLD
“能否再启动”在第 1 颗已读之后的预期，要等对第 503 行的裁定；未裁定之前只写代码行为。
===NEW
“能否再启动”在第 1 颗已读之后的预期，要等对第 503 行的裁定；未裁定之前只写代码行为。N1–N3 的“采纳 D 之后”一列（被拒之后在同一运行根再启动并完成）还要等对规格第 460 行的裁定（上面“须新增”一段）。
>>>END
@@ITEMS I41 n7-and-new-cases
<<<OLD
| N7 | N1–N5 各自做完之后，运行根里留下什么 | 列出文件与 `STATUS.json` 全文（替身数据，可以打印） | 同左，另断言没有 `STATUS.json` |
===NEW
| N7 | N1–N5 与 N8–N10 各自做完之后，运行根里留下什么 | 列出文件与 `STATUS.json` 全文（替身数据，可以打印） | 同左，另断言：被拒于第一次写状态之前的那次启动，没有在 `run/STATUS.json` 里留下该颗的条目，也没有写 `run/STOP.json`。`STATUS.json` 本身仍在：同一运行根后来完成的启动或已完成的第 1 颗会写它（`seed_main.py:111, 324`） |
| N8 | 第 1 颗完成之后，第 2 颗（另一例：前两颗都已完成，第 3 颗）在第一次写状态之后、ACCESS 之前停下（例如回执不过，`seed_main.py:138` 起），同一运行根再启动 | `stopped`，再启动被拒（`attempt_consumed`）；后面的种子因顺序被拒；joint 做不成。现有队列 `receipt_mismatch`（第 2 颗）、`control_fail`（第 3 颗）记下这种停下，但不再启动（`standin/harness.py:641`） | 不变：D(b) 只管第一次写状态之前。这是 R13b 对第 2、3 颗的情形 |
| N9 | 第 1 颗完成之后，第 2 颗因放行被拒（`verify_release`，`seed_main.py:105-108`，在第一次写状态之前），再带正确放行启动 | 同 N4，类别 `release_refused` | 同 N4。另一例：第 2 颗在清单阶段被拒（`release.py:319-337`，在第一次写状态之后），采纳 D 之后仍消耗该颗，同 N8 |
| N10 | 第 1、2 颗都完成之后，第 3 颗因环境被拒，再以正确环境启动第 3 颗 | 第 3 颗 `stopped`，再启动被拒；joint 做不成 | 同 N4，许不许须先裁定 |
>>>END
@@ITEMS I42 n-relation
<<<OLD
N1–N7 只用合成数据。“现行”一列在 dev33 上就能执行，用来把现行行为变成测过的。“采纳 D 之后”一列要在重建后的包上做（本节开头第 3 条）。它们与上面第 1–8 项预期变更的关系：第 4 项要换的用例由 N6 充当；第 7 项要新加的比较由 N7 落实。
===NEW
N1–N10 只用合成数据。“现行”一列在 dev33 上就能执行，用来把现行行为变成测过的。“采纳 D 之后”一列要在重建后的包上做（本节开头第 3 条）。它们与上面第 1–8 项预期变更的关系：第 4 项要换的用例由 N6 充当。第 7 项要新加的比较不能由 N7 代替：它要对现有的停止分支队列（第一个停下的是第 1 或第 2 颗，例如 `standin/harness.py:496` 的 `gate_fail`；不论前面结果总起三颗，`standin/harness.py:60`）另加一项 `run/STATUS.json` 的比较；现有的 `statuses` 读的是 `INPUT_STATUS.json`（`standin/harness.py:76`）。N7 只看新运行根。
>>>END
@@ITEMS I43 sentence1-spec7
<<<OLD
只说读取之前的失败挡住这一次进入，没说它终止整次运行。
===NEW
只说读取之前的失败挡住这一次进入，没说它终止整次运行。
   - 但规格第 7 行把 “the real entry” 用于整次真实读取：“@@SPEC7@@” 照这一用法，第 1 句的 “blocks the real entry” 也可以读成挡住整次真实读取；上一句的“这一次进入”是我加的词。这一点两种读法都要掂量。
>>>END
@@ITEMS I44 wrapper-in-reasoning
<<<OLD
这里的 “wrapper” 指 CL168、CL176 两个包装器（规格第 61、243 行），不是入口的返回码。
===NEW
这里的 “wrapper” 指 CL168、CL176 两个包装器阶段：规格第 41、455、486 行用这个词，第 61、243 行描述这两步并引包装器移植规格 W（第 588 行）。它们的非零返回就是入口 joint 一步的返回码 3、5、7（`entry.py:11-12`）；种子的登记停止是返回码 4，不在其中。
>>>END
@@ITEMS I45 section-8
<<<OLD
因为第 559 行与第 574 行（“之后每颗种子读一次真值；运行失败即停”）同在放行一节。
===NEW
因为第 559 行与第 574 行（“之后每颗种子读一次真值；运行失败即停”）同在补充说明 04 第 8 节“先后顺序”（第 551–575 行）：第 559 行是它的第 6 项，第 574 行是它第 9 项“先后次序”（第 565 行起）的第 5 步，即读取器放行。规格把两行分别引在第 12 行 “Preflight and failure” 与第 13 行 “Release” 之下，所以同在一节只是较弱的依据。
>>>END
@@ITEMS I46 db-both-readings
<<<OLD
两种读法下代码都要 D(b)。
===NEW
若要在同一运行根里再启动被拒的种子，两种读法下代码都要 D(b)。照我的读法、不修订规格时，第一次读取之前还有另一条路：换新运行根、重出放行（R7 的操作规则）；这时 D(b) 只是把“第 1 颗已读之后不再启动”从读取器挪到 C 来管。
>>>END
@@ITEMS I47 partly-r13a
<<<OLD
**部分：** R13a、R7 的前一段：只去掉代码里的阻挡，续跑还要修订与另一份启动器。
===NEW
**部分：** R13a、R7 的前一段：只去掉代码里的阻挡；照我的读法，续跑还要修订与另一份启动器，照反方读，只要一份允许并记录再启动的启动器。
>>>END
@@GAPS G01 title
<<<OLD
## 冻结之前要你定的缺口（第 3 版，文件修订号 r6；我没有改代码）
===NEW
## 冻结之前要你定的缺口（第 3 版，文件修订号 r7；我没有改代码）
>>>END
@@GAPS G02 supersede
<<<OLD
新增 R29、R30；其余逐字不变。
===NEW
新增 R29、R30；其余逐字不变。

取代文件修订号 r6（`edc6cf928e0b7ef01de11c0d21895a2bd318ec21192f17845a1ae0e2aa7e1c3d`，未交付）：按只读对抗审查（工作流 `wf_961812c4-951`，记录 `s12\records\A04_review_*.txt`；采用的事实由 `S47` 重新推出）改 R1、R2、R5d、R13a、R16、R29、R30；其余逐字不变。
>>>END
@@GAPS G03 source
<<<OLD
`S41`（CL559 四点）。
===NEW
`S41`（CL559 四点）、`S47`（审查之后的改正）。
>>>END
@@GAPS G04 r13a-what
<<<OLD
种子在第一次写状态之前被拒（环境与预算、放行、顺序），也被记为已尝试。
===NEW
种子在第一次写状态之前被拒（环境与预算、`verify_release` 的放行拒绝、顺序），也被记为已尝试；清单阶段的放行拒绝与写出时的容量停下在第一次写状态之后，归 R13b。
>>>END
@@GAPS G05 r13a-code
<<<OLD
部分：D(b) 只去掉代码里的阻挡。**三件齐了才全**：D(b)、读取之前的规格修订、续跑启动器
===NEW
部分：D(b) 只去掉代码里的阻挡。照我的读法**三件齐了才全**：D(b)、读取之前的规格修订、续跑启动器；照反方读，D(b) 加启动器即可
>>>END
@@GAPS G06 r13a-decide
<<<OLD
请用户在两条路里定：三件齐全；或只对容量一类让进程等而不退（不需要再启动，未画草图）
===NEW
请用户先定读法，再定路。照我的读法：三件齐全；或只对容量一类让进程等而不退（不需要再启动，未画草图）。照反方读：D(b) 加一份允许并记录再启动的启动器，不修订规格（第 5 节 D 末段）
>>>END
@@GAPS G07 r16
<<<OLD
joint 的误启动仍留 `STOP.json`
===NEW
joint 的误启动仍留 `STOP.json`。现行代码下提前误启动的种子也留独占的 `STOP.json`，吞掉第 1 颗以后的失败记录（`writers.py:134, 233`）；D(b) 对种子去掉这一点
>>>END
@@GAPS G08 r1-what
<<<OLD
（其后才导入的核模块可以被同名文件取代）。
===NEW
（其后才导入的核模块可以被同名文件取代；在此之前 `bound_modules` 已把 `scorer_dir`、`frozen_dir` 放到最前，`frozen/cl172_analysis.py:25` 又放一次 frozen 目录）。
>>>END
@@GAPS G09 r1-code
<<<OLD
`release.py:277-284, 291` | 否 | 部分：C 按固定清单核原生文件
===NEW
`release.py:277-284, 291`；`seed_main.py:43-44`；`cl131/scoring.py:36-37`；`frozen/cl172_analysis.py:25` | 否 | 部分：C 按固定清单核原生文件
>>>END
@@GAPS G10 r2
<<<OLD
| R2 | joint 不受放行约束：不核代码树、清单、配置、模式；给它 `--release` 会被默默忽略 | `entry.py:69`；`joint_main.py:168-176` |
===NEW
| R2 | joint 不受放行约束：不核代码树、清单、配置、模式；给它 `--release` 会被默默忽略。它还经 `frozen/cl172_analysis.py:25` 改搜索路径，其后的 `cl253_core`、`cl485_core` 先找 frozen 目录 | `entry.py:69`；`joint_main.py:168-176, 236`；`frozen/cl172_analysis.py:24-25` |
>>>END
@@GAPS G11 r5d
<<<OLD
| R5d | 几个核模块与 joint 的几处导入在读取之后才第一次发生 | `item12.py:46-48`；`arms.py:62-70`；`joint_main.py:236`；`readings.py:83` |
===NEW
| R5d | 几个核模块与 joint 的几处导入在读取之后才第一次发生；种子里另有包内的 `womdr.wrappers` 到噪声挂钩里才第一次载入 | `item12.py:46-48`；`arms.py:62-70`；`noise.py:432`；`joint_main.py:236`；`readings.py:83` |
>>>END
@@GAPS G12 r5d-code
<<<OLD
| 部分：全部提前到清单核对之前导入 |
===NEW
| 部分：全部提前到清单核对之前导入；joint 没有清单核对（R2），real 模式提供者的导入仍在核对之后（R1） |
>>>END
@@GAPS G13 r29-what
<<<OLD
另有一个要求目标为有限值。任一颗可判读种子触发，整个站点读法为空
===NEW
另有一个要求目标为有限值。冻结 S1 核心的 `Seed.add` 另有四处会抛错：轨迹、概率或目标非有限，供体方向非有限或不对齐，余项界（容差随量级变），增益一侧的 1 mm 核对；后两处取决于真值与它的量级。任一颗可判读种子触发，整个站点读法为空
>>>END
@@GAPS G14 r29-code
<<<OLD
`projection_sign.py:165-166, 179-180, 189-190, 199-200, 203-204`；`projection_sign_joint.py:121-125`
===NEW
`projection_sign.py:165-166, 179-180, 189-190, 193, 199-200, 203-204, 239-240`；`frozen/cl485_core.py:125-126, 139-140, 154-159`；`projection_sign_joint.py:121-125`
>>>END
@@GAPS G15 r29-rule
<<<OLD
部分：A 在真实无标签输入上走到前四个（前提 P）；目标是否有限取决于真值
===NEW
部分：A 在真实无标签输入上走到前四个（前提 P）；目标是否有限、核心的后两处过不过取决于真值，A 只在写定的合成量级上走过
>>>END
@@GAPS G16 r30
<<<OLD
| R30 | 读取之后有五处数值核对会停下（四处容差 1e-9、一处 1e-6），替身只在合成量级上走过；量级小的演练等于没测 | `wrappers.py:24, 60-63`；`step1a.py:26, 110-115`；`readings.py:188, 198-205`；`frozen/statistics_core.py:54`；`cl131/scoring.py:28, 124-125` | 否 | 部分：A 用真实坐标、写定噪声尺度的合成真值，运行前核真值文件，运行后报两类已落盘残差的余量；另两处只能报“未停下” | 不提议 | A |
===NEW
| R30 | 读取之后至少有九处数值核对会停下（CL559 点名五处，审查另查到四处），替身只在合成量级上走过；量级小的演练等于没测 | `wrappers.py:22-24, 60-63, 93-99, 279-281, 465-474`；`step1a.py:26, 110-115`；`readings.py:188, 198-205`；`frozen/statistics_core.py:54`；`cl131/scoring.py:28, 124-125`；`scoring.py:55-56` | 否 | 部分：A 用真实坐标、写定噪声尺度的合成真值，运行前核真值文件；运行后报随量级变化且已落盘的残差（W 恒等式、step 1a 前缀、CL168 与 T1 表、CL176 五项和与恒等式）；D−(J0−J) 与 CL168 对窗口表两边逐位相同，只报是否为 0；`statistics_core`、`cl131`、`scoring.py:55-56` 只能报“未停下”；闸不过时报“未覆盖” | 不提议 | A |
>>>END
@@PROC P01 supersede
<<<OLD
最后一段加上演练 A。其余逐字不变。
===NEW
最后一段加上演练 A。其余逐字不变。

第 4 版取代第 3 版（`b28ac4efa80497c20622cd6be1800d4eb84149cce97cca5ebb42a03a6bf0c26c`，未交付）：按只读对抗审查（工作流 `wf_961812c4-951`；事实由 `S47` 重新推出）改三处：进程树加上 C 第 3 步的搜索路径探测进程，C 的启动前子进程共三种；子进程一条写明检索式在哪、范围只是 `womdr`，并补上种子进程里唯一的 fork 路径；最后一段写明第 9 步在 A 下只走一半。其余逐字不变。
>>>END
@@PROC P02 tree
<<<OLD
├─ [每个进程之前] 导入核对 import_walk.py（设计，第 5 节 C 第 3b 步）─┬─ seed 子进程
===NEW
├─ [每个进程之前] 搜索路径探测（设计，第 5 节 C 第 3 步）── 与下一个进程同旗标、同目录、同环境的子进程
├─ [每个进程之前] 导入核对 import_walk.py（设计，第 5 节 C 第 3b 步）─┬─ seed 子进程
>>>END
@@PROC P03 spawn
<<<OLD
七种写法检索 27 个文件，0 处：`s12\records\S27_process_table_evidence.txt`）。P1–P4 都是启动者的直接子进程，依次运行。
===NEW
七种写法检索 27 个文件，0 处：`s12\records\S27_process_table_evidence.txt`；七种写法是 `s12\check\s27_process_table_evidence.py:21` 的检索式，记录里没有逐一列出）。范围只是 `womdr`：种子进程还执行 `cl298/cl298_core.py:256-258` 的 fork 进程池，只因 `arms.py:114` 传 `workers=1`、`environment.py:76` 拒绝别的值才不走。P1–P4 都是启动者的直接子进程，依次运行。
>>>END
@@PROC P04 step9
<<<OLD
第 11、12 步仍是合成提供者；真实提供者与真实放行仍是“没有”。
===NEW
第 11、12 步仍是合成提供者；第 9 步只走代码清单一半，来源元数据核对（`seed_main.py:163-164`）只在 real 走；真实提供者与真实放行仍是“没有”。
>>>END
