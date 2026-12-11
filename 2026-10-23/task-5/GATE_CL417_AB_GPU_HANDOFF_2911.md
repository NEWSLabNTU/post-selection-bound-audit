# CL417 单次 GPU 影子演练交接
Tier 2 - 单次尝试标志不可重用。现场不明独立核验。
Action: launch site_handoff_consumer_r6_template.py

cl635 active / v4。依据实测 C04 签认 C01 和 C02 的活体身份。准将 C03 作为本根唯一一次 GPU handoff，经 C07、C06 和 C08 发送；独立读回 C05，核实持久化尝试账、watcher 出生和 release 行。实际令牌另签。沿用已接受的 512 条纯合成输入、资源门槛及安全退出规则，2580 秒行动、120 秒退出，宿主 GPU1 与私有 ordinal 0 的 BDF 和 UUID 一致。回执不明先读回。生产另签。[C01][C02][C03][C04][C05][C06][C07][C08][C09]
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/SIGNOFF_2911_APPROVAL.json | e1856962aa97b83e7a82504c9aaf0636675abbf60933ccdd12c8a4a380aa76ef
C02 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/R6_SITE_LOCK_CANDIDATE.json | 00c948904c9b3215591bb37a0ff04c91e01eb1f5e5cf3033ea314747eb83ff82
C03 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/SIGNOFF_2911_HANDOFF.json | 8944b6396f9c7b1d7c9294616ebbddc34536869d7f487899a9a3fe33fecb3e9d
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2911_10.4.42.241/stdout.txt | 12235c60c5481727e73c95238e8c481ed9fdd298535ecc22aa827714bdac7ef3
C05 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/SIGNOFF_2911_WATCHER_READ.json | 719bade870b0625b0a99735577c3164109bd402619f4ea420756262c2280ddaf
C06 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/site_handoff_consumer_r6_template.py | 982163b74bf4263da8930ba229d126133e570869267455d55134dcef4ae42708
C07 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/freeze_reviewed_handoff_request_r6.py | 9dc0ae91607a65b4010419d4e201b0edbdc8d584911f0d3140d3951c21b31694
C08 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C09 | sha | GATE_CL417_LIVE_CPU_R6.md | 404327a7f65c464df58510e5d973e73cf16867e8b3fcdc1b11cf74946ed8e5ef
```
