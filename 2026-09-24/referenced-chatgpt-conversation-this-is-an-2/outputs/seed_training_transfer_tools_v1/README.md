# 迁移到有空余GPU的旧4090

目标已核查：RTX4090可用；数据盘44GB空闲；skillformer环境为Python3.9.25、NumPy2.0.2、Torch2.7.1+cu118、Lightning2.6.0，适配本次固定训练协议。

迁移包不包含Val原始数据库、地图文件或旧预测器checkpoint。包含冻结SkillFormer Python代码、VAE/z统计、原始nuPlan SDK、1195个mini样本包、原100场景结果备份。后者只提取面板和候选池，完整备份原样保留。原models配置单独保存作历史来源记录；新的models.json仅绑定训练所需源代码/VAE/z，不声称旧预测器已部署。

## 1. 本地PyCharm终端生成小包

先把 `seed_training_transfer_tools_v1.zip` 保存到Windows Downloads。工具包内含此前原版训练和mini数值核验工具，无需重复下载它们。

```bash
python -m zipfile -e \
  /mnt/c/Users/12254/Downloads/seed_training_transfer_tools_v1.zip \
  /home/thsxw

cd /home/thsxw/seed_training_transfer_tools_v1
python -u seed_training_transfer_v1.py local-package
```

优先从原导出目录 `/home/thsxw/confirmation_assets_export_v1/portable` 取已冻结文件并逐文件核验；若文件夹已删除，则从原1.2GB portable.tar.gz中只读取需要的文件，核验原包SHA256。不会修改源文件。输出：

```
/home/thsxw/seed_training_transfer_v1/training_transfer.tar.gz
/home/thsxw/seed_training_transfer_v1/transfer_receipt.json
```

它们分别是小数据包与传输哈希凭据。local-package会打印实际大小和SHA256。不得只上传数据包而漏掉凭据。现有同名输出时停止，不自动覆盖。

## 2. 本地PyCharm终端上传到旧4090

```bash
scp -P 48329 \
  /mnt/c/Users/12254/Downloads/seed_training_transfer_tools_v1.zip \
  /home/thsxw/seed_training_transfer_v1/training_transfer.tar.gz \
  /home/thsxw/seed_training_transfer_v1/transfer_receipt.json \
  root@connect.bjb1.seetacloud.com:/root/autodl-tmp/
```

不上传完整portable.tar.gz、不上传Val数据库。此次旧服务器的SSH端口为48329。

## 3. 旧4090服务器终端解包、核验、复用现有环境

```bash
cd /root/autodl-tmp

/root/autodl-tmp/envs/skillformer/bin/python -m zipfile -e \
  /root/autodl-tmp/seed_training_transfer_tools_v1.zip .

cd /root/autodl-tmp/seed_training_transfer_tools_v1
/root/autodl-tmp/envs/skillformer/bin/python -u \
  seed_training_transfer_v1.py deploy
```

核验传输包、冻结源/VAE/z及原备份哈希，重新逐样本核验1195个样本，并确认42个mini父日志与100确认父日志零重叠。只创建新目录；旧skillformer-project与历史结果保持原状。若目标目录已存在，工具停止，不自动覆盖。既有同版工具目录可核验复用。

创建 `/root/autodl-tmp/envs/confirmation` 指向现有skillformer环境的目录别名，以兼容此前训练脚本。不是创建/复制新conda环境，不安装新版Torch/CUDA。已有不同confirmation目录时停止。

接着注册随包复制的冻结SDK，只更新nuPlan的editable来源，不安装依赖：

```bash
/root/autodl-tmp/envs/skillformer/bin/python -m pip install \
  --no-deps --no-build-isolation \
  -e /root/autodl-tmp/confirmation_assets_v1/nuplan-devkit

/root/autodl-tmp/envs/skillformer/bin/python - <<'PY'
import sys
import numpy as np
import torch
import pytorch_lightning as pl
import nuplan
print('Python:', sys.version.split()[0])
print('NumPy:', np.__version__)
print('Torch:', torch.__version__)
print('Lightning:', pl.__version__)
print('nuPlan:', list(nuplan.__path__))
print('GPU:', torch.cuda.is_available())
PY
```

nuPlan路径应在confirmation_assets_v1/nuplan-devkit；其余版本保持原值、GPU=True。

## 4. 固定合同和GPU试运行

```bash
cd /root/autodl-tmp
/root/autodl-tmp/envs/confirmation/bin/python -u \
  -m controlled_seed_training_v1 prepare

mkdir -p /root/autodl-tmp/controlled_seed_workspace_v1/logs
nohup /root/autodl-tmp/envs/confirmation/bin/python -u \
  -m controlled_seed_training_v1 smoke \
  > /root/autodl-tmp/controlled_seed_workspace_v1/logs/smoke.log \
  2>&1 < /dev/null &

tail -n 20 /root/autodl-tmp/controlled_seed_workspace_v1/logs/smoke.log
```

准备应输出888/33训练、307/9开发、每seed70轮3920更新。GPU smoke检查梯度、冻结组件、初始seed差异、checkpoint严格加载和恢复下一次更新一致性，并报告耗时估算。只看到后台PID不代表检查通过。

## 5. GPU smoke通过后启动正式训练

```bash
cd /root/autodl-tmp
nohup bash /root/autodl-tmp/controlled_seed_training_v1/run_two_seeds.sh \
  > /root/autodl-tmp/controlled_seed_workspace_v1/logs/training.log \
  2>&1 < /dev/null &
```

两seed都在旧4090顺序运行，最终第70轮checkpoint为主比较，不利用100场景结果选取。进度、断点恢复和完成核验详见随包 `controlled_seed_training_v1/README.md`；研究设计和解释边界见 `controlled_seed_training_v1/DESIGN.md`。

## 本地验证范围

迁移工具使用小型fixture检查轻量文件筛选、签名/哈希串联、路径越界和链接拒绝；原训练工具已有11项CPU协议检查。实际服务器部署、SDK注册、GPU smoke和正式训练由用户终端执行，尚未在这里执行。
