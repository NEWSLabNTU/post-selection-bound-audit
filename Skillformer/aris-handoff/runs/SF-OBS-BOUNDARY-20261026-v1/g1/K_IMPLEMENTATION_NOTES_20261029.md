# K 正式入口的本地实现说明

依据用户最终决定 K_INTERPRETATION_USER_DECISION_20261029.json（SHA 2c73e9b6e9b0bf570d2081adf1585ed0f78b6c6349d99fa8458ff8cc4ec011ef），作为预注册441–469行的实现解释。预注册与合同原文均不改；没有读取真实D0/A，也没有冻结实际K。

## 边界与实现

四个新运行模块 formal_k_boundary/math/select/run_v1.py，以及三份测试/fixture文件。标准库门禁单独绑定input_only_K许可、purpose=D0_A_INPUT_ONLY_K、唯一attempt/输出、有限任务时长/输出大小、run03独立角色冻结、预注册与用户决定的完整SHA，以及全部R03/K运行代码。只允许D0、A的inputs产物，targets字段、V0、B、清单外父日志一律拒绝；不借用工程/校准/训练许可。

输入仍通过R03已审loader和共同时间规则。数值工作进程只导入load_inputs，没有load_targets调用；公共入口测试把子进程中的load_targets换成调用即报错的替身，覆盖D0与A全流程。源DB提取阶段的future-reader bomb证据在R03；K只消费已分离的输入产物，不直接打开DB。

S2特征源码 implementation/s2_observations/interface_observations.py 的固定SHA e4ce627ce7e2708ef7e045f7aee7c4bc8508bb14d252dab209d1ea3e6d9489c5 在执行其定义前核验；复用erase_channels、observation_features和_fit_normalizer。只取masked E/M/N均值、总体标准差、有效计数；去除邻居身份；统计量只由全部D0拟合，A只应用它们。固定source字节在读取核验后编译，不执行旧训练入口、不改原文件。

送审前把S2源码实际SHA核验提前到父门禁、输入产物打开之前；同一份已核验字节传入子进程编译，避免二次读源。新增“声明SHA正确但实际源文件错误”的拒绝用例。初次18项通过日志保留；最终送审代码以复测日志为准，不把初次日志当作最终字节的证据。

原S2 _kmeans只返回labels/centers/converged，不能报告实际轮数。新的最小数值函数保留其初始化、距离、平局、均值更新和相邻标签完全一致的停止判据，并按用户决定增加实际iterations、1000上限、记录数/不同特征行数严格大于K的前置条件；正向测试逐seed与旧S2明确传入1000后的labels/centers逐元素一致。达到上限即候选无效，不重试；每父cell规定的5个seed不是失败重试。最后一次S2分配用于输出标签，不计作新的拟合轮数。最终出现空簇也记无效。

E→M→N逐层，上层固定seed0分区；每个父cell均用字面seed0–4。本层每父cell的10对ARI先平均，再对父cell等权平均≥0.8；逐父cell列出结果，不称全部父cell稳定。A只按seed0中心分配；本层全部规划cell包括空cell入分母，精确10×达标数≥9×总数、每cell≥30。各层选最大通过候选；无通过者退回最小并披露；最小本身无效即停止，不合并/减K/变更n_min。

## 产物与失败

子进程只有CPU计算，父进程确认成功响应及child exit0后才创建唯一输出。selection.json含全部输入/控制/代码/源码SHA、所有候选和父cell的seed/实际轮数/失败原因/10对ARI/占用、seed0中心、D0统计量及D0/A分层记录分配。completion.json最后提交并绑定selection SHA、attempt和请求。提交失败可能留下待验收目录，不能只看selection存在认定完成。

科学选择失败仍保留诊断，状态BLOCKED_SELECTION，命令exit2；不会继续下一层，不得冻结。通过的状态只是SELECTED_PENDING_USER_FREEZE，命令exit0；程序不写预注册、不自动冻结K。未来K冻结必须由用户审阅实际产物、完成凭证及外层退出日志后另作决定。公共入口没有任何数据执行批准的默认值。

## 测试范围

18项合成测试：已知ARI及标签置换、严格样本门槛、旧S2等价、1000轮停止、5seed/10对、父cell等权而非记录数加权、90%/30及空cell分母、最大通过与退路、门禁/哈希/角色/目标拒绝、预算/唯一输出/失败无重试、D0统计不受A数值改变、相同输入数值产物逐字节确定、完整公共入口future-reader bomb与分层嵌套关系。输入与输出仅tempfile合成数据，用后清理。尚无真实输入规模、吞吐或实际K证据。

解释器/精确依赖沿用本批R06/R05环境：Windows C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe，Python3.9.13、numpy2.0.2、torch2.8.0+cpu，nuplan-devkit/einops未安装；WSL /home/thsxw/miniconda3/envs/wayformer/bin/python，Python3.9.25、numpy2.0.2、torch2.7.1+cu118、nuplan-devkit1.2.2、einops0.8.2。K数值本身只用NumPy，不调用Torch或nuPlan。未来服务器版本仍需核对。

