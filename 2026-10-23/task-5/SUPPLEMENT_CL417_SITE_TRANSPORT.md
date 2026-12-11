# CL417 只读传输补充
Tier 1 - 目标身份或传输不符会使回执失效，以冻结请求和原始日志复核。
Action: read-only CL417_AB_SITE_TRANSPORT_241.sh

cl635 active / v4。原派发范围与次数沿用。通用包装器逐字节转发 stdin，本身不插入 GPU 查询。按此前 241 已用请求的惯例，外层请求先读卡身份并核目标主机与账户，再用原 C01 完整字节作为内层 Bash 输入。卡身份未匹配时直接退出。[C01][C02][C03][C04]

在 T5 根用 python cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script CL417_AB_SITE_TRANSPORT_241.sh --timeout 60。限原请求尚未发送时使用。发送前在本地核外层 here-document 的内容摘要等于原 C01。现场判定用本次日志 meta.json 的 rc、request_sha256 与 stdout/stderr。若已发或状态不清，保留回执、不再发送。CPU 断线专用包装器不参与。沿原派发继续本地工作，GPU 和生产维持 HOLD。[C01][C02][C03][C05]

```claims
C01 | exec | CL417_AB_SITE_TRANSPORT_241.sh | 282c0dc7438010807b25417a867f2b3c103f7f574da9bee04f0fe4ac961f1436
C02 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | sha | CL417_AB_SITE_READONLY_241.sh | f077340510c0b98f0bb9bd368d98d39a0e0cebc7d062ad6b3309052d2a7e5837
C04 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/read_v2_provenance_241.sh | 10961dca558e2c5a4f1c66269aa500e42cd3f483f064d4f825facee91b575631
C05 | sha | DISPATCH_CL417_AB_SITE_AND_SUPERVISOR.md | 764f04ea6baa6e662eba94896b8b45dee32450703075f760d3b9f9b7d81ea49f
```
