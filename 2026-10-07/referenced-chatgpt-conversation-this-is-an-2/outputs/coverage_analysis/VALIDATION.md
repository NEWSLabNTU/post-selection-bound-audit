# 验证记录

## 复跑后的最终验证

用户批准在bjb2:52950重复训练原selector后，已完成全部50次fit，50/50 fold reproduction gates通过。完整paired分析成功，missing=[]；原摘要point estimates和5000次scene bootstrap CI均复现。

持久化核查：1000条raw rows、1000份score文件、50个checkpoint。scores的argmax、阈值no-op、action index、exact D对应U及J0全部一致。50个checkpoint重放全部1000个scene×seed×arm决策，max score difference=0。原网络/loss/训练段一致，启动时206个既有held-out缓存输入SHA256未变。下游没有训练。

补充诊断：5个重点scene共25次同一Coverage checkpoint的branch置零推理；完整branch分数再次逐值核对。无额外fit，无gated selector实验。

首次启动因独立脚本目录缺PYTHONPATH而在import阶段退出，未发生训练；已修正启动路径并保留失败日志。最终训练及分析exitcode均为0。详细结论见full_report_v1/FINDINGS.md。

以下为复跑前验证历史，其“未运行”的状态已由上述最终验证取代。

2026-10-07 完成：

- 本地与目标服务器各运行 9 个数值/完整性检查，全部通过。覆盖 trim/winsor 边界、配对完整性、重复键/fold 变化/无效 no-op、摘要拒收、bootstrap 可复现性、coverage 动作顺序、pooled beneficial/no-op 分母及真实 aggregate LOFO。
- 用临时合成 rows 与缓存执行完整 CLI 流程，验证排名、稳健统计、top-k、bootstrap、group、policy 和报告输出均可生成。合成数据不作为实验结果交付。
- 对服务器上全部 100 个真实 held-out 184D 缓存，新脚本 36D coverage 与原 v3 `unpack/coverage` 逐值完全一致。仅提取并执行这两个纯计算函数；没有执行原脚本主程序或训练代码。
- 真实 aggregate/cache 分析在服务器成功运行，验证每 fold 20 scenes、共 100 scenes、33624 个 action、protocol/splits/D/X 一致性。真实输出为 `current_report/`，本地副本附于交付包。
- 原 v3 未保存 raw rows。因此未在真实数据上运行逐场景 ΔU、trim/winsor/top-k、scene bootstrap 或所选 swap/no-op 分析；代码已实现，报告按缺失标记，没有补造数据。

最终代码、README、测试及依赖清单位于服务器 `/root/autodl-tmp/coverage_diagnostics_v1`。按用户明确授权上传代码；没有回传研究日志、结果或缓存。原 v3 与研究 workspace 未修改，也未训练模型。
