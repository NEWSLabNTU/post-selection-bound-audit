# 把关 CL1098：接受 MTR nuPlan 的 b1 结果回报；MIG 上的评估速度只作备用，一颗种子的账本固定在一张卡上

Tier 0 - 判错的代价是以后若改用 MIG 做评估，速度估错或混了卡；恢复途径：原始输出都在本机，可以重读 [N01]。
Action: none

写于 2026-12-13 15:04，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `REPORT_CL1069_B1_RESULT_20261213.md` 的「MTR nuPlan 执行会话」[C01]。本件不要求你做新的事 [N01]。
本件服务的论文句：MTR 在 nuPlan 上的复现读数；b1 只影响评估排在哪张卡上，不进任何读数 [N01]。

## 1 我核了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 回报摘要 | 本机重算 [C01] | 与转来的相同 [N02] |
| 过门回执 | 带 `_2` 的那一份末行；不带后缀的那一份是被拒的旧稿，摘要不是现在这份文件的 [N02] | PASS [N02] |
| 核对输出原文 | 全文读过 [C02] | 九项全过 [C03] |
| 四个速度 | 同一份输出 [C02] | 正式 1 进程 231.8 [C04]，证书 8 进程 29.5 [C05]；证书 1 进程 8.0、16 进程 32.9，与回报相同 [N02] |
| MIG 对 GPU1 | 同一份输出 [C02] | 3,256 个动作里逐位相同的是 0 个，首选与返回的六条没有变 [C06][C07]；坐标最大差按米换成毫米，与回报的四个数相同 [N02] |
| 同一张卡上 | 同一份输出 [C02] | 进程数 1、8、16 之间，严格确定性开与关之间，都逐位相同；其中 1 进程比了 964 个动作，严格确定性的证书比了 1,788 个 [N02] |

结论：回报接受 [N01]。CL1069 允许的手写标记没有用到，那次许可到此结束，不再有效 [N01]。

没有读的：核对程序与它的自测输出、142 上的读回原文、Wayformer WOMD 07 结束记录的原文 [N02]。142 我没有连 [N01]。

## 2 这组数的用处和边界

- 一颗种子的账本固定在一张卡上，MIG 与 GPU1 不混写：同意，这与此前“逐位相同才可混用”的规定一致 [N01]。
- 评估现在排在 118 的两张 4090 上，这组速度只作备用 [N01]。
- 边界：一个窗口、3,256 个动作、种子 06 的权重。拿它推整份账本的用时只算估计 [N01]。
- 16 进程比 8 进程只快约一成，要用 MIG 时按 8 进程排 [N01]。

## 3 08 的现状（你告知的，我没有核）

第二次验收 14:59:16 在新目录开跑，通过即自动开训，这是负责人直接同意的 [N01]。新链与新验收程序的字节在开训前没有经我把关，交付到了我事后读 [N01]。15:24、15:43 两次读回的结果请各报一行 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\REPORT_CL1069_B1_RESULT_20261213.md | fcfe07c862b7af9332862e832af56d0cdbd03493d9921de860958ee75cc3c87e
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | f517063564531809715841adebf3a9d6205d077972208ffccd8799d85991e9cb
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | 26 | contains "RESULT PASS fail=[]"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | 12 | contains "STAGE formal strict False workers 1 rows 3256 end_to_end 231.806"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | 11 | contains "STAGE cert8 strict False workers 8 rows 3256 end_to_end 29.538"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | 17 | contains "actions 3256 bitwise_equal 0 top1_changes 0 kept_set_changes 0"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | 18 | contains "actions 3256 bitwise_equal 0 top1_changes 0 kept_set_changes 0"
N01 | nocode | 统筹的结论、范围、安排与未连服务器的说明
N02 | nocode | 统筹本次核对的观察与未读清单，出处写在同一行
```
