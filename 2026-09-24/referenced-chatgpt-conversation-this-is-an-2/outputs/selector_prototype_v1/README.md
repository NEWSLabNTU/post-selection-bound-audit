# Selector 原型方案与本地数据划分审计

本包只有方案和只读核查工具，不启动 selector 训练。请在本地 Ubuntu / PyCharm 的 wayformer 环境运行，那里有原始 DB、已有缓存和 nuPlan 依赖；不需要云端 GPU。

1. 下载 `selector_prototype_v1.zip`，放入 Windows Downloads。
2. 在本地 Ubuntu 终端运行：

```bash
conda activate wayformer
cd /home/thsxw/real-Skillformer-master/real-Skillformer-master
python -m zipfile -e /mnt/c/Users/12254/Downloads/selector_prototype_v1.zip .
python selector_prototype_v1/audit_local_split.py \
  --project . \
  --data-root /home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini \
  --audit diagnostic_level3e_audit_v1_2/audit.json \
  --output diagnostic_split_audit_v1
```

脚本读取你自己的可信 pickle 缓存（不要用于未知来源 pickle）。数据库用 mode=ro/query_only。唯一写入是新 output 目录；已有 output 时拒绝覆盖，请换新目录名。缓存无法读取会记录错误，不会跳过错误后声称数据干净。

3. 复制输出到 Windows Downloads，并上传 `selector_split_audit_v1.json`：

```bash
cp diagnostic_split_audit_v1/split_audit.json \
  /mnt/c/Users/12254/Downloads/selector_split_audit_v1.json
```

主要文件：`prototype_one_page.md` 一页内容规模的原型方案；`split_findings.md` 已完成的证据核查；`audit_local_split.py` 采集本地缺失证据。不会重跑 r=1/r=2，也不会改动已有结果或正式锁定测试集。
