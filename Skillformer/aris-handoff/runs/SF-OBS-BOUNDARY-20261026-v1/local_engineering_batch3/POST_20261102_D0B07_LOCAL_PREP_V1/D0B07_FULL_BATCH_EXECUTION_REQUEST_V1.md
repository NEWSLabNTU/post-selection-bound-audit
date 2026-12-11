# 下一批 40 个 D0：d0b07 执行请求 v1（未批准）

状态：LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_LIMITED_REVIEW / DO_NOT_EXECUTE。

本请求只固定未来可能执行的 control-upload → 工程验收并 record-result PASS → batch-extract。此次本地准备没有连接服务器，没有初始化或修改真实 policy 条目，也没有读取 DB、地图、mini、数值数组、排除文件或另一主线文件。

## 1. 固定对象

- contract / batch / future policy entry / role：SF-OBS-BOUNDARY-20261026-v1 / d0b07 / scaleout_batch_d0b07 / D0。
- plan SHA-256：d68ac602308806211e3b6c267391c7cb1f84bdc98c3f3254fc0b342099768ed6。
- canonical batch spec SHA-256：74c3c202e0c4090229290abc4bad988ea78a1b62cb6f70465f2b6232f44824d4。
- control script / manifest SHA-256：acfe593f39dab56c72a558dcf094cfe766a6518bfbd2691938fa6ebb251b4c3a / fb05789d22079355ee2e0f5f2e17fd3d9da810f910cfa6de3db8a8fbf4f137bf。
- control script 大小：801,455 B，小于 1,048,576 B；40 个父日志全部容纳，不需要缩减。1 MiB 只是 runner v4 的上传载荷上限，不是资源门槛。
- upload list SHA-256：59a062f1ed523d87969c9a904c8a756d17f39ba8eaff93373222021c27f9b861。
- batch_sources_v3 SHA-256：e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd。
- D0 ledger revision 184 SHA-256：58395a29f5adff25804565e476dbe252d8b5c503f566a65732f95b6220bb9f64。
- 历史首个 D0 2021.05.14.00.01.18_veh-30 已明确排除。
- t8c1102b 时钟记录 SHA-256：58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4；测量时刻约为 2026-11-02 19:52:00.583204+08:00，server offset -242 s、round trip 1.093 s，driver 公式值 -274 >= -300。
- preparer v5 / bundle verifier v2 / static checker v1 SHA-256：dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c / dc9cc4b5aba1f24b1aea073262b3505fe77cb4745d0f70f3871d89fa712555ee / 07d24146230a2c30b6ae06659c0784e7032e82f629b54e3e3192d03d326a0ce8。
- gate v10 / runner v4 / driver v13 / worker v13 SHA-256：be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b / a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d / 630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9 / 0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0。
- ledger v2 / full-batch acceptance v4 SHA-256：e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5 / 7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067。

## 2. 固定父日志与规划量

父日志来自 revision 184 的 NOT_STARTED，排除历史首个 D0 后按字典序取前 40 个，无重复。40 个全部放入上传脚本：

1. 2021.09.10.07.02.31_veh-51（Singapore）
2. 2021.09.10.07.07.06_veh-49（Singapore）
3. 2021.09.10.07.30.47_veh-52（Singapore）
4. 2021.09.10.08.00.27_veh-51（Singapore）
5. 2021.09.10.14.26.51_veh-45（Pittsburgh）
6. 2021.09.13.14.24.27_veh-45（Pittsburgh）
7. 2021.09.13.18.55.23_veh-45（Pittsburgh）
8. 2021.09.13.19.54.06_veh-45（Pittsburgh）
9. 2021.09.15.13.26.07_veh-45（Pittsburgh）
10. 2021.09.15.14.18.26_veh-45（Pittsburgh）
11. 2021.09.15.14.57.57_veh-45（Pittsburgh）
12. 2021.09.15.17.01.41_veh-45（Pittsburgh）
13. 2021.09.15.17.41.38_veh-45（Pittsburgh）
14. 2021.09.15.18.28.05_veh-45（Pittsburgh）
15. 2021.09.24.02.09.56_veh-51（Singapore）
16. 2021.09.24.03.34.47_veh-51（Singapore）
17. 2021.09.24.05.44.10_veh-51（Singapore）
18. 2021.09.24.07.27.21_veh-51（Singapore）
19. 2021.09.24.08.02.36_veh-51（Singapore）
20. 2021.09.27.14.45.42_veh-44（Pittsburgh）
21. 2021.09.27.17.06.43_veh-44（Pittsburgh）
22. 2021.09.27.17.52.47_veh-44（Pittsburgh）
23. 2021.09.27.18.51.35_veh-44（Pittsburgh）
24. 2021.09.27.19.43.19_veh-44（Pittsburgh）
25. 2021.09.28.00.37.22_veh-53（Singapore）
26. 2021.09.28.00.58.30_veh-50（Singapore）
27. 2021.09.28.01.14.43_veh-53（Singapore）
28. 2021.09.28.01.36.44_veh-50（Singapore）
29. 2021.09.28.01.50.04_veh-53（Singapore）
30. 2021.09.28.02.16.28_veh-50（Singapore）
31. 2021.09.28.02.47.24_veh-53（Singapore）
32. 2021.09.28.02.54.23_veh-50（Singapore）
33. 2021.09.28.03.23.36_veh-53（Singapore）
34. 2021.09.28.03.58.38_veh-53（Singapore）
35. 2021.09.28.04.07.40_veh-50（Singapore）
36. 2021.09.28.05.46.14_veh-50（Singapore）
37. 2021.09.28.06.03.45_veh-53（Singapore）
38. 2021.09.28.06.24.06_veh-50（Singapore）
39. 2021.09.28.06.53.26_veh-53（Singapore）
40. 2021.09.28.06.59.11_veh-50（Singapore）

城市分布为 Pittsburgh 15、Singapore 25。冻结 grid_points=16,578、valid_anchors_provisional=13,406、284 个 DB 分片、分片总字节 8,618,790,912 B。冻结 grid 与 provisional anchors 只是规划字段，不是 extractor grid。

| 城市 | 父日志 | grid | provisional | read 硬上限 B | rchar 硬上限 B | output cap B |
|---|---:|---:|---:|---:|---:|---:|
| Pittsburgh | 15 | 7,149 | 5,684 | 39,010,791,424 | 129,782,628,352 | 1,649,410,048 |
| Singapore | 25 | 9,429 | 7,722 | 66,248,142,848 | 188,387,803,136 | 2,187,329,536 |
| 合计 | 40 | 16,578 | 13,406 | 105,258,934,272 | 318,170,431,488 | 3,836,739,584 |

逐父日志 shard+map 合计 19,359,588,352 B；按既有六点 D0/V0 的中位比例 1.35558785353449 粗估物理读约 26,243,622,819 B。缓存和共享负载未覆盖，因此估算不是保证或门槛。

规划活动时间 3,766 s；加 40 次 30 秒最小双采样间隔和 40 次 60 秒冷却、且没有额外门禁等待时约 7,366 s（2 小时 2 分 46 秒）。逐父日志 timeout+冷却上界为 45,600 s；再计每个父日志最多 1,800 秒门禁等待的完整上界为 117,600 s。cutoff 会让未启动父日志保持 NOT_STARTED，因此不保证 40 个或任意更小数量全部完成。

## 3. 本地校验结果

- validate_scaleout_bundle_v2 exit 0，结果 SHA-256：e2dd6e92ce1583bb14c37c832479c7abb80c550b2963d6e7ed88698aca9d7c25；状态 STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED。
- validate_scaleout_batch_static_v1 exit 0，结果 SHA-256：d4fd6f87469519ca4349dd5c181743b0c6d71df83e1790e7323214b8d90d6540；状态 PASS_LOCAL_STATIC_CHECK_NOT_AUTHORIZED。
- 校验器确认 40 个父日志字典序、revision 184、120 个上传文件、全部 ledger state 为 NOT_STARTED、每条 worker argv 与真实 driver 一致、CUDA_VISIBLE_DEVICES= 恰好一次且为空、历史父日志缺席。
- 最长本机证据路径为 232 个字符，小于 240。
- 固定时间得到 cutoff 06:55+08:00，policy expiry 比 cutoff+3000秒多 300 秒。

## 4. 时间与最晚结束证明

plan 固定 mainline_time_clock_basis=local、开始截止 2026-11-03 07:00+08:00、另一主线下一动作 2026-11-03 09:00+08:00、policy 到期 2026-11-03 07:50+08:00。driver 的真实启动 cutoff 为：

min(07:00, 09:00 - 2880 s) - 300 s = 06:55:00+08:00。

单父日志 worker SSH 本机上限为 3000 s。最后一个父日志若被启动，必严格早于 06:55，因此严格早于 07:45 返回；这早于 07:50 policy expiry，也早于 09:00 的另一主线时刻。时钟记录从测量到 07:50 约 11 小时 58 分，在 24 小时有效期内；未来每一步启动前仍须重新读取本机时间并由真实 validate_plan 复核。

## 5. 工程验收、失败和部分完成

- 四项硬门槛及放行条件不变：load1 <=24.0、MemAvailable >=8 GiB、I/O PSI some avg60 <=10.0、full avg60 <=5.0；真正放行要求连续两次 some <=2.0、full <=1.0。
- control-upload 与每个父日志在首次服务器写入或数据读取前最多等待 1,800 秒；一直不满足则 fail-closed。
- 每个父日志须满足 D0 正式工程验收，尤其 records + formal_exclusions = extractor_grid；extractor grid 从固定时间线按正式规则重算，不与冻结 grid_points 混用。
- 完整批次固定使用 validate_full_batch_acceptance_v4.py。
- cutoff 前未启动的父日志保持 NOT_STARTED，下一批再跑；runner 非成功退出且不得直接登记 batch-extract PASS 或 FAILED，须保留证据并由用户决定部分完成的登记方式。
- 已进入 RUNNING 的父日志若门禁或提取失败，则保留失败历史并转为 FAILED_PRESERVED，整批立即停止；不得静默重试或跳到下一父日志。
- 任一步失败、断线、超时、身份或 SHA 不符、状态不明均停止，保留证据和 hold；不重试、不清理、不自动重连、不放宽门槛。

## 6. 占用和共存字段

未来 occupancy window 建议使用 d0b07-scheduled-hold，但只有用户批准文本才能最终绑定。正式批准必须按届时事实填写：

- 若另一主线正在运行，running=true，并绑定一份经批准且 SHA 固定的通用共存决定文件、作业名、用户原文和另一主线回复 SHA；
- 若没有另一主线动作，running=false，全部共存字段必须为 null；
- hold 由用户担保且不会仅因时间到期自动释放；异常或状态未知时保持 hold，等待用户决定。

本批只做 CPU 提取，不在 GPU 启动进程，不写另一主线部署目录、写域或数据根；每次服务器动作的起止时间均须记录。不访问 B、mini、data/h5、runtime、GPU 或另一主线文件。

## 7. 固定 runner 命令（现在不得运行）

Control upload：

    & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b07' 'control-upload'

Batch extract：

    & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b07' 'batch-extract'

未来每个动作必须有单独 approval JSON 和执行方式记录，只对固定 runner 命令申请 sandbox_permissions=require_escalated；runner 返回或提权被拒后先 close，再读证据。control-upload 工程验收并 record-result PASS 后才可打开 batch-extract。

Claude 对本批有限核对 PASS、真实条目另行全锁初始化且用户明确批准前，上述命令不得运行。本请求不授权任何服务器连接、真实数据读取、GPU、K、A4、训练或其他父日志。
