# 本机 nuPlan-mini 初始运行检查

日期：2026-10-26。用户在合同/审计工作中补充授权“本机的GPU都是空闲的，用mini跑也行”。本次先完成一轮有界工程检查，运行进程已退出，没有后台训练。

结果：**ENGINEERING_SMOKE_PASSED**，退出码 0，进程内耗时 9.02 秒。环境是现有 `wayformer` conda Python，GPU 为 RTX 4050 Laptop。本次没有安装依赖或执行 ARIS 上游代码。

## 实际检查

- 通过已审阅的 restricted unpickler 读取指定本地缓存，丢弃两种 map SDK 对象，不调用 NuPlanDataset 构造器。
- 容器有 265 条；按运行前固定规则选前 32 条，检查 agents/matrix/labels 的有限数值和形状。
- 只读扫描 mini 的 64 个 DB 元数据，确认 52 父日志；32 个所选 token 全部有唯一一致的父日志/seed 时间映射，覆盖 17 个父日志，与旧 100 父日志排除集合无交集。
- 32 条均保存 anchor timestamp 与 iteration；尚未重新提取数组核验这些字段的内容，不把 seed timestamp 当 anchor。
- 从已核对源码中提取原 `_TrajectoryVAE` 类，严格加载现有权重；posterior 为 `[32,8]`，解码为 `[32,30,2]`，有限且同进程 posterior-mean 重复推理一致。
- 对 z 做 8 步梯度连通性检查，梯度有限、z 改变，codec 权重与梯度冻结状态保持正确。
- 所读 cache/VAE/utils 的前后 hash 相同。

重建 ADE 等工程数值保存在 [report.json](run_20261026_smoke01/report.json)，仅用于本次检查，不能当独立测试效果。当前旧 codec 的训练样本来源仍未知。

这不是 S4 的完整多起点求解，也未训练三种 head、构建四角色/嵌套 cell、比较六动作或做 q 擦除。这次小 VAE 批量检查的显存和耗时不能外推为完整训练/投影成本。

## 接触范围与产物

[exposure_ledger.json](run_20261026_smoke01/exposure_ledger.json) 保存选中样本、缓存 hash、父日志和扫描范围。整个缓存容器经过反序列化，选定条目被解码；该缓存不能再称“未观察 B”，涉及的 17 个父日志已经被本线工程检查使用。其它日志的历史接触仍待 P0 全面核验。数据库只扫描身份元数据不等于读取其所有未来轨迹。

`partial_exposure.json` 是 GPU 执行前的接触记录；`report.json` 是最终检查结果。它们不是新的训练 split 或可发表结果。

## 复核命令

仅在需要复现时运行，输出必须换一个不存在的新目录；该命令会重新使用本地 GPU，不属于纯文档核验：

```bash
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=0 timeout --signal=TERM --kill-after=10s 300s \
  /home/thsxw/miniconda3/envs/wayformer/bin/python -u \
  /mnt/d/Codex/Skillformer/aris-handoff/pilot/mini_smoke.py \
  --project /home/thsxw/real-Skillformer-master/real-Skillformer-master \
  --data-root /home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini \
  --output /mnt/d/Codex/Skillformer/aris-handoff/pilot/run_20261026_smoke02 \
  --records 32
```

后续适合继续做 S1–S4 的实现与真实吞吐 pilot。正式实验按独立日志与 cell 占用需求选数据量；mini 不够时，从实验室完整 nuPlan 选子集，无需预设全量训练。

## ARIS 安装后的受限复核

ARIS queue 加固后先运行 `run_20261026_queue_selftest02`：一项人工最小作业及严格 JSON validator 均退出 0，状态为 completed，无残留 screen/process。失败的 `run_20261026_queue_selftest01` 原样保留，用于记录本机 `/run/screen` 权限问题及修复过程。

随后用同一脚本、同一固定前 32 条记录和新的输出目录运行 `run_20261026_aris_preflight01`。结果仍为 **ENGINEERING_SMOKE_PASSED**，进程内耗时 8.27 秒，报告明确写入 `confirmation_eligible=false`。它没有新增未观察样本、没有开启 S1–S9，也不能作为独立重复实验或效果证据。

