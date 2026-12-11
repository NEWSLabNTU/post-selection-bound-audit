# CL417 影子新增连接离线验收计划

本轮只检查新接点。脚本 `verify_links.py`，SHA `f4bfe3ac787aea5b280fcd8c7e898bc3cde8c6b34e28fd69a8d825762cb445c2`。被检 `shadow_links.py`，SHA `5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f`。运行前记录本计划、脚本和被检文件三项摘要。

| 派发性质 | 来源与必须通过的用例 | 单项失配必须有的结果 |
|---|---|---|
| GPU 行归属 | 本派发要求 namespace、内外 PID、出生身份。稳定同源快照将 inner PID 3 接到未经修改的 host PID 4321 原行。 | 仅改出生时间为重用，或缺后一读，得 UNKNOWN。仅改尝试身份或 UUID，得 MISMATCH。 |
| 卡门属主语义 | 原 `watch_shared.py:cards` 目录 UID 与 job `gpu_owner` 四 UID。已知者原样返回。 | 仅缺后一读。watcher 回 None 走原 others，job 按原 ValueError 分支报告 `owner_unknown`。 |
| 监督持续至分离后 | 现 `start_shared.py` 的序列回执和 native `entry_stop.py`。watcher 返回且回执到位后保留监督并安排 r2。断线或到行动上限请求本身份 stop。 | 仅缺序列回执则延迟 r2。仅将 stop 改为已发布则不重发。仅缺已核 entry 则只 hold，按单独核准的退出期限处置。 |
| r2 与停止材料绑定 | `observe_shared_r2.py` 的确切接口与 `entry_stop.py` 的请求 schema。真实路径形状、host PID、run UUID、配置摘要和分支均绑定，离线只构造。 | 仅改 r2 root 到影子根外，或仅改 run record 的配置摘要，须拒绝。 |
| 独立退出读回 | 复用 CPU 结案 `gone` 证据形状，另要求 GPU 行有成功读回且仅允许其他人的 PID。 | 仅改一个退出状态为 PID 重用、同一 transport 重放，或仅加入本尝试 PID，须 UNKNOWN。 |

固定预算沿用行动最多 2,580 秒、退出总预留 120 秒。离线示例中 90 秒是测试输入，用来验证可在预留内触发 fallback，现场停止和独立读回的分配待锁定。验证不调用旧工具、GPU 查询、进程、停止文件、批准及远端。派发要求保留原生判据，尚未获裁的 session 缺失分类路径与实际启动链不列作已接通或已通过。
