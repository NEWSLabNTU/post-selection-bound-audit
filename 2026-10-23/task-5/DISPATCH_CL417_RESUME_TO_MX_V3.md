# CL417 恢复推进到 M_X v3 正式启动
Tier 1 - 授权本地修订与有界前台 CPU 准备，保护失败即关闭该现场步骤。
Action: run cl131_post_seed2_tools/phase_b/ssh_log.py

cl635 active / v4。负责人原话“修补额度不限，我让你继续盯着”，目标是完成影子 A/B、验收后启动 M_X v3。撤销此前两轮修补上限。静态 #2879、实测 #2874 和失败 #2884/#2885 各保留自身证据意义，不清除旧 hold、尝试账或回执。[C01][C02]

本轮你持唯一 CPU 现场发送权：先修正已定位的标准 Linux 隔离启动顺序，保证受限训练侧始终只看私有 proc、只读素材/代码、无生产路径或其他任务信息。采用专用新运行目录，按已有素材与作业参数重绑路径及摘要，旧目录不动。优先用普通账户已有标准隔离工具，禁止更改宿主配置或共享目录权限。先用同环境、相同入口的前台纯 CPU 无工作负载核验关键内核调用及退出，适用原 CPU 时间/空间预算。依据已保存的真实失败可继续修正，不重复发送结果不明的动作。每份实际现场请求均先核字节、主机、范围与门禁，再通过 C03 日志包装器执行。对无人值守的活体准备，先将冻结的准备和独立读回实件路径及 SHA 报统筹，收到实件签认后由你执行。取得有效身份和 site lock 立即报告，避免超过有效期。GPU handoff 与生产单独由统筹按实件签认，严格保留一次 GPU 消费点、独立退出和正常共享卡门。当前未授予 GPU 或生产启动。[C01][C02][C03][C04]

按精确文件读写。输入限本派发引用及交付报告逐件点名的工程文件。新本地工作目录由执行方在 integration_gpu_live_repair_2 的同级排他创建；服务器在原 ab_shadow 下使用命名明确的全新兄弟根，不访问保护资料，不做根目录发现。交付目标为可签现场证据而非另一份方案。科学判据、正式运行身份及参数沿原批准；未知只读核实，保全现场。[C01][C02][C04]
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/REPORT_CL417_STATIC_2879_AND_LIVE_CPU_SIGNOFF.md | a750b26cb63b8cb89cf1da01ebbbe0deb812f6e16ff970c098f011b34191cccd
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2885_10.4.42.241/stdout.txt | e389cbca6f99268f2fc338bf108d163db9e6ce12709aedf6904ff65876c0a71b
C03 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | sha | GATE_CL417_JOB_AND_CPU_STATIC_STAGE_R2.md | feddf8cf7641f236fb52c68444503d4181cf0a8f3e1dfa5acfbc2a3b0b901875
```
