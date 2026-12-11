# P2：原直接轨迹 Wayformer 的接口核验包

2026-09-30。独立模块 `transfer_pilots_p2_v1`，不覆盖 P1 的
`transfer_pilots_v1`、源码项目、权重或已完成结果。模型保持 frozen。
统计设计和场景面板仍沿用原 oracle transfer 协议，见 DESIGN.md。

## 公共源码核验发现

已阅读用户 GitHub 仓库的实际模型、配置、预处理、decoder、训练和评价源码。
模型文件页面记录的最后代码提交为 `482620bd981e844e9570887049a9606519f6b644`。
公开代码不能认证本地代码/权重，必须保留本地 strict load 与 native probe。

- 原生 `model.predict(mappings,device,num_query=-1,...)` 要求显式正数
  `num_query`。它通过模型 score 的 topk 选轨迹，返回 `[B,num_query,T,5]`。
  因此旧通用调用遗漏 num_query 会触发断言。本包支持显式 predict_kwargs。
- `num_query=1` 保持共同最高 score 单轨迹 XY ADE 目标。训练 `forward`
  读取未来 labels 进行监督，不可用来代替无 labels 的预测接口。
- 新 `top_score_singleton_xy` contract 严格要求调用 kwargs 为
  `{"num_query":1}` 和输出 `[1,1,30,D]`，只取 `[:,0,:,:2]`。它不是从 shape
  自动推断最高 score；本地源码核验后才允许 contract_verified=true。
- 原 `eval.py` 调用 `evaluate_model(k=6)`。源码的 get_minADE_k/get_minFDE_k
  对这六条轨迹取误差最小值。因此 README 的 0.3892 是 minADE 记录，不能
  当作本 pilot 的最高 score 单轨迹 ADE baseline，也不能据此声称 matched accuracy。
- 原候选过滤：三类交通参与者、100-track cap、历史首末 timestamp 筛选。
  历史最小距离排序与当前已提取池的规则基本对应。
- 原 NUM_AGENTS=19 截断邻车，然后拼 ego，总计20行。本 pilot 沿用共同
  K=18邻车加ego=19行，是共同预算干预；不声称复现原20行 baseline。
- 公开配置为历史2秒20帧、未来3秒30帧、16模式、ego heading转正Y方向。
  checkpoint配置、真实输出和本地 collect_future 必须在 probe 中再核验。
- `version_n` 是 TensorBoard训练运行编号；每运行保存 top1 val_loss 和 last。
  权重被 gitignore，GitHub 无法决定本机版本数量。prepare_probe 只扫描显式
  指定的本地项目，唯一运行时按 README 的 last.ckpt 选候选；多运行则停止。
  负 val_loss 包含不同损失项，不能解释成负 ADE 或与 SkillFormer loss 比大小。

来源：

- https://github.com/YatmingLuk/Wayformer-NuPlan-Reproduction
- https://github.com/YatmingLuk/Wayformer-NuPlan-Reproduction/blob/main/Wayformer/wayformer.py
- https://github.com/YatmingLuk/Wayformer-NuPlan-Reproduction/blob/main/Wayformer/utils.py
- https://github.com/YatmingLuk/Wayformer-NuPlan-Reproduction/blob/main/Wayformer/wf_dataset.py
- https://github.com/YatmingLuk/Wayformer-NuPlan-Reproduction/blob/main/Wayformer/wayformer_config.py
- https://github.com/YatmingLuk/Wayformer-NuPlan-Reproduction/blob/main/train_wf.py
- https://github.com/YatmingLuk/Wayformer-NuPlan-Reproduction/blob/main/eval.py

## 当前执行顺序（本地 PyCharm Ubuntu 终端）

```bash
conda activate wayformer
cd /home/thsxw/real-Skillformer-master/real-Skillformer-master
python -m zipfile -e /mnt/c/Users/12254/Downloads/transfer_pilots_p2_v1.zip .

python -m transfer_pilots_p2_v1.prepare_probe \
  --root "/home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master" \
  --output diagnostic_transfer_setup_v1/p2_preflight_v1

python -u -m transfer_pilots_p2_v1 probe-direct \
  --spec diagnostic_transfer_setup_v1/p2_preflight_v1/direct_spec.json \
  --panel diagnostic_transfer_panel_v1/panel.json \
  --pools diagnostic_pools_val_v1 \
  --device cuda:0 \
  --output diagnostic_transfer_setup_v1/p2_preflight_v1/direct_probe.json
```

preflight 不导入 torch、不加载权重、不做推理。它列出本项目实际 version、
checkpoint SHA256；只要有多个运行/多个 last候选就停止，不按 gain 选权重。
重复相同命令会复用相同配置；文件内容不同则停止并保留已有文件。

probe 仅对同一50场景面板的首场景做一次 native forward；没有 labels 输入。
保存本地 checkpoint/config、真实输出、predict/decoder/evaluate_model、
collect_agents/collect_future 源码、调用kwargs与sha。成功并不自动认证协议。
请审核 preflight.json 与 direct_probe.json 后再启用正式推理。

## 后续正式调用约束

本地审核确认后，在独立P2配置中设置 enabled=true、contract_verified=true，
output_contract=top_score_singleton_xy、trajectory_path=[]、xy_channels=真实D。
predict_kwargs固定为 {"num_query":1}。

正式运行使用新结果目录，例如 diagnostic_transfer_p2_runs_v1。v3仍从原
diagnostic_r1_val_v1严格复用完整矩阵并少量重放；direct才做23,094次完整单替换。
不要把这个新包重新写入原P1目录；不同包的代码哈希不会强行视为相同。
旧P1结果/manifest保留，旧包仍可继续汇总。

## 验证边界

新增单元测试检查调用签名、kwargs传递、最高score singleton形状、有限值，
并保留原矩阵对齐、来源完整性和统计测试。本开发环境没有真实本地权重或
PyTorch GPU；真实接口验证由上述本地 native probe 完成，不能用单元测试代替。
