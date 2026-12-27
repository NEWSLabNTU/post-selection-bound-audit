# 停止报告 CL1135：预检 b 的 P-2 没有通过；起跑、放行、总日志脚本演练通过 [C01]

Tier 1 - 判错的代价：带着没有验证过的原生路径去用掉登记的那一次开标签机会；恢复途径：本件没有开标签，预检可以重跑 [N01]。
Action: none

写于 2026-12-14 00:15，执行方：AutoBot 多对象 WOMD 会话，答派发 CL1135 [C01]。

## 0 结论

- **P-2 没有通过，我按派发停下** [C11][C14]。202 个训练场景里有一个在原生预处理里报 `IndexError`，整次扫描随之中断 [C11]。
- **P-1 通过：** 标签进程按正式次序走到开标签处，再首次运行登记的加载函数，返回了原生数据集与标注类 [C10][C08]。WALK 指出的空白就是这一步 [N01]。
- **P-3 通过：** 没有访问记录，没有构造取标签对象，没有碰评估集场景目录 [C13]。
- **P-4 到 P-9 通过**（用合成标签与假日志演练） [C40][C45][C49][C50]。
- 标签没有打开，正式模式没有启动，真的总日志没有写，v4 没有改 [N01]。

要统筹定的两件事在第 2 节末尾 [N01]。

## 1 逐条结果

| 编号 | 结果 | 通过的例子 | 必须失败的例子 | 出处 |
|---|---|---|---|---|
| P-1 | 通过 | 正式次序加载一次；不放假模块的对照 | 先放假 `omegaconf`、假标注类，两次都停住 | [C08][C10][C09] |
| P-2 | **没有通过** | 没有走完 | 三个例子都没有运行到 | [C11][C12] |
| P-3 | 通过 | 整个预检拒绝计数为零 | 对评估集目录的一次打开、一次列目录都被钩子挡下 | [C13][C15] |
| P-4 | 通过 | 命令与交付第 6.2 节逐词相同；演练进程的命令行也相同 | 参数个数不对、摘要格式不对、放行文件不存在都不启动；把 nice 改成 18 的副本被判不同 | [C40][C60][C42][C41] |
| P-5 | 通过 | 演练起跑 | 运行目录已存在；门改成 40,000 MiB | [C45][C43][C44] |
| P-6 | 通过 | 起跑前、运行中、结束后三份读数与文件清单齐全 | 派发写明无 | [C46][C47] |
| P-7 | 通过 | 读回进程号、命令行与日志第一条 | 派发写明无 | [C60][C45] |
| P-8 | 通过 | 正式入口自己的检查接受生成的文件 | 多一个字段、少一个字段、换运行目录、错摘要都被拒 | [C49] |
| P-9 | 通过 | 开始行与结束行各一次；被杀的运行一次 | 没有开始行就写结束行、重复写、摘要不符等都被拒 | [C50] |

总判定脚本给出 FAIL，列出的三项都属于 P-2 [C51]。
演练的标签进程以 0 退出 [C58][C46]。期间我们的子进程占 4,416 MiB，GPU0 空闲最低读到 20,445 MiB [C48][C47]。

## 2 P-2 为什么没有通过

**现象。** 训练分片 00020 里选出的第 53 个场景，在 `common_utils.py` 第 197 行报错 [C17][C27][C29]。

**原因查到这一步：**
- 评估集清点时排除的 9 个窗口，报的是同一个错误、同一个函数、同一行 [C18]。
- 正式扫描只对进了缓存的窗口走原生预处理，所以那 9 个不会触发它 [C19]。
- 我的训练场景没有先做这一层排除，比正式扫描的对象多出了这一类场景 [N01]。
- 逐个场景再跑一遍作诊断：200 个里 199 个通过登记的扫描，1 个停住 [C16]。把第 20 帧之后的状态清零再转换，也是同样的 199 个通过、同一个场景失败 [C16][C28]。

**这些不能代替 P-2。** 诊断只看每个场景能不能走完；与独立变换的数值比较、两份清掉一位的副本、三个必须失败的例子都没有做 [C12][N01]。

**还没有确定的一点。** 缓存是用只含历史的场景清点出来的，正式扫描用的是完整场景 [N01]。若这个错误会受未来帧影响，缓存过的窗口也可能在正式扫描里中断，那次开标签就浪费了 [N01]。200 个训练场景里两种转换的结果没有不一致 [C16]；但样本小，只能说没有看到，不能说不会 [N01]。看源码可以定，而那份源码所在的 `unitraj_root` 不在访问块里，我没有去读 [C59][N01]。

**请统筹定：**
1. 准不准我出预检 b 第三版：选训练场景时先做与评估集清点相同的排除（只含历史的转换失败者不选），其余检查与判据不变，重跑一次 [N01]。我建议准。我没有自己改了再跑，因为这会改变 P-2 的通过条件 [N01]。
2. 准不准我只读 `unitraj_root` 下的 `datasets/common_utils.py` 与 `datasets/base_dataset.py`，确认这个错误只取决于第 20 帧和地图 [N01]。我建议准，并排在第三版之前 [N01]。

## 3 交付的文件

| 文件 | 路径（在本目录下） | SHA-256 | 出处 |
|---|---|---|---|
| 起跑脚本（P-4 到 P-7） | `code/launch_formal.sh` | `4a43f9c348ab18ef06f2348d29ba0a8fb50d0b5eb76353d610f20950fd20a34b` | [C20] |
| 放行生成脚本（P-8） | `code/make_release.py` | `4d0d4759ab4b9fe2d2bab88afcd4d72378e7413ab16729ecf1f3e181ea62220b` | [C21] |
| 总日志开始行（P-9） | `code/shared_log_start.py` | `5c0b0b65ef3d75698f4886f838f08e3c744c20fddd7790347fa97f2c8f1ab4c0` | [C22] |
| 总日志结束行（P-9） | `code/shared_log_end.py` | `9d6e80fd2c77d58d0b4e7d56623cb9bfdc2de52e21a827fb7aa6bc9f5b3d00d8` | [C23] |
| 预检 b 第一版 | `code/preflight_b.py` | `47f56f6a9fb29b63479184b66804cd6bdccd35c589eaf6e5417d3289c1e068ae` | [C24] |
| 预检 b 第二版 | `code/preflight_b_r2.py` | `dc6f3dbd5d7aef94b64f212f8faef60099d2e3dd0eba6792ffbe24a6bdd93857` | [C25] |
| P-2 诊断，不作判定 | `code/diag_p2.py` | `44d632a9cbd7e2bdbd42eaf6d79c7abcc32e97fd691787dfa560cf257f4db92b` | [C26] |

- 起跑脚本的三个参数：放行文件路径、它的摘要、总日志开始行的摘要 [C42]。
- 放行生成脚本的四个参数：裁定文件路径、它的摘要、开始行摘要、正式配置摘要 [N01]。
- 总日志的路径由调用者作为第一个参数给出，标题行可选；真的总日志不在访问块里，我没有打开 [N01]。
- 演练用的副本只替换了字面量，差别全文在 `records/DIFF_launch_rehearsal.sh.txt` 等三个文件 [N01]。
- 计划之外多加了两道门：`/mnt/evo` 可用字节与可用内存，数值与标签进程自己的环境检查相同 [N01]。

验收计划：`ACCEPTANCE_PLAN_CL1135.md` `e8880fed5a5d0fa076d80fdcde837764f92896cb234a2721c46178e05a7ab8ca` [C02]
计划附页：`ACCEPTANCE_PLAN_CL1135_ADD01.md` `c867987f44c0d40b360b56b094592e0b6128310af0e3767108359fd9dd3e890d` [C03]

241 上在用的四个文件，与本机副本相同 [C34][C35][C36][C37]：

| 文件 | SHA-256 | 出处 |
|---|---|---|
| `provider.py` | `b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc` | [C30][C34] |
| `arms.py` | `acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7` | [C31][C35] |
| `seed_main.py` | `c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a` | [C32][C36] |
| `environment.py` | `de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1` | [C33][C37] |

原始输出在 `fetched/` 与 `records/` [N01]。

## 4 与派发要求不符的一处

派发要求计划的摘要在第一次运行之前记下 [C01]。我没有做到：写计划的脚本报错，部署已随同一条命令发出，预检 b 第一遍在 23:57:53 起跑，计划的摘要在 23:59:16 才记下 [C06][C04]。
补救：第一遍只算试跑；第二遍在计划与附页都记下摘要之后才跑，本报告的 P-1 到 P-3 都取自第二遍 [C05][C07]。判据写在脚本里，计划写下时还没有看到 P-1、P-2 的任何判定 [N01]。起跑与放行脚本的演练晚于计划 [C04][C45]。

## 5 自己修的工程问题

1. 预检 b 第一版一个场景都没有选出来：训练集目录已是指向 `/home` 的链接，脚本先解析真实路径再比前缀 [C55]。第二版改了选取，另加“选出数大于零”一项，检查项没有减少 [C54]。
2. 第一版在没有场景时写出无穷大，存结果文件报错；第二版改为写 -1 并判失败 [C54]。
3. 写计划的脚本报编码错误，原因没有细查；正文移到单独文件后正常 [N01]。
4. 本机四份检查输出按 GBK 或 UTF-8 存盘，引用的是统一转成 UTF-8 的副本（`_UTF8.txt`），原文件保留 [N01]。
5. 取回脚本有一处文件名写错，重取一次，24 个文件的摘要都相同 [N01]。读排除清单的脚本有一处取路径写错，已改 [N01]。
6. 第二遍外层脚本记下的退出码 0 不可信：那一行先执行了取时间的命令，记下的是它的退出码 [C56]。判定以预检自己写的 FAIL 为准 [C14]。起跑脚本没有这个写法 [N01]。

## 6 纪律要求的几项

- **第 0 步：** 派发文件的摘要与给我的相同，它的核验回执结尾是通过 [C01][C53]。
- **前提文件：** 派发、交付第 5 到 9 节、WALK、EVIDENCE、冻结包 v4 的脚本，动手前都读过 [N01]。训练场景用现成的 `/mnt/evo/thsxw/womd_train/converted_v2` 分片 00008 与 00020，只读；记录见读取线补充 03 报告 [C57]。
- **破坏性命令扫描：** 部署或运行过的脚本全部扫过，结果在 `records/DESTRUCTIVE_SCAN_01.txt` [C52]。
- **241 上写过的位置：** 只有 `/home/thsxw/cl131/cl1005_multiobj/womd/cl1135` [N01]。演练的访问日志也在里面，是合成标签的 [N01]。
- 没有给别人的进程发信号，没有用 sudo，现在没有本任务的进程在跑 [N01]。

我停在这里，等统筹的裁定 [N01]。

引用了有后继文件的两份 [N01]：

SUPERSEDED-OK ACCEPTANCE_PLAN_CL1135.md 计划本文仍有效，附页 01 只补充第二遍预检的脚本与输出目录
SUPERSEDED-OK preflight_b.py 第一版只为交代经过而引用，判定取自第二版

```claims
C01 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.md | a75232e077f145882df992e18ed9723b20666cf1511016b85d9197dd3ad23ff8
C02 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\ACCEPTANCE_PLAN_CL1135.md | e8880fed5a5d0fa076d80fdcde837764f92896cb234a2721c46178e05a7ab8ca
C03 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\ACCEPTANCE_PLAN_CL1135_ADD01.md | c867987f44c0d40b360b56b094592e0b6128310af0e3767108359fd9dd3e890d
C04 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\PLAN_SHA256.txt | 1 | contains "2026-12-13T23:59:16+08:00"
C05 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\PLAN_SHA256.txt | 2 | contains "2026-12-14T00:08:24+08:00"
C06 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\C_DEPLOY_01.txt | 23 | contains "2026-12-13T23:57:53+08:00 gpu0 free_mib=27778"
C07 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\H_RUN_B_R2_01.txt | 3 | contains "2026-12-14T00:08:25+08:00"
C08 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\pre_b_r2.log | 21 | contains "P1_registered_load_in_formal_order PASS"
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\pre_b_r2.log | 16 | contains "P1_must_fail PASS"
C10 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\pre_b_r2.log | 14 | contains "P1_state_before_the_load PASS"
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\pre_b_r2.log | 22 | contains ""stopped": "IndexError: index 0 is out of bounds for axis 0 with size 0", "selected": 202"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\pre_b_r2.log | 23 | contains "P2_must_fail FAIL {"ran": false}"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\pre_b_r2.log | 24 | contains "P3_no_access PASS"
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\pre_b_r2.log | 27 | contains "PREFLIGHT B FAIL"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\pre_b_r2.log | 1 | contains "P3_guard_refuses PASS"
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\diag_p2.log | 3 | contains "('ok', 'ok')": 199, "('stops', 'fails')": 1"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\diag_p2.log | 6 | contains "('00020', 53, 'stops', 'fails'"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\J_EXCLUDED_02.txt | 3 | contains "9 ('IndexError', 'index 0 is out of bounds for axis 0 with size 0', 'common_utils.py', 'find_true_segments', 197"
C19 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 308 | contains "if row.get('cached') and valid.all():"
C27 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\diag_p2.log | 4 | contains "1 full scene  IndexError: index 0 is out of bounds for axis 0 with size 0"
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\diag_p2.log | 4 | contains "datasets/common_utils.py:197 <listcomp>"
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\diag_p2.log | 5 | contains "1 history only IndexError: index 0 is out of bounds for axis 0 with size 0"
C20 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\code\launch_formal.sh | 4a43f9c348ab18ef06f2348d29ba0a8fb50d0b5eb76353d610f20950fd20a34b
C21 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\code\make_release.py | 4d0d4759ab4b9fe2d2bab88afcd4d72378e7413ab16729ecf1f3e181ea62220b
C22 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\code\shared_log_start.py | 5c0b0b65ef3d75698f4886f838f08e3c744c20fddd7790347fa97f2c8f1ab4c0
C23 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\code\shared_log_end.py | 9d6e80fd2c77d58d0b4e7d56623cb9bfdc2de52e21a827fb7aa6bc9f5b3d00d8
C24 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\code\preflight_b.py | 47f56f6a9fb29b63479184b66804cd6bdccd35c589eaf6e5417d3289c1e068ae
C25 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\code\preflight_b_r2.py | dc6f3dbd5d7aef94b64f212f8faef60099d2e3dd0eba6792ffbe24a6bdd93857
C26 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\code\diag_p2.py | 44d632a9cbd7e2bdbd42eaf6d79c7abcc32e97fd691787dfa560cf257f4db92b
C30 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc
C31 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7
C32 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C33 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\environment.py | de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1
C34 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\B_SURVEY_01.txt | 50 | contains "b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc"
C35 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\B_SURVEY_01.txt | 51 | contains "acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7"
C36 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\B_SURVEY_01.txt | 52 | contains "c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a"
C37 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\B_SURVEY_01.txt | 53 | contains "de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1"
C40 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\P4_TEXT_01_UTF8.txt | 22 | contains "CHECK_LAUNCHER_TEXT PASS"
C41 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\P4_TEXT_MUST_FAIL_02_UTF8.txt | 22 | contains "CHECK_LAUNCHER_TEXT FAIL"
C42 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\chain.log | 8 | contains "NOT STARTED: three arguments are needed"
C43 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\chain.log | 74 | contains "NOT STARTED: run folder exists"
C44 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\chain.log | 54 | contains "the gate is 40000 MiB"
C45 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\chain.log | 73 | contains "start rc=0"
C46 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\launch\END_FACTS.json | 1 | contains ""exit_code": 0"
C47 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\launch\DURING.txt | 59 | contains "free_mib=20445"
C48 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\launch\DURING.txt | 7 | contains "user=thsxw used_mib=4416"
C49 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\chain.log | 47 | contains "CHECK_RELEASE PASS"
C50 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\P9_LOG_TEST_01_UTF8.txt | 50 | contains "TEST_SHARED_LOG PASS"
C51 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\CHECK_REHEARSAL_02_UTF8.txt | 40 | contains "CHECK_REHEARSAL FAIL: ['P-1..3 preflight verdict', '  P2_must_fail: false items', '  P2_training_scenes: false items']"
C52 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\DESTRUCTIVE_SCAN_01.txt | 1 | contains "files scanned"
C53 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\CLAIMS_DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.txt | 28 | contains "RESULT: PASS"
C54 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\DIFF_preflight_b_r2.txt | 2 | contains "+++ preflight_b_r2.py"
C55 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\G_DIAG_01.txt | 10 | contains "/mnt/evo/thsxw/womd_train -> /home/thsxw/cl829_evo_relocated_20261202/womd_train link"
C56 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\pre_b_r2.rc | 1 | contains "preflight_b_r2 rc=0"
C57 | line | T5\cl436_womd_reader_implementation\REPORT_CL436_SUPPLEMENT_03.md | 26 | contains "00008"
C58 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\launch\EXIT | 1 | contains "0"
C59 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\K_CALLER_01.txt | 5 | contains ""unitraj_root""
C60 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\chain.log | 62 | contains "process: 3060725 thsxw     19"
N01 | nocode | 执行方的陈述、范围说明、建议与没有查到的事项
```
