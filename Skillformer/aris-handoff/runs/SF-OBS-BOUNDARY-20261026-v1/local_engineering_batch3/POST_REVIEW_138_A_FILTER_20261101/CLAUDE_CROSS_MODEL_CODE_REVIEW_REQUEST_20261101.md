# Claude 跨模型代码复审请求：A input-only lidar filter v2

## 0. 身份与边界

- 代码作者：Codex。
- 本次复审者：Claude；请记录具体模型、会话是否 fresh、审查时间。
- 本次是 cross-model code review。Codex 复审 141 仅为 same-model
  provisional，不能代替本次。
- 只做静态只读复审；不要运行代码或测试，不连接服务器，不读取真实或
  mini 数据，不打开数值数组，不改文件，不改 policy，不发送其他 API
  包。
- 本次结论不授权服务器动作、A 批次、K 冻结或 Y_A。

## 1. 必读文件与固定 SHA-256

1. aris-handoff/tools/formal_a_lidar_filter_v2.py  
   3883a95872d4e5305e77e701c663afecdbed520b8a21b856d2f29e68f75d0344
2. aris-handoff/tools/test_formal_a_lidar_filter_v2.py  
   f2dcc72c9cf0b5b5d5a68301b23856c1f744e48f80287c95019884e63ffe253d
3. aris-handoff/tools/formal_a_lidar_filter_v1.py  
   0a425f66a5017125d798acc139d4357c5e84dbea92bffb417be3088873a93e6e
4. aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/
   local_engineering_batch3/POST_REVIEW_138_A_FILTER_20261101/
   A_LIDAR_FILTER_MATCHING_RULE_V2.md  
   52bb288d0273fb907cdedc89f4e6fccc296cf56ea3f76ebcb3ab5c08805cd2ac
5. .aris/traces/experiment-bridge/2026-10-27_run02/
   140-a-lidar-filter-code-same-model.response.md  
   a3a6c55fae8f0b5021d759bbecac35decece7e78bd5de53169cb27037a6fd437
6. .aris/traces/experiment-bridge/2026-10-27_run02/
   141-a-lidar-filter-v2-same-model.response.md  
   a62195af8d60e2640dea43f0f4487f60fed483a185d8f7064a76d70da788d946
7. aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/
   local_engineering_batch3/POST_REVIEW_138_A_FILTER_20261101/
   LOCAL_SYNTHETIC_TEST_ATTEMPT3/ 下全部文本文件；summary SHA  
   2687791862b27875a5b9b67c0069111acab6db400a286a2968eae9b9a3194508
8. 同目录 ATTEMPT1/2 的 summary、exit、stdout、stderr，确认失败和旧
   PASS 证据均被保留。
9. aris-handoff/tools/lab_timeline_probe_v2.py 中 anchor_grid、
   metadata_check 和 recording 输出。
10. aris-handoff/tools/validate_timeline_probe_v2.py 的 timeline 与
    metadata 重算。
11. aris-handoff/tools/formal_k_select_v3.py 的 stream consumer。
12. aris-handoff/AMENDMENT_REQUEST.md 末节已采纳决定、执行澄清和
    本地状态补记。
13. 本地总报告
    A_LIDAR_FILTER_LOCAL_IMPLEMENTATION_AND_REVIEW_REPORT_20261101.md  
    74231186d67036daef5f628544f603150c89f7ba85a23c5399f16e15a2dd4a32

## 2. 必查问题

1. review 140 的三个阻断是否真正关闭：
   - probe origin 是否从 segment bounds 正确重算；
   - 同一 parent/grid 的多身份是否在普通列表和跨 stream chunk 都
     失败关闭；
   - metadata_check 是否与 probe 一致地重算，并要求身份核验通过。
2. actual anchor 到理想 5 秒网格的 nearest/earlier-on-tie/严格
   小于 150 ms 是否正确。
3. 完整未来网格与提取器尾部网格是否正确分开；尾点、断档和历史不足
   是否不会被静默误收。
4. input-only 路径是否在结构上读不到 future pose、target、Y_A、
   DB、地图和数组值。
5. stream adapter 是否会在 K consumer 中导致空块、排序、重复、
   one-shot iterator 或部分消费问题。
6. CLI 的 SHA、canonical JSON、路径、符号链接、排他输出和异常路径
   是否失败关闭。
7. 测试是否独立覆盖规则，而不是用被测函数产生期望值；保存的
   ATTEMPT3 是否足以支持其声称的 13/13 两环境合成 PASS。
8. 报告是否诚实保留：
   - 现有数量只“初步相符”；
   - 正式 per-anchor lidar-vs-full comparison 未执行；
   - 正式 K 入口尚未集成；
   - K 阶段只是 lidar 代理 occupancy；
   - 通过或失败都不自动决定 A 批次授权。

## 3. 已知非阻塞候选

- Windows 无创建 symlink 权限时，测试函数直接 return 而非显式 skip；
  WSL 日志含该分支的预期拒绝。
- 写入失败/短写没有故障注入测试。
- 正式 K 入口尚未挂接。

请自行判断它们是否仍为非阻塞；不要沿用 Codex 的分级而不核对。

## 4. 输出格式

请输出唯一总判定 PASS 或 BLOCK，并分别列：

1. BLOCKING
2. NON-BLOCKING
3. 审查范围与未验证内容
4. 审查者身份（模型、家族、会话是否 fresh）

若 BLOCK，请给出可定位的文件和行号、最小反例或静态推理。不要修改
代码，不要自动放行或禁止 A 批次。
