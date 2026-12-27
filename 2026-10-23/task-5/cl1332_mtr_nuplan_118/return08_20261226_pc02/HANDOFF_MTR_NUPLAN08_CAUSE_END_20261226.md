# MTR nuPlan 开发 08 原号查因与接续退出交班

Tier 1 - 本机行政收件，避免漏收和误把观察退出当作原作业退出。本件不授予执行权限 [C01][C02][C03][C04][N01]。
Action: none
台北 2026-12-26 22:00。12 月 26 日 21:44:32，原查因判定和外层接续均记录退出 0。分片 00 至 10 共 11 片均有退出 0 的记录。末次站端观察为 21:57:12，本机 21:59:13 收到并停止续查。本件不判定科学结论，不改变评分与生产安排 [C04][C07][C09][C12][C14][N01]。

## 第 0 步

原派发及上次交班各有相邻回执。四件的整件摘要与交来值相同，两份回执第 2 行各对应填时后正文摘要，末行均为 RESULT: PASS。上次截至 20:16:02 的交接点为分片 07 退出、08 已启动。首份新增原件第 98 至 102 行同此，未发现与续接理由矛盾的记录。旧件留存，先前生产、回读和全比不重做 [C01][C02][C03][C04][C05][C10][C16]。

## 一　新增回执与逐片交接

本轮仅接原号 w26201552 后的五件，以下时间均为台北时间。站端时刻取各件第 7 行。重复的原日志尾行按事件与发生时刻只计一次。观察时刻与分片实际退出时刻分别列出 [C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14]。

|站端观察|本机接收|原件所证|
|---|---|---|
|20:36:16|20:38:07|第 99 至 102 行仍见分片 08 和原接续进程 [C05][C10]|
|20:56:30|20:58:22|第 99 至 102 行仍见同一查因进程 1285000 [C06][C11]|
|21:16:44|21:18:39|第 101 至 105 行见 20:57:20 分片 08 退出 0，同秒转 09 [C07][C12]|
|21:36:58|21:38:56|第 102 至 105 行见分片 09，查因进程 3273951 [C08][C13]|
|21:57:12|21:59:13|第 105 至 108 行见 21:43:29 分片 09 退出 0，同秒转 10，21:44:32 分片 10 退出 0，查因结束 [C09][C14]|

上次交班已证分片 00 至 07。本次末件第 103、105、107 行逐片记录 08、09、10 的 exit 0 waits 0 failures 0。第 41 至 52 行列 DIAG64_FULL 及全部分片文件名，第 56、59 行列 JUDGE_FULL.out 和 MERGE.out。只使用行政记录中列出的名称，未打开这些文件 [C04][C09][C14][N01]。

## 二　真实退出与处置边界

末件第 108 行为“2026-12-26T21:44:32+08:00 CAUSE_END s08 JUDGE_EXIT 0”，第 16 行为“2026-12-26T21:44:32+08:00 AFTER_END CAUSE_EXIT 0”。第 109 行 AFTER08_END 和第 112 行 SSH_EXIT 0 仅属观察。第 14 行 FULL_EXIT 0 属于此前全比。分开记录这三类退出 [C09][C14]。

本次行政记录未单列 MERGE_EXIT，未核验判定正文或合并内容。至此收齐查因和接续的退出字段，停止本轮接收。原观察器启动时的次数实参仍无本轮凭据，未另查。超线的科学处置和后续放行不能由退出码推定。未接站、未另设观察，未发评分请求，未动原进程 [C02][C04][C09][C14][C15][C16][C20][N01]。

## 验收范围、前提与扫描

无新增实验或测试性质。运行前已记录范围与核对脚本摘要。只在原口 records 顶层取同号新增名，每次从上一件之后收取。五件第 3 行的原观察脚本摘要相同，每件均有一行 AFTER08_END 及 SSH_EXIT 0。各次本机原始记录列取名范围、观察值、预期值、时刻与原件摘要，见下列 C10 至 C14 [C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C16]。

前提底单与破坏性命令扫描原样见 records/scan01.txt。第 0 步据 C01 至 C04，第一、二节据 C04 至 C14。C15 与 C16 为工具与范围，C17 与 C18 仅作上次工具背景，C19 与 C20 为扫描件。扫描取本会话记录自台北 20:29 至本次扫描调用，覆盖 23 条调用，词法命中 0。未展开的辅助调用、文件编辑及扫描后命令人工补记为本机取名、读文、取摘要、新建本目录与记录、定时等待、运行归并与扫描、写交班和文证门禁。无新增服务器命令或 SSH 记录。已绑门禁按自身设计读取所列本机件 [C15][C16][C17][C18][C19][C20][N01]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_NUPLAN_RETURN_20261226.txt | cc4eef50ff09c5ea19ab612325580eeef4bc047988aee7518cd32df4517a48ca
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_RETURN_20261226.md | 52355b782980b20b9d2a27c150b5396b95d9095969d54483c7db7cd7f1ef44d8
C03 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc01\CLAIMS_HANDOFF_MTR_NUPLAN08_CAUSE_20261226.txt | 2f90adb567304bfaafd210348ea8be3ed4a495eedde445e1a6eb449cc2e4898e
C04 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc01\HANDOFF_MTR_NUPLAN08_CAUSE_20261226.md | b664ec60cf682320722fd49fee68020255d9ec41034d0c0b510085bb7c1eb004
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26203606.txt | e81ee12c649dff0a851d458b8d8df619c28eec11a79f7f636a00d6e2dbfed955
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26205620.txt | 254debcedfb5ade56dcc3a5f4437608e4e2122c156f72839f2f66d1b8817447d
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26211635.txt | fdf53d8193f4c9794630d54b478117bd15f0c32b03af6ced36e0a434c1da93c1
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26213648.txt | 3d23952becc2aa1df11b4f3c03e0e772651b0b05e4fb1b8400206d6875be0180
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26215702.txt | 0f6a9c8bf23199531ca20351f4ed72646f9c67cfaa17e091eb23d352a4206c97
C10 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc02\records\after_26201552.txt | 6e32d3b915622e299a1eaa8eabfa32e297328b4b1e291c1ac0639ee0a99c18cc
C11 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc02\records\after_26203606.txt | 5cc31696d3aa70cb952505021a0a99c0d180800d098c5702379efb19bbcf0fc4
C12 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc02\records\after_26205620.txt | 7fca91a39e38e573656d659c170e248d8f15d7120b36a0d3419076412a2f5577
C13 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc02\records\after_26211635.txt | 4ba32c42c8469f9bc17f8a9a1a788927b4ddc29de719f9d5fd2a58020438d790
C14 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc02\records\after_26213648.txt | 32b6995021aa16b36737c22020bd86107cc69cc9470d3fc4a84feb8451aad849
C15 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc02\increment08.py | 9a7392e3aff7a11abf4a1402123b13cd71a9bdfd972ec36e1818ee5c1a73c3d9
C16 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc02\SCOPE_INCREMENT08.md | 8e5f5dd0d41ea640dc94e6a15f8171e832337ee24a294b9edfd66c6ec256aea1
C17 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc01\collect08.py | c2ff3f3ec6e0377dadf4e9a9ba8667e1b8e24a0291d34adefd89ee115b8c9009
C18 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc01\scan08.py | 1a35b957b10ad2f596f5ed1aa7a909fc33a8c979f84530fb8462761b1d4d4e36
C19 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc02\scan_increment08.py | 0f40982362d77c52b476ada14aa4b3ad1a90c88ad270d2e236d8c154013bf75d
C20 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc02\records\scan01.txt | 60d43a3c0f1121a3fa5228a4eddba2a626951abf705570bd03ef75af6d9bba2d
N01 | nocode | 仅交原号行政证据和未核边界，不作科学判定，不签发后续动作
```
