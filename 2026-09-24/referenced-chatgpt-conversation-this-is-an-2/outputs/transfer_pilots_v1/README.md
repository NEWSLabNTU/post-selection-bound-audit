# 共享面板 Oracle Transfer Pilots v1

本包加入独立目录 `transfer_pilots_v1/`。不覆盖原 `diagnostics/` 或模型/训练代码。
只做 frozen inference。设计和公式见 [DESIGN.md](DESIGN.md)。

两个 pilot：P1 SkillFormer v3↔v2（v1 可选）；P2 SkillFormer v3↔原 direct Wayformer。
第二个 pilot 的 normalized G1 是附属描述，不是 latent mechanism 的因果检验。

## 当前已知事实与核查限制

- 已确认现有 `Real-Skillformer-Master/Wayformer/wayformer.py` 是 skill+VAE 单轨迹实现。
  不能因为类名叫 `WayformerPL` 就把它当直接轨迹模型。
- 旧清单列出的 v3、v2、v1 权重路径由配置生成器使用。v1 的文件名确实为
  `epoce=0-val_loss=0.0618.ckpt`。它默认不启用，兼容性必须 strict 验证。
- 本开发环境无法读取用户 WSL 实例，也没有 PyTorch/真实权重；真实 checkpoint
  加载和 GPU 前向尚未在交付环境执行。已核验备份里的真实 pool/recording panel；
  纯算法和完整性逻辑由测试验证。单元测试不代表实验已得到结果。
- P2 必须指定原 direct 项目的源码及其对应 checkpoint。公开
  [Wayformer-NuPlan-Reproduction README](https://github.com/YatmingLuk/Wayformer-NuPlan-Reproduction)
  记录了最高 score 选轨迹，但本机未取得 direct 源码和本地权重来认证 predict 接口。
  因此提供 native probe 和显式 output contract；不猜 tuple 布局，不跳过 state keys。

## 1. 放入原 SkillFormer 根目录，先进行只读核查

以下命令在**本地 PyCharm 的 Ubuntu 终端**执行，使用现有 `wayformer` 环境。
下载 ZIP 后可以直接解压到项目根目录，无需先解压再上传服务器。

```bash
conda activate wayformer
cd /home/thsxw/real-Skillformer-master/real-Skillformer-master
python -m zipfile -e /mnt/c/Users/12254/Downloads/transfer_pilots_v1.zip .

python -m transfer_pilots_v1 inventory \
  --project . \
  --search-roots "/home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master" \
  --output diagnostic_transfer_setup_v1/checkpoint_inventory.json

python -m transfer_pilots_v1 configure \
  --project . \
  --output diagnostic_transfer_setup_v1/models.json
```

这一步只查找 `.ckpt`、源代码和必需资产，**不加载权重、不运行 GPU**。
若查找根目录不存在，inventory 会公开记录该情况；可改成真实 direct 项目路径再查。
`models.json` 中 v3/v2 只有在确切权重及初始化资产存在时启用；v1/direct 默认关闭。
configure 不覆盖已有 models.json，保留人工修正。未启用模型不能被 run 偷偷跳过。

## 2. 固定共同 50 场景面板

```bash
python -m transfer_pilots_v1 panel \
  --pools diagnostic_pools_val_v1 \
  --groups-audit diagnostic_level3e_audit_v1_2/audit.json \
  --size 50 --seed 20260930 \
  --output diagnostic_transfer_panel_v1
```

已有 `diagnostic_level3e_audit_v1/audit.json` 也可用，只要保留完整 `scene_log_mapping`
和独立时间锚。本包从 `logfile` 重新合并 recording，不使用旧 49 个 segment group。
`scene_token` 的 seed timestamp 与真实 iteration anchor 有约 3 秒偏移；本包比较保存的
`timestamp_us`，避免重复此前错误。**不需要再次扫描原始 DB，也不需要重新提取池。**

生成 `panel.json`、`panel.csv`、`scene_ids.json`。应显示 50 场景、40/40 recording
（以真实本地输入统计为准）及每个新模型所需的 `Exact r=1 swap budget`。
没有读 J0/G1，没有模型前向。面板固定后所有模型都用它。

## 3. P1：先跑两个已存在的 SkillFormer checkpoint

先核对 models.json 的 `enabled`、完整 checkpoint 路径和 v3 `reuse_results` 路径。
复用旧结果严格比较权重/hash/完整原代码 inventory，并重放少量动作。如果提示代码
或初始化参数不同，需查明原因；不要绕过检查。若决定按当前兼容源码重新计算 v3，
把它的 `reuse_results` 改成 `null`，用一个新的结果目录。只计算面板内 50 场景。

```bash
python -u -m transfer_pilots_v1 run \
  --config diagnostic_transfer_setup_v1/models.json \
  --panel diagnostic_transfer_panel_v1/panel.json \
  --pools diagnostic_pools_val_v1 \
  --models skillformer_v3 skillformer_v2 \
  --device cuda:0 \
  --output diagnostic_transfer_runs_v1

python -m transfer_pilots_v1 summarize \
  --panel diagnostic_transfer_panel_v1/panel.json \
  --pools diagnostic_pools_val_v1 \
  --results diagnostic_transfer_runs_v1 \
  --models skillformer_v3 skillformer_v2 \
  --bootstrap 2000 \
  --output diagnostic_transfer_p1_tables_v1
```

源模型之间的迁移只读取保存的完整矩阵；不按方向重新做推理。模型在独立 Python
子进程中逐个加载，防止不同项目同名 `Wayformer` 包串用。每行日志显示正在跑哪个
scene 的多少行；`complete` 表示结果和矩阵已保存。Ctrl+C 后相同命令可跳过完整场景；
未完整的单个场景从头计算。不提供场景内中途恢复。

**不要为了并行而在同一张卡同时启动两个模型。** 两个 pilot 共享结果基础设施，
按场景/模型复用即可。需要服务器时复制包、pools、group audit、权重、源码、VAE 和
z_stats 到服务器，在服务器运行 configure/panel，重新生成该设备的结果目录。
真正长任务可放在已有 tmux/screen 会话中；关闭远端实例会停止计算。

v1 作为附加检查：确认文件/strict compatibility 后将其 `enabled` 改为 true，再跑
`--models skillformer_v1` 到同一 runs 目录；单独以 `--models skillformer_v3 skillformer_v1`
汇总到另一表目录。与 v2 是否存在更好结果无关，不能择优删除一个方向。

## 4. P2：先识别 direct 模型原来源，再 probe

从 checkpoint_inventory.json 中找出原 direct 源码项目与正确权重。**不能把 skill
项目里的当前类拿去加载 direct checkpoint。** 在 models.json 的 direct entry 填上
真实 `project_root`、`checkpoint`，先保留 `enabled=false,contract_verified=false`。
把该模型 entry 导出为单独的 spec：

```bash
python - <<'PY'
import json
from pathlib import Path
root=Path('diagnostic_transfer_setup_v1')
cfg=json.loads((root/'models.json').read_text())
spec=next(m for m in cfg['models'] if m['id']=='direct_wayformer')
(root/'direct_spec.json').write_text(json.dumps(spec,indent=2),encoding='utf-8')
PY

python -m transfer_pilots_v1 probe-direct \
  --spec diagnostic_transfer_setup_v1/direct_spec.json \
  --panel diagnostic_transfer_panel_v1/panel.json \
  --pools diagnostic_pools_val_v1 \
  --device cuda:0 \
  --output diagnostic_transfer_setup_v1/direct_probe.json
```

probe 只对固定面板第一场景做一次原生预测，保存输出 shape、结构、调用签名、原生
predict/evaluate 源码、配置与 hash。未来 labels 从预测 mapping 删除。需要 labels
才能选择模式的接口不被接受。probe 失败不自动替换实现。

核验 direct_probe 的坐标、horizon、预算语义和模式选择后，在 models.json 填协议。
以下是**接口声明格式**，不是对尚未见到的 direct 输出的猜测：

| 实际输出 | output_contract | trajectory_path | score_path | xy_channels |
|---|---|---|---|---|
| tensor `[1,30,2]` | `single_xy` | `[]` | 无 | 2 |
| tuple 第 1 项 `[1,M,30,D]`、第 0 项 `[1,M]` 模型分数 | `multimodal_xy` | `[1]` | `[0]` | 真实 D |
| dict 的 traj `[1,M,30,2]` 和 score `[1,M]` | `multimodal_xy` | `["traj"]` | `["score"]` | 2 |

必须确认 `[:2]` 确实是 ego-local x/y。已被原生 predict 选成 single trajectory 的
输出，也必须读源码确认是最高模型 score，而不是最接近 GT 的轨迹。协议通过后将
`enabled=true,contract_verified=true`。`expected_tensor_agents=19` 保持共同输入域。
若 direct 原预处理用了 19 个邻车+ego，本 pilot 的 18 邻车属于共同预算干预，不能
声称复现原 direct baseline；probe 会公开 native NUM_AGENTS 供核查。

```bash
python -u -m transfer_pilots_v1 run \
  --config diagnostic_transfer_setup_v1/models.json \
  --panel diagnostic_transfer_panel_v1/panel.json \
  --pools diagnostic_pools_val_v1 \
  --models direct_wayformer \
  --device cuda:0 \
  --output diagnostic_transfer_runs_v1

python -m transfer_pilots_v1 summarize \
  --panel diagnostic_transfer_panel_v1/panel.json \
  --pools diagnostic_pools_val_v1 \
  --results diagnostic_transfer_runs_v1 \
  --models skillformer_v3 direct_wayformer \
  --bootstrap 2000 \
  --output diagnostic_transfer_p2_tables_v1
```

## 5. 输出与分析目的

| 文件 | 内容 | 与本课题的关系 |
|---|---|---|
| 模型/scene/gains.npz | 完整 D、行列 track tokens | 同一组合在不同模型的效应原始事实 |
| 模型/scene/result.json | baseline、G1、精确枚举数、重复误差、缓存来源 | 前向可核验及可恢复 |
| transfer_per_scene.csv | 各方向 signed T、源动作、random/条件 random、retention | 迁移 scatter 与场景内组合效应对齐 |
| transfer_summary.csv | 各方向均值、比例、总体 Q | 方向矩阵；正向/负向迁移都保留 |
| sensitivity_per_scene.csv | baseline、原 G1、G1/J0、beneficial swap fraction | 精度差异和组成敏感性描述 |
| summary.json | paired recording bootstrap、分层、source-active统计 | 当前固定面板证据与不确定性 |
| figure_data.json | 汇总矩阵及 CSV 索引 | 核心迁移图需要的数据，无虚构效果图 |

优于随机动作与改善 baseline 分开报告。正迁移支持给定模型对的 oracle alignment，
不能直接证明场景因果重要性、skill-latent机制或部署 selector 可学。弱迁移也不等于
selector 不可行。这里不计算 r≥2，不重新训练，不开展更多数据集实验。

## 6. 开发验证

```bash
python -m unittest discover -s transfer_pilots_v1/tests -v
python -m compileall -q transfer_pilots_v1
python -m transfer_pilots_v1 --help
```

测试只用 NumPy/stdlib；真实模型依赖沿用已工作的 PyTorch/Lightning/nuPlan 环境。
runtime strict load、global history flags、output contract 与实际 GPU 重复误差在
正式 worker 中核验，不把 synthetic test 当作真实模型兼容性认证。
