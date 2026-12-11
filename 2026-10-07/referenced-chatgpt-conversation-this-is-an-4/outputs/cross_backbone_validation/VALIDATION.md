# 工程验证与运行状态

2026-10-07：正式运行完成。旧“strict pool failed导致停止”状态已由用户批准的native-pool协议替代；主实验保留全部100scene。

- 9项语义/feature/K/loss/GT隔离/缓存tamper测试，本地与服务器均通过；源码Python3.9语法检查通过。
- RTX4090、Torch2.7.1+cu118 frozen forward；两模型scorer均CPU相同runtime。
- 100/100 scene token、精确anchor、ego/map/GT对齐；outer folds和scene ordering不变。94同成员/6不同成员均明确标记；成员差异不再阻断主实验。
- 原184D五fold全部train/test feature重建、motion cross-fit split、GT隔离通过；LayerNorm only，无fold统计泄漏。
- SF/WF各100场景native no-op、repeat forward与canonical permutation检查通过；raw permutation数值差单独记录，不改变排序协议。
- WF独立新生成33,497合法exact swaps；SF复用自身核验过的33,624 exact cache，不冒充本轮重算。WF batch/singleton最大ADE差1.723e-6m。
- 共30个ranker checkpoints（2模型×3seed×5fold），每模型300条OOF scores/decisions。checkpoint reload scores一致，选择不读test gains。
- SF历史seed U=+0.008164159m，各fold复现通过；300 SF+300 WF最终selected native singleton回放通过，最大误差分别0和1.300e-6m。
- 原生pool分层、fold/seed/scene、E/G1/capture、scene bootstrap、94主relevance与100共享交集补充全部完成。
- WF最差同成员scene的只读诊断发现Top-1 mode3→9重排；未删除scene，未替换主指标。

实测结论：SF三seed meanU=+0.005790885m，WF=−0.017655937m；两者conditional CI都跨0，尚不能声称双模型稳定改善。完整数值见正式实验结果.md。

主J和旧WF报告minADE@6不同，旧evaluation的完整tokens/metric未绑定；已确认当前同panel/checkpoint原生baseline parity，未声称复现旧公开报告。

服务器工程`/root/autodl-tmp/cross_backbone_validation_v2`，正式工作区`/root/autodl-tmp/cross_backbone_selector_workspace_v2`；原project/checkpoint均未修改。旧v1_2目录及根目录strict audit为历史记录。配置、sources、cache、模型均有身份hash；独立实测产物ZIP带逐文件SHA256 manifest。
