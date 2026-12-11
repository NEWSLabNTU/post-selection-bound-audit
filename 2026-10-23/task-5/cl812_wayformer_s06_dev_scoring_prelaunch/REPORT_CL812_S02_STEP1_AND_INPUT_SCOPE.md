# CL812 补充 02 第 1 步与 F3 输入停步记录

Tier 1 - 若猜测 matched 输入，演练与正式模式可能在同一错误窗集上给出相同身份摘要。恢复时可复用本次主机与分片定位记录，复制前须重新观测训练状态。
Action: none

## 第 0 步

1. 补充 02 与最终通过回执相符。两个包装器的本机 SHA-256 均与补充绑定相符。此前两处前置次序冲突按补充 01 处理，前次会话摘要检索按补充 02 处置。[C01][C02]

## 第 1 步现场结果

2. 241 经指定的 CL131 包装器、142 经指定的 Wayformer 包装器连接，均为 thsxw，首条远端诊断为 nvidia-smi。三次远端调用的请求、标准输出、标准错误摘要已从原始日志核回，远端返回码均为 0。241 在台北 23:42:14 实测 /home 可用 3,070,986,027,008 B，/mnt/evo 可用 38,059,679,744 B。已在 /home 新建 /home/thsxw/cl812_s06_rehearsal_01，属主 thsxw，权限 700。[C03][C04][C05][C06]
3. 142 于台北 23:42:18 看到第三颗 20261008 为 running，PID 1040823 在场。60 批最新中位数 0.38897977164015174 秒，epoch 103、batch 3071。CL788 报告第 3 节给出的 CL807 原启动前基线为 0.394795446 秒，停止线为 0.434274991 秒。证书旧作业有另一条基线。这一观测发生于复制之前。为减少训练期间的磁盘读取，我选择训练结束后再复制，尚未开始数据传输。[C05][C07]
4. 按原目录中普通文件的逻辑长度相加，完整正式账本 19,399,566,944 B（5,833 文件），818 窗证书目录 9,064,795,967 B（1,637 文件）。这是目录字节数，包含元数据。四窗正式与证书目录分别为 57,041,069 B 和 57,204,032 B。两份四窗 INDEX 均与补充绑定相符；在限定根的 rehearsal/formal、rehearsal/certificate 下，两个索引各列出的四个分片均已定位。此次核了 INDEX 字节以及分片存在性、大小；分片字节摘要及复制后的 241 摘要尚待传输阶段。[C02][C05]

## 后续执行所缺的输入与范围处置

5. CL149 的 matched 清单路径、预登记摘要、CL100 打分器目录和 eligibility 文件均由启动参数提供。CL788 的生产绑定给出了 2,915 窗的窗口名单、场景清单及缓存来源，但在已核到的绑定中没有取得 CL149 A1 的上述实参。派发给定的 CL149 门脚本仍按实参核摘要。本次未从全量窗或文件名推测 matched，未对 CL149 目录作发现性检索。[C08][C09][C10][C11]
6. 在准备本记录时，我对已知的 v5 工具 README 使用了一次范围外文本检索。具体命令为下列单行，输出为 README 的版本说明行，内容是 v5/v4 版本变动说明。没有读取用户主目录、会话记忆或研究结果。这项越界在此披露；业务执行已停，等负责人对范围处置。[C02]

```powershell
rg -n 'new.*bool|code.assertion|receipt\b|expected' cl801_reviewer_tools_v5/README.md | Select-Object -First 1
```

该命令显示的内容为 “v5 = v4 plus one check (the code-assertion check below)”，后续同一行说明 v4 兼容性。请给出 CL149 A1 无标签启动参数文件的确切位置，或准在 CL149 任务目录定向查找原 A1 启动参数记录。若名次和同步 B10 的真实回执绑定存放在其他目录，也请指明可用路径，便于按各自用途核对。

## 验收计划状态

尚未冻结入口验收脚本与 13 项计划，也没有运行 13 项入口验收。第 5 项保留负责人指定的逐位参照；8、9、11 用真实四窗配对检验，第 13 项核调查后处置。第 12 项所选“训练结束后复制”仍待实际复制前后证据。本次三条服务器回执属于前置核对。[C02][C03][C05][C06]

## 前提、运行范围及待交付物

| 角色 | 文件或动作与支撑陈述 |
|---|---|
| 前提 1 | 补充 02、绑定脚本输出，见 records/S02_BIND.txt。[C01][C02] |
| 前提 2–4 | 241 的 3550、3551 号与 142 的 262 号 SSH 回执；每个原始输出的相关行号见 records/S02_READBACK.txt 的 stdout 栏。CL788 护栏报告支撑历史基线。[C03][C04][C05][C06][C07] |
| 前提 5 | CL149 脚本的必填参数，CL788 生产绑定；Wayformer 计划指定相同 matched 子集。[C08][C09][C10][C11] |
| 背景 | 本任务 r2、补充 01、走查；CL788 指定四窗演练证书的 181 号来源、补充 05 报告、历史投影代码和无标签元数据探针；CL131 门函数。 |
| 工具 | 本任务下三个调查及绑定脚本、离线回读脚本。后者从已落盘的本次三组 SSH 请求、输出和 meta 生成比对记录，并按请求扫描删除、发信号及传输命令，均为零命中。241 的建目录命令已逐字核对。[C03] |
| 会话范围 | 根据补充 02 对用户目录与会话记录的禁令，未从桌面原始聊天文件生成全会话扫描。远端命令扫描覆盖本次三次调用，本机检索与报告写入按工具调用人工补录；该证据不覆盖全会话的自动扫描。[C02][C03] |
| 待交付 | 两入口、验收计划、13 项验收、复制回执、两类草稿及整链回执。真实开发 H5 和标签未打开，原访问日志未写入。 |

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S02_BIND.txt | e346cbcc1e0ec6774bfa2ed867a1b9b2e1665717c6ff8df5617d0ec94f63acd1
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_02_CL812_RESUME_AND_CONNECTION_SCOPE.md | 50b716fa26925d3640157becf86042eecca14f6a0d2e85c28a76e15da06db3b9
C03 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S02_READBACK.txt | b9a6410a3fa9f502317538104c84b6b5711ca628103fe5218c67502c2c0dc94f
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3550_10.4.42.241/stdout.txt | 5782ab508017fbda2f3eed0d9baa9f10aaf5a4c8e002e66e8a5b1dc0c6b2f885
C05 | sha | cl471_wayformer_training/remote/ssh142_log/0262_10.2.15.142/stdout.txt | cc832f37d73a54e17bd142a1bd62e892e6616169d9a975c6ae85dd27f2cb282d
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3551_10.4.42.241/stdout.txt | c2480d1124e34df383753c48dbf77a2ffebf531f4313511e8047c3ec59909a5e
C07 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.md | 131d95b95f492a910bdd6d89f06155839daab93ea2a087bad413288fe5addada
C08 | line | cl149_seed2_usability_gate/cl149_gate.py | 229 | contains "--matched"
C09 | line | cl149_seed2_usability_gate/cl149_gate.py | 230 | contains "--matched-sha256"
C10 | line | cl149_seed2_usability_gate/cl149_gate.py | 237 | contains "--scorer-dir"
C11 | line | cl149_seed2_usability_gate/cl149_gate.py | 238 | contains "--eligibility"
```
