# CL417 第一次限额修补与现场验收
Tier 1 - 专用 CPU 目录内可逆的测量修正，错误会影响对隔离的验收；以保存的原始观测复核。
Action: run cl131_post_seed2_tools/phase_b/ssh_log.py

cl635 active / v4。负责人从 #2870 之后最多给两次修补机会。本派发计第 1 次，授权补测一次。本轮交付封账，保留第 2 次由统筹据证据决定；不得换名、拆包或重发来追加轮次。#2870 的整体结论保持 UNKNOWN，沿用已经实测的建树、原子发布、锁存停止与收束。退出及隔离仍需对本次真实身份成立。[C01][C02][C03]

**问题和判据。** 先核原客户端与验收计划。单一报错合并了行数和类型，跑前计划要求的是有效私有 proc。授权仅修合成测量客户端、其 runner 和请求打包，不改监督器、隔离、属主判据、生产或科学输入。跑前固定：保留精确挂载点 /proc 的全部原始 mountinfo 行，打开实际 /proc 目录，从该 fd 的 fdinfo 取 mnt_id，与同一视角的 mountinfo 匹配。要求有效挂载 ID 唯一匹配、挂载点和类型正确，内层 self PID、PID 1、pid/mnt/net、ready、与宿主视角的区别和原限制全部有证据。行数单独记录，同时输出旧断言两项各自结果。多条候选行本身不决定有效挂载。有效 ID 缺失/错配、类型有误或视角不符均不得通过。新一次观测不能追认 #2870 当时出错的原因。[C01][C02][C04]

**一次取得可诊断结果。** 进入下一断言前留存并刷新已观察证据、检查名与各条件结果；对旧 runner 的 json.loads(done.stdout) 合同显式验收，诊断可走已采集的 stderr，成功 stdout 保持可解析。失败、超时也须能读到截至失败点的证据，包括已绑定客户端身份。能安全独立执行的余项同轮完成；依赖未证隔离的项目标明未执行，严禁把推断当实测。完成 peer/字段范围、私有 cgroup 对 ready、同一门锁设备及 inode、CPU 拒绝 GPU rows、退出与独立身份读回。跑前在本地用单行、多行且有效挂载匹配、有效类型错或 ID 不明检查同一判定函数，并把真实 stdout/stderr 格式喂给实际 runner 解析。每项要么现场有值，要么得到清楚的失败原因。[C01][C03][C04][C05]

**怎么执行。** 从原 cpu-r3 的冻结件派生本地同级 integration_cpu_repair_1；同轮生成、核 SHA 并锁定确切 CPU 请求。241 使用 thsxw，专用新根 /home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-cpu-fix1；排他新建，原根保留。沿用原祖先、账户、首查、无链接、空间与退出约束。T5 根运行 python cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script <本轮已核请求路径> --timeout 175。采用 #2870 的 90 秒准备和 150 秒远端界限。包装器不插入命令；请求自身先只读核 GPU 身份。验收核 meta.rc、客户端结构化事件、终局及本次出生退出。回执不明只读核本次精确日志，零重发。远端写入限上述新 CPU 根，无实际 CUDA、GPU 尝试、GPU 根写入或生产授权。[C01][C02][C03][C06][C07]

**交件终点。** 当场通过就关闭该工程项，在同份决策页给出最短 GPU 放行顺序：复用拟部署清单与素材稿，本地能生成的动态件同轮备好，现场才能绑定的件注明取得时点与责任人；明确还需负责人签哪一项及其范围。若失败，交首个实质阻塞、原始操作数和有无依据动用最后一次机会，停止远端操作。输入限本派发点名工程文件及 C01、C08 逐名引用的文件；无目录发现、保护资料读取或额外实验。[C01][C08]
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/REPORT_CL417_241_CPU_STAGE_2870.md | 1a8e056270efc5fa4160dc3767776b613ac48fa1cce8db4485d88c6786bc2fda
C02 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/cpu_client.py | 71563f1952827cc8fdff6bb758d7170a64e1a66e6e26e834571c36b449c7085e
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2870_10.4.42.241/stdout.txt | b5f69c55f49ac30ba22f95778a98d7fe581662b9b1e743e83d2323d198a03a78
C04 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/ACCEPTANCE_PLAN_CPU_STAGE.md | ae7ed7621ecf9c1453f1403a28be1e85542b576bf0749feef3a5ee4256f4c07c
C05 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/site_runner.py | 6603345e779da38f4e92a3f77a9f5a08b106c35c40f46f9b37ff2a6002f817bc
C06 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C07 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/FROZEN_CPU_STAGE.json | 4cbdf55b423b1039b08c28e61561917ace7b07ef6027145c03382e016f41809b
C08 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/GPU_RELEASE_DECISION_AFTER_2870.md | b9149689d3d984ec43b842b2d9219f7a9170baf47db07f947b98670d0974691f
```
