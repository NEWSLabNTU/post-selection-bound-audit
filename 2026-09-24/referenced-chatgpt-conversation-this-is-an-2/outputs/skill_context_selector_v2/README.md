# 共享历史＋单层交互：完整增强 Selector v2

本轮只训练一个增强方案的折内运动预测器和收益打分器，冻结VAE及下游SkillFormer。使用修正版v1.1的Val100缓存，旧50GB RTX4090可运行；不需要原始Val数据库、mini数据库或重新下载数据。

所需旧目录：`skill_future_selector_v1_1`代码、`skill_future_selector_workspace_v1_1`成功结果、原r1引用/原生模型和SDK。v1.1及旧v1结果保留。新代码包只新增`skill_context_selector_v2`目录，不能覆盖旧代码。

## 1. 本地PyCharm的WSL终端：上传

先把本次ZIP下载到Windows Downloads。SSH端口沿用最近已知值48329；如控制台已变更，仅替换端口／主机。

```bash
scp -P 48329 \
  /mnt/c/Users/12254/Downloads/skill_context_selector_v2.zip \
  root@connect.bjb1.seetacloud.com:/root/autodl-tmp/
```

## 2. 旧GPU服务器：检查与解包

```bash
cd /root/autodl-tmp
nvidia-smi
df -h /root/autodl-tmp
sha256sum /root/autodl-tmp/skill_context_selector_v2.zip

context_python=/root/autodl-tmp/envs/confirmation/bin/python
if [ ! -x "$context_python" ]; then
  context_python=/root/autodl-tmp/envs/skillformer/bin/python
fi

test -f /root/autodl-tmp/skill_future_selector_workspace_v1_1/tables/replay_latency.json
test -d /root/autodl-tmp/skill_future_selector_v1_1
"$context_python" -m zipfile -e /root/autodl-tmp/skill_context_selector_v2.zip /root/autodl-tmp
```

核对ZIP SHA256与交付消息一致。沿用旧环境，不需要pip升级或再安装SDK。若新代码目录已经存在，先检查其是否就是同一SHA的交付包；不要用另一版本覆盖正在运行的实验。

## 3. CPU准备：先验证数据和旧参照

```bash
cd /root/autodl-tmp
"$context_python" -u -m skill_context_selector_v2 prepare
```

预期最后一行：

```text
Preparation complete: same100 parents, same33624 actions; no raw DB or model training.
```

这一步验证原修正版数据、完整候选、旧参照动作、模型指纹及折划分，并复制到独立新工作目录。无卡模式可做这一步。已有同协议准备结果可重复核验；不同协议不会被覆盖。

## 4. GPU模式：后台启动完整流程

确保GPU模式已开启且没有其他训练占用。必须先创建日志目录，再运行带重定向的nohup；不要把Markdown反引号粘进终端。

```bash
mkdir -p /root/autodl-tmp/skill_context_selector_workspace_v2/logs

nohup bash /root/autodl-tmp/skill_context_selector_v2/run_context_selector_v2.sh \
  > /root/autodl-tmp/skill_context_selector_workspace_v2/logs/pilot.log \
  2>&1 < /dev/null &

context_selector_pid=$!
printf '%s\n' "$context_selector_pid" \
  > /root/autodl-tmp/skill_context_selector_workspace_v2/logs/run.pid

tail -n 30 /root/autodl-tmp/skill_context_selector_workspace_v2/logs/pilot.log
```

流程：prepare → smoke → fit → report → replay → check。smoke先核验实际CUDA前向、梯度、掩码、缓存回读和原生模型，失败即停止。

这轮不是再次穷举33,624动作，也不重训主模型；实际耗时来自25个运动模型的预算校准／重新拟合，以及5个收益打分器。最多有25次临时校准加25次正式拟合，每次最多600个完整训练集更新。各模型会输出校准／拟合曲线和elapsed时间。本地没有CUDA，交付前不宣称具体运行时长；可从第一个`motion_inner_0.json`的elapsed_s和后续日志判断实际速度。中断重启只复用完整、哈希核验通过的模型和折；正在训练的模型通常须从头开始。

## 5. 进度与完成核查

```bash
tail -n 40 /root/autodl-tmp/skill_context_selector_workspace_v2/logs/pilot.log

cd /root/autodl-tmp
"$context_python" -m skill_context_selector_v2 status

ps -p "$(cat /root/autodl-tmp/skill_context_selector_workspace_v2/logs/run.pid)" \
  -o pid,etime,stat,args
nvidia-smi
```

`RUNNING`表示启动器还未记录最终退出码；状态文件只显示已提交进度，不能单独证明进程仍活着。日志示例：

```text
Outer 1/5: ...80 train/20 holdout
Inner 1/4:60 motion-training logs;20 cross-fit prediction logs
context motion select update ... | train ADE ... | inner validation ADE ...
context motion refit update ...
Completed outer fold ...; heldout actions committed before gain/future evaluation
```

结束后：

```bash
cat /root/autodl-tmp/skill_context_selector_workspace_v2/logs/run.exitcode
"$context_python" -u -m skill_context_selector_v2 check
```

退出码0只表示完整流程通过。收益和延迟是否改善，查看：

- `tables/report.md`、`tables/summary.json`：U/E、原参照与配对差、逐折和尾部。
- `tables/selection_per_scene.csv`：全部100场景实际选择收益。
- `tables/motion_per_scene.json`：候选运动ADE/FDE及完整／部分可见分母。
- `folds/*/motion_*.json`：内部划分、完整训练曲线和选定更新数。
- `tables/replay_latency.json`：100场景原生回放误差、3个候选规模完整管线P50/P95及原始样本。

候选预测ADE与最终ego ADE分开阅读。本轮仍是已观察面板上的探索评价，不能仅凭一次正向结果称“稳定兑现oracle”。

## 6. 备份并下载

```bash
cd /root/autodl-tmp
"$context_python" -u -m skill_context_selector_v2 backup
```

输出`/root/autodl-tmp/skill_context_selector_results_v2.tar.gz`及SHA256。包已存在时拒绝覆盖。

本地PyCharm的WSL终端：

```bash
scp -P 48329 \
  root@connect.bjb1.seetacloud.com:/root/autodl-tmp/skill_context_selector_results_v2.tar.gz \
  /home/thsxw/skill_context_selector_results_v2.tar.gz

sha256sum /home/thsxw/skill_context_selector_results_v2.tar.gz
```

哈希核对一致后，可将结果包复制到Windows Downloads再提供分析。

## 本地核验边界

`VALIDATION.json`记录真实100场景数字缓存检查、完整动作域、分组划分、Python3.9语法以及已有参照数值复算。交付环境没有PyTorch/CUDA，因此真实Torch网络前向／反向、训练、原生SDK回放与GPU延迟由服务器smoke和完整流程验证；这些结果尚未发生。
