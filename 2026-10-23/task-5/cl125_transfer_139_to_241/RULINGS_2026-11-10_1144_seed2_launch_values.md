# 用户裁定原文：2026-11-10 11:44（UTC+08:00），种子 2 开跑前的 6 项

- 背景：审查方 11:41 回复列出 6 项倾向（下列为审查方原措辞摘要）；同时 CL125（PROMPT SHA256 ab21656b13f07d407fc02f624212514d47cca697af69199d60ad5dcd744cf89c）已由用户派发。
- 用户原文（逐字）：

`CL125`已派发。这6项全部批准。

- 获批内容（种子 20261007，主机 241）：
  1. D2：各自顺序，data_order_seed = 20261007；报告按 CL110 意见写明三种子改变了哪些随机性。仅当 CL125 第 6 步实测显示随机顺序在 NVMe 上明显拖慢训练时重议。
  2. CPU 数值环境：不固定（null，入口 rev11）；论文披露 241 与 243 的初始权重只在 pos_encoder.pe 上有差异（147/2,688 个元素，最大 1.43e-6）。
  3. GPU：241 GPU1（00000000:04:00.0），启动时复查空闲；种子 3 待 GPU0 空闲再议。
  4. 配额 4 GiB（沿用 seed 1）；输出放 241 /home，剩余空间下限按 CL125 给出的依据定。
  5. first_seed_lineage_sha256：开跑前在 243 上对 seed 1 主链 RUN_LINEAGE 只做 sha256sum/stat/wc -l 取快照（不读内容）；依据 RULINGS_2026-10-28_1859.md 第 44 行。
  6. PYTHONHASHSEED = 20261007；run_wait_s 21 天；others_on_card_policy = continue_disclose（沿用 seed 1）。
