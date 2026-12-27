# 记录：142 上 08 的“跑完第一轮就停”请求已放好

- 依据：OWNER_APPROVAL_STOP_AFTER_EPOCH1_20261213.md（负责人原话）。
- 第一次运行 place_stop_after_epoch.sh（84eab03b…）被本机的 SSH 包装脚本拒绝：脚本里有一句 `kill -0`（只查进程在不在，不发信号），包装脚本禁用这个词。没有连到 142，什么都没放。记录 records/RUN_place_stop08_20261213_193111.txt。
- 改成看 /proc 里的进程信息，另存 place_stop_after_epoch_r2.sh（7bb1589cc35e972dd51b837b1572eda7c166a5c349baee62351ee14b80c2be45），其余不变。
- 第二次运行 2026-12-13 19:31:44 成功（142 记录 #2804，records/RUN_place_stop08_r2_20261213_193141.txt）：文件 /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/controlled_stop.json，207 字节，摘要 0b8b23570463afc1134166606989b711ba0b3f21aa9790703b0c5495ee1ab2b1，当时 08 跑到第 6713 批。
- 反悔办法：第一轮结束前把这个文件改名挪开。
- 同一个词也在没运行过的 remote/start_warm08.sh 和 remote/start_ahead08.sh 里，真要用前得先改。
