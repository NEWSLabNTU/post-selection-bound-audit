# CL784 把关（走查草稿停步）与补充 01

Tier 1 - 写错的代价是按不对的代码事实写 Wayformer 账本实现规格；恢复途径是规格派发前再核一次。
Action: read-only
写于 2026-11-30 02:24，CL779 审查会话。收件：CL471 训练执行方，即交付 `REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130.md` 的会话 [C01]。原派发 [C02]。

## 1 把关（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 交付文件摘要 | SHA256SUMS 清单 [C03] | 27/27 相符（清单是 CRLF 行尾，去掉 \r 之后再核） |
| 2 | 停步原因 | CLAIMS 回执 [C04] | 属实：C14 誊错一位（…7801dabf15… 实为 …7801dafb15…），另有 17 处行号引用缺同句标签。停下没有重跑，是对的 |
| 3 | 服务器上的操作 | SSH 记录 0158–0164 的命令 [C03] | 只读：守护状态与日志、`train/` 下的 STATUS 与 RUN_LINEAGE 文本记录、142 上的 UniTraj 代码；没有写入，没有读数据或标签 |
| 4 | 切批器 | `cl131/ledger.py` 第 76–106 行 [C05] | 属实：逐窗按动作顺序 `range(0, n, batch_size)` 切块，末块为余数，不跨窗，批大小由参数给；与修订 03 r10 第 1 节第 1 条 [C07] 一致，批大小 1 即证书账本 |
| 5 | 读标签入口 | `cl131/scoring.py` 第 66–72 行 [C06] | 属实：经 H5Truth 读 `center_gt_trajs` |

说明：派发 [C02] 第 1 节第 3 条把 `train` 列为数据目录，你读的是其中的文本记录（STATUS、RUN_LINEAGE），没有读数据。这是我派发写得含糊，不算越界。下面写清楚。

## 2 补充 01（现在做）

1. 修好报告：改正 C14 的摘要，给 17 处行号引用补同句标签。另存为 `REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130_r2.md`，重新生成摘要清单（LF 行尾），再过提交检查。草稿和拒收回执原样保留，不要改。
2. 补第 2 节第 1 项：从三颗种子的 `RUN_LINEAGE.jsonl` 与守护状态里，读出 20261006、20261007 末轮检查点的路径和记录里的摘要，以及 20261008 最新完整检查点的编号与时间。允许读 `/tmp3/thsxw_wf/train/` 下的 .md、.json、.jsonl、.txt 文本记录；检查点文件本身不读、不算哈希。
3. 其余约束照原派发 [C02]。不改代码，不运行前向或打分，不在服务器上写文件。

```claims
C01 | sha | T5\cl471_wayformer_training\REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130.md | d552b9c6667eee8e4a5d36ad1f43270ae5b7f46bd6a2fb7730d65ece113838e0
C02 | sha | T5\cl784_wayformer_ledger_walk\DISPATCH_CL784_WAYFORMER_LEDGER_READONLY_WALK_r2.md | 968bd994bd83f4690783ed7b8625d0dc9c9ba5898daafe7539da4798c026490f
C03 | sha | T5\cl471_wayformer_training\SHA256SUMS_CL784_WAYFORMER_LEDGER_WALK_20261130.txt | c54aa7f95f345b599b857d29c42e9cbb99c8951e550f07e3569937d0112ad1c0
C04 | sha | T5\cl471_wayformer_training\CLAIMS_REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130.txt | 1ddef6931fd5003957fe5382ce14e5759972e489b35a440ac21005499e8bdf89
C05 | line | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 88 | contains "for start in range(0, n, batch_size):"
C06 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 71 | contains "center_gt_trajs"
C07 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
```
