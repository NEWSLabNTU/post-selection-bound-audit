# CL286 P6 与工具历史补证
Tier 1 - 覆盖误判会影响访问裁定；保留缺口并由统筹复核。
Action: none

## 结论及第 0 步
派发与回执一致、C01–C11 全部摘要匹配；原计划要求准备 stderr 与运行 run.log，本派发没有改变该口径。建议 P6 维持 UNKNOWN；工具历史为部分覆盖，不能签成全历史合规。P1–P5 沿用统筹已签收结论。本次没有远端请求或计算重跑。[C01][C02][C03]

## P6 守卫覆盖表
|阶段|入口与生效点|输出去向|本地证据与判定|
|---|---|---|---|
|准备父进程|prepare_remote.main 的 approval 后安装 audit hook，build_full 前生效|prepare_N/stderr.txt|完成后全文件已取回；安装前 imports 不在 hook 时段内|
|准备三个 baseline 子进程|spawn 后 baseline_worker 首先安装 hook；FullRoles 构造后设 h5py.File sentinel|继承准备 stderr.txt|准备日志无拒绝命中，但没有每个子进程独立安装事件记录|
|第一代|p14_entry 调用 runtime.install，hook 与 HDF5/H5Truth sentinel 在 T.main 前安装|cases/N/truth_run_01/run.log，stdout/stderr 合流追加|完整日志缺件；不能用准备 stderr 替代|
|接续及第二代|同一入口重新安装；角色用 spawn|同一个 run.log 追加|未闭合分代时段、子进程覆盖及日志完整性|
|比较|compare.main 安装 hook 后读取比较配置与结果|comparison/prepare_N/stderr.txt|比较的空 stderr 不覆盖实际运行两代|

上述静态定位、进程入口与缺件条件详见 guard_table.json；代码行号及源摘要在 code_locations.json。未新增系统级跟踪条件。[C04][C05]

完整长度/摘要表为 log_coverage_table.md；对应原件字段、worker PID、launch、done、exit 和本地路径在 fetched_logs.json。准备 worker 与比较 worker 的 runner.stderr.txt 覆盖外层 worker；stderr.txt 覆盖其 subprocess.run 的子程序。取回算法读取完整文件并校验摘要，无尾部截取；但没有独立轮换历史证明。16 个已读取日志/元数据文件中未检出 P14_DENIED，所检查完整文本中的拒绝事件数为零；该观察不能代表未取回的运行日志。拒绝应算尝试被挡，不等于成功打开。[C06][C07]

原生 real_HDF5_opens=0 在比较源码中直接写入结果，不能替代运行日志。建议 UNKNOWN 的具体原因是第一代及第二代 run.log 完整覆盖缺失；准备与比较原件已补，不能再笼统写作所有 stderr 都缺失。没有找到证明实际打开真实 H5 的相反证据，不建议 FAIL。[C04][C05][C06]

## 工具审计表
详细逐候选表见 tool_audit_classified.json；原始关联元数据在 tool_audit.json。两表不复制原始载荷、聊天正文或可能受保护的返回正文。[C08][C09]

|范围/动作|证据与分类|约束/影响|
|---|---|---|
|同一线程原分片|精确 source 路径；session_meta id 匹配；行 1–19672；2483 次调用、2482 个同 call_id 返回|缺返回的一项和没有续段指针的其他时间区段保留未知|
|嵌套 functions.exec / 批量命令|记录 nested tool 名称、参数摘要、命令个数、返回行与退出码|不能从文字提及推成实际调用；脚本间接作用未完全透析|
|读取范围候选|逐调用编号与哈希定位，不复制路径载荷|未完成全历史逐裁定的对象范围匹配，UNKNOWN|
|VPN / SSH / retry|实际工具调用与文本提及分开；返回含拒绝或无终态者保留未知|此前 VPN 用户授权不由此次聊天正文重读验证；不能将历史返回中的拒绝字样直接判为本次拒绝|
|resume 与进程操作|历史 N 恢复管辖文本为 CL579d §4、CL579e；本次没有执行|逐调用授权与实际副作用仍待统筹定向复核，不能仅凭退出零判合规 [C08][C09][C13][C14]|
|破坏性关键词|候选保留在分类表；不把脚本源码中的 terminate/rm 等文字等同实际发生|无全历史语义闭合结论|

本次覆盖起点为 source 的 session_meta；连续性证据只到该单一分片的逐行工具记录，没有从会话库探索其他文件。返回配对不代表工具结果内容已获语义验收。退出码提取做了 JSON 转义归一化；旧扫描未识别的返回仍保留旧文件，不改历史判据。[C08][C09][C10]

## 缺件及以后定点条件
已知远端缺件：`/home/thsxw/cl131/cl286_noise_controls_execution/cl579a_p14_n_r2c_01/cases/N/truth_run_01/run.log`。需统筹另行裁定后定点只读取回，并记录字节长度、摘要、来源身份及是否轮换，才能核两代实际日志的完整时段与拒绝对象；本次不发送请求。其他会话分片位置未知，不扩大搜索。[C04][C08]

## 工程偏离、前提和生成
本次曾误写准备代码文件名 p14_prepare.py，返回不存在；随后沿已读取 worker 明确指向的 p14_prepare_remote.py 读取，没有根目录探索。此错误不影响既存运行。两层明确 invocation/fetched 定向列名来自 collect() 的固定生成规则，没有递归搜索。[C05][C06]
inputs.json 记录逐输入路径、字节、摘要；前提为派发、管辖文本、守卫/重定向源码与已取回日志；工具为两个新增本地脚本；背景为统筹有条件接收裁定。每项表格的引用分别绑定相应附件；生成只读取上述原件及 exact session 的工具/关联状态元数据。未读项为聊天正文、保护资料、其他会话分片、完整运行日志；没有把未读项写成不存在。[C01][C11][C10]

## 交付与建议
提交补证并停止，等待统筹复核：P6 UNKNOWN；工具历史覆盖 PARTIAL/UNKNOWN。准备日志缺口已收窄，运行日志及全历史审计仍未闭合。文档门禁只检查引用完整性，不是正式访问放行。[C04][C08][C09]

```claims
C01 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/p6_audit/step0.json | ecec1ad9e2b0140b795b656e5e74f857d50538638376c76c7adeafbd505e8df7
C02 | sha | GATE_CL286_N_FINAL_R1_CONDITIONAL.md | 689373874a2da66ca888a8219455d5e84316297813cef87f99ed4e3ef6c4f2c2
C03 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/ACCEPTANCE_PLAN.json | 743fbb092a0714915519b7412b175bcd1b3eb9707d2715d58105aa35d3f90b4a
C04 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/p6_audit/guard_table.json | 3b845022c38ab33c721879741642bd86551f9f233b68c59150a1a754052b2774
C05 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/p6_audit/code_locations.json | a434b2dfa03fe360b8a09bd5d0fd552c0eeb1aadbbb5cf3c4e1efd36b3777516
C06 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/p6_audit/fetched_logs.json | e5ca7100eba142083768454ac7c858c8241baa5683b380bdf9790d9d2d4df733
C07 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/p6_audit/log_coverage_table.md | be43389e34e8d03044003aee63d9a9bef28d054ebed7b68c5b4ba7b5fb255bff
C08 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/p6_audit/tool_audit.json | 8fd4194a9c3526bcc8bfa89a574172df93575667f1b064ac45f6a0b497167a53
C09 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/p6_audit/tool_audit_classified.json | bcebae240821b62b1834f55e7d1188027bab01df8f7adbe64283f2ae5827e352
C10 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/finish_p6_audit_r1.py | a618f3287579506915c7508797ee31fbe488e8912fd6f0ed1a1b1e42de893613
C11 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/p6_audit/inputs.json | 58842c86b17861289626ea0935e653c2fa1adc31a22f71ee430dea3e2428217d
C12 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/audit_p6_local.py | d193c7e1aadf6c4a7bac17a6fecf07415feab2f1f766066fb00f57a4f6da068e
C13 | sha | cl579d_cl286_n_launch_ruling_v2/LAUNCH_CL286_N_R2C_v2.md | 41fe63d98c2e69a0938c64252ba253a2c8bb14eac3f296cbdcbc41633cbf7d08
C14 | sha | cl579e_cl286_n_longpath/RULING_CL286_N_LONGPATH_RESUME.md | 2446eae915110c0f6be34ffa48cf65a8f659fffc3ae64e2a25a820a3717b1d62
```
