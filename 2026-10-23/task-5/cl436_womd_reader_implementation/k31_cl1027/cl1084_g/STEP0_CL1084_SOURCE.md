# CL1084 戊段第 0 步｜E-2 的数据来源
Tier 1 - 将正式主账本抽取件当成独立前向会使来源披露失真。保留现状，先厘清输入。[C01][C03][N01]
Action: none

## 0 事实和待确认项

相邻回执末行 PASS，派发摘要与收到的一致，逐项核了 C01–C26 引用。第 34 行称第 62 行目录中三份无标签 S0 为 118 前向，且数值来自正式主账本之外。CL1076 同时涉及 118 的前向和 133 主账本的抽取，两者的来源不能混用。[C01][C02][C03][C07]

CL1076 的 C29、C30、C31 所引 s0pre_fetch133_20261006、07、08 三份记录各自第 26 行为 newslab-server133，第 32、36 行各有 5858 行及流摘要，第 35 行指向本次点名的准确落地文件。三份本机文件长度和元数据逐颗与取回记录相符。这里只核了路径、长度和元数据，未打开压缩包，尚未判定现有压缩字节与取回当时相同。[C03][C07]

建议按 133 正式主账本的无标签 S0 抽取件定位，确认后先核压缩包和解压流摘要，再按 E-2 只验格式、有限性、首个最大值与身份，禁止据此打分。若必须使用独立的 118 产物，需另给 118 三份本机文件及绑定依据。两者不会被当成同一组测量。[C01][C03][N01]

## 验收范围

本件仅存第 0 步证据。尚未运行 E-1 至 E-9 的验收，后续验收计划在首轮执行前另存并记摘要。没有连接服务器或接触评估真值。[C02][C03][C04][N01]

## 前提与扫描

[原始输出](records/step0.txt) 附每颗回执行号。前提为派发、CL1076 及其三份取回记录、元数据和点名文件的长度。其余引用只用于第 0 步核对。[命令底单](records/scope0.jsonl) 与 [扫描原样输出](records/scan0.txt) 覆盖本轮截至导出时的 17 项命令与编辑，未命中所列破坏或远端命令。导出后的扫描、报告编写、散列和文档检查为本机工具操作，未覆盖隐式库访问。[C01][C02][C03][C04][C05][C06][C07]

```claims
C01 | sha | T5\cl1084_dispatch_reader_stage_e_dense_real_inputs\DISPATCH_CL1084_READER_STAGE_E_DENSE_REAL_INPUTS.md | 56ab986a1227e624f52c5e782cad490e7a636d2a96b13bf16a1998c6913da30d
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\step0.py | a57a07ca7b59cc6cd9057576feaa153070535fb928bc140e97a0b4ce22b4314c
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\step0.txt | 6b752eb528f93ced46047df1a483bc6252d0617cdb40637f52ee520087d38f00
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\scan0.txt | 9119d05121bbf0f4ff6ca37b3d435bccdca748bd363298611ab9c94c97771a36
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\scope0.jsonl | e4038daf20a2ccb1ddf932b0edebede594bb4fc92d7af3183d723c1d40a3c2f7
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\scan0.py | 53ea1486dbf274c2a7886b86e7a69209566753375c50dc04493489d028316e76
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1076_S0PRE118_20261213.md | 8044aa5274ce836aa48b4a9e136cf3a8afca3bb61b02241b540e69ba3b6c63bf
N01 | nocode | 本轮边界、处置建议与未执行事项
```
