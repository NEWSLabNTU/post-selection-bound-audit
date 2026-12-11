# CL417 S1 241 接管前本地证据

Tier 2
Action: launch the observer after reading back stage prerequisites
Written 2026-11-25 17:06 UTC+08

1. 第 0 步已核派发、相邻 PASS 和 SHA。#3020、#3021、#3022 已完成且没有待回执的本地调用。#3022 验证连续 1–23，实际原 judge 为 ALL_HOLD。现场接管的初值已写入 SEED_3022 和本地静默记录 [C01][C02][C03][C15][C16][C19]。
2. 冻结前置验收计划及核验脚本。实际 judge 在存档正例返回 0，46 个 checkpoint 哈希匹配，新增坏路径返回 10，删结束行返回 40。替身覆盖延迟落位、合并、运行身份变化、覆盖不足、排他预留及回执丢失 [C04][C05][C08][C09][C17][C20][C22]。
3. 替身的排他预留通过实际本地文件创建验证。Windows 注入 flock 冲突来走拒绝分支，Linux 锁要在 241 现场回读。比较管道字节与 judge 参数绑定分别已核。正式运行身份和首份服务器实际回执待现场验证 [C04][C05][C07][C09][C10][C13][C20]。
4. 守护每 45 秒看指定 v3 lineage，沿用 C05 nice 19 和既有 CPU 设置。单次比较 3000 秒、judge 45 秒，生命周期 80 小时，单文件顶 2 MiB，128 MiB 记录预算及 256 MiB 空间保留。发布后按已核前缀推进，遇真实差异或残缺停止比较并保留证据。份额与时限源自程序和实件 [C04][C05][C07][C14]。

## 前提与范围

本轮读取轨迹和命令扫描绑定本次 Codex turn。背景检查记录包括可选 WSL 环境查询失败和两个预想文件名缺失，验收没有依赖这些项。#3022 是迁移收令前已发的请求。本地替身执行时远端交接动作尚未发送。具体三次 C07 请求实件分别列为 stage、activate、status，执行与退出以之后各自索引和回执为据 [C03][C06][C11][C12][C13][C18][C19][C20][C21][C23]。

```claims
C01 | sha | DISPATCH_CL417_S1_SERVER_HANDOVER_r2.md | 8a0befe6954daaca438f8b4b4ce43500e53522e88284d23914c2f8436dc0e958
C02 | sha | CLAIMS_DISPATCH_CL417_S1_SERVER_HANDOVER_r2.txt | 63a6ce6098edead430eb9974e16ffe490964730d152d270c48575b7a11a0a659
C03 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/records/invocation_0003/coverage.json | 8a9076ec02fff719363d17f4a280857c4d51115f11b9a83f683a0a017d969346
C04 | exec | cl417_exposure_retraining/checks/20261123_cl612/script/cmp_v3v2_cl612_241.sh | b90a447ee9423950f56d1559e846156ca139d208bafcb87b54e38ebd71667393
C05 | exec | cl417_exposure_retraining/checks/20261123_cl612/compare/judge_v3v2_cl612_r2.py | f7f0c372f88d63c74b432bfdaec25d38f17852ad1bdbc0c5e481318a7d747196
C06 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C07 | exec | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/controller.py | 50295643270b0d4cb4b9a059e7f8b6345e8b383de6efbf03011113e180bf7cd0
C08 | exec | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/freeze.py | 687b9a5a3848595986212de524d282026d0b7d8a409fc4cc5b4dd0c6ea3a6f03
C09 | exec | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/verify_local.py | 123fbacdfeeef8e7fe41f8279f4a5b8e71661d69b298838fd9eaf978fa326cd7
C10 | exec | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/verify_241.py | db49b0edc4d18002ec43ce6266c8a20436d6833098d352d86f1c822a50dcb994
C11 | exec | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/stage_241.sh | d8c21688e340b4a4b2ab5699f90ddee61079a318935169701a57d69dd94900fb
C12 | exec | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/activate_241.sh | 62e43f910a732c1bd5422bc86aed857082f3d34ba57c3e4816851104689f2935
C13 | exec | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/status_241.sh | 4e8181368496dcafc9f7abc2232d2bc2a90d059e2c03376809c9165daf14cbc9
C14 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/MANIFEST.json | 6cac2e139420adceb11e2365ec86b88c7acacc106d6137f601131a85ec549d89
C15 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/LOCAL_SENDER_QUIESCENT.json | 0a9f51ffdac3827acbf823a48ee61b4b239b3ac08bdc6aee5fb8c7eea0c7d7e4
C16 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/SEED_3022.json | f7a713353aa7a3af7a1ae6baa57cfac8b570eb7e8a18f311fffd70dc0ec1294b
C17 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/ACCEPTANCE_PLAN.md | 5ae761882cb3ce4345b904552a6f03f3dce10a891729c37816ed0078a016a888
C18 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/REQUESTS.json | f04d12b251f82e2786879a5a208fb68b7bef33c65965081986a6b22453b9b517
C19 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/records/freeze.txt | a046ba8704dea3b7a1f69dc99a377c24a2ac61d0960c4b7734ba801d477be40c
C20 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/records/verify_local.txt | 1e6a16bd2472d26751872b30082cd846d4b5a594ed6735f90ad0a7d5347bb7ce
C21 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/records/scope_before_gate.txt | 83edea7ed02ffd680f1cae1d97000e133ded51d450726eceeb2be0788ad04577
C22 | output | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/records/verify_local.txt | regex ^RESULT: PASS$ | exactly 1
C23 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
