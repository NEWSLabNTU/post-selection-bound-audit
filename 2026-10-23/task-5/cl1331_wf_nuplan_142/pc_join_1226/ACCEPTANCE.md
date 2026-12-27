# Wayformer nuPlan 同进程增补的本机验收计划

仅本目录内存候选。派发 DISPATCH_WF_NUPLAN_JOIN_PC_20261226 第 1 至 3 项。文中代号按派发。运行只用自造三颗、五城、60 日、62 窗。唯一合成批走一次原流程。秘密提交、外部认证、预测核对和旧持久化服务均为替身。无真实输入或权限。源件核对和差异生成见 prepare_sources.py 和 records/source.txt。

|性质|脚本及 SHA-256|正例、预期和依据|只改一个字段的反例及预期|
|---|---|---|---|
|1 原序抽号和校准伪目标|synthetic_join.py 64ab709c68b3cb16c8658136149299813bfbe2008c8a006c9b6771f01bd1bd21|C16 §1、C17 §2–3、C36 _one 与 _calibrated、C61 forced_row。每颗 60 次有池调用各 20 抽，逐抽从正向原生误差推得校准目标，入出同数组同序。首窗中心 −250、真目标 0、供体目标 −500 毫米，最短位移 +125，强制改善 −125，含不动为 0。第四索引校准误差为 0 仍为 −625。两末窗同日独占速度层，开门缺，关门 0。分母与两种支持依次 62、61、60 窗。两项 H′ 贡献之和回 v1，逐颗及共同支持比值乘回原 AM。|替换首个供体编号拒 donor order。仅把目标序列加回首行拒 pseudo only。|
|2 固定原赢家的双向拆分|synthetic_join.py 64ab709c68b3cb16c8658136149299813bfbe2008c8a006c9b6771f01bd1bd21|C16 §2、C17 §4、C18 §5–6、C35 fourth 和 combine、C61 split。06 一处正并列应取槽 1，正常三颗取槽 1、2、3，弃权 None。每窗和三对日均合回两个原方向之和，合并按同日等权，绝对误差至多 1e-9 毫米。每对沿原两版档，加回全体。原索引在原 v2 分配处取得，核日签名与各城全部索引字节，两类带应均可用。|单换名单顺序、改单个换出 ID 均拒 ordered common roster。单改有效位拒 common support。用同长度相邻赢家行替换一行拒 selected order。单改合法范围内一个配对日索引拒 day identity。|
|3 提交先后、旧件不变与失败隔离|synthetic_join.py 64ab709c68b3cb16c8658136149299813bfbe2008c8a006c9b6771f01bd1bd21|C16 末段、C04 所引 after_host22.complete 和 choice.complete、C35 complete、C61 after_primary。提交并确认、预判、原出手、同批供体、旧流程收尾、两项汇总。对本次已得主件、原输入、原输出、原抽号和日索引取前后字节摘要，保持相同。仅以同次内存复用新支检故障，不重调旧生产者。|仅置提交为空，预判不进。仅将授权置假须停止。将任一新增回调换成 ArithmeticError 各一次，另一支结果字节及旧件均保持，出错项 unavailable。仅换成 PermissionError 不吞，后项不进。二次入同一对象拒 already consumed。|

候选 join_pc.py 为 a44187c54d678792514b9aa8e7c8dc1feba4e94e70b849764474b0e0c04d8554。四个接点的字节和原计算依赖在 pins.tsv，摘要 17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019。changes.diff 为 3eec38e4f3a185e34a7bb28229f89a4c24b924a376fbfbe3d5604b05ba6ec390。输出 records/synthetic.txt 独占创建。预列拒绝只用于合成，实际意外按 v4 停报。无第二次评分、原验收重跑或研究判断。
