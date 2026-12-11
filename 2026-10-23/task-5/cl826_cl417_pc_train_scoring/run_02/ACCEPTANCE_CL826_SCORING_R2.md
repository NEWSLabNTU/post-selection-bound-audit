# CL826 P1–P5 评分验收计划 r2

241 的首次预检 #4933 已核两臂头、索引和动作计数，后续在执行方字段访问处终止。#4934 保留原 traceback，原 CL131 cache_build.py 的 read_window_list 将登记的 actual_anchor_timestamp_us 存为 anchor_us。新版使用实际键名比较同一个窗口锚点，附两个单处差异。原目录保留，241 新目录末尾为 02_r2。243 沿用未占用的 02 目录。

窗口、训练 cache、两臂台账、CL131、CL100、metrics 和 D5 按 r2 与补充 01 绑定。P6 的运行前绑定、四个正负情形和两个故障翻转有独立原件。正式的源阶段和评分阶段各有一次启动回执。

| 性质 | 检查入口与期望来源 | 必过例 | 单字段失败例 |
| --- | --- | --- | --- |
| P1 | cl826_score_train.py 的 bind、validate_arm、merge_arm 与 report_arms。CL799 头和索引摘要来自 r2、CL799 终态。按各窗的原分片摘要读取。两臂各 12,940 窗，每臂按已登记资格覆盖 12,190,177 动作。 | r2 的 M_X 左、M_Y 右，全部窗口及动作。 | 互换两臂来源，冻结检查点核对拒绝。 |
| P2 | cl826_capture_targets.py 的 actual_handle、compare_history、bound_pair、capture。从已冻结 cache 头取路由路径和 h5_sha256，用打开的 H5Truth 文件描述符读路由字节。在同一 H5Truth 句柄对全数窗口的 10 个原 T1 字段逐位核对，并核源分片、组位置、场景及 ego。通过后经同一句柄及原 H5Truth.get 读每窗两个指定目标字段。241 的 target_table 再按每窗组号和摘要验证交接。 | 同原路由字节、同窗源组、缓存历史和交接一致。 | 换一个路由文件或在独立反例替换一窗目标组，两者均在各自后续读取前拒绝。 |
| P3 | 绑定原 CL131 score_ledger、原 CL100、metrics.same_arm_extract。原 CLI 函数的每批完整输出合并，原动作字段和顺序保持。 | 无分批与分批的合成动作表、窗口表逐字节相同，SUMMARY 数值逐项相同。正式按原台账逐窗抽取。 | 合成原动作表少一个 S0，覆盖检查拒绝。 |
| P4 | cl826_score_train.py 的 report_arms 调用原 d5.daily_tables、band、d5_reports.omit_one。各窗口的块来自冻结表。三个指标均交日表、e_X、e_Y、e、δ 的点值和带、实际支撑、逐个去掉的点值。c 与 c − δ 记 NA。 | 合成完整配对与正式冻结窗口对应，台账来源和窗口配对一致。 | 改右臂一窗的车日，日表拒绝。 |
| P5 | 沿用 P6 绑定的 verify_cl826_p6.py 内 r5_verdict。签字 r5 的 J 带可用、下端严格为正、两个块点值严格为正。 | 三项同时成立。 | J 的可用带下端设为 0，判为 FAIL。 |

工程布局采用 243 的原训练路由与本机 H5 原件，241 的原预测分片就地打分。243 以 r2 绑定的 H5Truth 读取原训练目标，任务私有目录通过原有认证链路将两字段和逐窗组号、摘要传到 241。PC 保留传输回执及摘要。241 以 CL131 的训练 DictTruth 接收已核数据，实际取值在 243 的前置源阶段由 H5Truth 完成。文件级和逐窗摘要、cache 组号及 roster 在评分前核验。P2 逐位核对和读取使用 243 的同一原路由句柄。

两臂按 UTF-8 序排过的窗号每批 128 个窗口切分，每份只含原索引子集，分片只读引用原件。使用 8 个 CPU 进程并行，调用原 CL131 score_ledger，按原顺序拼接各臂 CSV，整臂 SUMMARY 用原 CL100 aggregate。两臂合并后执行全量 metrics 与 D5。正式输出的首次判定和文件摘要由同一次进程写入。原动作表由 241 保存，附正式原件地址和摘要。正式结果交付按 r2 的已签处置分支。

- cl826_bound.py SHA-256 6f8a12846128126c8d524462da394fb0a5887c7d010b4019a2cd333bf1305c11。
- cl826_capture_targets_r2.py SHA-256 1f96093eb077104213ef4239fa96103febc2ba12ab35d6224abd8d724e3de5d4。
- cl826_score_train_r2.py SHA-256 f49c0f9882a88958cc208716b02de469215782c972e87fe4a4183f5da7b1ace5。
- cl826_score_selftest.py SHA-256 40db17473c2c3c7f0e729dcf5fe213971a426520c552d92efdebb7563e3e920e。
- 原 scoring.py SHA-256 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231。
- 原 metrics.py SHA-256 98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4。
- 原 d5.py SHA-256 acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268。
- 原 d5_reports.py SHA-256 d37092dd8ee84b79ccd0d09c055fe702952acf068d08dbeee32dd1f7862f1907。
- 原 ego_scorer.py SHA-256 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5。
- 原 reference_predictors.py SHA-256 c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb。
- 签字判定入口 verify_cl826_p6.py SHA-256 dd4254b2dbdf231866248324a4e3622f85830a3bcdcb6c136456519913fe48f4。
