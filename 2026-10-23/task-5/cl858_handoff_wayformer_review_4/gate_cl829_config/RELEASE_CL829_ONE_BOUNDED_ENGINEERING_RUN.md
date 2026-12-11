# CL829：接受配置修订，放行当前包的一次有界工程验证

Tier 2 - 错误准入会消耗目标卡并留下任务残留；以隔离、时限、精确包绑定和首败留证限制损失，不将工程结果用作科学结论。
Action: release T5\cl829_mtr_formal_training_entry\exec\run_gpu_v4_r2_config_118_r2.py

适用 cl635、research-core 现行快照、核对纪律 v4、提交检查 v5。负责人本轮强调“工程问题=0进度”；本裁定将工程验证与科学验收分开，并停止逐个可逆本机修复向负责人请示的工作方式。[C01][C02][N01]

## 裁定与科学边界

接受本次修订：独立复核确认配置差异限于 write_domain；当前配置通过真实入口至运行时前截止点，旧配置与单字段反例拒绝；路径检查和重绑后的 15 项集成演练通过。交付绑定、实际载荷及 16 个入口模块摘要均核对。[C03][C04][C05][N01]

**准许执行方通过下列精确入口进行一次有人值守的 118 工程验证。** 不把本机替身结果当目标成功；真实挂载、Linux/CUDA、驱动和退出证据正是这次验证要取得的材料。CPU 接受结论和已接受的并发审计器沿用，不重跑。[C03][C06][C07][N01]

本次使用既定训练子集、种子、顺序、模型、native v2 算子、精度、批大小和累积设置；限原 segment，不接续正式训练，不读 dev／评测真值，不计算或改判 S1 等科学门。工程终态只能表示环境及范围证据取得；不能写成方法有效、数值等价、正式训练通过或论文结论。[C03][C08][N01]

## 精确启动绑定与支出

入口是 exec/run_gpu_v4_r2_config_118_r2.py；参数 --after-ruling 指本文件绝对路径，--ruling-sha256 使用本文件提交检查后的实际摘要。必须先核相邻 PASS 与摘要。授权识别行如下，与清单及入口声明相同。[C06][C07][N01]

CL829_GPU_V4_R2_CONFIG_118_AUTHORIZATION 97a18a5ec63ae1a281c747b3d92ba4b54af059d24658bfc38b1ea7d91ebc4bc3 f4a56286d4d0a117ed0c0a5b22b1413c8dd70501567526a6eaf47524137b2873 [C06][C07]

GPU 为 GPU-911e7491-9515-5b40-860a-2a3e24c60be8，PCI 00000000:41:00.0，minor 1。沿用子运行 400 秒、TERM 20 秒、KILL 10 秒；发送器等待 500 秒，正常收回证据调用 90 秒。没有后台守护或自动续跑；执行会话留在场内直至收尾。[C06][C09][N01]

新写根仅为 /home/thsxw/mtr_formal_118/scope_recovery_v2 和 /home/thsxw/labdrive_home/mtr_formal/scope_recovery_v2；两根应不存在，不能清空旧根以绕过新建检查。缓存、HOME、临时文件和私有 shm 后端按包内布局放在前者。原 .nv/ComputeCache 保持不读内容、不删、不改名、不改权限。[C06][C09][C10][N01]

首命令 nvidia-smi。随后由实际边界脚本核主机、空闲指定卡、源摘要、工具非特权、规范路径和第一次写入前的 NAS 身份；目标原程序再次核输入和设备。任何前提失败即不进入候选，不安装工具、不用 sudo、不扩大设备列表或切换卡。准入与使用之间的挂载变化窗口未被宣称消除，运行期挂载和退出证据继续检查。[C06][C09][C11][N01]

允许已审程序对其自建进程组实施原 TERM/KILL 收尾，并让私有命名空间撤销；不按用户名或名称通配停止进程、删除共享 IPC。字符设备 I/O 限包内逐节点确认的 null、zero、random、urandom、nvidia1、nvidiactl、nvidia-uvm、nvidia-uvm-tools。禁止设备元数据改动、GPU reset／时钟／功耗／持久化设置修改、其他卡计算及 /dev 整体豁免。[C09][C10][N01]

## 收尾和工程自主处理

正常路径回取 policy、原 trace/stdout、退出回执、计算进程／私有 IPC 残留及设备设置，运行绑定审计器；SCOPE_CHECKED_DEVICE_EVIDENCE_REVIEW_REQUIRED 是交回设备证据复核的停点，不是最终科学验收。[C06][C11][N01]

非零、失联、超时或缺证据保留首次现场与本机 disposition，不自动再发送训练候选。远端残留不能凭进程名字猜测归属，更不能自行扩写清理权限。已获授权的控制器收尾继续执行；连接异常时如无法证明已退出，按原停步纪律报告具体进程证据需求。[C02][C06][C09][N01]

**持续有效的本机工程权限：**执行方可自行诊断、另存修复版本、补本机替身、重绑摘要并集中交付，不为路径拼接、序列化、记录解析等可逆问题逐项申请。先保留首败和查明原因；不改科学值、冻结判据、已接受输出或守卫语义，不用“修工具”掩盖实际越界。该权限不包含新版远端执行、追加 GPU 预算、安装或共享资源修改。[C01][C02][N01]

如本次失败，把同一根因涉及的发送、初始化、运行和收尾问题在本机一起修完，再交一次完整差异；不要只修第一条错误就交付。下一次审查只核新增变化和未闭合证据，已经证明相同字节的 CPU、配置科学值、审计分支不重复审查。[C01][C03][N01]

审查方直接另存发送器 r2：原授权行要求无标签，与 v5 对摘要行的声明要求冲突；现精确匹配带 [C06][C07] 的授权行，摘要与相邻 PASS 核验保留。单行差异检查及正常、错误标识、失败回执三个替身检查通过，无传输调用。原稿与首次提交拒绝保留；包、远端程序和运行参数未变。[C12][C13][N01]

## 审查范围与限制

本轮关闭交付／计划／生产器／发送器／载荷配置及独立演练；继续追读实际 train_entry 的运行、数据、训练、检查点及异常消费链，预算和发布实现，并沿用本会话已读的控制器、传输、布局、探针和审计器。此前把整个科学实现复验当作工程烟测前提，造成串行返工，予以收窄：本裁定准入的是隔离且有界的工程取证，不宣称完成整套模型科学正确性审查。[C01][C03][C04][C09][N01]

未关闭：第三方模型／库的全部科学实现、真实运行时事实、opaque ioctl 的实际设备效应及正式训练科学门。这些不被伪写成 PASS；前两类实际运行兼容性由本次取证，设备效应收尾后审，科学问题仍留在各自原门。本次没有新增昂贵科学实验或注册／冻结，不需要为工程烟测重建科学设计。[C03][C06][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
READ | pc | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
READ | 118 | /home/thsxw/cl820
READ | 118 | /home/thsxw/mtr_formal_118/smoke_v1
READ | 118 | /home/thsxw/labdrive_home/cl820_sample1024
READ | 118 | /usr
READ | 118 | /lib
READ | 118 | /lib64
READ | 118 | /etc
READ | 118 | /sys
READ | 118 | /proc
WRITE | 118 | /home/thsxw/mtr_formal_118/scope_recovery_v2
WRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/scope_recovery_v2
FORBID | 118 | /home/thsxw/.nv
```

上述系统读取限绑定程序的加载、挂载／设备识别及进程归属核对，不授权目录内容普查。NAS 父路径限挂载与规范路径元数据；/dev/shm 写权限仅命名空间内本任务后端。私钥由固定 SSH 包装器使用，不读取或显示其内容。[C06][C10][C11][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\research-core_read_snapshot.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_GPU_V4_R2_TARGET_CONFIG.md | a5206ca5b637c23830259633550a17516f96b4e054d51fdad6efa87c543ed240
C04 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\review.stdout.txt | 404c8f2f070402f29ce60b94b14b2211f47fd0b3f6427bbe8b768dd43db281a2
C05 | exec | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\review.py | 64c65f5dc48cac95848ede14f90dafeab61de224a05f1f8b2385c594d47b48ef
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\run_gpu_v4_r2_config_118_r2.py | f4a56286d4d0a117ed0c0a5b22b1413c8dd70501567526a6eaf47524137b2873
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2_config\manifest.json | 97a18a5ec63ae1a281c747b3d92ba4b54af059d24658bfc38b1ea7d91ebc4bc3
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2_config\config.json | 7173b2746eb45e5de4ab055eb95db086819eb5a6dc67ec2f9c43fa14cd0d4767
C09 | exec | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2_config\candidate_remote_program.py | 4883ac9ef76d90059ab28234925165ca33ff3376fc62863dc0d8f6fbd1c36cf3
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2_config\gpu_boundary_v2_layout.py | 20f7a9d053449fdd66368e32b3d414ce1c12885be36826822bd16b604a3123ee
C11 | exec | T5\cl829_mtr_formal_training_entry\exec\gpu_v4_r2_target_boundary.py | e9073994347102473bfdb58b09e5a8c67839ff45c0c620f2d2a1391574eb9ee1
C12 | exec | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\check_release_interface.py | a9db0c4861f32b79844e09392e7ab50b8a52a87636d62432ba750bd4753374d9
C13 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\interface.stdout.txt | ad2a1677f242530db0779d506900ff61fe77c675572f8674b6c28507fe0e4db8
N01 | nocode | 范围许可、科学与工程分工及开放项，不宣称目标已运行或科学正确性已验证
```
