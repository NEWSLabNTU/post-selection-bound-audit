# CL417 241 活体 CPU 验收及 GPU 现场签认输入

Tier 1 - 记录受限现场事实和待签 GPU 绑定件。
Action: none

**截至 #2893，R2 活身份和 site lock 候选均已取得。** 台北 03:14:55 尚余 587 秒，估算准备窗至 03:24:42，现场单调时钟截止 `5912794845754374`。GPU 批准仍为独立动作；现场活身份可用性以入口实时重验为准。[C03][C11][C12][C13][C14][C16][C21]

## 现场结论

1. 新派发、活体签认文件、各自 CLAIMS 的摘要及末行 PASS 均核过。现场用新 F2 与 R2 同级专用目录，已知失败的旧影子根保持原样。H5 与 512 条成员沿用原字节；两份合成索引只改变同一 H5 的规范路径，保留成员顺序；job、应用、root 记录和摘要按新影子身份重绑。前台、活体入口的六个关键函数在替换身份字面值后完全相同。[C01][C02][C03][C04][C06][C20][C23][C24]
2. #2888 在台北 03:05:53–03:06:01 实测前台 CPU `PASS`。让受信宿主控制端完成 UID 映射，再由 `unshare --mount-proc` 建立内部 proc。真实 UID 映射为 `1000090 1000090 1`，私有 proc 的有效 FD mount ID 为 5038，宿主 PID 1 路径不可见且无其他 proc 挂载。源及夹具只读、13 个点名路径 `ENOENT`。同一 boot 两次读回 witness/controller/namespace wrapper/私有 PID 1 全部退出。终局 wrapper rc 0、handoff false。[C05][C06][C07]
3. #2890 依 C03 发一次 live 准备并保持原 witness。#2891 原独立探针在 `private cgroup differs` 处返回 1。统筹授权同现场作一次修正读回，经 C10 的门禁后发送 C09。#2893 返回 rc 0，读回了真实 PID 1 `2469606 / 591198485`，宿主侧、私有 `/proc/1/cgroup` 及 ready 都为 `session-30412.scope`；独立探针自己及 broker hello peer 均为 `session-30422.scope`。探针 cgroup 单列，实际作业仍绑定 ready 对应 PID 1 的 cgroup。boot、出生、pid/mnt/net、私有 proc、UID 映射、路径保护、只读源、门锁、broker、部署及合成前序均已核。原 witness 未重启。[C03][C04][C08][C09][C10][C11][C12][C13][C14][C15][C21]
4. `controller_ready_seen.json`、`site_lock_CANDIDATE.json` 和 `private_scope_seen.json` 按原现场序列化重建，并与读回摘要一致。现场 `control/deploy_inputs.json` 和 `records/predecessor_exit.json` 的摘要收在精确待签绑定。现场锁、GPU 批准和 release 的实际写入仍待各自权限。[C11][C12][C13][C14][C15][C16][C21]

## 消费端

C16 是待签输入，授权端按其现场值生成独立 `LAB_AB_ONE_ATTEMPT`，保留 exact ready / lock / prepare / deploy / approval 摘要。C18 只用对应绑定 JSON、独立签认及其 CLAIMS PASS、C17 的确切源码生成 SSH 请求。授权摘要在绑定批准后附入，避免签认文件与绑定彼此引用摘要。实际消费端校验活期限、受信控制入口、独占锁及批准路径，通过原 `supervise_private_scope.py request-launch` 发 scoped handoff。一次消费点仍是原 `records/attempt_started.json`。watcher 身份只从绑定私有 PID 1 的子孙读取，原 watcher 的出生与 `waiting_release` 经核后才用另签 scope 发布精确 release。观察和独立退出按原 `host_evidence.py` 与已核 receipt SHA 办理。[C13][C14][C16][C17][C18][C19]

合成测试验证了批准摘要和部署摘要单改均拒绝、精确独占写入和 argv、重复发布拒绝、watcher release 的精确字节及观察/退出读回的命令绑定。Windows 夹具模拟了 Linux UID、门锁、发布和 exec 边界；真实 GPU 权限、实际 release 和现场 CUDA 仍未观察。[C17][C18][C19]

## 原始操作及未覆盖项

本轮使用原包装器。#2888、#2890、#2891、#2893 分别为前台、活体保持、首次独立读回和获授权的修正读回。#2888 第 6 行保留检查者内部原串，第 12–13 行给出退出与结论。#2891 的首次拒绝和 #2893 的原始读回均保全。外壳第一次遗漏 heredoc 分隔符，离线识别后另存 v2 才发。合成测试第一次将 Windows 目录属主当作 241 UID，比照实际夹具值后通过。活体窗口内传输完成前 #2890 的完整 meta 将由原包装器在该 witness 结束后落盘。[C03][C05][C06][C08][C09][C11][C12][C19][C20][C22][C23][C24]

```claims
C01 | sha | DISPATCH_CL417_RESUME_TO_MX_V3.md | 642d77a77722eafc73a7335e71811ddffc2c8a10242e194c64f3290611e8df31
C02 | sha | CLAIMS_DISPATCH_CL417_RESUME_TO_MX_V3.txt | 0e3c6aabc44957afe6fd22107516877665bd449f8d8eb62b0c1587c59e034726
C03 | sha | GATE_CL417_NEW_LIVE_CPU_2888.md | 4ecbb8aa127389207a9d8e7f422c5adc1c5aeb0c5ebdffab1dfe92b75380bc86
C04 | sha | CLAIMS_GATE_CL417_NEW_LIVE_CPU_2888.txt | c4d55c596366fd340705e698a78a5804bf89f6c25ffa10acb1b4f62c34272ac2
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2888_10.4.42.241/meta.json | 069e0b49065454df8d924f58ac75a30e0eb5abc8daa5f1e3706eef96cee4844c
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2888_10.4.42.241/stdout.txt | 6fe7771a9742cc3c8acfe25a12eff2c3f10894d0648e46aef46da13edcc2f70f
C07 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/records/foreground_2888_verified.jsonl | f7d71e65b759db6ce12c02dc63a0bfd208aa2deb40e4e97508b52c170dcb2266
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2891_10.4.42.241/stdout.txt | 752d4dc75baeb9de191aa049a2157576317fb17f51a4d369027663ce837dd772
C09 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/CL417_241_CPU_LIVE_READBACK_R2_PID1_v3.sh | be87d12f9e201c1c805acb409b69079bf0cecdac21022e11582dd5ec9814570b
C10 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/CLAIMS_READBACK_PID1_V3_SCOPE.txt | 3b6f3bc9cd0be4d1213efa709be9ad65c63e27ab902801cedd1266ed29198f4e
C11 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2893_10.4.42.241/meta.json | efffe5609323e459be248e3d5a3545020e80a8c9c4307f617144b3b7371186ad
C12 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2893_10.4.42.241/stdout.txt | 9aef63b902a4690bde72d4b218b86929e287407af1db70d40bb8852e2f7620ce
C13 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/controller_ready_seen.json | 78244d80b4c1197b474741d37ac3b00d07cc0e7d1270d6f0a602177a8eb2ffd4
C14 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/site_lock_CANDIDATE.json | a53bc9932c226e51f82b62445a97d1a5f826f7f4b91d74699a0cf75b78ecf64f
C15 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/private_scope_seen.json | df1680f7d1bd5dc3c04f516f72f89a4eda037533aa9733f61bde8b6783ce02df
C16 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/HANDOFF_PENDING_SIGNOFF.json | 0c86c113921b0292aff2304beeef446eb1b50fefdb91c5d5ffcf9de97d5644a5
C17 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/site_handoff_consumer_template.py | 32bc948f5e15ef4f880266ae52fd45225ca39d24e738cdbff2fff45a6104a4d6
C18 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/freeze_reviewed_handoff_request.py | a4d358e845af1eaad76d5147a874635699db977ad56272e2aeafd3633105f77f
C19 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/records/handoff_synthetic_final.jsonl | 7a8f4a3462a8958fd73aa387774c0c2452faddba0912f4fb17e024eac41fe864
C20 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/FROZEN_CL417_RESUME_CPU_REQUESTS_v2.json | a2083e591a07c332a7f911826ed9cf4c9eee2a5294ac7e1a0c0a22a016a5db4c
C21 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/records/live_2893_export.jsonl | 57919ed86497e013b240f085b434d60953dc77429fa3502c7344ca8a295ec9d4
C22 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C23 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/records/preflight_v2.jsonl | 72308077e2c12196f4fc0955a783c4aae822363a345ec51896e4f659490af671
C24 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
