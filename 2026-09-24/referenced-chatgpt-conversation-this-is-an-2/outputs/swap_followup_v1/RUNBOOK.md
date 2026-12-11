# 操作步骤

代码包只需要Python≥3.9和NumPy。服务器的`/root/autodl-tmp/envs/confirmation/bin/python`已经具备依赖，无卡模式即可。两个实验共用一次读取和审计，执行一个命令同时完成。

## 1. 上传与解压

将交付的`swap_followup_v1.zip`上传至服务器`/root/autodl-tmp/`，不需要先在本机解压。若文件名被浏览器添加了后缀，请先确认实际文件名。

在**服务器终端**执行：

```bash
cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -m zipfile \
  -e /root/autodl-tmp/swap_followup_v1.zip /root/autodl-tmp
```

压缩包只有一个根目录`swap_followup_v1/`。不用在冻结模型项目中安装，不改变原模型或确认代码。

## 2. 一次完成新100场景的两个诊断

```bash
cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -u -m swap_followup_v1 confirmation \
  --workspace /root/autodl-tmp/confirmation_workspace_v1 \
  --output /root/autodl-tmp/swap_followup_new100_v1
```

运行保持CPU模式，不需要开启GPU。读数据、验证哈希与2000次bootstrap通常很快；本地完整结果包实测约数秒，服务器文件IO不同可稍长。无需按r1枚举推理耗时估计。

成功输出会包含`Read-only input verification: 100/100 scenes`、`Complete`及summary路径。退出码非0、没有`summary.json`或status不是complete都不能认为完成。

脚本拒绝覆盖已有非空输出。若原运行成功，就读取已有结果；要复核，用新的目录，例如`swap_followup_new100_v1_recheck`。不要删原结果、编辑manifest或关闭校验来绕过错误。

## 3. 查看结果

```bash
cat /root/autodl-tmp/swap_followup_new100_v1/report.md
ls -lh /root/autodl-tmp/swap_followup_new100_v1/
```

| 文件 | 内容 |
|---|---|
| protocol.json | 本次补充诊断的固定口径 |
| summary.json | 所有均值、描述区间、有效分母、配对差、原指标复现及代数校验 |
| summary_table.csv | 适合汇报引用的完整指标表 |
| conditional_per_scene.csv | U/R/E及固定侧对照、selected-set可加分量 |
| components_per_scene.csv | 三模型的变异份额、RMS、数值/结构退化标记 |
| component_transfer_per_scene.csv | 完整/分量关联、Pearson协方差贡献 |
| selected_top5_actions.csv | 源Top-5%动作token和两个目标gain |
| input_audit.json | 输入哈希、结果/模型身份与复现记录 |
| bootstrap_plan.json | 原2000次父日志抽样 |
| report.md | 可读结果汇报与解释边界 |
| conditional_controls.svg | 原生矢量条件对照森林图 |
| component_variance.svg | 三模型中心化变异份额图 |

## 4. 可选：旧50场景同口径分析

旧P1/P2原始gain矩阵主要在本地项目中；新服务器的确认结果包不包含这些矩阵。仅有CSV/summary不能替代完整矩阵，也不能从这些聚合反推出残差。

将代码包下载到Windows Downloads后，在**本地PyCharm的WSL终端**可解压并运行：

```bash
cd /home/thsxw/real-Skillformer-master/real-Skillformer-master
python -m zipfile -e /mnt/c/Users/12254/Downloads/swap_followup_v1.zip .
python -u -m swap_followup_v1 pilot \
  --panel diagnostic_transfer_panel_v1/panel.json \
  --pools diagnostic_pools_val_v1 \
  --p1-results diagnostic_transfer_runs_v1 \
  --p2-results diagnostic_transfer_p2_runs_v1 \
  --output diagnostic_swap_followup_old50_v1
```

这段用已有NumPy环境（原wayformer环境可用）。路径必须是实际完整结果目录；缺失即停止，不自动补推理。该old模式已沿用审计过的P1/P2读取器，公式单元测试通过；交付前没有旧完整矩阵可用，因此未宣称已完成旧50的此次分析。

新旧报告分别保留，只比较同一定义/单位，不合并抽样。新100结果在交付前已用你上传的确认备份实测完成；服务器步骤是复核，不是尚需启动一个耗时新实验。

## 5. 可选：只读准备新日志重训的候选角色

```bash
cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -u -m swap_followup_v1 retrain-plan \
  --workspace /root/autodl-tmp/confirmation_workspace_v1 \
  --output /root/autodl-tmp/retraining_candidate_plan_v1
```

只生成20 train / 6 dev / 6 fresh-test候选父日志角色，整组排除已观察100和known-mini。它不证明原生特征可用、不生成训练cache、不启动训练。期望32候选不满足就停止而不是调整测试归属。科学对照和现有训练代码问题见`RETRAINING_DESIGN.md`。

## 6. 备份和下载新结果

在**服务器终端**执行：

```bash
tar -czf /root/autodl-tmp/swap_followup_new100_v1.tar.gz \
  -C /root/autodl-tmp swap_followup_new100_v1
sha256sum /root/autodl-tmp/swap_followup_new100_v1.tar.gz
```

不要覆盖既有同名备份；若已存在，另取名称。随后在**本地PyCharm终端**执行（只有端口/域名仍与此前一致时）：

```bash
scp -P 52950 \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/swap_followup_new100_v1.tar.gz \
  /home/thsxw/swap_followup_new100_v1.tar.gz
sha256sum /home/thsxw/swap_followup_new100_v1.tar.gz
```

服务器重启后SSH地址可能改变，按当前控制台登录指令更新端口和域名。两端SHA256一致才视为传输通过。
