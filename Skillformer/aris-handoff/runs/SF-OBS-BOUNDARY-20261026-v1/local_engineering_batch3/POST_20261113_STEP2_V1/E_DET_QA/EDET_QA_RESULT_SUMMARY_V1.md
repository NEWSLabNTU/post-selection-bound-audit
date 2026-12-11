# 批次 E：E-det（Edet_Qa）结果汇总（2026-11-20）

中文摘要：
- **结论：** 三次运行逐位一致（bitwise），三元组状态 COMPLETE_VALID，并行放行等级 release 1。
  - Q2 可以生成，只能单通道；双通道被拒（"two lanes need an E-det release of 2"）。
  - 这与用户 2026-11-14 的决定（Q2 单通道）一致，不需要新的决定。
- **计算方式：** 本地计算，没有服务器动作。用冻结代码（prepare_step2_v2d 的 _approval、_lock、_segment_histories、_edet_report，以及 edet_triple_state_v1.triple_state，与生成 Q2a 批次时的门检查完全相同）作用在已接受的证据上；工具 E_DET_QA/compute_edet_qa_v1.py（b100e81f…）。
- **证据范围：** E-det 只是确定性与并行放行的工程证据，不进入学习率选择、U 或 B。

## 三次运行
| 运行 | 角色 | 批次 | 训练时间（单调钟） | 最终 checkpoint | 结果 |
|---|---|---|---|---|---|
| edqa_pa | pair_a | b4（两条并行） | 3,527.6 s | 1cfb5d48… | 完成，stage 2 已记录 |
| edqa_pb | pair_b | b4（两条并行） | 3,527.6 s | 1cfb5d48… | 完成，stage 2 已记录 |
| edqa_so | solo | b5（单独） | 1,017.8 s | 1cfb5d48… | 完成 |

- 三次的损失和学习率序列（1–960 步）逐位相同，最终 checkpoint 的 SHA-256 相同。
- 第 960 步的滚动快照（snapshot_rolling.pt）三次不同。按规则这只披露，不是放行条件。

## release 1 的两个原因（报告原文）
1. **"(b) pair throughput is below 1.2 x the single run's"**
   - 两条并行时，两次运行共用 3,526.9 s；单独一次只用 1,013.7 s。
   - 折算并行吞吐只有单独运行的 0.57 倍（门槛 1.2 倍）。在这块共享 GPU 上，两条并行比依次跑慢得多。
2. **"edqa_so: wall-clock and monotonic training durations disagree beyond 2 s + 0.1 %"**
   - 单独运行的墙钟训练时长 1,013.68 s，单调钟 1,017.80 s，差 4.12 s，超过容差 3.02 s。
   - 可能是 241 上运行期间墙钟被校时调整过几秒。这只影响放行等级，不影响有效性（三元组仍为 COMPLETE_VALID）。
   - 调度和截止时间用的是单调钟。

## 文件（SHA-256）
- E_DET_QA/edet_inputs.json 95611305…（两批的 spec 与 result、三次的 request、completion 和返回证据，全部按 SHA 固定）
- E_DET_QA/edet_report.json 6582ede3…
- E_DET_QA/triple_state.json b2627ece…
- E_DET_QA/RESULT.json

## 下一步（未开始）
- Q2a 第一批：链 s2ej、8 行、每行 64,800 秒、单通道。
  - 需要逐动作复审和委托批准。
  - 到期时间须落在约 18 小时的区间内（P2J_SELF_CHECK_V1.md 第 6 节）。
  - 配置里的 edet_inputs 用上面的 edet_inputs.json 内容。
