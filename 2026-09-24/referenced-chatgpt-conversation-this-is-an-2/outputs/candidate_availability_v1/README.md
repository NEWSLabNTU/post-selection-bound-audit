# 九段候选 recording 可用性检查

目的：在决定 selector 原型如何划分数据之前，量化候选记录中可读取的输入场景数。只做输入可用性，不评估模型收益或认证独立性。

在本地 Ubuntu 的 wayformer 环境中运行。不要在旧终端中同时启动其他预处理任务。

```bash
conda activate wayformer
cd /home/thsxw/real-Skillformer-master/real-Skillformer-master
python -m zipfile -e /mnt/c/Users/12254/Downloads/candidate_availability_v1.zip .
python candidate_availability_v1/check_availability.py \
  --project . \
  --split-audit diagnostic_split_audit_v2/split_audit.json \
  --data-root /home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini \
  --map-root /home/thsxw/Wayformer-Nuplan-dataset/maps \
  --output diagnostic_candidate_availability_v1
```

回传单个小文件：

```bash
cp diagnostic_candidate_availability_v1/availability_bundle.json \
  /mnt/c/Users/12254/Downloads/candidate_availability_v1.json
```

## 固定规则

- 只使用审计 v2 排除旧诊断和两份旧训练缓存后剩下的九段 recording；审计 SHA256 固定，不能自动扩大候选集。
- 保留原 14 种场景类型、有效 mission goal 过滤、ScenarioMapping、iteration=0、subsample=.5；关闭每类型/总量采样配额、shuffle。不是旧 val_ratio=.2 划分的重现。
- N 来自原 `sampled_tracked_objects_to_agents` 的实际返回，保留 first-seen cap100 和历史有效性过滤；原 `collect_agents` 返回值不变，并核对 baseline tensor/token。无需改训练代码。
- 单独读取原地图输入；只检查 DB 同一 LiDAR 流起止时间是否覆盖历史和未来窗口，不读取未来 ego/agent 轨迹，不计算 ADE，不加载权重，不拟合 selector。
- DB 元数据连接 mode=ro/query_only；SDK 可能初始化普通地图缓存。新报告写入新目录，不覆盖旧缓存或实验结果。
- 报告全部 builder 场景，包括 N≤18 和失败场景。连续三次同样错误会停止，标记未检查项，不把部分结果说成全量完成。
- 5 秒间隔计数仅说明时间密度，不用作自动生成测试名单；大量相邻帧不是大量独立 recording。

`inputs_ok` + 时间范围覆盖只表示输入和时间范围初检成功。将来正式实验仍需检查未来标签长度/有效性，且不能从本检查推断冻结模型/VAE 未见过这些记录。若原14类场景为零，保持零结果，不自动改为其它场景类型。

无需云端 GPU。耗时取决于原类型标注数量、地图加载和本地 CPU，暂不承诺分钟数；前面会打印原类型 token 总数，之后每 10 个场景报告进度。首次地图加载期间可能暂时没有逐场景输出。
