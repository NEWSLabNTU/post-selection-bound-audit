# 坐标修正与完整复跑 v1.1

旧v1代码/工作目录保留。新GPU结果写入`/root/autodl-tmp/skill_future_selector_workspace_v1_1`。本轮不重训下游SkillFormer，不重跑oracle穷举；从头训练全部折内小网络。设计见DESIGN.md。

分两台机器完成：有Val数据库的新服务器以无卡模式导出精确时刻的修正JSON；有空闲GPU的旧服务器接收该小文件，完整复跑。两台机器此前已有相同v1准备文件、冻结SDK和模型引用；旧服务器不用上传整个Val数据库，也不用重新迁移原模型。

SSH端口以当前控制台为准。下述沿用新服务器52950、旧服务器48329。若已变化，仅替换scp的端口/地址，不改变实验路径。

## 1. 本地PyCharm/WSL上传代码到两台服务器

把新ZIP保存到Windows Downloads，再执行：

```bash
scp -P 52950 /mnt/c/Users/12254/Downloads/skill_future_selector_v1_1.zip \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/
scp -P 48329 /mnt/c/Users/12254/Downloads/skill_future_selector_v1_1.zip \
  root@connect.bjb1.seetacloud.com:/root/autodl-tmp/
```

不要覆盖或重新解压旧v1包。新ZIP顶层目录是skill_future_selector_v1_1。

## 2. 新服务器终端：无卡导出修正

启动有Val数据库的实例，无卡模式即可。执行：

```bash
cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -m zipfile -e skill_future_selector_v1_1.zip .
/root/autodl-tmp/envs/confirmation/bin/python -u -m skill_future_selector_v1_1 export-ego-fix
```

输出应为100个精确anchor核验通过，以及：

```text
Patch: /root/autodl-tmp/skill_selector_ego_velocity_patch_v1_1.json
SHA256: ...
```

会对所用原数据库做哈希核验，读盘阶段可能较慢；不使用GPU、不训练。只允许原iteration timestamp精确关联，不用scenario seed或最近时间替代。已有同名patch时拒绝覆盖；已成功导出则直接使用该文件。

## 3. 旧GPU服务器终端：拉取小文件并解压代码

```bash
cd /root/autodl-tmp
scp -P 52950 \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/skill_selector_ego_velocity_patch_v1_1.json \
  /root/autodl-tmp/skill_selector_ego_velocity_patch_v1_1.json
sha256sum /root/autodl-tmp/skill_selector_ego_velocity_patch_v1_1.json

fixed_selector_python=/root/autodl-tmp/envs/confirmation/bin/python
if [ ! -x "$fixed_selector_python" ]; then
  fixed_selector_python=/root/autodl-tmp/envs/skillformer/bin/python
fi
"$fixed_selector_python" -m zipfile -e skill_future_selector_v1_1.zip .
nvidia-smi
```

核对patch SHA256与新服务器输出一致。无需再次pip安装SDK；沿用刚跑完v1的原环境。若跨服务器scp连不上，在本地先下载该JSON，再scp到旧服务器相同路径。

## 4. 旧GPU服务器：启动完整后台复跑

必须先建立日志目录，再执行带重定向的nohup：

```bash
mkdir -p /root/autodl-tmp/skill_future_selector_workspace_v1_1/logs
nohup bash /root/autodl-tmp/skill_future_selector_v1_1/run_skill_selector_fixed_v1_1.sh \
  > /root/autodl-tmp/skill_future_selector_workspace_v1_1/logs/pilot.log \
  2>&1 < /dev/null &
fixed_selector_pid=$!
printf '%s\n' "$fixed_selector_pid" \
  > /root/autodl-tmp/skill_future_selector_workspace_v1_1/logs/run.pid
tail -n 30 /root/autodl-tmp/skill_future_selector_workspace_v1_1/logs/pilot.log
```

阶段为repair→smoke→fit→report→replay。repair只改ego速度两项；smoke先核对v1环境；fit从头拟合全部25个运动模型和15个打分器。末尾再核验候选运动/history对照与v1的一致性。修正版本尚未在服务器实际完成，不能预告收益。

不增加长时间组合穷举，工作量与原小网络试验相近，修正准备阶段只读100个anchor。可关闭网页/本地终端，GPU复跑期间保持旧实例开机/GPU模式。

## 5. 进度与完成条件

```bash
tail -n 40 /root/autodl-tmp/skill_future_selector_workspace_v1_1/logs/pilot.log
cd /root/autodl-tmp
"$fixed_selector_python" -m skill_future_selector_v1_1 status
cat /root/autodl-tmp/skill_future_selector_workspace_v1_1/logs/run.exitcode
```

另一个终端没有fixed_selector_python变量时，直接使用`/root/autodl-tmp/envs/confirmation/bin/python`。status报告已提交进度，不证明实时存活。最终run.exitcode为0，且下列文件均存在并通过才表示完整结束：

- tables/summary.json、selection_per_scene.csv、motion_per_scene.json、report.md。
- tables/replay_latency.json：100场景原生回放通过，分别报告旧10%目标和补充100ms温启动模型管线参考。
- tables/unaffected_reproduction.json：passed=true，motion/history没有意外变化。

延迟目标为false是实测结果，不是程序失败。若门控失败，保留日志检查，不能放宽门槛继续。

断点续跑前确认原进程已结束，再用第4步命令把`>`改成`>>`。仅复用这个v1.1目录内已核验的完整模块/折，绝不复用旧v1拟合缓存。

## 6. 备份与下载

```bash
cd /root/autodl-tmp
"$fixed_selector_python" -u -m skill_future_selector_v1_1 backup
```

输出`/root/autodl-tmp/skill_future_selector_results_v1_1.tar.gz`及SHA256；已有同名包时拒绝覆盖。然后在本地PyCharm/WSL终端：

```bash
scp -P 48329 \
  root@connect.bjb1.seetacloud.com:/root/autodl-tmp/skill_future_selector_results_v1_1.tar.gz \
  /home/thsxw/skill_future_selector_results_v1_1.tar.gz
sha256sum /home/thsxw/skill_future_selector_results_v1_1.tar.gz
```

保留v1包与v1.1包，分析时比较同场景U、配对差、动作变化与延迟。GT-VAE重构指标直接使用实际未来，只是表示诊断；它不是在线预测或selector输入。不能从这项指标直接推出“增强VAE就能改善选择”。
