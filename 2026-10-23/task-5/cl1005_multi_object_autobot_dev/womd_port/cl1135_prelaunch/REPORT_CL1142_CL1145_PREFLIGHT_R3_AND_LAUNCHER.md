# 交付：CL1135 补充 01 与裁定 CL1145。预检 b 第三版通过，六样身份相同，起跑脚本演练通过 [C01][C02]

Tier 1 - 判错的代价：带着没验到的步骤去用掉登记的那一次开标签机会；恢复途径：本件没有开标签，全部可以重做 [N01]。
Action: none

写于 2026-12-14 01:01，执行方：AutoBot 多对象 WOMD 会话 [N01]。收件：科研（8） [N01]。

## 0 结论

- **CL1145 的三样都有了** [C02]：
  - Q-2：这次的正式配置与 12-06 登记读取，六样全部相同 [C04]。
  - Q-3：报错与第 20 帧之后的状态无关，处理路径上没有随机数 [N01]。依据在第 2 节。
  - Q-1：预检 b 第三版通过，P-2 走到底 [C42][C46]。
- **补充 01 的 P-1 到 P-9 都通过**，逐项核对 51 项，没有不同 [C59]。
- **起跑脚本改过一版**：第一版把正常起来的进程误报成“未确认”，第二版已修好并整套重跑 [C60][C61]。请批第二版，第一版作废 [N01]。
- 标签没有打开；正式模式没有启动；真的总日志没有打开，也没有写；v4 没有改 [C62][C63][N01]。

**请批这四个文件** [N01]，它们在本目录的 `s01/stage_r2/`，241 上在 `womd/cl1135/s02/`：

| 文件 | 用途 | SHA-256 | 出处 |
|---|---|---|---|
| `call_formal.sh` | 正式起跑 | `dd7fbaca919e8f57f6632b1c412bb50dd16d0c95d5e61d40c35a7563dcd03c67` | [C85] |
| `wmo_start_common.sh` | 门、采证、监视的公共文件 | `23599501d9be50b449db78ad2c14e9b3ed363604736703950cc4f6cdbeee9d81` | [C86] |
| `wmo_evidence.py` | 退出后的四件事与采证检查 | `046ae516491ccd49061139a185771b74afdae410779921d0738bd97ed9d1ae87` | [C87] |
| `make_release.py` | 放行生成（签字摘要未填） | `310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75` | [C88] |

配套的 [N01]：

| 文件 | 用途 | SHA-256 | 出处 |
|---|---|---|---|
| `call_rehearsal.sh` | 演练起跑 | `6264d87d6b2f624bf8669c50058362e8360895b53faa5d4ead2bba305d98e6d6` | [C89] |
| `fill_ruling_sha.py` | 填签字摘要 | `184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7` | [C90] |
| `verify_release.py` | 放行核验 | `ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef` | [C91] |
| `shared_log.py` | 总日志开始行、读回、结束行，在 PC 上跑 | `fa86691a3ead4f47b426c1e4ef6a9a30c35f8c114fce9a1666a2cd59224d701c` | [C92] |
| `preflight_b_r3.py` | 预检 b 第三版，在 `s01/stage/` | `69d46774ac9fd06ff2106733a00b2ec397327de0106057491f3b183c6d7fe29a` | [C93] |
| `select_training_scenes.py` | 选训练场景，在 `s01/stage/` | `c5231cc5bd6ef6c9827da2143a7b26a7a30344f12d55de04a02f57db431fda3c` | [C94] |
| `q2_identity.py` | 六样身份，在 `s01/src/` | `774aed714fb6b2cb05356ccc7c382af0424036b9087ef18a96745ae3d0ff890c` | [C95] |
| `q3_source_check.py` | 源码身份，在 `s01/src/` | `25c0f16131397f167c5f316b25096dfc2e445260d6188dffef77171a1038829f` | [C96] |

批准之后的步骤见第 6 节 [N01]。

## 1 Q-2：六样身份

登记读取第一次启动是 12-06 00:07:31 [C05]。

| 六样 | 结果 | 当时一侧取自 | 出处 |
|---|---|---|---|
| 缓存及其索引 | 相同，5,858 个窗口 | 登记配置 | [C06] |
| 待扫名单（放行件、窗口、排除清单） | 相同 | 登记配置与放行件 | [C07] |
| UniTraj 源码树 | 相同 | 登记配置的路径；12-05 读回的四个文件摘要；整棵树的最后改动时间 | [C08] |
| Stage0 代码 | 相同 | 同上，两个文件摘要 | [C09] |
| 解释器环境 | 相同 | 解释器摘要、版本、四个包的版本；最后改动时间 | [C10] |
| 读取程序包 | 相同，98 个文件 | 登记的代码清单 | [C11] |

**登记读取自己的记录：** 06、07、08 三颗各查了 5,867 个场景，其中 5,858 个在缓存里且 30 帧全有效，走原生分支；9 个不在缓存 [C12][C13][C14]。三颗都一次跑完，退出码 0，错误输出 0 字节，没有中断 [C12][C13][C14][C15]。这次配置里的缓存窗口就是当时走原生分支的那些场景 [C15]。

**必须失败的例子：** 六样各改一位摘要，六次比较都报出被改的那一样，没有报别的 [C16]。

**这项证据的边界** [N01]：

1. 源码树、Stage0、环境这三样，登记配置当时只绑了路径，没有绑整棵树的摘要 [N01]。其余文件靠“整棵树最后一次改动早于登记读取”来补，改动时间依次是 11-09 23:42、11-14 23:20、11-09 23:38 [C17][C18][C19]。这比当时就有摘要弱。报错所在的 `common_utils.py` 也属于靠改动时间的那一类。
2. 加载时还用到访问块之外的两处：MetaDrive 和 ScenarioNet [C55][C56]。它们不在六样里，我没有查它们的改动时间。
3. 启动变量不全相同，我列出来，不判断有没有影响：登记读取另设了 `XDG_CACHE_HOME` 与 `TORCH_HOME`；临时目录不同；我们的 `PYTHONPATH` 多了包目录本身 [C57][C58]。线程数、不用卡这两项相同 [N01]。

## 2 Q-3：读源码

两个源码文件的摘要与我读的相同，结论所依的 22 行都在原行 [C20][C21][C22]。改一个字节就判为不采信 [C23]。

**报错的条件：** `find_true_segments` 的输入掩码长度为零 [C25]。

**输入从哪里来：**

| 量 | 来自 | 行 |
|---|---|---|
| 掩码的长度 | 一条地图折线的点数 | `base_dataset.py` 748、749、275 [C26][C27][C28] |
| 折线 | 场景的 `map_features`，与轨迹无关 | 158 [C29] |
| 长度为零的来由 | 折线插值后没有点，代码放一个空数组 | 273；`common_utils.py` 445、18 [C30][C31][C32] |
| 掩码的值 | 折线与中心对象在当前帧的位置 | 752、667 [C33][C34] |
| 当前帧 | 历史长度减一，即第 20 帧 | 315 [C35] |
| 中心对象 | 只取自车 | 318、320 [C36][C37] |

所以会不会报错只看地图，连第 20 帧的位置也不影响 [N01]。第 20 帧之后的状态没有进入 [N01]。

**随机数：** 两个文件里的用处都列在输出里 [C24]。它们分别在设种子、抽样策略、数据清单、按分布抽样、画图、切分数据这些函数里，单个场景的预处理与处理不调用它们 [N01]。数据清单那个加载函数由 Stage0 的类改写 [N01]。

**另外量到的：** 两个训练分片里 972 个合条件的场景，完整场景与只含历史的场景，喂给该函数的参数全部相同 [C38]。两个场景报错，两种转换都报 [C39]。

## 3 Q-1 与 P-1 到 P-3：预检 b 第三版

选场景在另一个解释器里先做完 [N01]。200 个入选，另有 2 个备用 [C40]。选满之前排除了 1 个：分片 00020 的 `904fb7425ad2cbd3`，错误是 `IndexError: index 0 is out of bounds for axis 0 with size 0` [C40][C41]。972 个里另一个报错的排在选满之后，没有进入选择，输出里没有记它的名字 [N01]。

| 编号 | 通过的例子 | 必须失败的例子 | 出处 |
|---|---|---|---|
| Q-1 | 排除后扫描走到底 | 照裁定用现成输出：这个场景在选集里时，扫描停住 | [C46][C47] |
| P-1 | 新解释器按正式次序走到开标签处，再由替身调用登记的加载函数；加载前原生模块都不在模块表里；返回 `Stage0Dataset` 与 `CausalLabels` | 换一个指向别处的假模块：加载函数读到了它，按自己的检查拒绝 | [C48][C49][C50] |
| P-2 | 202 个场景走到底，200 个走原生分支，九项核对各 200；坐标与另算的变换最多差 4.3e-6 m；另 2 个是清掉一位有效位的副本，按规则跳过 | 源有效位不动，把原生掩码翻一位：停在掩码不等；同一场景不翻就过 | [C46][C51] |
| P-3 | 拦下次数为零，没有访问记录，没有构造取标签对象，没有查标注 | 对评估集目录的一次打开、两种列目录都被拦下 | [C52][C53] |

四种情形各用一个新解释器 [C42][C43][C44][C45]。原扫描函数里哪几段被省略或替代，逐条写在 `s01/records/PREFLIGHT_SHOWN.txt` [C54]。

## 4 P-4 到 P-9：起跑、采证、放行、总日志

全部在 241 上用第二版重跑，合成标签、60 个场景前向 [C61][N01]。

| 编号 | 通过的例子 | 必须失败的例子 | 出处 |
|---|---|---|---|
| P-4 | 正式命令与交付 6.2 的 28 项相同；两份调用脚本差 4 行：模式、配置路径、配置摘要、运行目录 | 少一个参数、放行摘要不符、环境脚本失败、环境脚本不在、公共文件摘要不符：都不启动 | [C65][C66][C67] |
| P-5 | 门是 8,192 MiB；正好 8,192 放行 | 8,191、读数失败、不是数、为空、运行目录已在、悬空链接、日志已有一行：都拒绝。演练起来后再起一次也被拒 | [C68][C69][C70] |
| P-6 | 采证齐全；采证目录在运行目录之外 | 缺退出后采样、退出后读数失败：检查报错 | [C71][C72] |
| P-7 | 进程号、命令行、第一条日志都读回；返回码 0 三处一致 | 读回外壳的进程号时报错；进程很快退出时报“未确认”，不再拉起 | [C61][C73][C74][C75] |
| P-8 | 冻结包自己的检查接受生成的文件，5,867 个定位 | 摘要未填、签字摘要不等、字段多一或少一、换开始行：都拒绝 | [C76][C77] |
| P-9 | 开始行、读回、放行、起跑、结束行走通 | 改一个字节读回报错；未配对、残行、重复、末行无换行都不写 | [C78][C79][C80] |

- 演练期间我们的子进程占 4,416 MiB；GPU0 空闲最低 16,943 MiB，采样没有失败 [C81][C82]。门留了约一倍余量 [N01]。
- 退出后的报告按补充 01 分开写四件事，在 `POST_EXIT.json` [C03][N01]。
- 门里另有两道计划写明的检查：`/mnt/evo` 可用 70 GB，可用内存 24 GiB，与标签进程自己的检查相同 [N01]。最后一次过门时 `/mnt/evo` 可用 158 GB [C83]。

## 5 按旧表做的与重做的

- **照留：** `check_release.py`，内容没有改 [C84]；6.2 的命令文本；6.3 的七个字段；70 GB 与内存两道门；演练配置的做法 [N01]。
- **重做：** 预检 b、选场景、起跑（拆成公共文件加两份调用脚本）、采证、放行生成、总日志脚本，以及它们的全部演练 [N01]。旧的 `code/` 下的脚本不再用 [N01]。

## 6 批准之后的步骤（现在都没有做） [N01]

1. 签字记录放到 241 后，您给出它的摘要；用 `fill_ruling_sha.py` 把摘要填进 `make_release.py`，改的是一行字面量；新文件的摘要由您核。
2. 在 PC 上用 `shared_log.py start` 写总日志开始行，再 `readback` 读回。
3. 在 241 上用填好的 `make_release.py` 生成放行文件，`verify_release.py` 核一遍。
4. 起跑：`call_formal.sh` 加三个参数：放行文件路径、放行文件摘要、开始行摘要。
5. 退出后把 `POST_EXIT.json` 取回 PC，用 `shared_log.py end` 写结束行。门拒绝时也要写，打开数写 0。

`call_formal.sh` 的退出码：0 已起来并读回；3 没有启动；4 情况不明，先看现状，不再起第二次 [N01]。
真的总日志的路径由您给；它不在我的访问块里 [N01]。结束行比交付第 7 节多一个字段 `start_line_sha256`，用来配对 [C80][C03]。

## 7 还没有验到的 [N01]

- `call_formal.sh` 与正式的 `make_release.py` 一次都没有运行，只做了静态核对；这是补充 01 的要求 [C03]。
- 总日志脚本是在自造的日志上试的，没有对真的总日志格式试过。
- 预检 b 的取标签对象是替身；真实标注文件的查询一步没有走。
- 标签进程卡住时脚本不会处理，按补充 01 报您 [C03]。

## 8 摘要

241 上部署的登记读取程序与环境脚本 [C97]：

| 文件 | SHA-256 | 出处 |
|---|---|---|
| `env.sh` | `a5f698b3da720bc8fca7e2fa6fe30019059bb1843de807a2eb4d0faa5a239425` | [C98][C99] |
| `provider.py` | `b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc` | [C100][C101] |
| `arms.py` | `acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7` | [C102][C103] |
| `seed_main.py` | `c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a` | [C104][C105] |
| `environment.py` | `de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1` | [C106][C107] |
| `preflight.py` | `91487a8bd37d53ef1d8faed6cf36fa33e1dfa8e227dba539efeeded43a66ff7f` | [C108][C109] |

验收计划，都在首跑之前登记摘要 [C110][C111][C112]：

| 文件 | 登记时刻 | SHA-256 | 出处 |
|---|---|---|---|
| `ACCEPTANCE_PLAN_CL1145_Q2_Q3.md` | 2026-12-14 00:29:20 | `973c77aa7fb842cc626862a769323ef210fce858f889f7506f89aa089d7d842a` | [C110] |
| `ACCEPTANCE_PLAN_CL1142_P1_P9.md` | 2026-12-14 00:33:23 | `6a8faeea4a7bfffa6c0f0faf969f21f72e875e736020136380e6b02e7c863663` | [C111] |
| `ACCEPTANCE_PLAN_CL1142_P1_P9_ADD01.md` | 2026-12-14 00:41:51 | `e39cd43c5fd048fc4617967293d92213414eec329705ccc05a8e13e840f32df7` | [C112] |

其余脚本与首版的摘要见 `s01/records/STAGE_SHA256.txt`、`s01/records/STAGE_R2_SHA256.txt` [C113][C114]。调用脚本的差异全文见 `s01/records/r2_DIFF_call_formal.sh__call_rehearsal.sh.txt` [C115]。

## 9 自己修的问题 [N01]

1. 第一版的进程判断读 `/proc/<进程号>/exe`。登记的环境检查把标签进程设为不可转储，之后读不到 [C116][C117]。第一遍演练因此退出 4 [C60]。第二版改为核对命令行全文和进程名，判据没有放宽；计划附页在第二版首跑前登记 [C112]。差别全文在 `s01/records/DIFF_r1_r2.txt` [C118]。
2. 本机核对脚本有一处期望清单没有排序，报了一项假不同；排序后重核 [C119]。
3. 预检脚本初稿里期望的检查项个数写错，首跑之前改正。

**核对办法：** `check_s02_b.py` 的摘要在取回第二遍结果之前登记 [C120]。那时第一遍的输出已经看过。

## 10 纪律要求的几项

- **第 0 步：** 补充 01 与裁定 CL1145 的摘要与给我的相同 [C01][C02]。
- **前提文件：** 两份件全文、停报、交付第 5 到 9 节、冻结包的起跑相关脚本，动手前读过 [N01]。
- **破坏性命令扫描：** 96 个文件，没有命中 [C121]。
- **241 上写过的位置：** `/home/thsxw/cl131/cl1005_multiobj/womd/cl1135`，没有别处 [N01]。
- 正式目录都不存在；v4 的包与正式配置摘要未变；没有本任务的进程在跑 [C62][C63][C64]。没有给任何进程发信号 [N01]。

我停在这里，等您按摘要批准 [N01]。

SUPERSEDED-OK ACCEPTANCE_PLAN_CL1142_P1_P9.md 计划本文仍有效，附页 01 只补充起跑部分的第二版
SUPERSEDED-OK make_release.py 同目录的 make_release_unfilled.py 是演练里“摘要未填”那一例的副本，不是后继版本

```claims
C01 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SUPP01_CL1135_PROPERTIES_REPLACED_AFTER_REVIEW.md | 4fb641473f769046138b72b8c292f45c6a4f11ff1ebeecaa2e81a2b23c781ac4
C02 | sha | T5\cl1145_ruling_cl1135_p2_stop_and_owner_sign_words\RULING_CL1145_P2_STOP_IDENTITY_CHECK_AND_R3.md | 4ddeaa4a3f4261eb1b613bb8265998e1158c346a3bde6b6ab183c3afb183f771
C03 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SUPP01_CL1135_PROPERTIES_REPLACED_AFTER_REVIEW.md | 4fb641473f769046138b72b8c292f45c6a4f11ff1ebeecaa2e81a2b23c781ac4
C04 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 78 | contains "Q-2 SAME"
C05 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 1 | contains "first start 2026-12-06T00:07:31+08:00"
C06 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 3 | contains "1 cache and its index SAME"
C07 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 11 | contains "2 list to scan SAME"
C08 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 25 | contains "3 UniTraj source tree SAME"
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 33 | contains "4 Stage0 code SAME"
C10 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 41 | contains "5 interpreter environment SAME"
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 56 | contains "98 entries then, 98 now, equal True"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 73 | contains "20261006 {"scenes_looked_up": 5867, "scenes_in_census": 5867, "cached_and_all_30_frames_valid": 5858, "not_cached": 9"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 74 | contains "20261007 {"scenes_looked_up": 5867, "scenes_in_census": 5867, "cached_and_all_30_frames_valid": 5858, "not_cached": 9"
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 75 | contains "20261008 {"scenes_looked_up": 5867, "scenes_in_census": 5867, "cached_and_all_30_frames_valid": 5858, "not_cached": 9"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 77 | contains ""cached_windows_of_our_config_equal_the_native_scenes_then": true, "never_interrupted": true"
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 77 | contains ""negatives_right": true"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 58 | contains "newest ctime 2026-11-09T23:42:00+08:00"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 60 | contains "newest ctime 2026-11-14T23:20:00+08:00"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 62 | contains "newest ctime 2026-11-09T23:38:53+08:00"
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q3.log | 1 | contains "common_utils.py f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a same as read: True"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q3.log | 2 | contains "base_dataset.py c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3 same as read: True"
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q3.log | 3 | contains "lines 22 of 22 hold"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q3.log | 15 | contains "must fail, one file changed -> accepted: False"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q3.log | 4 | contains "random number use  common_utils.py:250"
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 16 | contains "find_true_segments:197 > <listcomp>:197"
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\Q3_SOURCE.txt | 963 | contains "polyline_index = polyline_dict.get('polyline_index', None)"
C27 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\Q3_SOURCE.txt | 964 | contains "polyline_segment = all_polylines[:, polyline_index[0]:polyline_index[1]]"
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\Q3_SOURCE.txt | 490 | contains "cur_info['polyline_index'] = (point_cnt, point_cnt + len(cur_polyline))"
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\Q3_SOURCE.txt | 373 | contains "map_feat = scenario['map_features']"
C30 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\Q3_SOURCE.txt | 488 | contains "cur_polyline = np.zeros((0, 7), dtype=np.float32)"
C31 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\Q3_SOURCE_2.txt | 44 | contains "new_distances = np.arange(0, max_distance, step)"
C32 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\Q3_SOURCE_2.txt | 19 | contains "polyline_pre[0] = polyline[0]"
C33 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\Q3_SOURCE.txt | 967 | contains "in_range_mask = (abs(polyline_segment_x) < map_range)"
C34 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\Q3_SOURCE.txt | 882 | contains "center_objects_list.append(obj_trajs_full[obj_idx, current_time_index])"
C35 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\Q3_SOURCE.txt | 530 | contains "ret['current_time_index'] = self.config['past_len'] - 1"
C36 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\Q3_SOURCE.txt | 533 | contains "if self.config['only_train_on_ego']:"
C37 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\Q3_SOURCE.txt | 535 | contains "'track_index': [ret['sdc_track_index']],"
C38 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 13 | contains "scenes whose arguments are identical, full against history-only: 972"
C39 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 15 | contains "2 ('full IndexError: index 0 is out of bounds for axis 0 with size 0', 'history-only IndexError"
C40 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 17 | contains "chosen 200 spare 2 excluded before the choice was full 1"
C41 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\PREFLIGHT_SHOWN.txt | 29 | contains "'scenario_id': '904fb7425ad2cbd3'"
C42 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 21 | contains "PREFLIGHT B positive PASS"
C43 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 23 | contains "PREFLIGHT B neg_load PASS"
C44 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 25 | contains "PREFLIGHT B neg_mask PASS"
C45 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 27 | contains "PREFLIGHT B neg_guard PASS"
C46 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\pre_positive.log | 19 | contains "P2_training_scenes PASS"
C47 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\pre_b_r2.log | 22 | contains ""stopped": "IndexError: index 0 is out of bounds for axis 0 with size 0""
C48 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\pre_positive.log | 18 | contains "P1_registered_load_in_formal_order PASS"
C49 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\pre_neg_load.log | 14 | contains "P1_must_fail PASS"
C50 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\PREFLIGHT_SHOWN.txt | 20 | contains "unitraj.datasets.base_dataset"
C51 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\pre_neg_mask.log | 19 | contains "P2_must_fail PASS"
C52 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\pre_positive.log | 20 | contains "P3_no_access PASS"
C53 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\pre_neg_guard.log | 1 | contains "P3_must_fail PASS"
C54 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\PREFLIGHT_SHOWN.txt | 24 | contains "real mode is not approved here"
C55 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\PREFLIGHT_SHOWN.txt | 12 | contains "/home/thsxw/cl133/src/MetaDrive/metadrive/__init__.py"
C56 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\PREFLIGHT_SHOWN.txt | 16 | contains "scenarionet/__init__.py"
C57 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7502_10.4.42.241\stdout.txt | 15 | contains "XDG_CACHE_HOME"
C58 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7502_10.4.42.241\stdout.txt | 3 | contains "export PYTHONPATH="
C59 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\CHECK_S02.txt | 53 | contains "CHECK_S01 51 items, 0 different PASS"
C60 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 141 | contains "start rc=4"
C61 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\chain.log | 114 | contains "start rc=0"
C62 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\R6_FETCH_S02.txt | 45 | contains "womd/formal*': No such file or directory"
C63 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\R6_FETCH_S02.txt | 57 | contains "c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73  deploy.tar"
C64 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\R6_FETCH_S02.txt | 58 | contains "071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77  ../cfg_v4/config_real.json"
C65 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\P4_STATIC_r2.txt | 2 | contains "number of tokens"
C66 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\P4_STATIC_r2.txt | 7 | contains "lines in which the callers differ"
C67 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\CHECK_S02.txt | 34 | contains "P-4 reasons"
C68 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\chain.log | 2 | contains "at_the_gate"
C69 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\CHECK_S02.txt | 25 | contains "P-5, P-7 unit cases"
C70 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\CHECK_S02.txt | 38 | contains "P-5 second start refused"
C71 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\CHECK_S02.txt | 47 | contains "P-6 check of the evidence"
C72 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\CHECK_S02.txt | 26 | contains "P-6, P-7 evidence cases"
C73 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\CHECK_S02.txt | 44 | contains "P-6, P-7 exit status in three places"
C74 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\chain.log | 11 | contains "pid_of_the_shell"
C75 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\CHECK_S02.txt | 36 | contains "P-7 a process that leaves at once: not confirmed"
C76 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\chain.log | 30 | contains "RELEASE ACCEPTED, locators 5867"
C77 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\CHECK_S02.txt | 28 | contains "P-8 reasons"
C78 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\P9_CASES_r2.txt | 69 | contains "TEST_SHARED_LOG cases 18 checks PASS"
C79 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\P9_REHEARSE_r2.txt | 10 | contains "TEST_SHARED_LOG rehearse 2 checks PASS"
C80 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\P9_CLOSE_r2.txt | 15 | contains "TEST_SHARED_LOG close 5 checks PASS"
C81 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\DURING.txt | 10 | contains "user=thsxw used_mib=4416"
C82 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\CHECK_S02.txt | 52 | contains "smallest 16943 MiB; failed samples 0"
C83 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\GATE.txt | 1 | contains "evo_bytes=158110109696"
C84 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\check_release.py | a9720638e2f4ca6f55aa52dbbe575fe9c218e983435fbcfdcab23f9b9f3c4387
C85 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\call_formal.sh | dd7fbaca919e8f57f6632b1c412bb50dd16d0c95d5e61d40c35a7563dcd03c67
C86 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 23599501d9be50b449db78ad2c14e9b3ed363604736703950cc4f6cdbeee9d81
C87 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_evidence.py | 046ae516491ccd49061139a185771b74afdae410779921d0738bd97ed9d1ae87
C88 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\make_release.py | 310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75
C89 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\call_rehearsal.sh | 6264d87d6b2f624bf8669c50058362e8360895b53faa5d4ead2bba305d98e6d6
C90 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\fill_ruling_sha.py | 184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7
C91 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\verify_release.py | ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef
C92 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\shared_log.py | fa86691a3ead4f47b426c1e4ef6a9a30c35f8c114fce9a1666a2cd59224d701c
C93 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage\preflight_b_r3.py | 69d46774ac9fd06ff2106733a00b2ec397327de0106057491f3b183c6d7fe29a
C94 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage\select_training_scenes.py | c5231cc5bd6ef6c9827da2143a7b26a7a30344f12d55de04a02f57db431fda3c
C95 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\src\q2_identity.py | 774aed714fb6b2cb05356ccc7c382af0424036b9087ef18a96745ae3d0ff890c
C96 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\src\q3_source_check.py | 25c0f16131397f167c5f316b25096dfc2e445260d6188dffef77171a1038829f
C97 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 1 | contains "digests of what is deployed"
C98 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 2 | contains "a5f698b3da720bc8fca7e2fa6fe30019059bb1843de807a2eb4d0faa5a239425"
C99 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_env\v4_env.sh | a5f698b3da720bc8fca7e2fa6fe30019059bb1843de807a2eb4d0faa5a239425
C100 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 3 | contains "b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc"
C101 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc
C102 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 4 | contains "acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7"
C103 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7
C104 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 5 | contains "c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a"
C105 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C106 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 6 | contains "de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1"
C107 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\environment.py | de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1
C108 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\chain.log | 7 | contains "91487a8bd37d53ef1d8faed6cf36fa33e1dfa8e227dba539efeeded43a66ff7f"
C109 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\preflight.py | 91487a8bd37d53ef1d8faed6cf36fa33e1dfa8e227dba539efeeded43a66ff7f
C110 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\ACCEPTANCE_PLAN_CL1145_Q2_Q3.md | 973c77aa7fb842cc626862a769323ef210fce858f889f7506f89aa089d7d842a
C111 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\ACCEPTANCE_PLAN_CL1142_P1_P9.md | 6a8faeea4a7bfffa6c0f0faf969f21f72e875e736020136380e6b02e7c863663
C112 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\ACCEPTANCE_PLAN_CL1142_P1_P9_ADD01.md | e39cd43c5fd048fc4617967293d92213414eec329705ccc05a8e13e840f32df7
C113 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\STAGE_SHA256.txt | 52051834b42d93b2eec744f99e49c8f1eeb36362014629e80cdf09b40a9f87e1
C114 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\STAGE_R2_SHA256.txt | 69fd3a2344ff08bbfab3bad072ac6ca42be0ea00f2b343e03c23d303aca21281
C115 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\r2_DIFF_call_formal.sh__call_rehearsal.sh.txt | e76987da49f0589309d118c4dfd1ed140d45d3832ae3af6e0f399a794376b8a0
C116 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\environment.py | 62 | contains "libc.prctl(PR_SET_DUMPABLE, 0, 0, 0, 0)"
C117 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\R_DIAG_EXE.txt | 3 | contains "Permission denied"
C118 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\DIFF_r1_r2.txt | 3c02978a7dd8664d5297b3fafccf774477b4e84160aeace39a51a3eb0b4684ba
C119 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\CHECK_S01.txt | 7 | contains "P-1..3 positive: check groups"
C120 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\PLAN_SHA_S01.txt | 6 | contains "check/check_s02_b.py"
C121 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\DESTRUCTIVE_SCAN_S2.txt | 1 | contains "files scanned 96 hits 0"
N01 | nocode | 执行方的陈述、读源码得出的结论、范围说明、建议与没有查到的事项
```
