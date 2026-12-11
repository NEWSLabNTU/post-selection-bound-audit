# 受控重训 R1：执行步骤

工具只读取已核验mini缓存与冻结SkillFormer源/资产。在新目录写输出，不修改旧checkpoint、旧诊断结果或mini缓存。可先在无卡模式prepare；smoke和train需要GPU模式。需要当前confirmation环境（Python3.9.25、NumPy2.0.2、Torch2.7.1+cu118、Lightning2.6.0）。不额外安装依赖。

## 1. 本地PyCharm终端上传工具

将收到的 `controlled_seed_training_v1_1.zip` 保存到Windows下载目录；使用当前服务器SSH端口，以下仍是52950。

```bash
scp -P 52950 \
  /mnt/c/Users/12254/Downloads/controlled_seed_training_v1_1.zip \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/
```

实际mini样本已经完成上传与服务器核验，无需重复上传。

## 2. 服务器终端解压并固定合同（无卡模式可运行）

```bash
cd /root/autodl-tmp

/root/autodl-tmp/envs/confirmation/bin/python -m zipfile -e \
  /root/autodl-tmp/controlled_seed_training_v1_1.zip .

/root/autodl-tmp/envs/confirmation/bin/python -u -m controlled_seed_training_v1_1 prepare
```

预期末尾：train888/33parents，development307/9parents，70epochs/3920updates。签名合同位于 `/root/autodl-tmp/controlled_seed_workspace_v1_1/training_contract.json`。prepare不会推理、训练或读取100场景结果。已有同名workspace时会停止，避免混合版本。

## 3. 切换GPU模式，后台运行100步试运行

先让AutoDL实例运行在有GPU模式。切换模式若需要重启，应在prepare完成后进行；磁盘文件保留。以下不需要nvidia-smi，脚本直接检测PyTorch CUDA可用性。

```bash
cd /root/autodl-tmp
mkdir -p /root/autodl-tmp/controlled_seed_workspace_v1_1/logs

nohup /root/autodl-tmp/envs/confirmation/bin/python -u \
  -m controlled_seed_training_v1_1 smoke \
  > /root/autodl-tmp/controlled_seed_workspace_v1_1/logs/smoke.log \
  2>&1 < /dev/null &

tail -n 20 /root/autodl-tmp/controlled_seed_workspace_v1_1/logs/smoke.log
```

每10步输出进度。需要看到 `GPU smoke passed` 和每run/两run预估小时数，且生成 `/root/autodl-tmp/controlled_seed_workspace_v1_1/smoke/gate.json`。只看到PID或空日志不代表通过。GPU缺失、loss/梯度/来源/roundtrip检查失败时停止；不要删检查或直接改batch/训练轮数。失败smoke可在问题解决后重试同一命令；已通过同合同、同runtime的gate只核验，不再重复训练。

smoke用训练角色样本更新100步，并在307个mini开发样本上测一次评估吞吐；另用两次丢弃更新检查断点恢复后的下一次更新一致性。不会用100个Val确认场景。优化器和训练后的参数都不进入正式run。耗时估计不是完成时间保证。

## 4. smoke通过后，在服务器启动两个完整run

```bash
cd /root/autodl-tmp

nohup bash /root/autodl-tmp/controlled_seed_training_v1_1/run_two_seeds.sh \
  > /root/autodl-tmp/controlled_seed_workspace_v1_1/logs/training.log \
  2>&1 < /dev/null &
```

两seed在同一GPU顺序训练，不争抢显存。脚本拒绝缺失的smoke gate或不同runtime，每个seed从头初始化。后台命令启动后可以关闭本地PyCharm/浏览器或断开本地网络，服务器保持开机。

进度及完成核验：

```bash
tail -n 25 /root/autodl-tmp/controlled_seed_workspace_v1_1/logs/training.log

cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -u -m controlled_seed_training_v1_1 status

cat /root/autodl-tmp/controlled_seed_workspace_v1_1/logs/run.exitcode
```

`run.exitcode`运行中为RUNNING，外层脚本退出后写入数值退出码。最终应为0，并看到两seed各70/70epochs、3920/3920updates。status显示的是已保存完整轮，不是进程是否存活。启动器和各run均使用文件锁拒绝重复并发运行。

每seed输出：`runs/seed_20261003/` 或 `runs/seed_20261004/`，含 `history.json`、可恢复的 `last.ckpt`、主checkpoint `final_epoch_070.ckpt`、完成核验 `complete.json`。根目录 `trained_models.json`仅在两run均核验完整后生成。此工具还没有启动100场景r=1评估。

## 5. 如正式训练中断

先检查日志，确认原进程已停止；不要同时启动同seed。只恢复最后完整轮：

```bash
cd /root/autodl-tmp

nohup /root/autodl-tmp/envs/confirmation/bin/python -u \
  -m controlled_seed_training_v1_1 train --seed 20261003 --resume \
  > /root/autodl-tmp/controlled_seed_workspace_v1_1/logs/resume_seed_20261003.log \
  2>&1 < /dev/null &
```

如中断的是第二seed，改为20261004。恢复第一seed完成后，可重新执行第4步，已完整run会核验后跳过；第二seed若也有未完整的last.ckpt，需要使用其对应显式resume命令。不中断时无需操作第5步。

恢复严格读取同contract、代码、GPU环境、optimizer/scheduler及完整RNG状态。修改代码或合同后不能拿旧last.ckpt续跑成“同协议”结果。

## 验证记录

本地环境没有PyTorch/GPU。已运行CPU协议测试，覆盖真实父日志划分计数、prefix预算变换、每轮样本全覆盖、缓存数值哈希及篡改拒绝、路径、原生非dataclass NUM_HEADS字段兼容。GPU训练、梯度和Lightning roundtrip由第3步在服务器实测，不能把本地测试通过当作这些运行检查通过。详细设计和结论边界见DESIGN.md。
