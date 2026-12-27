# 验收计划（补充 01 新表 P-1 至 P-9，CL1145 的 Q-1），首跑之前写定

取代 `ACCEPTANCE_PLAN_CL1135.md`（旧表）。判据照补充 01 第 1 节与 CL1145 的表，我不改。
脚本都在 `s01/stage/`，首版 SHA-256 全表是 `s01/records/STAGE_SHA256.txt`（52051834b42d93b2eec744f99e49c8f1eeb36362014629e80cdf09b40a9f87e1）。241 上的目录是 `womd/cl1135/s01`。下表写前 8 位。

| 项 | 脚本 | 判据，期望值的出处 | 通过的样子 | 必须失败的样子 |
|---|---|---|---|---|
| Q-1 | `select_training_scenes.py` c5231cc5 | 先做只含历史的转换，失败的不选，逐个记名和报错（CL1145 Q-1） | 选出 200 个加 2 个备用；不选的列名。已知 00020 分片有 1 个会被排除（`../fetched/diag_p2.log`） | 把它放回选集，扫描停住：已有的 `../fetched/pre_b_r2.log`，照 CL1145 用这份现成输出 |
| P-1 | `preflight_b_r3.py positive` 69d46774 | 新解释器，正式的导入次序；加载前原生模块一个都不在表里；返回 `Stage0Dataset` 与 `CausalLabels`；各模块实际文件在配置点名的目录（`provider.py` 的 `_prepare`，`config_real.json`） | 5 组检查没有一个假；`PREFLIGHT B positive PASS` | `neg_load`：换一个 `UR` 指向别处的假模块；加载函数读到它，并报 `Stage0 module binds another UniTraj root` |
| P-2 | 同上 `positive` | 每个走原生分支的场景逐项核：输出个数、中心对象、场景身份、维度、前 30 位掩码、坐标有限（`provider.py` 扫描段） | 扫描走到底；至少 1 个场景走原生分支；每项的计数等于走原生分支的场景数；另算的坐标差小于 1e-3 m | `neg_mask`：源有效位不动，原生掩码第 8 位翻一位，停在 `mask_identity`；同一场景不翻就过 |
| P-3 | 同上 | 拦下的次数为 0；没有访问记录；没有构造真实的取标签对象；没有查标注 | 四项都真；省略或替代的段落逐条写在输出的 `REPLACED` | `neg_guard`：一次打开、两种列目录都被拦下 |
| P-4 | `call_formal.sh` afe0c019、`call_rehearsal.sh` f19c8d8a、`wmo_start_common.sh` 8cb43049；静态核对 `check/check_caller_text.py` 36920b9a | 正式命令与交付 6.2 逐项相同；两份调用脚本只差 4 行 | 28 项相同；差异恰是模式、配置路径、配置摘要、运行目录 | 参数缺一个、环境脚本返回失败、环境脚本不在、公共文件摘要不符：都不启动，退出 3 |
| P-5 | 公共文件里的 `wmo_gate`；`t_gate.sh` 62ba3df5 | 门 8,192 MiB（上一轮实测子进程占 4,416 MiB） | 正好 8,192 放行 | 8,191；读数失败；读数不是数；读数为空；运行目录已在；是悬空链接；日志已有一行：都拒绝 |
| P-6 | `wmo_evidence.py` 9babcf6c；`t_evidence.sh` 33aad40b | 补充 01 P-6 列的各项 | 演练的采证检查 `EVIDENCE COMPLETE` | 缺退出后采样、退出后读数失败：检查报错，退出 5 |
| P-7 | 公共文件里的 `wmo_is_label`、`wmo_watch` | 进程号是 python 进程自己的，命令行逐字等于要启动的；返回码单独存 | 演练 `STARTED`，返回码 0 三处一致；进程很快退出时报 `NOT CONFIRMED`，退出 4，返回码照记 3 | 读回的是外壳的进程号：`wmo_is_label` 判否，采证检查报错 |
| P-8 | `make_release.py` 310f23da（摘要字面量未填）、`fill_ruling_sha.py` 184a1e9a、`verify_release.py` ad726a17、`check_release.py` a9720638 | 字段照交付 6.3，七个 | 冻结包自己的 `verify_release` 接受，5,867 个定位 | 未填字面量、签字摘要不等、字段多一或少一、换开始行摘要：都拒绝 |
| P-9 | `shared_log.py` fa86691a；`check/test_shared_log_s01.py` d517dcf6 | 次序照补充 01 P-9；字段照交付第 7 节，结束行多一个 `start_line_sha256` 用来配对 | 开始行、读回、放行、起跑、结束行在自造的日志上走通 | 开始行改一个字节读回报错；未配对、残行、重复、末行无换行、有尾无头：都不写 |

演练次序：PC 上自造日志写开始行并读回；241 上 `chain_s01.sh` 6f2365a9 依次做选场景、四次预检（各用一个新解释器）、门的单元用例、放行文件、拒绝用例、快速退出、整套演练（合成标签、60 场景前向）、采证反例；取回后在自造日志上写结束行。

P-1 或 P-2 不过：链停住，我停下报告。我不跑 `call_formal.sh` 和未填字面量的正式 `make_release.py`。真的总日志不在访问块里，不打开；P-9 用自造日志。
