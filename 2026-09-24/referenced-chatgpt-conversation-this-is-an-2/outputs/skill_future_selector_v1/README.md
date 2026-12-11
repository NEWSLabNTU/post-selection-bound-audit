# Skill未来辅助Selector：运行说明

使用**带Val数据库的可扩容4090服务器**（之前端口52950），GPU模式开机。本包复用已停止r2实验的原r1参考数据；不重启r2，不需要重新安装环境、上传checkpoint或重训SkillFormer。

下载本次提供的skill_future_selector_v1.zip到Windows Downloads。若SSH端口已变化，以当前AutoDL登录指令为准。

## 1. 本地PyCharm / WSL终端上传

```bash
scp -P 52950 /mnt/c/Users/12254/Downloads/skill_future_selector_v1.zip \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/
```

## 2. 服务器终端解压和确认GPU

首次使用执行：

```bash
cd /root/autodl-tmp
nvidia-smi
/root/autodl-tmp/envs/confirmation/bin/python -m zipfile -e skill_future_selector_v1.zip .
mkdir -p /root/autodl-tmp/skill_future_selector_workspace_v1/logs
```

依赖原有目录：confirmation_assets_v1、confirmation_workspace_v1、confirmation_experiment_v1、new_log_seed_workspace_v1、new_log_seed_confirmation_v1、val_r2_three_seed_workspace_v1、val_r2_three_seed_v1，以及nuplan_confirmation_v1_1/databases。两个未完成r2的seed无需补跑。

## 3. 一次启动完整后台流程

```bash
nohup bash /root/autodl-tmp/skill_future_selector_v1/run_pilot.sh \
  > /root/autodl-tmp/skill_future_selector_workspace_v1/logs/pilot.log 2>&1 < /dev/null &
skill_pilot_pid=$!
printf '%s\n' "$skill_pilot_pid" > /root/autodl-tmp/skill_future_selector_workspace_v1/logs/run.pid
tail -n 30 /root/autodl-tmp/skill_future_selector_workspace_v1/logs/pilot.log
```

阶段依次为prepare（100场景DB读取、历史回放、未来标签）→smoke（GPU小检查）→fit（五折）→report（先保存选择、后评分）→replay（400次原生结果回放、延迟测试）。失败会停止并保留日志，不能绕过校验。文件没有错误、且之后显示GPU smoke passed和Outer 1/5才表示进入了正式训练。

不会安排长时间穷举：GPU只训练小网络并回放少量动作。准备阶段的数据库读取和哈希可能比网络训练更花时间；没有实测前不承诺固定分钟数。可以关闭网页/本地终端，计算期间保持实例开机和GPU模式。

## 4. 查进度

```bash
tail -n 35 /root/autodl-tmp/skill_future_selector_workspace_v1/logs/pilot.log
cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -m skill_future_selector_v1 status
```

status显示已准备场景数、已完成外层折数，以及已保存报告/回放状态，不等于实时进程存活。如需查看进程：

```bash
ps -p "$(cat /root/autodl-tmp/skill_future_selector_workspace_v1/logs/run.pid)" -o pid,etime,stat,args
```

断点续跑：先确认旧进程结束，再用第3步相同命令启动，日志重定向改用`>>`；不用重新解压或删除工作目录。已核验场景/折/模块会复用，中断的当前模块从头训练。smoke模型绝不作为正式模型初始化。

## 5. 完成核验、看结果和备份

```bash
cat /root/autodl-tmp/skill_future_selector_workspace_v1/logs/run.exitcode
cat /root/autodl-tmp/skill_future_selector_workspace_v1/tables/report.md
cat /root/autodl-tmp/skill_future_selector_workspace_v1/tables/replay_latency.json
cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -u -m skill_future_selector_v1 backup
```

run.exitcode为0才是全流程完成。latency_target_met=false表示本版未达到预设延迟目标，不代表程序错误；不能将其描述为轻量指标已经达标。

备份输出/root/autodl-tmp/skill_future_selector_results_v1.tar.gz并打印SHA256。本地PyCharm终端下载：

```bash
scp -P 52950 \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/skill_future_selector_results_v1.tar.gz \
  /home/thsxw/skill_future_selector_results_v1.tar.gz
sha256sum /home/thsxw/skill_future_selector_results_v1.tar.gz
```

备份包含方案、代码、固定划分、运动/打分模型、标签和历史文件、测试所选动作、完整逐场景表格与GPU回放/延迟结果，不打包原始151GiB数据库或旧大型checkpoint。已存在同名备份时脚本拒绝覆盖。

## 如何解读

主要看skill组是否改善原Top-K，以及skill−history和skill−cv配对差；仅优于随机不足以说明优于baseline。候选预测更准确、GT重构较好都不能替代实际下游收益。Val100已经观察，本轮只能提供下一步确认的探索线索。

这是新的匹配对照，不能将本轮history组直接等同于之前mini上88特征线性探针。具体参数、公式、数据隔离和局限性见DESIGN.md。
