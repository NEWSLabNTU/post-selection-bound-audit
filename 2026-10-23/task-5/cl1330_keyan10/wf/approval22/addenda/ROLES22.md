# Wayformer 7b 代码版本对照

本机复核，未签署，未部署。原 INDEX22.json 55fd2b09… 及其引用的原件保持原状。ROLES22.json 的 selected 按主机和职责列出本次候选，historical_only 逐项指出易混的原行和替代摘要，evidence 只记录原件身份。未列为候选的条目不能从上下文清单自动加入。此件不代完整 inventory、批准、服务签发或运行回执。

| 用途 | 采用依据 | 不作为本次执行版本的记录 |
|---|---|---|
| 241 首段 | first22_r2/trust241.py 第57–90行按 COLD.tsv 验64件，sources 必须等于其中全部54个 code/ 成员。其余为6个写入器文件和4个配置文件。 | 不将旧 50 件或其他索引中同名文件并进 sources |
| 241 构建及比对 | code/port241.py 222b86ee… 来自 first22，已收入 first22_r2。build142.py 第9、13、102行调用 prepare 和 audit。code/phase.py 0e5b94b2… 来自通道 r2 | INDEX142 第8、10行，PINS 第6、21行，audit22/BINDINGS 第44行的 7411a9f0、59a72d24、61952957 仅留作原据 |
| 241 传输 | 通道 r2 的 bind241_r4.py 6cb0ceb9、phase.py、channel30.py 4b9b956f、prior30.py ba718851、relay30.py 93ce833f 已收入新包。service241/bootstrap241.py 与 dependencies24.py 只由受托传输服务加载 | PINS 第2–6行是改动前的基线，不能按 basename 覆盖第7–12行 |
| 142 前向与传输 | INDEX142 第2–7行及 PINS 第8、9、11、12行。forward142.py e37f483b，attach142.py 7faead7c，port30_142.py 3faec580 仅用 prepare。endpoint142.py 6e319b5c 第22–35行先核前置三件再交正文并 finish | INDEX142 第1、11、12行旧入口和通道已替换。第8–10行仅对侧说明。第13–17行留作证据 |
| PC 转发 | r2/relay30.py 93ce833f 仅供经批二进制流及回执比对 | 原 relay30.py 59c01fe8 不再用于新通道 |
| 套用与分析 | REF22 第2–5、11–12行，audit22/BINDINGS 第2–12、18行。上游第13–16行与新 REF22 同字节。241 的 actions.py、bridge.py 已按此版入包 | audit22 第19–37行包含夹具、历史版本及旧索引。第41–45行是接口依据，不能据第44行替换部署包 |

## 合成与上线的区别

通道 r2/synthetic30.py 第40、56行仍引用旧 port241。两版模块的顶层函数逐项比较，原 audit 有改动，另增 rejected。prepare、seed_check、receive_seed、send_history、localize、population、sources 的函数语法树逐项一致。原合成仅证明当时测试组合，不能写成64件新包已在两机实跑。

241 侧配置应取 first22_r2/RECIPE.json 的本地 sources。该模板当前为 UNBOUND，对端 sources、models 为空。正式绑定时由 142 端交完整 sources，与 241 端 peer.sources 逐项相同。两端核同一 forward142.py 和实例标识。142 本机依赖与设备状态须按自身证据核对。ROLES22.json 内的 142 条目仅是必用模块子集，不得用来覆盖其余依赖。

## 复核

运行 python -IBS -X utf8 roles22.py 只在本机比较既有文件。已核 64、54、17、21、12、44 项和独立绑定件。逐条将旧行摘要代入相应候选位置，12次模拟替换均被拒绝。此结果只针对核对脚本，不代表运行中的父程序已更新。

- roles22.py 的 SHA-256 为 74c50580f3ddb97f5903b5e747330673659c8f2fbf30d8f25199c1647fe06daf。
- ROLES22.json 的 SHA-256 为 2ee41dca0e27f79b2c4e5bd7069ada5de35de6d605f6d64c59fb55f3daacbaa3。
