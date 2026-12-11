# AutoBot 正式训练准备：阶段A报告

完成时间（UTC）：2026-10-13T11:37:27Z

**结论：阶段A通过，A5无缺项；六条数据放行条件全部满足。阶段B未获授权，未启动训练。**

## 放行条件逐条核对

| 条件 | 判定及证据 |
|---|---|
| 1 跨机 | 沿用data_check原表加批准补充表：10样本96,031字段逐位相同 |
| 2 冒烟 | 沿用冻结v2三类模型A/C及A/B逐位相同 |
| 3 环境及封装 | 实测4个冻结实现文件SHA一致；172行pip freeze --all清单一致；三个仓库HEAD与工作区一致；sampler和masked损失沿用补充通过结论 |
| 4 修订 | 注册10.1已登记新目标与监督定义，首次训练不变，本轮不实现修订 |
| 5 本轮核查 | 已完成数据核查；46个排除依据注册10.2统一计为转换失败，5c已满足 |
| 6 传输与读取 | 沿用70文件哈希、cache-only与两进程实际读取次序结论；本轮再次核对全部缓存 |

A1出处（实测）：A1/result.json；冻结记录来自prep/smoke_v2/frozen_code_sha256.txt。A2人工决定逐字节摘取提示词第七节，见HUMAN_DECISIONS.md。注册10.4保留于source/REGISTER_AS_RECEIVED.md；本轮没有修改注册、提示词或冻结代码。

## A4：正式规格及五次运行读取次序

formal_spec.json原样复制自data_check/item7/formal_data_spec_v2.json，哈希相同。27训练单元、8验证单元，8,819训练样本、218验证窗口，无子集。

五次运行各在独立CPU进程，按种子→对应模型构造→训练集→验证集的顺序取得键集合、数据集次序和100轮sampler索引/对应样本身份。所有运行次序一致；AutoBot首两轮与data_check A2、B清单逐项完全相同。只生成预期身份序列，不重新执行100轮数据遍历；前轮已实读首两轮。依据：code/expected_order.py及logs/order_*.log、A4/expected_order_*.json。

## A5：阶段C材料与可执行性

三个模型的冒烟评估checkpoint实际键包含model、optimizer、scheduler、rng四类状态、epoch、global_step、eval_history、order_sha、model_kind、lr_after_epoch、sampler；last和评估checkpoint由同一个ck对象保存。

已实测CPU加载、模型/优化器/调度器载入、sampler及评估历史epoch断言、Python/NumPy/torch CPU状态恢复。阶段A没有调用CUDA恢复；其既有GPU证据为prep v2冒烟A/B，正式验证在C4完成。checkpoint整体加载使其指标字段进入内存，但只检查键/类型和epoch，不访问或报告指标值。

eval_epoch_XXX.npz实际头信息包含ids、轨迹/概率float32、窗口指标float64；只读数组头和形状，不读数组值。keep-epoch-states在冻结代码中存在，保存四类RNG；原运行记录每步loss、读取次序、epoch模型/优化器状态哈希。C4可复制epoch45评估checkpoint为新目录last.pt，辅助记录截到45，再用原入口resume。已有stop-after 50，保持epochs=100，不需外部强杀。

证据：A5/result.json（实测及读代码）；冻结train_wrapper.py的build_checkpoint、save_checkpoint、load_checkpoint、restore、evaluate及main。A5无缺项。

## A6：磁盘核算

| 模型 | 冒烟checkpoint最大字节 | 正式运行估计字节 | 重放估计字节 |
|---|---:|---:|---:|
| autobot | 17951443 | 392168827 | 146452197 |
| gate | 4038101 | 99953785 | 35143369 |
| noagent | 3343461 | 85366790 | 29586276 |

五次正式运行合计约0.763GB；五次重放约0.276GB；一次最大运行现场副本约0.392GB。加2GB余量，要求约3.431GB；收尾实际空闲7.658GB，满足预算。按69步/epoch、100epoch、218验证窗口推算，属于容量估计，非磁盘占用保证。B启动前再次核对，多次中断须重新预算。出处：A6/budget.json、A1/df.txt。

## A7：启动方案与恢复规则

launch_plan.md及run_all.sh、code/b_driver.py、code/recovery.py已写出，Python语法和shell语法检查通过，没有执行。入口要求B_AUTHORIZATION.json，当前不存在。五次按冻结学习率和100epoch串行，返回码非零或次序差异即停止后续。

恢复先复制整目录保留现场，再依据完整checkpoint截断有效日志，恢复后核对无重复。冻结代码实际写出顺序：steps→order→epochs→评估NPZ→eval_history→last→评估checkpoint→可选epoch状态；不靠猜测排序。每步日志在epoch末才写出，突然中断的未提交epoch内更新数与精确耗时可能无法恢复，报告时写无法判定而不是0。计时以外部启动/退出记录限定；不修改冻结代码取得这些数字。

设备（只读查询）：{'driver': '595.71.05', 'cuda': '13.2', 'model': 'NVIDIA GeForce RTX 4090'}；与v2冒烟GPU型号/驱动/CUDA记录一致：True。当前查询无其他计算进程，未进行GPU运算。

## 工程失败与偏离

本轮辅助脚本先后修正了清单相对路径解析、scenarionet目录大小写和pip导出命令口径；第一次默认freeze少显示pip/setuptools/wheel，查证前轮使用--all后同口径逐行完全一致。首次输出及日志保留，判据未放宽；没有安装、卸载或修改任何包。

本轮无质量/封存数据访问、无新数据下载、无GPU训练、无模型前向；没有修改52950。只在本轮新目录写入。注册与r2提示词未修改。

## 前后文件清单与待决定事项

既有目录快照71,627条，收尾71,627条，大小及mtime变化0条；全部70缓存SHA及mtime再次一致。证据：snapshots/comparison.json、A1/result.json。

阶段B尚需用户明确写“授权阶段 B”，并说明质量集城市规则已冻结。首次质量检查前仍须落实新修订的内存/磁盘/训练机器；旧117,682目标及78GB不作为新预算。本轮不推进该研究。

阶段A未读取验证指标数值；因此没有研究结果数值章节。

## 执行记录限制

A4后台驱动、五个构造进程与材料核查进程均记录PID。部分短命只读子命令（pip、git、nvidia-smi）及一次性收尾辅助进程未逐一留存PID，这是执行约束第4条的记录偏离，不能事后补造。它们有完整命令/输出记录且已返回；本轮没有终止任何进程，也没有操作其他任务。启动B时所有直接启动的子进程均须在启动后立即登记PID。
