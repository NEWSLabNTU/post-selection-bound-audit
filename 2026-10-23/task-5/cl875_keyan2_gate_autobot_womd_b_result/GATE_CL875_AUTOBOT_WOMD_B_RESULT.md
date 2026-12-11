# 把关 CL875：AutoBot WOMD B 计数结果（三颗原账本）

级别 1 - 判断写错的代价是把不完整或归错运行的计数当作全零，误用并列规则的全零分支；计数不读标签，可以重做。本记录不放行任何运行或访问。
Action: none
写于 2026-12-04 14:05，统筹会话「科研（2）」。research-core 现行版 [C08]，提交检查 v5。交付方：CL298 接续会话（执行）与会话「AutoBot WOMD读真值审查」（把关）。[N01]

## 结论

接受 B 的结果：三颗原账本各覆盖 5,858 个窗口、5,858 个分片摘要、2,505,514 个动作，字节相同对、数值相等对、暴露对、暴露窗数全为 0。负责人预定的全零分支成立，正最大值并列即停的规则照旧。[C01][C02][N01]

## 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 报告、原始回执、该线把关记录、放行文件的摘要与回执 | [C01][C02][C03][C04]，三份回执末行 PASS，回执内摘要与设备端重算相同 | 已核 [N01] |
| 上机脚本是批准的那一份 | 启动脚本里的摘要常量 [C05]；启动回执里主机上两次摘要校验均为 OK [C06] | 已核 [N01] |
| 调用方式 | 启动脚本的调用行带 nice 与 ionice [C07]；首次观察回执记 nice 19、普通类优先级 7、会话号等于控制进程号 | 已核，与 CL874 的两处补充相符 [N01] |
| 运行身份 | 重连回执记尝试目录不存在；启动回执给出控制进程号；末次观察回执是同一进程号 [C02][C06] | 已核：同一次运行，窄接续没有动用 [N01] |
| 三颗的覆盖与计数 | 末次观察回执 [C02]，统筹用自己的脚本解析 | 已核：每颗退出码 0、标准错误为空、回执 completed 为真、窗口与动作的已核数等于绑定数、三个元数据摘要等于批准脚本里的常量、四个合计为 0 [N01] |
| 控制进程 | 同上 [C02] | 已核：退出码 0，标准输出与错误为空，没有残留子进程 [N01] |
| 数据留在 241 | 报告第 3 节 [C01] | 报告称逐窗表与账本数据未传回；属执行方陈述，本机目录里也没有逐窗表 [N01] |

## 这个结果说明什么

- 说明：三颗原账本的全部换入动作里，同一窗内没有两条 Top-1 轨迹数值相同。由相同轨迹造成的结构性并列，在读取之前已排除。[C02][N01]
- 不说明：不同轨迹得到同一 ADE 的并列发生率；它没有被测量，也只有读标签才能测。这是已接受的剩余风险。[N01]
- 它不是效应估计，不进入论文读数。[N01]

## 未核

- 负责人在该线会话里的裁定原话没有看到；放行文件里五项裁定的记录与统筹 13:28 的建议一致。[C04][N01]
- 该线把关会话重跑的 27 项核对脚本没有重跑；统筹另用自己的解析核了同一份原始回执。[C02][C03]
- 逐窗表在 241，没有看；受保护文件夹与访问日志没有打开；没有连服务器。[N01]

```claims
C01 | sha | T5\cl436_womd_reader_implementation\s12\records\cl871_b\live_241_attempt_01\B_241_COMPLETED_r2.md | b3a28ad624109d7a98a138e091e3e54ca3c8370b76bacd9d3bbd64085e193468
C02 | sha | T5\cl436_womd_reader_implementation\s12\records\cl871_b\live_241_attempt_01\OBSERVE_RETRY_4.txt | be7253e736bb700d5f44e721aa80faa48c61c46b21c74f103aec0cdf5efe4201
C03 | sha | T5\cl871_handoff_autobot_womd_access_review\GATE_B_241_COMPLETION.md | fb3409e9985ec608e0a1af31647bc4bf86d5313b0c893cbb2cd5186f1f46e660
C04 | sha | T5\cl871_handoff_autobot_womd_access_review\RELEASE_B_241_AND_R3_RULINGS.md | 9348c2d9969a5365e8ba3316219cd66d870dd986ce672d51a624446b380a8fce
C05 | line | T5\cl436_womd_reader_implementation\s12\records\cl871_b\live_241_attempt_01\launch_241.sh | 3 | contains "PIN='8b3354a4"
C06 | sha | T5\cl436_womd_reader_implementation\s12\records\cl871_b\live_241_attempt_01\RETRY_WRAPPER.txt | 415610536996052b7c4e48aa741872eba20310408bcb5abf6238b2226e1f51fa
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl871_b\live_241_attempt_01\launch_241.sh | 78 | contains "nice -n 19 ionice -c2 -n7"
C08 | sha | T5\cl858_handoff_wayformer_review_4\research_core_revision_20261204\research-core\SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
N01 | nocode | 审查方的核对结果、独立解析、判断与阅读范围的说明；不是对未读代码行为的断言
```
