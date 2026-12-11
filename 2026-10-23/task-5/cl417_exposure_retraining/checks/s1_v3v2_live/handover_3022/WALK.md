# CL417 S1 241 接管执行顺序

Tier 2
Action: launch the approved single server-side checkpoint observer
Written 2026-11-25 17:06 UTC+08

1. 第 0 步，本轮派发及回执的字节、同载摘要和末行 PASS 已相合。当时无与派发理由冲突的原始观察。按收到的迁移指令先令本地静默，以已完成 #3022 的连续 1–23 为边界 [C01][C02][C03][C15][C23]。
2. 运行前先核清单和冻结参数。C05 以原字节通过管道送入 Bash，C06 用 C05 原始 stdout 为实参。交接程序仅写新任务控制树 [C04][C05][C07][C14][C18]。
3. 通过 C07 发送一次 stage。两个 native ID、生产 v3 的 job/entry 出生、主机 UID/boot、落位 pins 由安装读回同时核实。先运行本地 stage 核对，远端退出零且全部匹配后进入下一步 [C06][C10][C11][C14][C18]。
4. 通过 C07 发送一次 activate。独占预留及进程锁单独建立，观察器拥有独立 session。发送不明则保全，不重发，在绑定入口仅作独立身份和回执读回 [C06][C07][C10][C12][C13][C17]。
5. 结束 activate 的 SSH 后，按最近步速估计第 24 轮发布及比较所需时长，再作有界 status 读回。读实际 PID、birth、SID、boot、排他锁以及第一份包含新 epoch 的原始和 judge 摘要。若尚未完成，在有发布依据时才补必要读回。持续本地静默，除非独立读回证明远端无接管者且能安全恢复 [C03][C06][C07][C10][C13][C15][C17]。
6. 比较逐份保存，末轮或首个差异退出。在同一 root 下读 state.json、observer.log 和 records/after_NNN/receipt.json；实际不符时保留原件并报告。训练停机权留负责人 [C01][C04][C05][C07][C14]。

## 验收及前提

计划在执行本地替身前已摘要固定。替身结果、冻结清单输出和命令扫描均保留。已存 #3022 原始回执判定、程序字节和新请求是可执行前提。扫描尾段缺少的执行和远端证据由后续 C07 编号及验证输出添列 [C03][C08][C09][C17][C18][C19][C20][C21][C22]。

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
