# R06 本地实现说明（复审050）

状态：实现和合成验证；尚未通过 fresh 复审，不是任何真实运行授权。

本批继续使用已批准的研究合同与2026-10-29地图决定。此前 `LOCAL_BATCH1_CONFIG_REFERENCE_DIFF_20261029.md` 的34字段逐项差异继续有效；它记录的是当时预注册哈希。当前只增加了已批准的时间/地图说明，见 `R03_V3_PREREG_DOCUMENT_CHECK_20261029.json`。

- 原始结构：从已存源码按名称抽取 FourierEmbedding、StateAttnEncoder、EarlyFusion/Encoder/RoadGraph 等层与 TrajectoryVAE/物理特征/Jacobian 函数。全部源码字节先验SHA，既不导入旧配置，也不执行旧数据或权重加载入口。有效配置明确为 hidden256、6个 temporal/spacial 交替块、2 heads、FFN512、decoder4层、Fourier64、20历史帧；StateAttnEncoder原dropout0.5保留。
- 三个head共享native骨干和单query decoder，raw输出60、latent输出8；codec-1固定且eval。q删除按此前S2通路，ego_map/ego_only无interaction tokens，ego_only无map tokens；full保留继承的interaction表示（其含ego）及单独ego-history表示。这不是新增信息来源。
- R03的真实presence传递到数值、位置编码及attention；地图点mask在RoadGraph内使用，空行的临时数值保护不会开放下游token。原EncoderBlock会修改局部全空mask，因此每块传入副本并在输出重置无效位置；原层参数/计算结构保留。
- 训练批次固定32：每个epoch洗牌后连续组成批次，尾部接下一次洗牌，避免少量尾批与固定形状FLOPs口径混淆；V0允许尾批并按记录计权。固定计量形状为32×20个agent、32×60条lane、每项20点；不同q删除对应token轴。原19邻居+ego、lane60及历史未生效10/5说明不变。
- U/20采用严格整数口径：正式入口仅接受已冻结且可被20整除的U，不自动取整。若未来A4决定给出不可整除的U，入口拒绝并另报用户，而不自行改变验证频率。没有现在冻结U或选择训练结果。
- VAE完整复用已存训练源码中的四项损失与10个有放回坐标的Jacobian正则；物理“速度”保持旧实现的相邻点位移均值，不擅自除以dt。统计采用D0的sample std，V0 posterior mean重建ADE选epoch；不存在旧z_stats加载通路。
- S6：AdamW、OneCycleLR、梯度clip5、fp32、高精度matmul、登记学习率与seed，全部按明确配置；实际U、逐更新loss/LR、V0验证及best update、参数数目、训练FLOPs代理均记录。FlopCounterMode仅统计支持的算子，计量一次固定批前后向乘实际U，不是硬件总运算量或实际计时替代；计量不更新权重、恢复torch RNG、清空梯度，推理成本另列未测。
- GPU启动检查仅为将来获批命令中的实现：授权必须明确包括两条nvidia-smi查询和job，空闲条件为一张卡、显存<1024MiB且无计算进程。不空闲即失败，不重试；本轮仅mock此检查，从未实际查询/使用GPU或服务器。
- 新codec必须有COMPLETE来源报告，且绑定角色冻结、当前D0/V0输入/目标SHA、codec-1/seed1和D0统计。旧资产的预期SHA先拒绝；读取后核验同一字节，再以weights_only=True反序列化。新训练输出保存请求、代码、来源、输入、checkpoint及报告哈希。失败保持非零退出；最终提交超时可能留不完整唯一目录，父成功和子exit0共同构成完成。
- 队列、R11/R13/R14/R18、本地mini、真实训练、服务器与B都未开放。R06正式门禁不能由local_pilot或本批工程许可代替。R05的专用标定门禁尚未实现，本轮不通过工程模式启动标定。

环境沿用已登记解释器及依赖。Windows没有einops，4项原生层测试明确跳过；codec、入口和训练循环测试仍执行。WSL已有依赖运行全套；未安装任何依赖。后续服务器核对版本和硬件兼容性，有差异先报告，不能把本地通过当作5090验证。
