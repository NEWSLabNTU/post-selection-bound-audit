# 第2项A4本地准备交付

新增一个stage入口提供codec-1/raw/output_only三条显式远端命令，以及独立GPU只读probe；原formal_calibration_run_v3、training/plan gate、训练器/加载器均不改。stage入口固定原代码SHA、复用全部原A4边界，增加完整codec过程/同codec/共享U预算与五条件证据位置核对；preflight模式不执行训练或打开数组。三个真实模板K_freeze=None/UNMET，状态DRAFT，全部真实入口exit2；没有虚构K值/产物/预算。

已运行test_a4_remote_entries_v1.py，exit0，证据test-evidence/A4E1_4f0649f7。counterfactual synthetic controls分别让3个stage走真实calibration gate和新入口preflight正例；K未冻结、缺五条件各自拒绝，3个真实草案均拒绝。这里只在test-evidence中使用明确合成的freeze/完成元数据，未写入真实请求。全部训练入口都不启动训练，未产生checkpoint。

GPUprobe的真实main只替换nvidia-smi Popen，使用实际csv bytes格式：空闲、PID存在、显存恰1024、格式坏、超时均符合预期；阈值严格<1024和0计算进程，未创建CUDA context、未执行真实GPU查询、无重试。本包没有宣称已跑完整A4训练或SSH正例；交付的是远端入口与不可执行请求，实际transport/逐任务用户授权、完整manifest/预算/clock和K冻结仍须届时满足。

执行请求逐条列出5条件与预定证据位置，条件3结果依赖部分保持待验，codec-2不改。没有改真实policy、init/open任何真实条目、连接服务器或读取真实数据，不用GPU。状态LOCAL_PREFLIGHT_TEST_PASS/CLAUDE_REVIEW_PENDING，按第2级单独交Claude。
