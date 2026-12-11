# CL417 241 原生导入阻塞：来源核对
Tier 1 - 误绑依赖会使后续对照失去可比性；先核证据再决定修复。
Action: read-only

接受原生 CPU 预检的部分结果与失败记录 [C01][C02][C03]。真实 loader、四 worker、独立 cgroup、GPU A/B 均未验收。冻结探针与独立跑前计划的记录分别保留；禁止事后补写成预先签核。GPU 演练及生产 HOLD。

请先核已经成功的 v2 当时究竟如何解析依赖。逐份查看原会话已绑定的 v2 启动回执、启动器、配置、环境及软件来源记录，对照当前候选入口 [C04] 与 CPU 探针。逐项列解释器、启动参数、site 与 editable 解析顺序、路径重映射或挂载、两个包真实导入链及候选来源证据。特别区分包元数据存在、finder 指向、源码实际可读和内容身份匹配。v2 成功本身不能证明旧环境今天仍在，也不能证明路径以前存在。以事实检验“探针与正式入口路径不同”和“宿主路径发生变化”两种解释。
对原记录明确引用的精确路径，可用既有包装器在 241 做有界只读核实并保存原始输出。不得全盘或从根目录搜索、猜测其他用户目录、扫描网段。若找到可信的源码或既有候选映射，列路径、版本或提交、摘要依据、影响范围及最低改动方案；如无权威来源，给出需由环境维护方提供的最小信息。禁止安装依赖、建链接、改 finder 或共享挂载、用替身模块通过检查。此轮不重跑同一失败探针，不写远端、不占 GPU、不消费尝试。将下一次测试的计划、实际输入、探针摘要、判据和失败处置在运行前单独留档；来源与处置方案交统筹后再定续测。独立项可先完成。
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_preflight/REPORT_CL417_241_NATIVE_CPU_PREFLIGHT_R2_REVIEW.md | 9543f8ab6cab2d6720f8ad0edb63ff2ef0988c866297fd543c83d7e4bc9b37a4
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2839_10.4.42.241/stderr.txt | 6e847cdc43a01531b811150f735fe084b7055b5d00d741e8687efb069aafebb0
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2840_10.4.42.241/stdout.txt | 75ec4e7b889b1394e3b44d4ab4578dfbafad7a188b144b510a58ccf760a24d94
C04 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/train_entry.py | c67875a05117c72e4c4f9bf57bcddf7272551c1ba300ddd64da2b4037c0fcd25
```