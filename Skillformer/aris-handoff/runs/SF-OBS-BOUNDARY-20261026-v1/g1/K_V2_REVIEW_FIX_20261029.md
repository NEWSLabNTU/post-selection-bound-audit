# K v2 最后一轮修复说明

053第1/2轮BLOCK唯一P1：随记录数增长的完整报告通过只适合小摘要的管道回传，随后父进程序列化/写盘，无法强制中断。七个v1保留；另存v2，R03/R06/R05冻结文件、S2原文件、用户科学决定、合同和预注册不改。

v2把完整selection报告的构造、JSON序列化、输出大小检查、目录创建和selection.json写入全部移到已受bounded_call监督的工作子进程。管道只发送四个固定键：候选状态、selection SHA、字节数、科学选择状态；没有记录级分配数组。原始selection标为PENDING_PARENT_RECEIPT_AND_CHILD_EXIT0。

父进程观察到子进程成功响应和exit0后，仅构造小完成凭证，检查包含凭证的输出字节预算、截止时间和授权；写待提交凭证后再次检查，最后改名为completion.json。候选写出后子失败或任何超时，没有有效凭证，不可只凭selection存在接收。科学最小候选无效仍保留BLOCKED_SELECTION诊断并返回exit2；不能冻结。完整成功仍要用户决定实际K。

原18项测试保留。新增5项：
1. 真实公共入口子进程在大报告序列化时阻塞，6秒时限终止；标记证明确已进入该阶段且只尝试一次，无输出目录。
2. 在selection写入时阻塞，6秒终止；保留模拟partial文件，无completion，只有一次写入尝试。
3. 子进程写完候选后显式失败，候选待验收、无完成凭证、无重试。
4. 真实公共入口输出超额，在建目录前拒绝，仅一次工作尝试。
5. 子进程返回摘要小于512字节，且完成凭证计入总输出预算，预算不足拒绝提交。

这些失败是测试中显式注入的合成故障，不是真实数据运行失败。全部tempfile自动清理。数值kmeans/ARI/占用/退路规则不改；math v2与v1源码文本相同，但Windows另存引入LF/CRLF差异，字节哈希不同，已分别登记。其他无关模块只更新同一版本组引用或代码哈希文件名。没有调整1000轮、样本门槛、seeds或特征。

两端解释器/精确依赖与本批此前报告一致：Windows C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe（Python3.9.13、NumPy2.0.2、Torch2.8.0+cpu，无nuplan/einops）；WSL /home/thsxw/miniconda3/envs/wayformer/bin/python（Python3.9.25、NumPy2.0.2、Torch2.7.1+cu118、nuplan-devkit1.2.2、einops0.8.2）。最终测试计数/耗时见v2 REPORT；K数值只有NumPy CPU，无真实D0/A、mini、GPU或服务器。原复审者第2/2轮仍BLOCK即停，不开第3轮。

