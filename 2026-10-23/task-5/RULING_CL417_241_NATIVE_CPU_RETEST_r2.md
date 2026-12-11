# CL417 241 原生 CPU 续测裁定
Tier 1 - 目标是复核合成加载链；一次同步 CPU 请求可与 GPU 单次尝试分开审计。
Action: run cl417_exposure_retraining/checks/ab_241_dependency_provenance/NEXT_CPU_PROBE_DRAFT.py

接受来源核对 [C01][C05]。准许原账户在 241 按待审计划执行一次有时限的纯合成 CPU 续测 [C02][C03]。先比对探针与计划绑定摘要；从草案 [C04] 另存有效输入，authority 绑定本裁定路径与实际摘要。保持候选解释器、两仓库顺序、正常 site、随机种子和全部判据。先在隔离解释器核四个 .pth，再启动正常 site 子进程。禁止共享环境修改、下载、替身、GPU、训练及正式数据。仅准独占新 CPU 目录。旧目录与证据保留。
发送前独立记录有效输入与草案差异、完整请求/探针/helper/计划摘要、目标和新目录、超时与退出核验；检查请求等同获审计划且调用范围限于获准 CPU 逻辑 [C02][C03]。authority 非空本身不作为批准凭据。若需改探针、扩大数据/权限或改变验收标准，回统筹。已证包入口摘要足以验证本次解析假设；完整仓库历史保持未核，不作为这次 CPU 测试的前提。
回报实际 sys.path/site、两个包及入口子模块实路径和摘要、真实 UniTraj/Lightning loader、合成 H5 与成员绑定、四个 worker 各一批 128 的顺序/内容与四个退出码、CUDA 未初始化及实际隔离范围。区分历史已绑定与首次观测的摘要。失败保留首次错误及已完成阶段；SSH 回执未知先查本次进程身份与退出，不重发。GPU A/B、生产继续 HOLD，无需预约。既有 poll4 独立继续。
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/REPORT_CL417_241_DEPENDENCY_PROVENANCE.md | 800da57159281f940c4e2e211d6d6ed05a9f96e59cd13027a10b2ca8fe2be555
C02 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/PLAN_NEXT_CL417_NATIVE_CPU_REVIEW.md | c7d6da9583fbe8e41ae9b698878051436d1132f716d98d0b5da540f48798f0ca
C03 | exec | cl417_exposure_retraining/checks/ab_241_dependency_provenance/NEXT_CPU_PROBE_DRAFT.py | 3d5017eb2f5ddce77c9b992f7a6bed40b47993729cf9d39b005b4aa66fa4f676
C04 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/NEXT_CPU_INPUT_DRAFT.json | 83b4874bd055f625d1788a24280428aa53461f22f55a7733467a81373632af08
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2842_10.4.42.241/stdout.txt | 29c07a6fdeb433c92881146f1fff832baf0ca77d986393a80c8c610dac8d7588
```