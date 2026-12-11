# R05 A4 专用门禁实现说明

本批仅本地实现、合成测试与复审；不是A4执行授权。新文件为 tools/formal_calibration_run_v1.py、test_calibration_fixtures_v1.py、test_formal_calibration_gate_v1.py。R03十三个v3、R06十个v2及更早版本均不修改。

入口单独要求 policy.calibration_pilot.authorized=true、purpose=A4_calibration_only，并绑定这一次请求、七份控制文件、R03代码、R06代码及R05自身的SHA；正式训练或mini工程许可不能代替。请求必须声明not_confirmatory=true。调用者必须给出唯一attempt、唯一输出、明确设备、有限单任务时间与存储上限；GPU查询及任务仍单独批准，无隐式连接、排队、重试或多任务串联。

角色使用R03独立run03冻结及正式D0/V0加载器，只接受D0训练和V0选模。A/B/清单外父日志拒绝。按已批准流程，A4之前K已冻结：核验获批预注册中的FROZEN、实际K_E/K_M/K_N/n_min、依据、冻结说明与证据引用形状。该预注册完整SHA由本次人工执行批准绑定；这里不重新读取K证据或原始输入，也不冒充重新验证K的科学选择。实际K冻结仍由用户另行审阅真实输出决定，当前测试中的冻结值都是临时合成数据。

允许三种独立任务：
- codec-1：seed1，明确1–400个epoch，沿用R06的D0统计、V0重建ADE选模；
- raw：full、raw_waypoint、seed1001、lr3e-4、codec-1身份；
- output_only：full、output_only_frozen_D、同seed/rate，要求新codec完成凭证引用，由已审R06加载门禁继续验证。

两种native任务的updates是本次获批pilot的有限观察时域，明确标为provisional，≥20且可被20整除，沿用R06的20次V0评估、optimizer/scheduler/FLOPs及完整曲线。不要求最终U、最终网格和codec-2先FROZEN，以避免循环前提；不会计算并自动冻结最终U，也不会把pilot计入确认性网格。实际pilot时域、是否足以按既定“最后25%改善小于1%”得到U，须在具体pilot合同和之后证据审阅中处理，不能据门禁通过宣称收敛。

复用R06父监督及完成凭证，最后提交仍由已审accept_candidate完成；失败不重试，后续资产必须核对凭证，外层退出日志仍另验收。初始化和OneCycle剩余默认参数的既有披露继续有效，具体训练批准前展示有效配置，不把本门禁当作默认参数科学冻结。

11项合成测试覆盖三种阶段通过、K和授权/代码哈希/角色/参数/预算拒绝、工程与正式许可不能替代、监督失败无重试/凭证，以及公开codec入口真实子进程合成往返。未运行完整native pilot；数值模型/20步循环证据复用R06测试。Windows使用授权项目下tempfile以支持同目录改名；WSL第一次启动被Wsl/E_ACCESSDENIED拒绝、没有测试结果，原日志和失败记录保留，同范围CPU测试通过自动执行权限审核后继续。没有真实数据、mini、服务器、GPU、依赖安装或外部源码读取。

解释器/版本沿用本批最近R06证据：Windows C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe，Python3.9.13 / numpy2.0.2 / torch2.8.0+cpu，nuplan-devkit、einops未安装；WSL /home/thsxw/miniconda3/envs/wayformer/bin/python，Python3.9.25 / numpy2.0.2 / torch2.7.1+cu118 / nuplan-devkit1.2.2 / einops0.8.2。上服务器前另核对环境版本；不声称5090已兼容。

