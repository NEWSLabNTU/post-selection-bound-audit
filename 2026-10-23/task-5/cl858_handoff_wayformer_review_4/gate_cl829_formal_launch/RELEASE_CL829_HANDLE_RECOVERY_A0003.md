# CL829 句柄生命周期修复及 a0003 接续放行
Tier 2 - 错误会损失正式训练或改变读取语义；以旧包、冻结输入和失败原件恢复。
Action: launch T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\start_20261006_memory_candidate.sh

接受实际差异。按绑定安装入口完成三颗现场轻量解析后，直接启动首颗a0003，无需再次批准。适用research-core、CL635现行纪律及v5。不重跑S1，不追加测试、基准或防护代码。[C01][C02][C03][N01]

## 指定运行与范围

首颗20261006指定a0003，完整重新训练40轮；a0001、a0002及失败前缀保留，不按曲线选择、不扣除未完成轮数、不称checkpoint恢复。后两颗仍a0001，使用本次reader绑定配置；前颗正常终态及原发布链齐全后沿用串行接续授权。[C01][N01]

a0002退出1、5739个完成微批及无checkpoint/request/ack有返回原件支持。Killed的内核原因未证实；本次只接受具体句柄生命周期修复，不宣称OOM确诊或保证解决全部资源问题。[C01][N01]

## WALK：实际差异

候选reader全文、native open和物化消费者已读：文件切换时close旧句柄并clear，随后原open及group[name][()]物化不变，物理身份、形状、值与次序处理不变。[C01][C04]

特别核对了native _get_file的lru_cache：它仍持有已关闭的Python对象，不能泛称所有缓存清空。当前冻结生成按root分组，100个root文件各异；SequentialSampler、8 workers及persistent_workers=False不变。每worker本轮索引向前、下轮重建，所以当前用法不会重取已关闭的旧文件。这个结论不扩展为任意文件重访的通用实现；不为未采用的模式增加代码。[C01][C04][C05][C06][N01]

独立核对35份清单、22份包载荷和3份嵌入载荷；三颗逐叶差异重放后与候选整文一致（9/3/3项）。100个root路径唯一，train_shuffle为false。17个入口模块仅reader不同，其余16个字节一致。生成器、安装/启动全文及只读时钟适配差异已读。[C01][N01]

执行链：install_memory_candidates.sh写新控制载荷，安装器安装22文件并完成三颗轻量解析，随后start_20261006_memory_candidate.sh新鲜环境启动a0003。吞吐使用本次read_memory_throughput_20261203.py；其变化仅为身份断言。现场解析失败按具体原因处理，不写成启动成功；被绑定字节需改变时只交实际差异。[C01][C02][C03][C07][N01]

## EVIDENCE与工期

保留失败原件及摘要。回传真实解析、新运行自身身份/配置/入口/GPU绑定与首个微批和更新；沿用逐轮原件及PC回执。旧EVO迁移及200文件验收继续有效，不重新搬数据。[C01][N01]

旧2048前缀保留为历史观测；新正式训练自然记录更新完整首轮、归档和总工期，计入本次失败与接续已耗时间。PC容量安排沿用前次接受，不新增17.82分钟单轮停步线。[C01][N01]

关闭：故障返回原件与摘要、reader/native open/物化消费者、次序生成与worker生命周期、配置差异、生成器/载荷/安装/启动/吞吐及观察器差异。未观测：内核归因、a0003目标执行、完整轮资源行为。不变第三方库内部继承旧审查。本次不产生科研结论。[C01][N01]

## 访问范围

模型、环境、冻结成员/次序、PC接收目录和运行时范围继承原放行；本次在原任务根内新增安装、runner及a0003原件，EVO输入只读。[C01][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\
READ | 241 | /home/thsxw/mtr_formal_241
WRITE | 241 | /home/thsxw/mtr_formal_241
READ | 241 | /mnt/evo/thsxw/mtr_formal_241_evo_20261202/products
NOWRITE | 241 | /mnt/evo/thsxw/mtr_formal_241_evo_20261202/products
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\install_memory_candidates.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\install_memory_recovery_20261203.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\start_20261006_memory_candidate.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\read_memory_throughput_20261203.py
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\REVIEW_REQUEST_CL829_HANDLE_RECOVERY_A0003.md | a7b2016cea2920ab8bf6616411df46b08136aec60c0d34d89e31fb706c9ce43e
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\install_memory_candidates.sh | f232edcfc695a6acaae4de046d637b2d79d5e5325b41a68130cf47a2a6cc08b4
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\start_20261006_memory_candidate.sh | 5fe5096dfbba35eb06eab509efb6b5aa5e60c90e42c14cbc06046921f5dc2d1e
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\candidates\entry_evo\mtr_ordered_data.py | b1782431fa7a9cdbb224ec60a92b7e12fd05bad9a72fb045fe3dbfaae4fb5830
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\reference_order.py | 6f9af198d47e779c835e5c9d24c0423ee4685836a9168d049e9d68c6c51f8eee
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\build_membership.py | 05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665
C07 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\read_memory_throughput_20261203.py | 2a4d71914af6fce1c9976a9e50a687de952132847eac6919696a0742da99efcc
N01 | nocode | Review disposition, scoped inference, inherited authorization and future instructions; no claim of unobserved execution or diagnosed OOM.
```
