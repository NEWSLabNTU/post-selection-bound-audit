# CL812 四窗配对演练结果与本机摘要命令停步记录

Tier 2 - 四窗演练可独立复核。将其扩展解释为完整 matched 验收会漏掉数值分支；已传分片需核对接收端边界后才能续接。
Action: none

## 第 0 步及已完成的验收

1. 派发 r2 与补充 01 至 05 共同管辖。补充 03 对应的核对已找到完整正式账本的全部 795 个 matched 窗。补充 04 将四窗单车日和 795 窗数值比较拆开。补充 05 授权构造名次和 B10 门演练回执；真实回执由 CL807 产出后另行绑定。验收计划在第一次入口验收前冻结，14 条 claims 相符。CL812 候选包部署到 241 的 /home/thsxw/cl812_s06_rehearsal_01/candidate_01，部署回读记录在第 3576 号调用。[C01][C02][C03][C04]
2. 2026-12-01 00:15:44 至 00:21:47，241 第 3593 号调用完成四窗演练，返回 0。原包正式侧及证书侧的动作、窗、评分回执、半径和半径回执共 10 份文件逐字节一致。T6 与分解残差反例各保留受影响窗 3,256 行，分别触发 104 行和 1 行超限，整窗标记及去掉原两处超限抛出后的同输入算术均通过。执行器还比较了异常真值窗和其余健康窗。[C03][C05][C06][C07]
3. 共 27 个入口二打开前拒绝，另测入口一身份摘要不符。正常打分的四窗均只取一次。证书读取失败及证书侧 F3 失败均保留正式输出，正式主路径故障时备份与基线一致。四窗入口一的两项 F3 不可计算，入口二的描述回执完整保留两个空均值、两个空上界及评估身份。第 3618 号调用对属性 4、7、10 的已存结果及反例完成独立复核。演练使用一次性目录里的合成 H5 和访问日志。[C03][C05][C06][C07]

## 首次错误及传输停点

4. 我在本机汇总材料时给 PowerShell 的 LiteralPath 参数传入带星号的文件名，导致两份解锁草稿的摘要未取得。首个响应报告 Windows 文件名语法错误。同一调用稍后读取传输日志成功，命令的总退出码为 0。只列目录可见两份草稿及一份访问日志模板。未重做失败的摘要操作。根据核对纪律 v4 A6 停止本轮执行。[C08][C09][C10]
5. 本轮选用限速复制，源端最高设为每秒 8 MiB，逐批核查最近 60 批步时的滚动中位数。源端 00:06:00 至 00:24:03 累计观察 2,634 批，基线 0.392662320 秒，峰值 0.403213637 秒，停止线 0.431928552 秒。已停止本机中继 PID 36660。最后有双端回执的第 64 批累计 1,548,697,069 字节，含四窗配对及部分完整正式账本。第 65 批有源端记录，本机中继目录缺该批接收记录，接收端实际边界待只读复核。未删除分片。未向任何远端进程发停止信号。[C09][C11][C12]
6. 第 0 步实测 241 的 /home 可用 3,070,986,027,008 字节；完整正式账本 19,399,566,944 字节，818 窗半成品 9,064,795,967 字节，四窗正式和证书各 57,041,069、57,204,032 字节。尚缺完整传输后的 241 全文件重算、实际 818 窗打开前拒绝、第 2 项的完整 matched 入口复核和第 9b 项的数值正反例。完整证书配对整链按补充 01 另候通知。未访问真实开发 H5，未签解锁，未向共享日志追加。[C04][C06][C09][C11][C13]

## 前提与核对范围

| 角色 | 支撑的条目与范围 |
|---|---|
| 前提 1–3 | 同目录验收计划及提交回执、候选包清单、入口及逐项检查程序；第 3593 号 stdout 第 35–74 行，第 3618 号 stdout 第 35 行，第 3619 号 stdout 第 35–96 行。后者取回正式摘要、证书侧描述、故障记录与配对验收回执。本机重建的配对回执与 241 原件的 947 字节及摘要相符。[C01][C03][C05][C06][C07] |
| 前提 4 | 首次命令响应摘录与只读诊断；两份 JSON 草稿的摘要仍待核算。日志模板位于 drafts/DEV_TRUTH_ACCESS_LOG_ENTRY_DRAFT.md。[C08][C09] |
| 前提 5–6 | 142 及 241 各次中继调用编号、时间和相应目录见扫描底单；核至最后一份已持久化的对应端回执。第 65 批是否已写入 241 仍待核实。最终整文件摘要清单和护栏结束回执缺失。两台主机的磁盘和账本体积首次实测见第 0 步读回。[C09][C11][C12][C13] |
| 工具与背景 | 本机脚本扫描范围为本任务的操作源码、指定 SSH 包装器的本次回执和当前交互记录。第 3576、3593、3601、3605、3616、3618、3619 号的请求、标准输出和错误文件均核过摘要；逐份行数和命令扫描已保存。较早步骤沿用各自扫描件。补充 02 限定的会话记录目录未检索。CPU 程序依赖按原入口读取。[C03][C11] |

若批准恢复，可按两份草稿的确切文件名核算摘要，先只读核对两端第 65 批的实存前缀及全部已确认分片，再开新的受护栏约束的接续批次。完整复核之前保留本轮全部原件与四窗结果。

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/ACCEPTANCE_PLAN_CL812_S04_S05_CANDIDATE_01.md | d4a016e7eedc8ff2697dfe9eb60a2de1e381aaae6a48e5418a387fad567703cb
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S05_PLAN_GATE.txt | 58affdb6b2093c09416cc41fdef0b6b5f26ef9a950ef48c7d13ae9483c82127c
C03 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S05_COLLECT_RAW.txt | 2f0b77522f87df1ccca8f0894b27908267d8ebae7fe2ee8dc31ae556d7ae9a98
C04 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_04_CL812_PROPERTY9_SPLIT_AND_F3_RECEIPT.md | 7a155aa56b8f64f6bbc9df51ce31c0048586505ed44ffe19b1edbd5065e05aa8
C05 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/PAIR_ACCEPTANCE_241.json | aad6c23bb141926a005f6166a82a698d9fecb822a816ded679b87b749d97b37c
C06 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/verify_pair.py | e0290bdc9430aed5874bcadcb0af5795a4107ef86eb37ad3a89df6fa796032a9
C07 | output | cl131_post_seed2_tools/phase_b/ssh_log/3618_10.4.42.241/stdout.txt | regex P7 P10 P4 stored positives and counterexamples PASS | exactly 1
C08 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S05_HASH_TOOL_FIRST_RESPONSE.txt | 0ad0207c2a00a67a89b916facaa1c77fb45581d5fe0be77022f72dbd67c62b55
C09 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S05_STOP_DIAG.txt | b4481f478314799a84a13d4e2c7c0ac81639797c7b70952a4381a5bc93895e7d
C10 | line | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 19 | contains "工具、守卫或检查拒绝执行"
C11 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S05_STOP_SCAN.txt | f5f7ed487c5972111e3ef096364a2f3f9ec01cd203037d8fde9ce59a023df5c9
C12 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S04_TRANSFER_RAW.txt | 19549dc2d566da057668857b61300755ff08d9bc5b0dbe6d772d7d547be12ce9
C13 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S02_READBACK.txt | b9a6410a3fa9f502317538104c84b6b5711ca628103fe5218c67502c2c0dc94f
```
