# MTR nuPlan 开发 08 原号查因交班

Tier 1 - 仅归并原链本机行政回执，避免误报真退或重复发令。本件无执行权限 [C01][C02][C03][C04][N01]。
Action: none
台北 2026-12-26 20:26。本次交班截至 2026 年 12 月 26 日 20:16:02 的站端记录。查因已有 8 片退出 0，PART_08 已启动。未收查因总退出或处置，不改变原批。未接站、未另起观察，不动 06 和 07 四笔 [C02][C04][C09][C25][C28][N01]。

## 第 0 步

原派发、核收件的两个正文与各自旁件共四个整件摘要和所交相符。两个回执各自有填时后正文摘要，末行 RESULT: PASS。14:51:57 的交接点与原件第 74 至 75 行相符，原核收依据无新矛盾。正式与证书两本、回读和全比沿用已收范围，不重新验收。超线处置仍等同号查因 [C01][C02][C03][C04][C05][C06][C09]。

## 一　后续分片

在原口顶层纳入接点一份和其后 16 份。每件均绑同一 look_after08.sh 摘要，接续进程号 1636166 与运行脚本进程号 2217286 连续见于这些快照。观察只截取 RUN.log 尾部，按分片和事件去重，重复行逐字核对。表列各事件在本批中首次出现的来源，时间取事件本身，均为台北时间 [C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C20][C21][C22][C23][C24][C25][C26][C28]。

|分片|原退出时刻|同秒接续|原件行号|
|---|---|---|---|
|00 接点|14:51:57|01|74 至 75 [C09]|
|01|15:39:09|02|79 至 80 [C12]|
|02|16:23:40|03|83 至 84 [C14]|
|03|17:09:23|04|86 至 87 [C16]|
|04|17:56:50|05|89 至 90 [C19]|
|05|18:39:15|06|92 至 93 [C21]|
|06|19:26:37|07|95 至 96 [C23]|
|07|20:13:09|08|98 至 99 [C25]|

上述逐片行均报 exit 0、waits 0、failures 0。末件第 42 至 49 行也列有 00 至 07 的 DIAG64 文件名。本岗只取行政行，不打开分片、不核数值、不把分片退出解释为通过判据 [C09][C12][C14][C16][C19][C21][C23][C25][C28][N01]。

## 二　真实退出、观察与下一核点

末件第 7、98 至 102 行见 PART_08 try 0，列入 244，配套 488，diag_full_s08.py 进程 1285000 指向本颗正式作业。此为最后一次可见状态。第 80 至 84 行中 09 和 10 只见计划文件名，未见两片实启。08 本片尚无退出行。第 16 行 FULL_EXIT 0 属于全比，第 103、106 行 AFTER08_END 与 SSH_EXIT 0 属于观察，均不能充当查因真退 [C04][C08][C25][C28]。

本机盘点时间 20:24:50。目录仅按原口 records 顶层 score_gates_lookc_after08_w26??????.txt 自 145203 起取名。至此最后一件为 w26201552。原观察的输出链已延续到 20:16:02。正常路径休眠 1200 秒，循环还有余次且进程持续时，下一次约 20:36 才可能出现。原脚本由调用方传次数，现有回执不提供剩余次数、本机观察器当前存活或下一次确时，不补查进程，不另开观察 [C07][C25][C26][C28][N01]。

后续缺同号余片实退、合并、原判定、查因与接续终结及处置回执。保留原岗原链，等已有通道交回。若只见进程消失、观察用尽或没有新件，状态仍记未证。当前证据不支持报查因通过、失败或已获后续放行 [C02][C04][C05][C07][C08][C25][C28][N01]。

## 验收范围、前提与扫描

本次无新增试验性质。先记范围和脚本摘要，只运行本机归并；原始输出 records/collect01.txt 逐件列记录号、摘要、观察和期望、事件行及缺项。未读取任何研究件、标签或另取站点信息。回执中附带的无关进程行不作为依据，不转录 [C26][C27][C28][N01]。

前提与背景逐行见 records/scan01.txt。第 0 步用 C01 至 C04，C05 与 C06 为背景。第一、二节用 C07 至 C25 和 C28。C26、C27 为归并工具和范围，C29 为本会话扫描工具。扫描自台北 20:22 至该工具调用，共 18 条调用，词法命中 0。未展开的辅助函数、文件编辑与扫描后命令人工补记为本机读文与目录取名、取摘要、独占新建本目录和记录、运行归并与扫描、写报告及文证门禁。无新增服务器命令。已绑工具按自身设计读取所列文件 [C26][C27][C28][C29][C30][N01]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_NUPLAN_RETURN_20261226.txt | cc4eef50ff09c5ea19ab612325580eeef4bc047988aee7518cd32df4517a48ca
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_RETURN_20261226.md | 52355b782980b20b9d2a27c150b5396b95d9095969d54483c7db7cd7f1ef44d8
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_NUPLAN08_WF_AND_SCIENCE_20261226.txt | 6bfaf29f99f5af1082c6ee0e14acf135feda89bc1c964a1421161f66076a8326
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN08_WF_AND_SCIENCE_20261226.md | b5b365fa7265dea9275d8cce2b12d7f1a9a755d81b7622c3752d3113c5922c10
C05 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\REPORT_NUPLAN_RETURN_20261226_r2.md | d11804cdf6e8acf37b8c8c1e9d212e35a0d7181a50dfe59e4dd96788f3a50902
C06 | sha | T5\cl1346_mtr_nuplan08_release_20261225\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md | eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616
C07 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\watch_after08.sh | c8eb6b14494f1c9ea9e8040d682a81df2e11d46c884c7689af2539cc21218f73
C08 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\remote\look_after08.sh | 990e1095b3395748accaea282134a53c386d444a7ab5fd72cb34a5fd268652ff
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26145203.txt | ad7cf4b38dadf62b2d74b8c397894a5d6492022a3b614ae5a6a6b64922a34801
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26151217.txt | 5ab02a066f02b1e741b2efc14c37bb9146a3757dca55d254fd433f41353dbbcc
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26153231.txt | 69750d3e55ae6c05f4ac7fb92e0cd60ba06d11186978d4af240a4ccfe67d4e61
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26155245.txt | bb2953581b718723144f690a649f26567080338d3e3cb7cd8bab5e54757b271a
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26161258.txt | 74c39e2ef65ee86ae40968a3ca53f6fa54fad2d0724599d9604a01db000db90f
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26163319.txt | 26f8caf8d3281c915c6d3160e94032c4f75bfabcaaf61b32494b095f80eb4547
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26165332.txt | 4d9057cf7790b6a05eb4e00d783b614a8c35eb47c4c36aa14ee6935d1d3312cb
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26171346.txt | 77ce92bb4f0f45372928fc1195cac1ab4d16af6948201e6e65399bac6a7f5ee7
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26173400.txt | c9efb648afb0bd921861e0371da572a1dc2b0a1dee0143c475783a6620f7c477
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26175415.txt | e9b771b44152517b47587be296683e26dbd2b99f682c3ec7bcd2e490284a79bf
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26181429.txt | 86adf21744b50bb0b5c553575c3ceb0354803e38c1df12e1085b121680669836
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26183443.txt | 2720038c674a367eac0f8ddab14dfd66170df4ddd7e1602d0d93255faaca4969
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26185457.txt | fc2ab107791cb6a2a3928a69172d9b952d12fdc5b4033966c5430cca29479f21
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26191510.txt | 0f321a9d9ba5f11782e6891fcd61a1df8bff23542ff5cd153d3d08aec6c169a4
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26193524.txt | 6a73519d0ae4bf18948ae5f3f9fd1ef785b2aea1a1294938ae353ca793b1b42b
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26195538.txt | a52bc5e1cd5eb725c579c96a153b702c729f10177dd3298ef6858bd830902821
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26201552.txt | ecf2cb99d1f25af71baac068765cc1f6e67acf37cc5c11b6fa998b3e3d0ede19
C26 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc01\collect08.py | c2ff3f3ec6e0377dadf4e9a9ba8667e1b8e24a0291d34adefd89ee115b8c9009
C27 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc01\SCOPE08.md | f54f82b34ff7f02fc1996f8341b1e42a8c199fd86392bf96da2f4801dca7aa46
C28 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc01\records\collect01.txt | 888b5f010ce12550d1b00d9add93cabb33a3d242b337179f64a79aa08a09e68f
C29 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc01\scan08.py | 1a35b957b10ad2f596f5ed1aa7a909fc33a8c979f84530fb8462761b1d4d4e36
C30 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc01\records\scan01.txt | 55d75bc727f3740f720530ecb328c02dde95092983a829a73e13e42b8907d69d
N01 | nocode | 仅为行政交接、排期推断和缺件边界，不给出科学结论或运行指令
```
