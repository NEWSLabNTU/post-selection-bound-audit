# 执行步骤

## 1. 当前下一步：本地导出冻结模型资产

下载本代码 ZIP，存放在 Windows Downloads，然后在本地 PyCharm 的 Ubuntu 终端运行。这里使用原来的 wayformer 环境，不是服务器无卡环境。

```bash
conda activate wayformer
cd /home/thsxw/real-Skillformer-master/real-Skillformer-master
python -m zipfile -e /mnt/c/Users/12254/Downloads/confirmation_experiment_v1.zip .
cd confirmation_experiment_v1
python -u -m confirmation_experiment_v1 export-assets \
  --audit prior_audit.json \
  --map-root /home/thsxw/Wayformer-Nuplan-dataset/maps \
  --output /home/thsxw/confirmation_assets_export_v1
```

输出为 `/home/thsxw/confirmation_assets_export_v1/portable.tar.gz` 和 `export_summary.json`。包含三个固定 checkpoint、所需 VAE/z-stats、原代码、SDK、地图及一个旧场景重放基准；不包含完整 mini 或训练缓存，不进行模型推理。

若源代码、checkpoint、环境或已有参考结果与审计记录不一致，会停止并指出文件。不要跳过检查或替换 checkpoint。失败后保留输出目录以便检查；修复后使用新的输出目录名。

将代码 ZIP 和 `portable.tar.gz` 上传到新服务器 `/root/autodl-tmp/`。使用新实例控制台提供的 SSH 主机和端口，不能沿用旧实例的 48329。也可以通过 JupyterLab 上传。上传后用 `sha256sum /root/autodl-tmp/portable.tar.gz` 对照本地导出输出。

## 2. 服务器解包与配置

仍可使用无卡模式。新日志候选计划已经存在，以下命令直接使用它，不重跑 inventory。

```bash
cd /root/autodl-tmp
python -m zipfile -e confirmation_experiment_v1.zip .
cd /root/autodl-tmp/confirmation_experiment_v1
python -m confirmation_experiment_v1 unpack-assets \
  --archive /root/autodl-tmp/portable.tar.gz \
  --output /root/autodl-tmp/confirmation_assets_v1
python -m confirmation_experiment_v1 configure \
  --assets /root/autodl-tmp/confirmation_assets_v1 \
  --output /root/autodl-tmp/confirmation_workspace_v1/models.json
bash scripts/bootstrap_env.sh
```

环境固定 Python 3.9.25、NumPy 2.0.2、PyTorch 2.7.1+cu118、Lightning 2.6.0。SDK 使用导出的原版本，不在线换成新版本。安装脚本使用 PyTorch 官方 cu118 索引。

## 3. 原生特征提取与固定面板

先确保下载/解压/日志核查任务已经结束，再切换到正常 GPU 模式。此处特征提取不做模型前向，但需要原生环境和足够 CPU/内存；不要按无卡模式 2GB 内存假设运行原生 SDK。

在服务器终端检查 GPU：

```bash
/root/autodl-tmp/envs/confirmation/bin/python -c 'import torch; print(torch.__version__, torch.cuda.is_available()); print(torch.cuda.get_device_name(0))'
```

执行特征提取（建议后台运行）：

```bash
cd /root/autodl-tmp/confirmation_experiment_v1
mkdir -p /root/autodl-tmp/confirmation_workspace_v1/logs
nohup /root/autodl-tmp/envs/confirmation/bin/python -u -m confirmation_experiment_v1 extract-pools \
  --plan /root/autodl-tmp/confirmation_workspace_v1/inventory/candidate_plan.json \
  --project /root/autodl-tmp/confirmation_assets_v1/projects/skillformer \
  --map-root /root/autodl-tmp/confirmation_assets_v1/maps \
  --output /root/autodl-tmp/confirmation_workspace_v1/pools \
  > /root/autodl-tmp/confirmation_workspace_v1/logs/extract_pools.log \
  2>&1 < /dev/null &
```

用 `tail -n 20 /root/autodl-tmp/confirmation_workspace_v1/logs/extract_pools.log` 查看进度。以完成记录为准，发现错误先处理错误，不同时启动另一个提取进程。已完成池保留；中断后可使用原命令续跑。

确认特征提取成功后固定面板：

```bash
cd /root/autodl-tmp/confirmation_experiment_v1
/root/autodl-tmp/envs/confirmation/bin/python -m confirmation_experiment_v1 freeze-panel \
  --plan /root/autodl-tmp/confirmation_workspace_v1/inventory/candidate_plan.json \
  --pools /root/autodl-tmp/confirmation_workspace_v1/pools \
  --output /root/autodl-tmp/confirmation_workspace_v1/panel
```

必须得到 100 个不同的新父录制日志及 100 个场景。候选顺序先前固定，按顺序取每日志首个输入完整且 N>18 的场景。历史/未来边界或候选数不足属于输入条件，技术错误不会被当成低收益场景跳过。这里不读 ADE，不加载预测模型。

固定后打印实际 r=1 组合预算，再决定运行时长；不能用旧 r=2 的耗时直接推算本实验。

## 4. 旧场景重放和正式完整 r=1

下面脚本依次执行：三个模型分别在一个既有场景重放；比较原结果、输入和语义；通过后执行新面板完整 r=1；最后验证并汇总。各模型在独立 Python 进程加载。

```bash
mkdir -p /root/autodl-tmp/confirmation_workspace_v1/logs
nohup bash /root/autodl-tmp/confirmation_experiment_v1/scripts/run_confirmation.sh \
  > /root/autodl-tmp/confirmation_workspace_v1/logs/confirmation.log \
  2>&1 < /dev/null &
```

后台启动后可以关闭浏览器和本地电脑，服务器保持开机。进度：

```bash
tail -n 30 /root/autodl-tmp/confirmation_workspace_v1/logs/confirmation.log
cd /root/autodl-tmp/confirmation_experiment_v1
/root/autodl-tmp/envs/confirmation/bin/python -m confirmation_experiment_v1 progress \
  --panel /root/autodl-tmp/confirmation_workspace_v1/panel/panel.json \
  --pools /root/autodl-tmp/confirmation_workspace_v1/pools \
  --results /root/autodl-tmp/confirmation_workspace_v1/results
```

最终查看 `cat /root/autodl-tmp/confirmation_workspace_v1/logs/run.exitcode`，需为 0，并且 `tables/summary.json` 成功生成。未启动结果时 progress 可能提示结果不存在，并不表示提取失败。

若正式运行中断、尚未生成完整 tables，可原命令续跑，保持代码、模型、设备及参数不变。完全成功后不要再次启动脚本；汇总输出目录已有文件时会停止以保护结果。

## 5. 结果备份

```bash
cd /root/autodl-tmp/confirmation_experiment_v1
/root/autodl-tmp/envs/confirmation/bin/python -m confirmation_experiment_v1 backup \
  --workspace /root/autodl-tmp/confirmation_workspace_v1 \
  --output /root/autodl-tmp/confirmation_results_backup_v1.tar.gz
```

只打包审计、固定面板、候选池、重放、逐场景结果、汇总、日志和配置，不打包原始 151GB 数据库或模型资产。下载后比较 SHA256，再考虑关闭服务器。

输出分析包括：v3→v2 和 v3→direct 的实际平均改善 U、完整 r=1 均匀随机期望 R、额外收益 E=U−R、归一化指标、全组合 Spearman，以及同场景/同日志 bootstrap 的两个目标配对差异。旧 mini pilot 与新确认结果分别报告，不合并充当独立样本。
