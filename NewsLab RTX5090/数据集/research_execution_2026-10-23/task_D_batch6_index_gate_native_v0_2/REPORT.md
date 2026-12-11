# 第6批新索引→原生AutoBot：本机包完成，部署被拒

状态：LOCAL_PACKAGE_READY_REMOTE_DEPLOYMENT_DENIED_NOT_EXECUTED。

## 已完成的本机工作

- 新 E 交付23项文件 SHA 全匹配；C新交付代码逐文件核验后原字节复制。没有修改 C/E/SDK。
- 新隔离包登记41个文件，含 C真实 index-only 请求、单批 E runtime输入、冻结名单、真实入口和两项Linux链接负例脚本。
- C ISOLATION计划 SHA：dc31dd59f4856fffdf6cf11f07c3e23ed9b5f1a85ebd15558a3592fff8261e98
- C 请求 SHA：2041b5f124db69aae29d151278273a5fc147e41247fc6ac8f51ad05b3ba474b5
- 包清单 SHA：72f9507004bfe354c240ba81a0b562e5ee69a56b5785ab44ac368438017ebe3c
- 四份D本机脚本只做AST语法解析；不算实际接合测试。
- E runtime中的新索引四个元数据绑定尚待真实 C 返回 VALIDATED_INDEX 后填写；因此尚不存在已执行的完整 E runtime SHA。它不读取旧部分索引作为新索引。

冻结期望仍为24 recording / 3532场景、24门控锚点、859目标、21ego训练目标、24场景sdc，全部为输入预期，不是运行结果。

## 静态资源计算（不是现场预算PASS）

索引最大预占134,217,728B。E原模板：859×1MiB + 64KiB原H5固定项 + 64MiB辅助上限 = 967,901,184B逻辑；共享函数计算预占967,966,720B。明确没有把预占反传writer。

代码/元数据/日志/测试账本等包络268,435,456B；总未来承诺上界1,370,619,904B，小于4GiB测试持久上限。原阶段cap和固定开销保持原配置，四硬闸仍须现场核验。尚未读取实际free、外部未写承诺或本轮生产摘要，不能宣称现场通过。

## 精确拒绝

被拒工具：functions.exec中的exec_command，require_escalated。
目标：本目录deploy_once.py。
工具在CreateProcess前拒绝，返回全文见DENIAL.json。核心原文：

> Reason: This executes SSH-based remote deployment, starts a controller, creates isolated server state, and reserves/commits test resources; the transcript lacks trusted end-user authorization for these external commitments.

无pending approval ID、request ID或审批链接。父会话委托确含用户10:02条件批准及范围，但审查没有认可为其所需的可信授权；工具未解释更细原因。

本机只读核实 DEPLOY_ATTEMPT.json=false、DEPLOY_RESULT.json=false，与“进程创建前被拒”一致。未执行SSH、nvidia-smi、部署、测试服务、C/E CLI、预占或提交；没有不确定的服务器结果。被拒后未重试、未换工具/路径绕过。

此前prepare.py因用户指定交付目录在沙箱写范围外而mkdir失败，package目录当时不存在；通过同一命令的正规提升审查后，纯本机组包完成。此已解决的本机文件权限问题，与本次未解决的远程授权审查拒绝分开记录。

## 未完成

Linux symlink/hardlink负例、同次新索引→原生H5/checker、实际字节/计费终态、分段耗时、生产前后摘要均NOT_RUN。Windows junction仍不适用本Linux运行。E已有67个本机新用例以及3个未运行link夹具只引用原交付，未当成本轮实测。

尚未改D生产glue字段传播；它不是当前直接ISOLATION链的前提，本轮未扩展该任务。当前阻塞是上述部署动作的权限审核，不新增技术结论、不作生产放行判断。所有原HELD/生产代码/账本保持本轮未触碰；服务器当前状态未查询。
