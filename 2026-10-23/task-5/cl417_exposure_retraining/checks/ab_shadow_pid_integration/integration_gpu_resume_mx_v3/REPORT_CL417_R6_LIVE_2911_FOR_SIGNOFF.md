# CL417 R6 现场实锁待签

Tier 2 - 该身份绑定共享 241 的一次影子演练和独立退出。
Action: none

## 已闭合

- GATE 已签。旧 R2 的受控停止 #2907 返回 0，#2909 从独立 SSH 两次确认原见证、监督器和 PID 1 均消失。R2 hold 已锁存，GPU 消费标记缺失。[C01][C02][C03]
- R6 C02 经专用连接维持 CPU 见证。独立读回 #2911 返回 0，私有 PID 1 的内外 cgroup 与 ready 一致，独立探针归属另一 SSH cgroup。PID 1 的宿主 PID 为 `3704140`，出生 ticks `591403718`。宿主 GPU1 与私有 ordinal 0 均核对同一 BDF/UUID。锁内含宿主和投影视图的实际 mount namespace。读回时余 794 秒，约到台北时间 2026-11-25 03:58:54。[C04][C05][C06]
- 现场库根为 `/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r6`。C05 和 C06 分别是原序列化 ready 和 site lock。C07 绑定部署、前序退出、准备和现场期限。正式 GPU 动作仍待独立签认绑定。[C05][C06][C07]

## 待签输入

- C07 为精确待签绑定。签认后用 C08 网关冻结 C09 消费入口的请求。实际审批必须发生在本身份有效期内。watcher 进入 `waiting_release` 后，以本次出生与启动 SHA 单独签发 release，保持原首个前向和停止判据。[C07][C08][C09]
- 生产选卡由正式入口前的宿主物理 GPU1 查询与正式 entry 的原生设备绑定事件验收。影子内 ordinal 0 属于同一 BDF/UUID 的隔离投影。[C04][C10]

```claims
C01 | sha | GATE_CL417_LIVE_CPU_R6.md | 404327a7f65c464df58510e5d973e73cf16867e8b3fcdc1b11cf74946ed8e5ef
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2907_10.4.42.241/stdout.txt | 5bab13c719693b8ecfb858663f823d385e8394a84a1807170136018e1d45d7cc
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2909_10.4.42.241/stdout.txt | 499c3611c03d0ff1079fe2d6563982eadc626cfec001e43b968e884df3ee5c25
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2911_10.4.42.241/stdout.txt | 12235c60c5481727e73c95238e8c481ed9fdd298535ecc22aa827714bdac7ef3
C05 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/R6_CONTROLLER_READY_SEEN.json | e01381952e1d9429e5fa7e853834d993e4678c12d21fb3aa2b8a59b6e4f52b0f
C06 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/R6_SITE_LOCK_CANDIDATE.json | 00c948904c9b3215591bb37a0ff04c91e01eb1f5e5cf3033ea314747eb83ff82
C07 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/R6_HANDOFF_PENDING_SIGNOFF.json | fae6f4c0c57512c1167f7156a7957cd1f2511e3baf019d73d194fc04a34a23c0
C08 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/freeze_reviewed_handoff_request_r6.py | 9dc0ae91607a65b4010419d4e201b0edbdc8d584911f0d3140d3951c21b31694
C09 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/site_handoff_consumer_r6_template.py | 982163b74bf4263da8930ba229d126133e570869267455d55134dcef4ae42708
C10 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/REPORT_CL417_R6_CPU_AND_OBSERVATION.md | 62bd0c78a038294a9bc490bc4b1ae67353ecb8f1decf51db6616912f8cd63fbc
```
