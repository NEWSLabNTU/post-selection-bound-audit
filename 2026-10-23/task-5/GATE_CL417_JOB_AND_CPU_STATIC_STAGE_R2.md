# CL417 作业参数签认与静态落位批准
Tier 1 - 作业签认限本次纯合成影子演练；静态写入限专用新根，回执用于复核实件。
Action: approve CL417_AB_GPU_CPU_STATIC_STAGE_241_r2.sh

cl635 active / v4。依据负责人本轮委托，统筹签认 C01 的完整参数及 C02–C05 的确切字节。适用 cl417-ab-rehearsal-20261125-exit-r1：AutoBotEgo v5r3，种子 20261007，学习率 0.00075，batch 128，4 workers。作业写入 cap 4 GiB，卡门复查 60 秒，job 等待 1740 秒。其余运行界限、退出和共享资源处置依 C01。作业签认与启动批准分立。[C01][C02][C03][C04][C05]

批准 CL417 使用 C07 向 10.4.42.241 发送一次 C06 的冻结字节。项目根运行 python cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/CL417_AB_GPU_CPU_STATIC_STAGE_241_r2.sh --timeout 115。账户 thsxw，远端 90 秒，排他写入 C08 的新根。按冻结件核素材、实际盘、别名、mtime、合成前序退出和部署摘要。若已发或回执不明，保全原始记录，零重发。[C06][C07][C08]

成功交付本次 meta、CPU_STATIC_STAGED、deploy_inputs_sha256 和 predecessor_exit_sha256；失败给出首个具体阻塞及已写入范围。现场只读挂载及生产路径隔离留到活体准备，需另审入口。实际 GPU 一次许可待有效现场身份、site lock 和部署摘要绑定后独立签认。生产 HOLD。本轮无 CPU 补测。[C01][C06][C08]

输入限点名派发、回执、v4 纪律及派发逐件引用的本地工程文件。缺件暂停依赖项；禁目录发现或接触保护资料。[C01]

```claims
C01 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/CL417_JOB_SIGNOFF_AND_241_CPU_PREP_REQUEST.md | b1fd598ff085c1de096fbfae3fa022913f085537e167b8f0f40cc79c088a4807
C02 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/JOB_PARAMETERS_FOR_SIGNOFF.json | 9027cf2ae5a84b9bd60c29f301021182ab81f61733fdbe0516a45d0c6dcd4620
C03 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/review_bytes/frozen/formal_application.json | 5ae08f66ab9e727145eb7c0f5c7af1d9627533e2ffc3364f4e61163212f90a26
C04 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/review_bytes/job/job.json | c65cf0e776378934e969e1b88fd3f5802e7bccc9011121c42d31bf1bcd6ea5c6
C05 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/review_bytes/job/job_payload.json | ea8e8d661bcd1a5b7112e4d3f456971ef92573ae3521264e09c1e1e9637b63c8
C06 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/CL417_AB_GPU_CPU_STATIC_STAGE_241_r2.sh | f2b0f65ec0f794b6fc69f5a95fd49aa3de7f512962bb85511287d2a520a7eca3
C07 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C08 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/FROZEN_241_CPU_STATIC_STAGE_REQUEST_r2.json | a13bf9c79aa398375eec6a8e7bdc2f4d1ae5dd75a557e3a7e704c5f2c55b80d7
```
