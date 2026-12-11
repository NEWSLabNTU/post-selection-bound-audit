# 后续最小 Linux 正向接合的现有接口/输入事实（未授权、未执行）

1. D实际入口为 `python -B <deployed D>/production_cli.py run --plan <final-plan> --plan-sha256 <full SHA> --approval <external-approval> --approval-sha256 <full SHA>`。目前本机候选output_namespace=null、run_id占位；不存在本轮部署路径及有效批准，不能原样执行。
2. 该入口固定完成前缀1–5、恢复6、续批7–20。`validate` 调 `recovery_glue.validate_inputs`，检查本次新增五个证据索引、formal A/名单/样本、14个runtime表。实际部署时必须按SHA定位证据副本并绑定新完整计划，不把本机盘符路径声称为服务器现存路径。
3. 准入需原v1.2 scheduler配置/endpoint、旧1GiB精确HELD绑定、只允许该旧HELD的真实静止状态及四预算闸。现有新索引HELD若未关闭仍应拒绝；入口无关闭能力，本轮未调用服务、未更新状态。
4. C实际调用：`index_only_entry.py --request <request> --request-sha256 <SHA>`。D `prepare_index_spec` 传同一总plan+external_approval、batch6/index_only、admission、24rec/3532来源、registry、code_sha256、index最大128MiB；`call_index_cli` 执行该程序。新结果必须COMMITTED且0新原场景预占，经 `resolve_validated_index` 核新路径/manifest/hash，再进入gate。旧部分index不得替代。
5. E实际调用：D `e_writer_adapter.run_writer`→`prepare_writer`→既有 `run_dynamic_autobot_sample.py` 的真实CLI。输入含第6批冻结样本、A、模型配置、真实新index/scene_manifest/conversion_binding/mapping、同一总plan+approval+admission、operation/tag；解释器为已绑定unitraj_cu128，非C recording守卫或内存比较外壳。本轮未执行原生H5。
6. gate6 PASS且全部回执绑定相等后，原循环通过 `c_dispatch_adapter.py`→C `recording_dispatcher.py` 执行0007–0020；每笔runtime/publish生命周期和两笔终态要求沿用原代码。输入为14个runtime_cbound表、冻结A身份、同一总plan/approval、预算与read-only maps/font契约。没有重转首批或第6批的分支。
7. 现有C固定恢复入口只接受PRODUCTION模式的外部批准；D隔离合成批准不能直接穿透真实C恢复入口。E真实生产校验也要求正式模式和已登记formal_plan。此处是现有契约事实；新的Linux正向隔离运行如何获得相应受限合法输入须由父会话决定，不能把本轮合成approved:true拿去运行，也不能绕过白名单。此前C/E局部或普通原生测试不能冒充本恢复总链已验收。
8. 仍缺生产registry与213来源风险的外部决定、唯一新部署/run/output绑定、对应最终SHA批准及现场资源/服务/未结检查；输入顺序对最终预处理的影响仍按原报告未解决。上述是输入清单，不是执行授权或放行建议。
