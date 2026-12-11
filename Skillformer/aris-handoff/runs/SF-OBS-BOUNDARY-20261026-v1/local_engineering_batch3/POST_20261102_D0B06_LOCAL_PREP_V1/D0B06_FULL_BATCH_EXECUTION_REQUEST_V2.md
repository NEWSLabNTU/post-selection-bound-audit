# 下一批 40 个 D0 `d0b06` 执行请求 v1（未批准）

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_LIMITED_REVIEW / DO_NOT_EXECUTE`。

本请求只固定未来可能执行的 `control-upload → 工程验收并 record-result PASS → batch-extract`。本地准备没有连接服务器，没有初始化或修改真实 batch policy 条目，也没有读取 DB、地图、mini、数值数组、排除文件或另一主线文件。

## 1. 固定对象

- contract / batch / future policy entry / role：`SF-OBS-BOUNDARY-20261026-v1` / `d0b06` / `scaleout_batch_d0b06` / `D0`；
- plan SHA-256：`22ab062e9448c037a8283e9555f24bf92a5eae0b3966944e0e80a62b64352c4e`；
- canonical batch spec SHA-256：`5b1dc8c8f5211be061ea8261f02854ba80e149e536e7b12f743c637435477c03`；
- control script / manifest SHA-256：`b89e96ce2d295574bef1d83a79382117e388ba557d8ff71fb14cda4af0e570d1` / `926419405c08a49d1d52f82deb17f8b54fdbdb6364fae3f0defe5de2536c3af7`；
- control script 大小：`790,437 B < 1,048,576 B`；1 MiB 只是 runner v4 的上传载荷上限，不是资源门槛；
- batch_sources_v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- D0 ledger revision 104 SHA-256：`b2f829357c4efc040696f5bc66340317a47fc872fa024a83c99cfb348739a2e7`；
- 历史首个 D0 `2021.05.14.00.01.18_veh-30` 已明确排除；
- 新时钟记录 SHA-256：`58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4`；记录于 `2026-11-02T19:52:00.583204+08:00` 左右，server offset `-242 s`、round trip `1.093 s`，driver 公式值 `-274 >= -300`；
- preparer v5 / bundle validator v2 / static validator v1 SHA-256：`dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c` / `dc9cc4b5aba1f24b1aea073262b3505fe77cb4745d0f70f3871d89fa712555ee` / `07d24146230a2c30b6ae06659c0784e7032e82f629b54e3e3192d03d326a0ce8`；
- gate v10 / runner v4 / driver v13 / worker v13 SHA-256：`be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b` / `a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` / `0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0`；
- T8 通用共存决定 JSON SHA-256：`7d2a41b15444397e08a16d88d9bda30cb6cb1ac23eae54bf29536de260e51f67`；作业名固定为 `T8`，用户原文 MD SHA 为 `cc26f2b66d0a7343d34a85b10e7d63d5b9ff1f0a4886b90b22477850848c4269`，另一主线回复 SHA 为 `4dc50e13b6bb3fca2ec121140a76d041a921e1fa1525dc8a7b56efda4321697f`。

## 2. 固定父日志与规划量

父日志来自 revision 104 的 `NOT_STARTED`，排除历史首个 D0 后按字典序取前 40 个，无重复：

1. `2021.08.23.19.47.22_veh-42`（Pittsburgh）
2. `2021.08.25.08.01.53_veh-51`（Singapore）
3. `2021.08.25.13.48.45_veh-28`（Boston）
4. `2021.08.25.17.17.57_veh-42`（Pittsburgh）
5. `2021.08.25.17.22.01_veh-41`（Boston）
6. `2021.08.25.17.54.16_veh-42`（Pittsburgh）
7. `2021.08.25.17.55.51_veh-41`（Boston）
8. `2021.08.25.18.29.43_veh-42`（Pittsburgh）
9. `2021.08.25.19.06.07_veh-42`（Pittsburgh）
10. `2021.08.25.19.22.51_veh-41`（Boston）
11. `2021.08.25.19.45.41_veh-42`（Pittsburgh）
12. `2021.08.25.20.20.58_veh-42`（Pittsburgh）
13. `2021.08.27.17.45.33_veh-40`（Boston）
14. `2021.08.27.18.20.07_veh-40`（Boston）
15. `2021.08.30.07.18.25_veh-51`（Singapore）
16. `2021.08.30.08.35.28_veh-51`（Singapore）
17. `2021.08.31.14.55.32_veh-08`（Pittsburgh）
18. `2021.09.02.13.11.17_veh-40`（Boston）
19. `2021.09.02.13.53.58_veh-40`（Boston）
20. `2021.09.02.14.28.39_veh-40`（Boston）
21. `2021.09.02.17.40.11_veh-40`（Boston）
22. `2021.09.02.18.12.27_veh-40`（Boston）
23. `2021.09.02.18.43.39_veh-40`（Boston）
24. `2021.09.02.19.27.43_veh-40`（Boston）
25. `2021.09.03.16.25.50_veh-42`（Pittsburgh）
26. `2021.09.03.17.02.10_veh-42`（Pittsburgh）
27. `2021.09.03.17.40.20_veh-42`（Pittsburgh）
28. `2021.09.07.13.26.54_veh-40`（Boston）
29. `2021.09.07.14.03.48_veh-40`（Boston）
30. `2021.09.07.14.51.48_veh-40`（Boston）
31. `2021.09.07.15.28.24_veh-40`（Boston）
32. `2021.09.08.02.30.38_veh-51`（Singapore）
33. `2021.09.08.03.13.47_veh-51`（Singapore）
34. `2021.09.08.03.54.54_veh-51`（Singapore）
35. `2021.09.10.03.54.15_veh-51`（Singapore）
36. `2021.09.10.05.48.49_veh-49`（Singapore）
37. `2021.09.10.06.18.56_veh-51`（Singapore）
38. `2021.09.10.06.21.57_veh-52`（Singapore）
39. `2021.09.10.06.24.49_veh-49`（Singapore）
40. `2021.09.10.06.56.28_veh-52`（Singapore）

城市分布固定为 Boston 17、Pittsburgh 11、Singapore 12。冻结 `grid_points=13,708`、`valid_anchors_provisional=10,767`、258 个 DB 分片、分片总字节 `9,460,576,256 B`。冻结 grid 与 provisional anchors 只是规划字段，不是 extractor grid。

逐父日志 `(shard+map)` 合计 `19,645,333,504 B`；按既有六点 D0/V0 的中位比例 `1.35558785353449` 粗估物理读约 `26,630,975,477 B`，缓存和共享负载未覆盖，故不是保证或门槛。物理读硬上限合计 `105,544,679,424 B`，rchar 硬上限合计 `281,426,264,064 B`，输出 cap 合计 `3,191,865,344 B`。

规划活动时间 `3,107 s`；加 40 次 30 秒最小双采样间隔及 40 次 60 秒冷却、且没有额外门禁等待时约 `6,707 s`（1 小时 51 分 47 秒）。逐父日志 timeout+冷却的无门禁等待上界为 `45,600 s`，再计每个父日志最多 1,800 秒门禁等待的完整上界为 `117,600 s`；由于 cutoff 存在，不保证 40 个或其中任意数量全部完成。

## 3. 工程验收与部分完成

- 每个父日志须满足 D0 正式工程验收，尤其 `records + formal_exclusions = extractor_grid`；extractor grid 从固定时间线按正式规则重算，不与冻结 `grid_points` 混用。
- 完整批次固定使用 `validate_full_batch_acceptance_v4.py`（SHA-256 `7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067`）。
- cutoff 前未启动的父日志保持 `NOT_STARTED`，下一批再跑；runner 非成功退出且不得直接登记 batch-extract PASS 或 FAILED，须保留证据并由用户决定部分完成的登记方式。
- 已进入 `RUNNING` 的父日志若门禁或提取失败，则保留失败历史并转为 `FAILED_PRESERVED`，整批立即停止；不得静默重试或跳到下一父日志。

## 4. 时间与最晚结束证明

plan 固定 `mainline_time_clock_basis=local`、开始截止 `2026-11-02 23:00+08:00`、另一主线下一动作 `2026-11-03 00:30+08:00`、policy 到期 `2026-11-02 23:50+08:00`。driver 的真实启动 cutoff 为：

```text
min(23:00, 00:30 - 2880 s) - 300 s = 22:55:00+08:00
```

单父日志 worker SSH 本机上限为 `3000 s`。最后一个父日志若被启动，必严格早于 22:55，因此严格早于 23:45 返回；这早于 23:50 policy 到期，也早于 00:30 的另一主线时刻。时钟记录在整批上界内仍处于 24 小时有效期；未来执行前仍须由真实 `validate_plan` 复核。

## 5. 等待、失败、占用与 T8 共存

- 四项硬门槛不变：load1 `<=24.0`、MemAvailable `>=8 GiB`、I/O PSI some avg60 `<=10.0`、full avg60 `<=5.0`；真正放行要求连续两次 some `<=2.0`、full `<=1.0`。
- control-upload 与每个父日志在首次服务器写入/数据读取前最多等待 1,800 秒；一直不满足则 fail-closed。
- 任一步失败、断线、超时、身份/SHA 不符或状态不明都停止、保留证据和占用；不重试、不清理、不自动重连、不放宽。
- 未来 occupancy window 建议固定为 `d0b06-t8-coexist-hold`。正式批准时必须按当时事实填写：若 T8 仍运行，则 `running=true` 并绑定上述 T8 决定 JSON、作业名、用户原文 SHA 和回复 SHA；若没有另一主线动作，则 `running=false` 且五个共存字段必须全为 `null`。
- 用户担保占用的含义仍是不给另一主线新增批准行；若 T8 已经在运行，它可继续运行。本批 CPU 提取不得在 GPU 启动进程，不写 T8 的部署目录、写域或数据根；每个服务器动作的起止时间须记录。
- 不访问 B、mini、`data/h5`、`runtime`、GPU 或另一主线文件。

## 6. 固定命令（现在不得运行）

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b06' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b06' 'batch-extract'
```

未来每个动作必须有单独 approval JSON 和执行方式记录，只对固定 runner 命令申请 `sandbox_permissions=require_escalated`；runner 返回或提权被拒后先 close，再读证据。control-upload 工程验收并 record-result PASS 后才可打开 batch-extract。

Claude 对本批有限复审 PASS、真实条目另行全锁初始化且用户逐项批准前，上述命令不得运行。本请求不授权任何服务器连接、真实数据读取、GPU、K、A4、训练或其他父日志。
