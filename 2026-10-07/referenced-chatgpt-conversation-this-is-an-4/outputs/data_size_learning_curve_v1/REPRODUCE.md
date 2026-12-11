# 执行状态与复现入口

本轮已在48329服务器的4090启动。所有frozen predictor、motion frontend和selector训练计算均在该服务器；本机仅生成注册、校验代码、传输和汇总。运行目录：`/root/autodl-tmp/data_size_learning_curve_v1`。不要重复启动或修改plan；20 sealed recordings不参与，UniTraj未执行。

执行顺序：registered split preflight → SF native/gains/features → WF native/gains/features → outcome-free feature index + loss/gradient equivalence tests → 360 continuous inner trajectories → inner-only selection30 stopping steps → 90 scratch refits → preselected outer singleton evaluation → report。GPU阶段不静默回退CPU；技术失败写failure.json并停止，修复需保留原注册与代码版本，不得替换场景或暗填U0。

查看`STATUS.json`及`*_progress.json`判断真实阶段；`ACCEPTANCE.json`存在且passed、STATUS=complete、两个evaluation_complete.json都通过时，才能称完整实验完成。此时`实验结果.md`、RESULTS.json、tables/recording_utilities.csv、selected_steps.csv及learning_curve.png供复核。当前不会把启动成功当实验完成。

原REGISTRATION.json与预注册源码hash不可覆写；CODE_REPAIRS.json记录在训练前增加的Top1/Top6核验、oracle tie rank回归和无outcome元数据隔离。SF生成进程从原注册版本启动，涉及data.py的修正只加WF一致性检查；WF及之后阶段使用修正版本，source_history保留每版。CODE_ADDITIONS.json记录feature index工具，tests.py先验证其hash。

训练固定full-population update：一个update遍历全部合法训练窗口，即等效一个epoch；不同规模的实际action曝光不同，报告同时列出数量和选中step。前端固定且未见新80recordings，数据增量结论仅针对selector。主64-40、次64-20不可交换；探索性报告不自动启用sealed confirmation。
