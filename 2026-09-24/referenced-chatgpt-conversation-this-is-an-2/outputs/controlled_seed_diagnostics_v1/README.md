# 执行位置：旧RTX4090服务器

解压到/root/autodl-tmp，使该目录下出现controlled_seed_diagnostics_v1。
使用现有/root/autodl-tmp/envs/confirmation/bin/python，不安装新依赖。
本包复用原完整r=1推理引擎和Top-5%统计实现，新增两个受控训练checkpoint的来源核验和双向汇总。

1. cd /root/autodl-tmp
2. /root/autodl-tmp/envs/confirmation/bin/python -u -m controlled_seed_diagnostics_v1 prepare
3. nohup bash /root/autodl-tmp/controlled_seed_diagnostics_v1/run_diagnostics.sh > /root/autodl-tmp/controlled_seed_diagnostic_workspace_v1/run.log 2>&1 < /dev/null &
4. tail -n 30 /root/autodl-tmp/controlled_seed_diagnostic_workspace_v1/run.log
5. /root/autodl-tmp/envs/confirmation/bin/python -u -m controlled_seed_diagnostics_v1 progress

progress显示已核验的完成场景/100和swap/33624，不是进程存活检查。
主日志显示当前场景、swap rows和完成时间。第二模型顺序运行，因此第一模型运行时第二模型not started正常。
完成后cat /root/autodl-tmp/controlled_seed_diagnostic_workspace_v1/run.exitcode应为0，tables/summary.json应status complete。

若中断，使用相同启动命令续跑，不重复prepare。代码、runtime、checkpoint或输入哈希改变会停止。
如果已有tables，保留旧汇总，不覆盖。新的代码/协议应使用新包和工作目录。

查看tables/summary.json、transfer_summary.csv、transfer_per_scene.csv、sensitivity_per_scene.csv、selected_top5_actions.csv、input_audit.json、bootstrap_plan.json。
原训练checkpoint、mini训练数据、原100场景池和历史结果都不改动。
不需要原始Val数据库或额外地图；本阶段使用迁移到旧4090的已核验100场景特征池。

预计与之前完整r=1量级相近，但新checkpoint的实际耗时要以每场景日志为准。训练25分钟的估计不能直接当作本诊断的估计。
