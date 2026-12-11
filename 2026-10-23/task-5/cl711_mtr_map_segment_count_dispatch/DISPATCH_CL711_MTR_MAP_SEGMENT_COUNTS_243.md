# CL711 派发：243 上已建好的那一批 MTR 输入，数四个无标签的地图量（只读计数；先于试训与全量构建）

级别 1 - 写错的代价是按不对的数去定地图方案，或在切碎的地图输入上做试训与全量构建，白费一到两天；恢复途径是这一批留在 243 上，可以重数。
Action: run [C10]
写于 2026-11-28 13:23，审查方（接手写试训派发的审查会话；skills 发布 `T5\cl635_skills_release_active`）。收件：交付了 `REPORT_CL680_CL678_STAGE_A_20261128.md` [C01] 的执行会话。输入：243 上 A 段的产物与第 0001 批转换场景（位置见阶段报告 [C11][C12]）；A 段用过的计划与读取配置 [C02][C03]。写入目标：243 上你任务目录下一个新建的子目录；本机你的任务目录。下游：负责人定地图方案；试训派发；全量构建派发。可能的花费：243 上单进程的处理器时间，不占显卡。

## 0 发出条件、服务的句子、通用规定

- 负责人发出本派发即批准在 243 上做这次只读计数。A 段产物已由把关记录 [C08] 接受为可用的输入。
- 本派发不批准：任何构建或重建、训练或试训、向 142 传任何东西、读开发集或确认集或留出集或 WOMD 的任何文件、删除任何东西、改动 A 段产物的任何字节。
- 服务的论文句子：方法部分对 MTR 地图输入的描述（模型看到的地图有多远、由什么样的折线段组成），以及第三个模型的复现结论所依赖的“输入照发布的样子、可用”这一前提。
- 负责人的原话：“可以数” [C13]，所指是每个样本里第 256 近与第 768 近的那一段离中心多远。本派发第 2 节的 Q1 是这一项；Q2 至 Q4 是两份审查意见 [C05][C06] 提出、由本审查会话采纳的补充，负责人发出本派发即一并同意。
- 子代理与工作流可以用；代理的结论由存成文件的脚本重新得出才进交付；交付附代理工具调用的范围记录。
- 核对纪律：现行 v4 [C09]，自 `---` 一行起到文末原样适用。第 0 步照纪律 C 做：对第 1 节我写的每条读码结论，指出与之矛盾的文件或读数。
- 登录用你在 A 段用过的 243 包装器与主机配置；包装器按词表拒绝时不改写命令去躲，停下报告。
- 看不懂或拿不准某一条是否触及停下的类别：停下问，不要猜。

## 1 我读到的（本机克隆 [C10]，未运行；行号是本机克隆的，你用服务器上实际导入的那一份核对并写出它的行号）

- 手工切段：全场景的地图点连成一串，相邻两点相距超过断开阈值就断开，每串按每段点数上限切段；候选段数超过折线上限时，取“段内有效点的平均位置”[C14] 到“目标对象沿自身朝向前移一段后的那一点”的平面距离 [C15]，从小到大排序后取前若干段 [C16]。断开阈值、每段点数上限、折线上限、前移量都取自 A 段的读取配置 [C03]，不手抄。
- 预处理：道路标线与道路边缘在进入切段之前无条件按固定步长重采样；车道中心线在原始点数少于配置里的车道点数上限时才重采样 [C17]；人行横道与减速带取多边形顶点，不重采样 [C18]。
- 由此的假设（没有读数）：原始点数不少于上限的车道中心线，若转换器写出的点距大于断开阈值，会被切成每段一两个点；多边形多半也是。A 段读到的候选段数中位数 7,898 分不清这是不是发生了 [C19]。
- 阶段报告写明服务器上导入的那一份与本机克隆的差别限于一处读数据的进程数补丁、切段与地图函数两边相同 [C20]；这是你的读数，我没有核服务器上的文件。
- A 段的截断前计数脚本 [C04] 我读了全文：它重新跑预处理得到每个场景的全部地图点，并与产物里的地图掩码交叉核对。本次可以沿用它的读场景与导入方式，也可以另写；用哪条路由你定，交付里写明。

## 2 要数的四个量（性质；你写验收计划：每条一行，含检查脚本的路径与摘要、对照值来源、一个必须通过的用例、一个改一个字段必须失败的用例；第一次运行前记下计划摘要）

| # | 性质 | 它保护什么 | 检查必须失败的情形 |
|---|---|---|---|
| Q1 | 对每个训练样本，用与构建相同的距离与排序（第 1 节第一条），报排在第 256 位与第 768 位的那一段的距离。各报最小、5%、25%、中位数、75%、95%、最大；一行按样本键，另一行每个场景取其各样本的中位数后再求分位数。另核：按这个排序取出的前若干段与产物里留下的段是同一批（每个样本比对，报不符个数） | 方法部分“MTR 的地图看到多远”一句；两套地图方案（折线上限取 256 或 768）的取舍 | 在一个段中心已知的人造样本上给出已知的两个距离；把参照点换成对象自身位置时须报出不同的数 |
| Q2 | 对每个样本，留下的段的有效点里，落在 Wayformer 那条路径所用方框内的占比（方框的中心、半边长与判断方式照服务器上导入的那份代码里不切段的那个函数 [C22]，读代码后写明它在那一份里的行号）；折线上限取 768 与取 256 各报一组分位数 | “与 Wayformer 的地图范围是否相当”这句话要有可比的量；径向距离与方框不能直接比 | 人造样本里已知个数的点在框内、其余在框外时给出已知占比；把框的边长改一个值须给出不同占比 |
| Q3 | 每一段里有效点的个数（1 到每段点数上限）的分布，按地图元素类型分开（车道中心线、道路标线、道路边缘、人行横道、减速带、停车标志，照代码里的类型列；类型列的取值与含义读代码后写明），两套口径各一份：截断前的全部候选段（按场景）；每个样本留下的段（按样本键）。每个类型另报“有效点不多于 2 个的段”的占比与段数 | 这批输入能不能用：车道若被切成一两个点一段，MTR 的地图输入是坏的，试训与全量构建都要等处理 | 在 A 段计数脚本自检用的那类人造折线（各串长度已知）上给出已知的分布；把断开阈值改小到使每个点自成一段时须给出全部为 1 的分布 |
| Q4 | 转换后的场景里，按地图元素类型：每条原始折线的点数分布、相邻点间距的分布（各报分位数）；车道中心线另报“原始点数不少于车道点数上限”的条数与占比，以及其中相邻点间距超过断开阈值的间距个数与占比 | 直接回答转换器写出的点距，不依赖切段结果；Q3 若显示切碎，它指出原因在哪一类 | 在点距已知的人造折线上给出已知的间距；点距改一个值须给出不同的数 |

可另加至多三行“未列的性质”，各写它防的损失。

不设通过线。四个量都作描述报告；它们怎么读由负责人看数后定。

## 3 科学约束（不可改）

1. 只读。A 段产物、第 0001 批场景、已部署的代码与环境，一个字节都不改、不移动、不删。服务器上的写入限于你任务目录下新建的子目录。
2. 用 A 段的同一份计划与读取配置 [C02][C03] 与服务器上同一份导入的代码；开始前核它们的摘要，与阶段报告所记不符即停下。不改构建代码。
3. 产物里的未来轨迹是训练标签。本次不打开产物里与未来轨迹有关的任何字段；读的是地图字段、地图掩码与目标对象的当前位姿。若某个量非读别的字段不可，停下问。输出里是计数、距离与占比的统计，不打印任何轨迹数值，也不打印逐点坐标。
4. 不读开发集、确认集、留出集与 WOMD 的任何文件。
5. 不向别人的进程发信号，不用 sudo，不删任何东西（含你自己的产物与草稿；多余的留着，交付里列出）。本机也不删、不改名。
6. 243 有别人在用。计数进程降低优先级、单进程运行，实际用的优先级写进记录；输出写到文件，不靠会话的缓冲区。你留在会话里看到它结束。运行须自带 3 小时的墙钟上限（沿用派发 [C07] 对单次运行的上限），到时自行结束并留下已得的输出，然后报告，不重试；要停进程而包装器拒绝时不绕过，停下报告。A 段两组检查各自的墙钟见阶段报告 [C21]，可作排时间的参考（那是当时负载下的读数）。

## 4 要防的失误

(1) 检查不过时改检查脚本或改对照值去迁就；(2) 对照值、阈值、上限手抄而不是从配置与代码读出并记进输出；(3) 行号用本机克隆的而不是服务器上导入的那一份的；(4) 各类型合在一起报，车道的问题被数量更多的标线盖住；(5) Q1 的参照点取成对象自身而不是前移后的那一点；(6) 把 Q1 的径向距离与 Q2 的方框直接比大小并写进结论；(7) 为了省时间只数一部分样本或场景而不写明（要抽样先停下问）；(8) 计数挂在后台而会话离开；(9) 包装器超时设得比运行时间短（A 段出过一次，输出丢在缓冲区）。

## 5 交付与授权

- 交付：你任务目录下一份带日期的报告，含第 0 步结果、四个量各自的表与原始输出路径、读代码得到的行号与类型列含义、验收计划、前提文件节、破坏性命令扫描、243 上新留下的文件清单与体积、实际墙钟。交付后停下。
- 授权：环境与工程问题（依赖、路径、内存、分块读取、输出格式）在第 3 节约束内自己解决，事后记录。执行方自加的检查是你自己的工具，它出问题不挡交付，照纪律 E 处理并在交付里列出。

```claims
C01 | sha | T5\cl680_cl678_mtr_pilot_build_exec\REPORT_CL680_CL678_STAGE_A_20261128.md | b5c1ec4ed6d8a3b9f58b97dcfe5287460f6a7fa066121954d24b8f23e12cd29d
C02 | sha | T5\cl680_cl678_mtr_pilot_build_exec\plans\plan_a.json | 38fbdbe73ed480ad231f6d5219b2c32ce986d3f46c618815690465110614d35c
C03 | sha | T5\cl680_cl678_mtr_pilot_build_exec\code\mtr_read_config.json | c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b
C04 | sha | T5\cl680_cl678_mtr_pilot_build_exec\code\p5_count.py | 535c8904ffd61ab74c2ad4734d19cae378958ada742e3a9c5e1ac2b101bd7c80
C05 | sha | T5\cl708_coverage_distance_definition\PROPOSAL_CL708_COVERAGE_DISTANCE_DEFINITION.md | 1b9d82c9a94cec1573fd7b0711e2b4da3e1212d1187d11c00ff420ae1ef4ba81
C06 | sha | T5\cl710_opinion_on_coverage_proposal\OPINION_CL710_ON_COVERAGE_PROPOSAL_r2.md | c695e5e189311ea035ffadbd2c2c60c0955b07a2a6547e4f079ad86fe5a9357e
C07 | sha | T5\cl678_nuplan_mtr_pilot_build_two_hosts\DISPATCH_CL678_NUPLAN_MTR_PILOT_BUILD_TWO_HOSTS.md | 7fc95071c846584324339acdd2e41ce15b38fcf8d8baeb742ebf6f3dad8a408c
C08 | sha | T5\cl707_cl680_stage_a_gate\GATE_CL680_STAGE_A.md | 2f50c0e6d65bd6c2ede2d8ff66b9046b1832e3eb5399d74851681790cd1a8535
C09 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C10 | exec | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | baddda02d5e6082d139b5b40b1a9fd67a9dc01f61f828febfcfc84c1e4c69b24
C11 | line | T5\cl680_cl678_mtr_pilot_build_exec\REPORT_CL680_CL678_STAGE_A_20261128.md | 80 | contains "/mnt/disk1/thsxw/cl680_mtr_pilot/a/out/"
C12 | line | T5\cl680_cl678_mtr_pilot_build_exec\REPORT_CL680_CL678_STAGE_A_20261128.md | 32 | contains "train-s02-batch-0001"
C13 | ruling | T5\cl707_cl680_stage_a_gate\RULINGS_2026-11-28_1303_coverage_distance.md | 9 | contains "可以数"
C14 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 899 | contains "polyline_center = np.sum(batch_polylines[:, :, 0:2], axis=1) / np.clip("
C15 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 911 | contains "dist = np.linalg.norm(pos_of_map_centers[:, None, :] - polyline_center[None, :, :], axis=-1)"
C16 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 914 | contains "topk_idxs = np.argsort(dist, axis=1)[:, :num_of_src_polylines]"
C17 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 237 | contains "> polyline.shape[0] and"
C18 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 259 | contains "polyline = v['polygon']"
C19 | output | T5\cl680_cl678_mtr_pilot_build_exec\fetched_r2\a\p5\p5_result.json | regex "p50": 7898\.0 | exactly 1
C20 | line | T5\cl680_cl678_mtr_pilot_build_exec\REPORT_CL680_CL678_STAGE_A_20261128.md | 156 | contains "c190bd89"
C22 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 750 | contains "in_range_mask = (abs(polyline_segment_x) < map_range) * (abs(polyline_segment_y) < map_range)"
C21 | line | T5\cl680_cl678_mtr_pilot_build_exec\REPORT_CL680_CL678_STAGE_A_20261128.md | 129 | contains "P5 + U2 11:20:23–11:36:24"
```
