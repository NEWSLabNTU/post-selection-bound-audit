VERDICT: PASS

# 执行绑定第七次跨家族复审

复审者为 Codex（OpenAI / GPT 家族），实现者为 Claude Opus 5.5（Anthropic）。这是已知跨家族复审，沿用本会话，非 fresh。

## BLOCKING

无。第六轮 B1、B2 均已关闭。按用户采用的分级原则复核了授权、远端动作范围、成功验收与终态处理。

## NON-BLOCKING

无。第六轮的 `interrupted` 记录问题已关闭。准备 close 时收到中断，驱动只调用一次 close，将 `interrupted` 记为 true，再抛出原中断。干跑 H 的方法记录显示 `close_invocations=1`、`gate_left_open=false`、`interrupted=true`。

## 四项专门判断

1. **裸 VPN 命令符合用户原文和门禁语义。** 提权调用的完整命令为 `rasdial`，无参数、无重定向。普通权限的 `begin` 和 `finish` 分别记起点和转录结果。记录明确把提权上下文和转录归于操作者声明。取起点向下舍入到秒只会增大证据的表观年龄，且 `finish` 要求相对起点经过 0–120 秒。gate 核对无参数命令、退出码 0、固定方法 SHA、`require_escalated=true`、独立的 `NEWSLAB442` 行和时效。本轮用注入转录验证这条链，真实工具调用由实际操作者按方法执行。见 `vpn_record_v2.py:1–21,62–107`、`a4_action_common_v20.py:455–461`。
2. **B1 已关闭，四文件按同一次调用的一致性规则绑定。** `BEGIN.json` 和 `METHOD_RECORD.json` 的 schema、目录标签和起点相符，记录的结束时刻在允许窗口内，记录和证据的观测时间均对应同一舍入起点。记录与证据均须为规范 JSON，两个文本值均须等于从原始 `stdout.txt` 解码并归一化换行的结果，原始字节 SHA 须匹配方法记录。交给 gate 的证据 SHA 取自刚校验的字节。上轮的观测时间后移、断开状态原文配已连接文本这两条复现均被拒绝。见 `execute_delegated_action_v7.py:317–350,489–500`。
3. **B2 已关闭，两个输入标签都限制为普通名称。** 记录器和驱动接受 `[A-Za-z0-9][A-Za-z0-9_-]{0,63}`，并要求解析后的路径直接位于指定根目录下。记录器在创建目录或写文件前校验。驱动在读取对应证据及登记使用前校验 probe 和 VPN 标签，正式模式还要求固定根目录并拒绝 TEST 标签。路径类负例在记录器和驱动入口均被拒绝。见 `vpn_record_v2.py:51–59,67–85`、`execute_delegated_action_v7.py:306–314,471–500`。
4. **修复说明中的测试声明均有对应结果。** 核对了 `BINDINGS_V6/BINDING_REVIEW6_FIXES.md` 列出的用例与两个结果文件。覆盖两种历史复现、其余 VPN 一致性拒绝、记录器成功与拒绝、两处入口的标签拒绝、32 项 gate 故障矩阵、既有 runner 与复审绑定分支，以及中断标志和干跑 A–H。对应结果见 `BINDINGS_V6/EXECUTOR_V7_TEST_RESULT.json.txt` 的 `results` 和 `BINDINGS_V6/DRY_WALK_EXECUTOR_V7_RESULT.json.txt` 的逐场景键。

## ARIS Phase 2.5 核查

- 请求与清单 SHA 分别为 `ab2a4ed7037b224a2b622ddac406a7ee345b2384c42cb41ac0e5cd53660c48ab`、`f01cc242e85af61f2cf398e77a40a01a62a15fce2c542514bf0a58f733026d36`，与用户提供值一致。清单中 35 个文件的 SHA 均匹配。上传和 raw 启动计划在 V3、V4、V5、V6 间逐字节一致。
- 上传限于 41 个固定文件和指定目录，限额 120 s / 2 MiB。启动仍以前驱上传 PASS 为条件。raw 的 H=19,200、seed 1001、lr 3e-4、q=full、fp32、batch 32 均沿用原绑定。任务限额仍为 36,000 s / 44 MiB 输出 / 60 MiB 回传，共卡 cap 为 7,168 MiB，启动要求至少 9,216 MiB 空闲。见 `BINDINGS_V6/UPLOAD_REQUEST.md:9`、`BINDINGS_V6/RAW_LAUNCH_REQUEST.md:9`、`DEPLOY_DRAFTS_V5/raw/training_request.json:1`、`DEPLOY_DRAFTS_V5/bundle/formal_s6_train_v5.py:176`。
- 绑定变更未改动训练或评估路径。优化使用 D0 目标，V0 评估对照 V0 真实目标。两份计划保留各自的入口、结果目录与前驱条件。故障路径保留证据，传输结果不确定时按相应状态登记，close 子进程调用一次。见 `DEPLOY_DRAFTS_V5/bundle/formal_s6_train_v5.py:131–166`、`DEPLOY_DRAFTS_V5/bundle/formal_s6_train_v2.py:37–47`、`execute_delegated_action_v7.py:602–659`。

## 实际重跑

- Windows Python 3.9 `-B test_execute_delegated_action_v7.py`，退出 0，141 项通过。目录为 `test-evidence/Q244`。
- Windows Python 3.9 `-B dry_walk_executor_v7.py`，退出 0，A–H 通过。目录为 `test-evidence/P6fe`。在 policy 副本上使用真实 gate 和 runner，注入 SSH `Popen` 与 VPN 转录。
- 补充内存探针用 `-I -B` 验证匹配原始 SHA 的 CRLF 转录可通过，BEGIN 或 METHOD 标签不符、方法 SHA 不符均被拒绝。合成的非 UTF-8 转录未生成门禁证据。

本轮没有网络命令、真实 VPN 调用或提权调用。真实 policy、预注册和合同的前后 SHA 一致。本复审记录只提供审查结论。
