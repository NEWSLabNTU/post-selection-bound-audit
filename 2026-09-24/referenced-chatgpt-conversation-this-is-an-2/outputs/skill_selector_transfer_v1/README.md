# Val100准备完成后迁移到旧4090

目的：沿用Option B原v1方案，在新机无卡模式提取Val100后，将小数据和必要冻结模型部署链交给旧4090。原预测器、VAE、标签、五折划分、代码与阈值全部保持原绑定；不修改原JSON或放松校验。原r2任务不会启动。

工具保留相同 `/root/autodl-tmp` 路径。打包不含151GiB原始DB、地图、环境、r2矩阵及断点。包含100场景的inputs/targets/r1标签、原候选池、冻结模型/源码/SDK，以及原校验链所需三个seed的r1参考和小型来源清单。另两seed只作为原校验链的只读资产，本次下游仍只有seed03。

## 1. 本地WSL/PyCharm上传工具至新服务器

将本工具ZIP保存到Windows Downloads。若SSH端口变化，以当前控制台登录指令为准。

```bash
scp -P 52950 /mnt/c/Users/12254/Downloads/skill_selector_transfer_v1.zip \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/
```

## 2. 新服务器，无卡模式导出

仅在prepare显示完成后执行：

```bash
cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -m zipfile -e \
  skill_selector_transfer_v1.zip .
/root/autodl-tmp/envs/confirmation/bin/python -u \
  /root/autodl-tmp/skill_selector_transfer_v1.py export
```

输出目录 `/root/autodl-tmp/skill_selector_transfer_export_v1/`，包含selector_gpu_inputs.tar.gz与transfer_receipt.json。工具校验原prepare与原r1资产，再计算每个文件和整包哈希，打印压缩/解压大小。无GPU训练、无额外穷举。需要保留传输凭据，不能只搬压缩包。

## 3. 旧服务器直接拉取数据包

先在本地WSL/PyCharm上传工具ZIP到旧机：

```bash
scp -P 48329 /mnt/c/Users/12254/Downloads/skill_selector_transfer_v1.zip \
  root@connect.bjb1.seetacloud.com:/root/autodl-tmp/
```

然后在旧4090终端执行，输入新服务器的SSH密码：

```bash
scp -P 52950 \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/skill_selector_transfer_export_v1/selector_gpu_inputs.tar.gz \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/skill_selector_transfer_export_v1/transfer_receipt.json \
  /root/autodl-tmp/
```

如果服务器间SSH访问不可用，使用本地中转：

```bash
mkdir -p /home/thsxw/skill_selector_transfer_v1
scp -P 52950 \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/skill_selector_transfer_export_v1/selector_gpu_inputs.tar.gz \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/skill_selector_transfer_export_v1/transfer_receipt.json \
  /home/thsxw/skill_selector_transfer_v1/

scp -P 48329 \
  /mnt/c/Users/12254/Downloads/skill_selector_transfer_v1.zip \
  /home/thsxw/skill_selector_transfer_v1/selector_gpu_inputs.tar.gz \
  /home/thsxw/skill_selector_transfer_v1/transfer_receipt.json \
  root@connect.bjb1.seetacloud.com:/root/autodl-tmp/
```

## 4. 旧4090：核验部署

选择本机已有同版本环境；confirmation不存在时使用skillformer。

```bash
cd /root/autodl-tmp
selector_python=/root/autodl-tmp/envs/confirmation/bin/python
if [ ! -x "$selector_python" ]; then
  selector_python=/root/autodl-tmp/envs/skillformer/bin/python
fi
"$selector_python" -m zipfile -e skill_selector_transfer_v1.zip .
"$selector_python" -u /root/autodl-tmp/skill_selector_transfer_v1.py deploy
```

工具先核验整包、清单及全部内容，再检查全部目标冲突。相同已有文件保留，缺失文件独占创建；任意不同文件会停止并打印路径，绝不覆盖。若文件冲突，提供报错再决定新命名空间适配，不要删除旧资产、修改manifest、强行解压覆盖。

成功应显示 `Migration verified: same Val100 / frozen model / original protocol and references.`。这只是CPU部署校验，GPU门控尚未执行。

## 5. 旧4090：安装同一SDK、启动GPU阶段

仅上一步成功后执行，不要调用原run_pilot.sh；它会重新进入依赖数据库的prepare阶段。

```bash
"$selector_python" -m pip install --no-deps --no-build-isolation -e \
  /root/autodl-tmp/confirmation_assets_v1/nuplan-devkit

mkdir -p /root/autodl-tmp/skill_future_selector_workspace_v1/logs
nohup bash /root/autodl-tmp/run_skill_selector_gpu_v1.sh \
  > /root/autodl-tmp/skill_future_selector_workspace_v1/logs/pilot.log \
  2>&1 < /dev/null &
selector_gpu_pid=$!
printf '%s\n' "$selector_gpu_pid" \
  > /root/autodl-tmp/skill_future_selector_workspace_v1/logs/run.pid

tail -n 30 /root/autodl-tmp/skill_future_selector_workspace_v1/logs/pilot.log
```

顺序为smoke→fit→report→replay。原CUDA、Python/Torch/NumPy/Lightning及4090名称约束和原生r1回放全部保留；驱动版本不要求与新机相同。smoke检查失败不会进入正式训练。看到 `GPU smoke passed` 和 `Outer 1/5` 才表示门控通过且正式五折训练开始。没有服务器实测前，不承诺固定完成分钟数。

## 6. 进度、结果与备份

```bash
tail -n 35 /root/autodl-tmp/skill_future_selector_workspace_v1/logs/pilot.log
"$selector_python" -m skill_future_selector_v1 status
```

完成后：

```bash
cat /root/autodl-tmp/skill_future_selector_workspace_v1/logs/run.exitcode
cat /root/autodl-tmp/skill_future_selector_workspace_v1/tables/report.md
"$selector_python" -u -m skill_future_selector_v1 backup
```

退出码0和最终原生回放记录是完整运行结束条件。延迟目标是否达到单独报告，不把false当程序损坏。结果包在旧机 `/root/autodl-tmp/skill_future_selector_results_v1.tar.gz`；下载时使用旧机48329端口并核对SHA256。

原输入已准备，GPU过程中只读取小数据与pool数组，不需下载mini数据库。Val100是已观察的探索性五折评价，不称新独立测试。源码设计见原skill_future_selector_v1/DESIGN.md。

本地验证覆盖损坏传输、路径安全、额外/链接成员、已有文件冲突和签名保持；真实服务器源资产导出、SDK安装和GPU训练回放需按上述步骤验证。
