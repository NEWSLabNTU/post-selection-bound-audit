# 执行状态

2026-10-08。用户已确认使用本机CPU完成四组实验。原服务器无卡CPU仅0.5核，重复任务已停止，67个已提交模型保留作历史记录，不混入本轮主结果。

本机完成30个独立baseline回归核验：SF/WF合计600次OOF选择、U与旧正式实验完全一致。Windows与Linux参数有微小浮点差异，不能宣称旧权重逐位复现。主实验四组将在同一本机PyTorch2.7.1+cpu/NumPy2.0.2环境全部重新训练。

主实验120个模型与两个独立train-only probes均已完成，状态分别见results_local_cpu/progress_SF.json和progress_WF.json。冻结1000份feature缓存均校验SHA256；不需要本机原始nuPlan-val，不调用GPU或downstream predictor。

losses.py已通过原BCE2RankNet的loss/gradient/RNG逐位单元核验。所有组保持100updates、原optimizer、原features/MLP/pair sampling/no-op规则。报告阶段只在OOF decisions提交后读取heldout gains；不按中间结果调参。

独立evaluation与最终协议审计均通过：两模型各60个主模型、两probe、600个baseline OOF决策精确复现，初始化、same-K、fold访问与原缓存hash核验通过。全部八组均保留100 scenes与300次OOF决策。

以实验结果.md、results_local_cpu/tables/summary.json及audit/final_protocol_audit.json为准。本轮三个新loss均未满足WF正收益且SF不受明显损害的双模型标准。四个WF loss的三seeds均为负；不将小幅均值改善表述为稳定成功。
