# 获准量纲修复前的字段与表头审计

审计仅查看分析输出的字段名称、CSV/Markdown 表头及代码中的量纲转换路径，不读取或展示实际点估计数值。

|注册量|原输出的量纲覆盖|缺项|
|---|---|---|
|D、D_pert、D_rem、I 的 M=1 有符号均值|signed/m、signed/rel；Markdown 换算 mm 和 %|无|
|上述量的 M=1 Abs(Δ)|abs/m、pct_abs/rel；Markdown 换算 mm 和 %|无|
|主口径的平移最好收益与 S_w、G1|m 与 rel；Markdown 为 mm 和 %|无|
|固定 M、M_w 分层的分子和分母|m 与 rel；Markdown 为 mm 和 %|无|
|删除对照的分子、分母|m 与 rel；Markdown 为 mm 和 %|无|
|名次 swap 平均 D|mean（米），Markdown mm|缺相对值、分母；需新增显式 mm 字段|
|名次删除平均 D_rem|mean（米），Markdown mm|缺相对值、分母与显式窗口数；需新增显式 mm 字段|
|名次 × δ 平移 Abs(Δ)|abs_mean（米），Markdown mm|缺相对值、分母；需新增显式 mm 字段|

缺项文件共 9 张：rank_{swap,delete,shift}_SF_top1.csv；rank_{swap,delete,shift}_WF_top1.csv；rank_{swap,delete,shift}_WF_minADE6.csv。对应 JSON 的 rank_tables 和 Markdown 名次章节也须增加相同字段和表。其他统计格不修改。

口径按用户授权固定：原每格事件等权均值不变；相对值除以该格覆盖的不同窗口的 J_1(S0) 均值，窗口等权；输出分母及窗口数。WF 两个指标各用各自的基线。平移按名次 × δ，检查同一名次全部 δ 的窗口集合与分母相同。概率、计数不换算。空格只报计数；零分母相对值未定义。

修复前已读结果：停止前 SF 三张名次 CSV 的表头和前两行；正式完成标记、前向计数、两本账、分析进程的统计格数量。其余真实统计数值没有用于修复设计；已生成的原分析文件仅做复制和 SHA256 校验。本次审计从 cells 字段中只提取 metric/family/quantity/unit，从 rank_tables 只提取键名。

旧回拷已结束，161 个原输出文件 SHA256 全部相符，见 transfer/initial_copy_verification.json。旧回拷没有保存本机系统 PID，仅保存了工具会话编号 90833；这是登记偏离，未据模式匹配终止任何进程。后续复制记录系统 PID。

原 analysis_code/ 和 analysis/ 全部保留；修复仅在 analysis_code_r2/，新输出写 analysis_r2/。对比时仅排除 results JSON 的 meta.started_utc、meta.finished_utc 两项运行时间戳；去掉获准新增的名次字段后，其余 JSON 字节须相同。Markdown 去掉有标识的新增量纲块后须逐字节相同。原名次 CSV 各行旧列须逐字节相同。所有其他输出文件必须逐字节相同，包括自助表、cells CSV 和输入清单；有任一不符即停止。
