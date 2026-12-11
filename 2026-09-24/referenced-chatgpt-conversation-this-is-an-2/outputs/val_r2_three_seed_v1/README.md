# 执行说明

完整方案见DESIGN.md。工作量：每模型4,620,141次新exact-r2，共13,860,423次；不再训练。按此前受控seed的r1速度粗推约19h/模型、57h/三个模型。启动会对三个模型分别测速和回放，实际耗时以日志估计为准，不能保证具体小时数，不人为延长任务。

本包分别上传旧GPU服务器（48329/bjb1）和新数据GPU服务器（52950/bjb2），解压到/root/autodl-tmp。旧机仅只读核验并导出三个模型的原r1矩阵；新机复用已经完成新20日志实验的模型/部署、原100面板和pools。**不用再次上传checkpoint、原始Val数据库或mini训练样本，不重新安装环境。**

## 1. 本地PyCharm终端上传同一个ZIP

先下载本任务提供的val_r2_three_seed_v1.zip到Windows Downloads。然后在本地WSL终端执行：

```bash
scp -P 48329 /mnt/c/Users/12254/Downloads/val_r2_three_seed_v1.zip root@connect.bjb1.seetacloud.com:/root/autodl-tmp/
scp -P 52950 /mnt/c/Users/12254/Downloads/val_r2_three_seed_v1.zip root@connect.bjb2.seetacloud.com:/root/autodl-tmp/
```

## 2. 旧4090服务器：导出原r1，只需CPU

```bash
cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -m zipfile -e val_r2_three_seed_v1.zip .
/root/autodl-tmp/envs/confirmation/bin/python -u -m val_r2_three_seed_v1 export
```

最后会打印Archive和SHA256。原模型、结果和工程保持原样。需保留旧机现有controlled_seed_extension_v1及相应训练/诊断工作目录，不能把新包替换旧包。

## 3. 新的可扩容4090服务器：拉取并准备

```bash
cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -m zipfile -e val_r2_three_seed_v1.zip .
scp -P 48329 root@connect.bjb1.seetacloud.com:/root/autodl-tmp/val_r2_reference_export_v1/val100_three_seed_r1_reference_v1.tar.gz /root/autodl-tmp/
sha256sum /root/autodl-tmp/val100_three_seed_r1_reference_v1.tar.gz
/root/autodl-tmp/envs/confirmation/bin/python -u -m val_r2_three_seed_v1 prepare
```

SHA256应与旧机导出一致。prepare核验已完成new_log_seed_workspace_v1退出码0、三个冻结checkpoint、原100面板、全部300个r1矩阵及旧bootstrap。完成后打印Prepared和New calls/model:4620141。它不会读取全部Val DB做重新提取，也不会启动推理。

依赖现有/root/autodl-tmp/new_log_seed_confirmation_v1、new_log_seed_workspace_v1、confirmation_workspace_v1/pools及冻结模型源码/VAE/z。不要修改这些旧协议代码；新包通过现有部署验证复用。

## 4. 新服务器：启动GPU后台全流程

保持GPU模式开机，执行：

```bash
nohup bash /root/autodl-tmp/val_r2_three_seed_v1/run_val_r2.sh > /root/autodl-tmp/val_r2_three_seed_workspace_v1/logs/r2.log 2>&1 < /dev/null &
val_r2_pid=$!
printf '%s\n' "$val_r2_pid" > /root/autodl-tmp/val_r2_three_seed_workspace_v1/logs/run.pid
tail -n 30 /root/autodl-tmp/val_r2_three_seed_workspace_v1/logs/r2.log
```

流程：三个模型基准测速及旧r1回放→三个模型完整r2串行→六方向统计及配对差→完成核验。先看到三个benchmark passed与out-pair rows进度再离开；若有Stopped/Traceback先保留日志，不调低校验。使用nohup，可关闭网页/本地终端；计算期间不能关机、切无卡模式或释放实例。

## 5. 查看进度与续跑

```bash
tail -n 30 /root/autodl-tmp/val_r2_three_seed_workspace_v1/logs/r2.log
cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -u -m val_r2_three_seed_v1 status
cat /root/autodl-tmp/val_r2_three_seed_workspace_v1/logs/run.exitcode
```

status显示三个模型已验证场景数、96个r2场景完成数、当前换出pair行与已提交动作数（每模型分母4,620,141）。这是数据进度，不保证进程仍活着；RUNNING只是启动标记，可用`ps -p "$(cat /root/autodl-tmp/val_r2_three_seed_workspace_v1/logs/run.pid)" -o pid,etime,stat,args`查看进程。只有最终run.exitcode=0并打印Six-direction tables verified complete才是全流程结束。

如因进程中断停止，先确认旧进程已结束，再用第4步同一启动命令续跑，日志重定向改为`>>`以保留历史。不要再prepare、重新解压覆盖代码或删除工作目录。flock阻止重复启动。已提交行核验后复用；未提交行重算，最多一行，N最大场景每行2415个动作。

## 6. 完成后打包

```bash
cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -u -m val_r2_three_seed_v1 backup
```

默认生成/root/autodl-tmp/val_r2_three_seed_results_v1.tar.gz，并打印SHA256。包含完整D2矩阵、全部原r1参考、100个数值pool、panel、协议、速度估计、逐场景数据、Top5动作、六方向汇总、r2−r1配对差、bootstrap和输入哈希，不打包151GiB原始DB或重复模型权重。下载后核对哈希再上传用于分析。

本地WSL终端：

```bash
scp -P 52950 root@connect.bjb2.seetacloud.com:/root/autodl-tmp/val_r2_three_seed_results_v1.tar.gz /home/thsxw/
sha256sum /home/thsxw/val_r2_three_seed_results_v1.tar.gz
```

## 核验范围

本地无PyTorch/GPU，因此本包的自动化验证覆盖组合域、唯一子集、断点续跑/损坏检出、统计分母/随机对照/配对差和Python3.9语法。真实native GPU回放与时长由服务器启动门控确认；没有把本地单元测试说成GPU实验已通过。
