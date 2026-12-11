生产恢复审批候选包 v0.1 — 仅本机机械整理，未作放行判断

候选计划文件：MACHINE_PLAN_CANDIDATE.json
完整SHA256：365bdbe5864bdf7e74b8360524224138b5de26ff7ae149a83766190cc1c0738a
其schema明确为 NOT-EXECUTABLE，approved/production_authorized/continuation_authorized等全部false。
PENDING_APPROVAL.json不是有效批准；仅翻转approved不能补齐执行入口和生产绑定。

本次实际完成
- 对297个现有本机文件登记完整SHA和长度。旧v0.27部署索引所列125文件重新比对哈希，无缺失或不同。
- C v1.10.3的18源文件与v0.46实际包18对应文件共36项，逐项同登记完整SHA匹配。
- 复用既有报告/JSON，不执行生产模块、测试或比较器，不重新反序列化真实summary/mapping，不重新读服务器。
- 新建此候选目录；历史文件/代码/账本/H5均未修改。没有SSH、部署、转换、关闭HELD、进程控制或新委派。

原始数值汇集
- 待批第6批：24已提交recordings/3532scenes，只恢复新索引及冻结AutoBot样本门控，不重转。
- 待批第7–20批：436 recordings/49751scenes，保留原批次/recording顺序。
- 第6–20批冻结AutoBot压力样本总计460锚点/14126预期目标/427预期ego训练目标/460预期场景sdc；这些是期望，不是已验收结果。
- 新publication额度：原logical×1.25向4KiB取整，initial=max；436笔reserved合438498009088 B。
- runtime logical67108864 B / reserved67174400 B，每笔initial=max；436笔future29288038400 B。
- 索引上限134217728 B是最大预占，不是payload容量。15笔6–20future2013265920 B。
- 最大publication+runtime同时next预占5082222592 B；不首次启用追加路径。

预算是历史快照，不是实时门控
CL51采集server_ns1792904669691421769，即2026-10-25T05:04:29.691Z（+08为13:04:29.691）。
free8306794704896 B；未写在途9180622848 B（生产1075056640 + 独立隔离8105566208）。
future scenes469799313408 B；future AutoBot15820783616 B；WF0。
完成后free投影7811993985024 B；scene阶段完成投影726642823168 B，对cap900000000000 B。
最大双预占next后free8292531859456 B；scene next投影261925732352 B。
全部四硬拒绝公式保持；没有把“预算历史算得过”写成当前放行。完成占用、未写在途、4TB缓冲分开；已有写入不重复扣。
CL51空strata输入返回的pointestimate0不能解释为未来0占用，本包将该独立点估计留null。

不能从现有证据填成最终执行的字段
- D0.46 production_cli.py94–104要求生产起点index==1（0002）；completed_batch_proof.py7–12只支持已完成首批。它不是可直接从0007开始的恢复入口。
- 没有连接好的 index6-only→gate6-only→7–20 orchestration；C index-only CLI本身存在并支持精确旧HELD绑定。
- 新生产部署根、输出根、index-only请求及SHA、gate-only请求、最终可执行plan/hash、最终启动命令、生产revalidation registry均null。
- 正常新runtime收尾与指定历史index关闭需分别绑定待批范围；现有旧D批准接口close_held要求false，不自行改变其语义。
- index token历史writer身份已找到：2265273/start631826320；当前退出和残留稳定证明、当前服务/预算/未结集合尚未查询。
- 首rec213来源风险接受、顺序输入影响仍开放。其余证据保存边界见MISSING_ITEMS.json；未以推断填值。

证据限定
- v0.46实际两rec152场景完成、runtime close和publication commit后才下一笔；151对rawSHA仍全部不同，不是全等PASS。
- v0.47全151对结构内容相等、六类字典顺序差异；尚不能声称预处理一致。
- CL51 A明确AutoBot用unitraj_cu128真实E writer，无C RuntimeGuard/no-detach/audit hook；不是内存比较外壳。
- CL51b项2是共享真实writer层不足4096的拒绝，不是CLI欠额；其零字节commit仅隔离夹具终态。
- 项5是验收记录路径解析器拒旧路径，不是完整训练消费链重测。
- 项6是原执行证据，未在本机重新反序列化。原token不是新revalidation提交；隔离approved:true不能给生产权限。
- 首213只有v0.33退出后基线与当前核验；其余23rec3319场景已有原树摘要约束。详见SOURCE_213_RISK.md，未代用户接受风险。

文件用途
MACHINE_PLAN_CANDIDATE.json：待批范围、顺序、绑定及空缺，不可执行。
PENDING_APPROVAL.json：无效待批模板，所有授权false。
SOURCE_SHA256_MANIFEST.json：297本机原始文件完整SHA。
CODE_CONFIG_ENVIRONMENT_BINDINGS.json：实际代码/配置/解释器/调用路径绑定。
FROZEN_BATCH_BINDINGS.json：批6–20冻结样本/名单逐批哈希。
CAPACITY_BY_RECORDING.json：436笔提升25%的逐recording准确额度。
BUDGET_RECOMPUTATION.json：历史输入、公式、可复算结果，不执行代码。
HEADROOM_TABLE.json：125历史条目与5新路径隔离条目，实际/预占/最大/已记录峰值；未知不估算。
EVIDENCE_INDEX.json：有限验收证据和原文范围。
SOURCE_213_RISK.md：待接受来源边界。
STARTUP_CHECKLIST.json：未来另批启动前需新取得的只读证据。
START_COMMAND_CANDIDATE.txt：存在的CLI语法和未填占位；未生成可运行恢复命令。
MISSING_ITEMS.json：12项字段/证据限制。
FILES_SHA256.json：新包文件清单（不自包含）。
HANDOFF.json：交接及清单哈希。

本包没有给建议放行或总体PASS。下一决定归父会话/用户；本任务到此范围停止。
