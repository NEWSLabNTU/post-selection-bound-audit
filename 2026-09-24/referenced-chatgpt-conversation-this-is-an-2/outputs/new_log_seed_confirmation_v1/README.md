# 两台服务器上的执行步骤

将此ZIP同版本分别解压到旧GPU服务器和新数据GPU服务器的/root/autodl-tmp。包自带原生提取支持与原样推理/统计引擎，无需改旧工程或重新安装依赖。

旧机器（cf62499659，48329）：

    cd /root/autodl-tmp
    /root/autodl-tmp/envs/confirmation/bin/python -m zipfile -e new_log_seed_confirmation_v1.zip .
    /root/autodl-tmp/envs/confirmation/bin/python -u -m new_log_seed_confirmation_v1 export

新数据机器（3qpgehnrj1，已知端口52950；若控制台变化用当前端口）：

    cd /root/autodl-tmp
    /root/autodl-tmp/envs/confirmation/bin/python -m zipfile -e new_log_seed_confirmation_v1.zip .
    scp -P 48329 root@connect.bjb1.seetacloud.com:/root/autodl-tmp/new_log_seed_export_v1/seed_checkpoints_for_new_logs_v1.tar.gz /root/autodl-tmp/
    sha256sum /root/autodl-tmp/seed_checkpoints_for_new_logs_v1.tar.gz
    /root/autodl-tmp/envs/confirmation/bin/python -u -m new_log_seed_confirmation_v1 prepare

检查接收哈希与旧机器导出值一致。prepare会核验导出所有文件、三模型权重、原panel签名、原提取记录、训练父日志排除、原source及SDK/maps资产，再冻结未尝试候选与六方向合同。核验失败保持原数据，不绕过检查。

prepare成功后新数据机器启动：

    nohup bash /root/autodl-tmp/new_log_seed_confirmation_v1/run_new_logs.sh > /root/autodl-tmp/new_log_seed_workspace_v1/logs/pipeline.log 2>&1 < /dev/null &

流程：原生提取所有未尝试父日志→冻结符合资格的面板→三模型跨服务器回放→三个完整r1→六方向汇总。

    tail -n 30 /root/autodl-tmp/new_log_seed_workspace_v1/logs/pipeline.log
    /root/autodl-tmp/envs/confirmation/bin/python -u -m new_log_seed_confirmation_v1 status
    cat /root/autodl-tmp/new_log_seed_workspace_v1/run.exitcode

日志可关闭页面，但不要关机。status报告已核验结果数，不代表进程存活。run.exitcode=0才表示全部完成；结果位于tables/summary.json和CSV。原场景、模型、日志、结果不会覆盖。

中断后只重跑同一nohup命令：资格提取按已记录决定恢复，推理按完整场景恢复，已有最终汇总验证后保留。不要重复prepare或更换代码。未通过资格最小样本数或出现技术错误时先检查日志，不能按需要修改资格条件。

耗时需等待新资格数量、N分布和磁盘速度后估算。单次提取可能涉及多个DB指纹；不能因面板只有20个候选就承诺固定分钟数。推理规模为3×sum[18(N−18)]，不会重训三模型。
