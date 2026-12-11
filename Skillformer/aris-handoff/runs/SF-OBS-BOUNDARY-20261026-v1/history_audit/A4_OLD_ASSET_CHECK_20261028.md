# A4：确认性流程是否引用旧资产（本地代码检查）

合同：`SF-OBS-BOUNDARY-20261026-v1`。日期：2026-10-28。依据：用户决定 A4（`AMENDMENT_DECISION_20261028_183320.json`）。

只检查代码和登记文件，不读取任何结果或数据。检查对象是 WSL 项目树中的 `s1`–`s8`、`g1_freeze`，以及 `aris-handoff/implementation/`。

## 1. 已登记的规则（`config/preregistration.json`）
- **第 112 行：** 旧 VAE、场景 checkpoint、`z_stats` 和 cache 的训练用途不明，**不用于确认性实验**，只允许用于探索性或兼容性检查。
- **第 176–197 行：** 确认性实验的解码器（codec）在 D0 的未来轨迹上重新训练，在 V0 上选择；旧 VAE 只用于探索。
- **第 202 行：** 所有归一化统计量只在 D0 上估计；`use_z_norm` 为 False，不使用 z 统计量。

## 2. 代码检查结果
- **正式模块：** `s4_projection/decoder_projection.py`、`s6_training/interface_training.py`、`s6_training/run_control.py`、`s7_native_projection/native_projection.py`、`s8_report/report_interface_boundary.py` 等，**没有任何一行引用旧资产的路径**（`pth/…`、`trajectory_vae`、`z_stats`、旧 `.ckpt`、`vae_weight_path`）。这些文件中的 `frozen_D` 只是一个变体的名字（output_only_frozen_D），指的是冻结的解码器，不是旧 VAE 的权重文件。
- **引用旧 VAE 权重 `pth/trajectory_vae_8d_best.pth` 的只有三个工程检查脚本：**
  - `s4_projection/native_codec_smoke.py:31`
  - `s6_training/native_engineering_sanity.py:106, 113`（同时读取 `config/wayformer.1.json`）
  - `aris-handoff/implementation/chain_sanity/synthetic_chain_sanity.py:95`
  
  它们都是 smoke 或 sanity 检查，符合第 112 行“只允许用于兼容性检查”的规定。它们的产出（如 `s6_engineering_outputs/run_20261027_sanity01/`）都是工程产出，不是确认性结果。

## 3. 结论与后续
- **结论：** 按登记的规则和当前代码，旧资产不进入确认性流程，满足第 6.2 节的要求。
- **防护建议：** 在正式模式的授权门禁中（G1 审计已指出 S6 `mode="formal"` 缺少授权门禁），加一条检查：拒绝加载旧资产，判断依据是 `asset_provenance.json` 中记录的哈希。这条建议放到 G1 之前处理，不在本次审计范围内。
- **仍需在论文中披露：** 继承下来的设计选择（例如 `traj_loss_weight`、VAE 结构、16 位隐变量的划分方式）来自以 mini 训练、按 `val_loss` 选模的旧实验，其中前三次训练在另一台台式机上进行（报告第 9 节）。A1 采纳后，B 不再含 mini 日志，所以这些选择的来源数据与 B 不重叠；这一点以训练代码中的声明为依据，没有原始训练清单作为文件证据。
