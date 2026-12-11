# K选择执行请求V2草案：B1/B2修复后，未完成、不可执行

取代V1草案的读取接线描述；V1原字节保留。合同、预注册、K候选/ARI方案二/seeds0–4/固定seed0/1000轮/n_min=30/含空cell的90%占用/最小候选退路、负载/clock/hold/单次不重试规则全部不改。接口为 k_select_worker/common/gate/runner/remote v2 + k_select_input_stream_v1。正式选择仍由原boundary v6、select v3、math v2与run v6报告收据执行，不自动冻结。

## B1：真实逐父日志catalog

data_artifacts.D0/A.inputs分别绑定SHA固定的角色catalog及完整冻结parent_logs；**这个SHA是catalog，不冒称角色合并manifest**。每条catalog包含parent_log及已验收回执path/SHA。遍历必须正好覆盖全部冻结D0和A，不能缺、多、重复。

逐父日志按回执→inputs_manifest→固定INPUT_SPEC读取。回执必须ENGINEERING_ACCEPTED、角色/父日志/合同一致、numeric_arrays_read_by_receipt=false；manifest路径必须为回执role_output_dir/inputs_manifest.json，SHA从回执取得，且只含该父日志。复用生产read_manifest / load_group / _validated_rows，校验冻结controls、原代码SHA、未来有效性标记、条数、文件名/内容SHA，并核输入文件size/SHA属于回执numeric_artifacts。不同父日志保持各自 runs/<batch>/<parent>/formal_output/<role>，不在服务器合并或复制store。不打开exclusions或targets。总记录上限在打开每父数组前检查。

## B2：worker直接生成逐行A代理判定

取消stored_A_proxy输入。将固定SHA的timeline JSON和matching-rule文档作为明确上传文件；worker经固定SHA adapter v2 prepare_binding只保留冻结A，调用固定filter v4 classify_candidate和原唯一性核对，按实际输入record_id、parent、anchor计算判定。每行原样保留grid、offset、eligible_for_K_occupancy、reason并在report.A_proxy_decisions回传；仅eligible的A输入用于占用。selection.A_filter_provenance绑定逐行判定SHA；runner/gate验回传SHA与原selection/completion绑定。

时间线只来自已批准保存的固定元数据，不是重新读取DB；不扩大到A未来位姿/坐标/targets。若使用原混合角色timeline，JSON包络解析后adapter仅按recording_id选A，非A正文不验证、不保留；这和已审adapter v2语义一致，不能把它写成“从未解析包络”。未来真实上传清单必须具体列出每份timeline来源及SHA，优先使用固定A-only payload；本轮未读取真实timeline或制作真实投影。B数组、目标及未来数据没有读取入口。

## 独立动作与仍未满足事项

upload/read各自用户批准、全锁init/open/唯一runner/先close/验收/record-result；read需同root/spec upload PASS。远端仍仅自己的唯一k_select_*目录，CUDA空/CPU单线程；原负载与1800秒等待、时间和内存、stdin/回传上限、逐上传SHA回读、双侧时间记录不变。候选完成只记K_SELECTION_REQUIRES_USER，actual_K_frozen=false。v0b04收尾前不init/open任何真实条目、不连接服务器。

**non-blocking仅登记、不在此轮实现：**（1）历史首D0输入读取前必须先导入回执并列入catalog；（2）D4真实零缺行证据与boundary v6 schema衔接、真实预算/clock/批准等仍待补齐。全部真实catalog、输入路径/SHA、timeline上传清单、pre-K比较及用户差异决定、资源预算、占用/共存、互斥解除、本轮Claude PASS与逐动作批准当前均不完整。没有真实可执行plan，不用合成值补齐这些缺项。A冻结后按完整规则复筛、不重选K及cell披露义务不变。
