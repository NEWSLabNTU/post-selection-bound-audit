# CL417 S1 从 #3022 移交到 241

Tier 2
Action: read-only record the accepted S1 transfer
Written 2026-11-25 17:26 UTC+08

1. **移交通过。** 本地用 #3022 封住连续通过的 1–23。241 以第 24 轮为首轮触发，17:22:42 写入正式回执。原比较器与 judge 均返回 0，E1–E5 通过，判定 `ALL_HOLD`，累计连续验证 1–24。第 24 轮 checkpoint 全局步数为 99,288。服务器 17:24:45 独立读回时已回到 `WAITING`。复核输出的末行是 `RESULT: HANDOVER_CONFIRMED` [C01][C02][C05][C13][C20][C23]。
2. 同一次观察器在两次独立读回都持排他锁。宿主 `newslab-server-241`，UID `1000090`，PID/SID `2934352`，出生 ticks `596217072`，boot `f109deb2-a488-4e80-afaa-480cf6c65d59`。比较仍对应原 v3 `a93dde243a8a4fddbdc3ff9f5bb9387b` 和 v2 `419f3d89d8a64662975b40c5c7da31c9` [C02][C03][C04][C05][C22]。
3. 本轮共 4 次 SSH。#3023 落位并核实际生产 job/entry 与装机摘要。#3024 是唯一激活，启动器尝试报告前已生成独立进程，报告代码读取未赋值的 `state`，因此外层返回 1。#3025 独立读到同一 PID 在比较第 24 轮，#3026 独立确认比较已通过并重算四个流的哈希。原控制器和已落位字节保留，后续以已验的只读入口查询 [C03][C04][C05][C10][C15][C16][C17][C18][C19][C20][C21]。

## 服务器证据与告警

控制根为 `/home/thsxw/cl417_exposure/s1_v3v2_live_20261125_3022`。首份回执在其 `records/after_023/receipt.json`，同目录保存原比较器 stdout、stderr 和独立 judge stdout、stderr。完整路径、时刻、执行参数及五份 SHA-256 记录在 `SERVER_FIRST_RECEIPT_INDEX.json`，原始只读 SSH 输出也保存了这些值 [C02][C05][C20]。

后续 checkpoint 发布由 241 本机观察器接续，桌面比较发送入口继续静默。需要查看告警时，使用本目录已验的 `status_direct_241.sh` 经登记 C07 包装器只读查询。其 state 段含 `phase`、连续验证轮次和 `last_receipt`。若有差异或不完整，`stop_reason` 与对应回执保留第一条差异或缺口，停止后续比较。顺利到第 100 轮时看 `phase=COMPLETE` 和 `last_receipt`，若提前结束看相应终止状态和已验证前缀 [C02][C13][C14][C21][C22]。

## 第 0 步、验收与前提

- 派发及相邻 PASS 摘要核对见 WALK 和 EVIDENCE 的接管前门禁。序列从已完成的 #3022 开始，现有本地调用均有配对回执。两次门禁和独立读回门禁均通过 [C01][C08][C09][C10][C13]。
- 本地验收以存档实际 judge 和合成反例核发布、错身份、首差异、残缺和丢回执。Windows 注入排他锁冲突，Linux 实锁由两次 241 回读核实 [C04][C05][C09][C11][C12]。
- 命令扫描和前提底单见 `records/scope_before_gate.txt` 与 `records/scope_after_gate.txt`。远端发送仅为四个编号所列。此轮未向训练发信号，也未向 M_Y 发送请求 [C06][C07][C15][C16][C17][C18]。

```claims
C01 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/records/invocation_0003/coverage.json | 8a9076ec02fff719363d17f4a280857c4d51115f11b9a83f683a0a017d969346
C02 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/SERVER_FIRST_RECEIPT_INDEX.json | a2aef599357a4d7042af82f8386828144879e0d6f52d6275b0aa127b9606f7fc
C03 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/records/stage_3023.txt | a1504069e0c479e2a7d6bddffe3984f32b1c18c21f606f0f379d7d887604dd5b
C04 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/records/readback_3025.txt | 3cf3e25f38994dd988f1ad5ee780421ba40b99c797c03820f4771a1f89a6749a
C05 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/records/readback_3026.txt | ebcf8732603ba525fda8b162e5e125c9ed73142e939b23748df04a7b41791d7d
C06 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/records/scope_before_gate.txt | 83edea7ed02ffd680f1cae1d97000e133ded51d450726eceeb2be0788ad04577
C07 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/records/scope_after_gate.txt | 226d464db500d61b2999607c38dd7bec2c6e819c9acde4c3a1c1373b32513820
C08 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/CLAIMS_WALK.txt | 948fe6de3b4e71eeebc781d686800c2f6b289131afde496f3f967bdc65832a8e
C09 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/CLAIMS_EVIDENCE.txt | 466ec874a2a1241c05bcf7189e1a33c59d6413a2a0aaee34b2912c0332921d3c
C10 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/CLAIMS_DIRECT_READBACK.txt | 5c357524d8b9dc48eab261ffc7e0f84d199a8b1f1b1c908dc904cf4dabe21c71
C11 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/DIRECT_READBACK_PLAN.md | e94752bfb1cd2175ce46d8cd54277a449ab53d2f17d21487117a5005b38a21fa
C12 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/ACCEPTANCE_PLAN.md | 5ae761882cb3ce4345b904552a6f03f3dce10a891729c37816ed0078a016a888
C13 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/LOCAL_SENDER_QUIESCENT.json | 0a9f51ffdac3827acbf823a48ee61b4b239b3ac08bdc6aee5fb8c7eea0c7d7e4
C14 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C15 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3023_10.4.42.241/meta.json | 65ccff7250a75f374ec2a7196ceb3cea7fc4f4ae7ae71f4aec2a346bb842e06b
C16 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3024_10.4.42.241/meta.json | e13464aa83ce376998fadf5d7c1d3d5cb2d03100b0cc2f7be0e546d51b0c2345
C17 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3025_10.4.42.241/meta.json | a892d02a833af8eb10cc6ad2e2dd13f1d6df63f2011da9e37b8487f6c5fa9d4a
C18 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3026_10.4.42.241/meta.json | 108a0f8eb0224cf6ddf42c0d6f6d8c6495a7122c9234ac348f3640b9cc81d0f1
C19 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3024_10.4.42.241/stderr.txt | 523bb7120b8080f4d2978aaa653c537989f92831859525efffef34a53cc26377
C20 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3026_10.4.42.241/stdout.txt | c51573f7e0f91622567453afb085bc6e22aa05f335c83376ab0996b48bebf36a
C21 | exec | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/status_direct_241.sh | da605f1dad34dfd0daae33b94448f8998f6ce484180914591f33ca3df5f7dfe6
C22 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/MANIFEST.json | 6cac2e139420adceb11e2365ec86b88c7acacc106d6137f601131a85ec549d89
C23 | output | cl417_exposure_retraining/checks/s1_v3v2_live/handover_3022/records/readback_3026.txt | regex ^RESULT: HANDOVER_CONFIRMED$ | exactly 1
```
