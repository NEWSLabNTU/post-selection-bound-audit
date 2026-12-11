# 补充 05 验收计划（CL968 前提；首跑前定稿）

依据：补充 05（d93a8d6a）第 2 节 P1、P2、P3；工具开发期的本地试跑（records\rehearse_s05_wsl_dev2.txt）不算验收首跑。验收首跑顺序：本地正式演练 rehearse_s05_wsl_r2.sh（标签 f1），然后 243 第 11 轮。本文件摘要记下之后，下表脚本若再改，用新文件名并另写计划。

脚本（均在 exec_h5pre\scripts）：

- X = s05_extract.py，bccb7117cb1b5b5fdb2f3434f30645b7cec2368a7eb987fc862336159a4c0213
- K1 = s05_p1_check.py，077b7c6ce0b482b79972498412d0154a17ce18404dd2fb1ea6a50490ed6a406c
- DR = s05_drive.py，36d05ea454a71ed835cc24d38c715ba5353174a10cc7fa371306aa91b5c0294c
- CMP = s05_compare.py，59bca7f3df91a4d5f36a71ef494a2148d2f685c502a8d0cf083d81a9013b4c2f
- JOB = s05_job_r2.sh，1089a7007143e787ff834ef0ff5e467d8a4f68042514a2b3f46aa20c78571a1f
- 子集成员表 s05_members.txt，a9eb7c32f883747e72d742fab5438aeba01b5e7cfd72e0994cd3a05bc699452f；子集锚点表 s05_rows.json，78c9cf9c5f43259fbc9240e840d313a51ca05d68988f49b5038fde743282db95（select_s05.py 055d474b… 生成，records\select_s05_01.txt）
- 本地演练 REH = rehearse_s05_wsl_r2.sh，d3653edc64629d992e111902328e1f587e069b3dc6fed99e2546404a6bf2c038（合成压缩包、合成行、替身账本模块与替身适配器；入口用按第 8 轮原文重建的副本，摘要 550cc8e0 与 243 一致）

|性质、出处|检查脚本|期望值及其来源|应通过情形|单字段反例（应失败）|
|---|---|---|---|---|
|P1 只解开子集成员（补充 05 §2）|K1（由 JOB 第 2 步调用；X 负责解开）|dbroot 下 .db 集合等于成员表的 4 条路径；4 来自 dev 清单（select_s05_01.txt：3 段录制、4 个文件、55 行），不是观察值|243 真跑：K1 打印 `P1 VERDICT: PASS`，额外 0、缺 0；REH 情形 1 同|REH 情形 2：多解一个同分片（train_vegas_3）的非子集成员，K1 打印额外 1、`P1 VERDICT: FAIL`|
|P2 用的是在案入口与环境（补充 05 §2）|DR 的 P2 段（转换前执行，不过则退出 5、不转换）|入口摘要 550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae，出处补充 01 交付所引 r4_243_console.txt 第 16 行；解释器 realpath 在 `env/miniforge3/envs/convert_nuplan` 之下，出处补充 05 第 1 节第 4 条|243 真跑：`P2 VERDICT: PASS`；REH 情形 1（入口副本 550cc8e0、解释器在替身前缀下）同|REH 情形 3：换成另一份入口副本（末尾多一行注释），`P2 VERDICT: FAIL`、退出 5、输出目录未建；另 3b 只改环境前缀，同样 FAIL|
|P3 对比能分出不同（补充 05 §2）|CMP 的 P3 控制段（每次都跑，不依赖转换结果）|A：同一锚点的一对（dev 场景文件与其自身）判 SAME；B：错配锚点的一对（演练产物 N1 对 dev 的 N2）判 DIFFERENT 且差异字段数大于 0；期望来自性质原文|243 真跑与 REH 情形 1：A=SAME、B=DIFFERENT，`P3 VERDICT: PASS`|REH 情形 4：把比较改成对任何一对都判相同的副本，B=SAME，`P3 VERDICT: FAIL`|
|X1 未列性质：写入不出 cl968_rehearsal（防的损失：动到共用地图、dev 场景、压缩包或代码目录）|DR 的写入守卫（Python 层写意图一律拒绝并记录）+ JOB 第 3、5 步前后快照与较新文件计数|守卫拒绝 0 次；地图目录、dev 场景目录、压缩包、代码目录快照前后相同；这些目录及 HOME 缓存目录下比转换开始更新的条目 0（出处补充 05 §3 第 1 条）|243 真跑与 REH 情形 1：拒绝 0、快照相同、较新 0|REH 情形 6：替身适配器往允许根之外写一个文件，守卫拒绝并记 1 次，文件不存在|
|X2 未列性质：比较能报出不同的字段（防的损失：不一致时只报“不同”而无字段）|CMP 主比较|有差异时按字段路径给出叶子数与最大绝对差；期望来自补充 05 第 1 节第 5 条|REH 情形 5：只改 dev 一个场景的一个字段一处，主比较报 1 个文件 DIFFERENT、路径 `/tracks/*/state/heading` 1 处、最大差 0.25|同一情形若比较只报 SAME，即不合格（情形 4 的坏副本即此类）|

说明：243 上转换产物与现存 dev 场景的主比较结果（相同或不同、哪些字段）是补充 05 要的结果，不是验收性质；不一致照实报告，不改参数重跑。
