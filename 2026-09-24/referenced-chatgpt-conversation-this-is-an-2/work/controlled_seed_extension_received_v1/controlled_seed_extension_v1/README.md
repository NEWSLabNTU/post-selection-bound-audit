# 使用现有旧RTX4090，增加第三seed

解压ZIP到/root/autodl-tmp。依赖原封不动的controlled_seed_training_v1_1和controlled_seed_diagnostics_v1，以及现有mini训练样本、原100场景特征池。无需Val原始数据库或重新下载地图。

CPU准备：

    cd /root/autodl-tmp
    /root/autodl-tmp/envs/confirmation/bin/python -u -m controlled_seed_extension_v1 prepare

成功后启动后台完整流程：

    nohup bash /root/autodl-tmp/controlled_seed_extension_v1/run_extension.sh > /root/autodl-tmp/controlled_seed_extension_workspace_v1/logs/extension.log 2>&1 < /dev/null &

流程依次执行新GPU smoke、第三模型训练、第三模型完整r1、六方向自动汇总。任何门控失败立即停止，最终run.exitcode为0才表示全流程成功。

查看：

    tail -n 30 /root/autodl-tmp/controlled_seed_extension_workspace_v1/logs/extension.log
    /root/autodl-tmp/envs/confirmation/bin/python -u -m controlled_seed_extension_v1 status

status显示训练已完成epoch、已核验场景和swap、六方向汇总；不是进程存活检查。可以关闭浏览器，不关机。

中断后同一启动命令可续跑：训练明确从last.ckpt的完成epoch恢复，未完成epoch重复；诊断按完整场景续跑。原两模型不重训、不重推理。不要重复prepare。已有summary保留；代码、checkpoint、runtime、数据变动都会拒绝复用。

工作目录：controlled_seed_extension_workspace_v1。
第三模型：training/runs/seed_20261005/final_epoch_070.ckpt。
诊断矩阵：diagnostics/runs/skillformer_seed_20261005。
完整汇总：tables/summary.json、transfer_summary.csv、transfer_per_scene.csv、sensitivity_per_scene.csv、selected_top5_actions.csv、bootstrap_plan.json、input_audit.json。

耗时只新增一组约12分钟训练和一个模型100场景r1，另外加CPU核验、GPU smoke、checkpoint写入和统计开销。总耗时通常是数十分钟量级，具体以新日志为准，不能把训练smoke估时当诊断推理估时。
