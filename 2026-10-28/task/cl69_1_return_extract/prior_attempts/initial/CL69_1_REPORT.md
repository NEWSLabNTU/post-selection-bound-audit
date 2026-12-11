# CL69_1_REPORT

状态：EXECUTION_ERROR_STOPPED
提示 SHA256：e8b4f511023fc2263b11c928e6d1acfcc0d745d259f410938a01e95b929120aa
调度脚本 SHA256：992ab31489f5e7327f517d48310ec8d865a11da65f29eba0cf2091a6733c8345

## 输入与环境

五份输入的核验明细及每格运行前后 SHA 见 DISPATCH_LOG.jsonl。
源端传输前核验由父任务的传输记录提供；本报告不把云端到达核验冒称源端核验。
主机：e42f280f073b；WORK：/workspace/scratch/111dd933a388/cl69_1_r2_run。
Python：3.12.14 (main, Aug 25 2026, 14:00:49) [Clang 22.1.3 ]；NumPy：2.3.5。
最大同时运行组合数：1。

## 结果与未决项

已验证完成 8 / 20 格。逐格状态、G1/V1 数字见 SUMMARY.md。
基线复现：REPRODUCED。
本报告不批准统计方法或训练，不从复现结果反推历史环境。
本地回传是否完成由父任务另行核验；本脚本不访问用户电脑。

执行错误：
[
  {
    "observed_at_utc": "2026-10-28T16:32:28+00:00",
    "execution_session": 97954,
    "tool_error": "write_stdin failed: Unknown process id 97954",
    "lock_check_at_utc": "2026-10-28T16:32:56.034973+00:00",
    "dispatcher_lock": "UNHELD",
    "raw_state_sha256": "48f7c1b0e9b0afdde4ab0e87a6e16cca5ae459e162b2dc478b78a7bf2698f598",
    "raw_state_snapshot": "RUN_STATE_AT_INTERRUPTION.json",
    "cause": "UNKNOWN",
    "dispatcher_exit_code": null,
    "inflight_worker_exit_code": null,
    "restarted": false
  }
]


## 中断处置与交付状态

2026-10-28 16:32 UTC 轮询时，执行接口返回 `write_stdin failed: Unknown process id 97954`。随后只读检查确认调度锁未被持有，原状态文件仍停留在第 9 格 RUNNING。没有取得该格或调度器的退出码，也没有该格输出文件。中断原因未知，不归因于用户电脑关机、统计方法或 OOM。

完成并核验 8 格；第 9 格 skew_shared_j0 × 0.0 标为失败／未验证完成，其退出状态未知；后续 11 格未运行。没有重新启动、补跑或更改参数。原状态字节保存在 RUN_STATE_AT_INTERRUPTION.json，现场观测见 INTERRUPTION_EVIDENCE.json。

G1 满足；V1 的 heavy_tail 零效应检查满足；skew 与 sparse 的 V1 未取得结果，因此不能形成整套放行结论。

云端收尾时五份输入 SHA 再核全部匹配。当前未发现已连接的用户电脑，D: 盘回传尚未完成。本次先在对话交付报告及部分结果包，待电脑重新连接再处理本地回传。
