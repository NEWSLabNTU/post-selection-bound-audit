# v0b04 本地准备报告 v1

结论：`LOCAL_PREPARED / VALIDATORS_PASS / TIME_DECISION_RECORDED / NOT_INITIALIZED / NOT_AUTHORIZED / NO_SERVER_CONNECTION`。

- 使用 V0 ledger revision 96（SHA-256 `8961cdb8b441bf496556dfe9686f32b9310fdfd9ab4dfa2c82db15b6b39aba2f`），取字典序最前的 25 个 `NOT_STARTED` 父日志；城市分布为 Las Vegas 24、Pittsburgh 1。
- 使用 `wk1103b` 时钟记录（SHA-256 `31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056`），offset `-243 s`。
- plan / script / manifest：`0568c50ee1835c3851bbc110fca3afe17c8897c991add85c6f8abd922befc76a` / `444e7421d2cfcda83d38c39bdbb9e7fb3552474f4d0b73ec20cb73f76797f282` / `8e11ecac3fea4688d8fea51b7d4ab553224c48a5beee495d8c4a66f4dbb54803`。
- script `498,326 B < 1 MiB`；上传文件 75 个，25 个父日志全部装入；最长本机证据路径 232 字符。
- verifier v2 与 static checker 均 exit 0；结果 SHA-256 分别为 `c04ed084f0698b0a142cdbb3323e80996a6882f282d84fae43e7fc58c0ffb22e` 和 `7d9b2b570fdaf809bc7157ea6d243449325857ff201e61ac238d61b0d010abcb`。
- verifier 确认 25 条 worker argv 与真实 driver v13 一致，`CUDA_VISIBLE_DEVICES=` 每条恰好一次且值为空；所有 ledger state 均为 `NOT_STARTED`。
- 用户已明确选择保留 true start deadline `23:10`，接受固定公式算出的 cutoff `23:05`；policy expiry 仍为 `23:57`。最后 worker 若在 cutoff 前启动，会在 3,000 秒本机上限内严格早于 `23:55` 返回，因此早于 expiry 和 00:00 的下一主线动作。
- 规划：物理读粗估 `114,408,984,347 B`，read/rchar/output 硬上限合计 `138,085,150,720 / 664,555,012,096 / 5,399,117,824 B`；无额外门禁等待约 `8,218 s`。均为规划值，不保证 25 个全部完成。
- WK 共存绑定：V2 决定 SHA `b66107563a3516a8dab4e485502af6255d605d49f9782394a78182db07745a58`，job `WK`，回复 SHA `37d21c65add7bbe1d8ab9f1441a5d0042c0c69b14ff52474bb79039343f1378d`。用户确认除正在等卡的 WK 外，另一主线 24:00 前没有新服务器动作，并且 v0b04 收尾前不批准 WK 状态读取。
- VPN 检查沿用 d0b08/v0b03 的无参数 `rasdial` 方法。
- 没有连接服务器、没有打开真实数据、没有修改真实 execution policy、没有初始化条目、没有使用 GPU。

此前的 `V0B04_TIME_CONFLICT_REPORT_V1.md` 作为历史决策依据保留；用户采用其中选项 1 后，本报告与最终执行请求按 cutoff `23:05` 定稿。
