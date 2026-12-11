# v0b03 本地准备报告 v1

结论：`LOCAL_PREPARED / VALIDATORS_PASS / NOT_INITIALIZED / NOT_AUTHORIZED / NO_SERVER_CONNECTION`。

- 使用 V0 ledger revision 76（SHA-256 `d8ac7be5fdde85a87eee7fbee9b84a5cabe6ca6359379e3c6a91bad7cd6342db`），取字典序最前的 10 个 `NOT_STARTED` 父日志。
- 使用 `wk1103b` 时钟记录（SHA-256 `31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056`），offset `-243 s`。
- plan / script / manifest：`acf9de30139e05bf579ffccadf26c1efca6e284917177e05bc0c2ea43b87316c` / `5dded35b563595aa186f263cfd3f1539369fe5e4e9eba18029ed6e772259528f` / `0da71a0755ea4a52743ed880cccb8092ef79e2c0b5cf5a6abc78b8bb5c0d39a5`。
- script `220,267 B < 1 MiB`；上传文件 30 个；最长本机证据路径 232 字符。
- verifier v2 与 static checker 均 exit 0；结果 SHA-256 分别为 `f0e46668b6e0d252c1072491b5874478571443b42b36c6b97b37cedeef7ce298` 和 `67402f21fc56348e934b7834345acdca3fde54741e3c91a494da03a30e8202c0`。
- verifier 确认 10 条 worker argv 与真实 driver v13 一致，`CUDA_VISIBLE_DEVICES=` 每条恰好一次且值为空；所有 ledger state 均为 `NOT_STARTED`。
- cutoff 为 `2026-11-03T21:00:00+08:00`；expiry 为 `21:50`，恰好等于 cutoff + 3,000 秒。最后 worker 若在 cutoff 前启动，会在 3,000 秒本机上限内严格早于 expiry 返回。
- 规划：物理读粗估 `36,161,948,575 B`，read/rchar/output 硬上限合计 `48,151,048,192 / 226,892,627,968 / 1,979,711,488 B`；无额外门禁等待约 44 分 31 秒。均为规划值，不保证 10 个全部完成。
- WK 共存绑定：V2 决定 SHA `b66107563a3516a8dab4e485502af6255d605d49f9782394a78182db07745a58`，job `WK`，回复 SHA `37d21c65add7bbe1d8ab9f1441a5d0042c0c69b14ff52474bb79039343f1378d`。
- VPN 检查沿用 d0b08/v0b02 的无参数 `rasdial` 方法。
- 没有连接服务器、没有打开真实数据、没有修改真实 execution policy、没有初始化条目、没有使用 GPU。

v0b02 已按用户决定在 tracker 登记为 cutoff 正常部分完成；`wk1103b-clock-hold` 实际释放时刻为 `2026-11-03T19:53:46.7415257+08:00`，release record SHA-256 `8173e64462d3685a0a94a035f075146de0390aa87ec009cbda4c5f6c8f332bae`。未复审的部分登记器保留但未使用。
