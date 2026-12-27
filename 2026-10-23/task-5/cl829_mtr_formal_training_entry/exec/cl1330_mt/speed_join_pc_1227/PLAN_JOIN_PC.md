# MTR WOMD 同次接入本机验收计划 [C700]

Tier 1 - 若同额错窗或只核身份便取下一批，会造成配对不实或提前访问 [C700]。
Action: none
台北 2026-12-27 01:36。原合成已经收妥，只在本机新造一个联合小例，旧验收不再运行 [C700][C660]。

## 第零步 [C700][C701]
已核相邻回执存在、回执摘要、末行通过、填时后摘要及派发原件 [C702][C703]。
原候选把计算与确认留给外层，旧分段接口单收逐窗差，因此本次接实同批来源和独立确认有据，未见相反原证 [C630][C640][C660][C700]。
原归约的两个函数作并列版本，各处差异与固定点见本目录 reduce_join.py 及 records/reduction.diff。保留原件和原协同补位程序 [C505][C216][C704][C705][C706][C707]。

## 两项首次运行前固定 [C700]
两行共用本目录 records/check_join.py，SHA-256 51ca82b463aea7df246927bb53e6ce2b367f68306febc5256dff303e4dc94e97，原始输出排他写入 records/check_join.txt。只替身模拟保管、认证和取件，归约执行原函数和本次接点 [C709][C708][C706][C630][C640][C505][C216]。

|性质与出处 [C700]|应通过的手例及预期 [C709]|单字段反例与预期 [C709]|
|---|---|---|
|同次同列 [C700][C505][C640][C216]|五折各十窗，速度按零至九排列，均可换。每十窗原差依次为负一、零、一、负五、负四、负二、负一、一、三、八。造数分别乘一、二，正式三颗分别乘一、二、三。正式中高段各二十、十五窗，均值负六、八，贡献负十二除五与十二除五。第七切点为六点三。对同一抽号直接逐次选窗核带，同时核原低速、固定组、借菜单、补位点和各折。前两批均不产三颗补位 [C709][C706]|仅换逐窗差向量中同段两行的位置，总和及段和不动，停在 column-pin [C709][C706]|
|先造数确认再正式 [C700][C74][C18][C630]|三批按序实际计算并确认。一次清单、五十个成员、十五个末版缓冲，共六十六次不同取件。支持与计算共用五份原字节。旧标签次数、空交接清单、无未结停单与合并验收保留分别输入 [C709][C708]|只改第二批一个 W2 值，连带按替身格式重绑定摘要，身份仍有效，停在计算。另只缺第二批确认，停在确认。两者均只取五十七件，不请求正式身份或记录 [C709][C708][C505]|

小例展示值核算用绝对误差十的负十二次方，接入口径取原产品容差并逐颗核同。先经文证给出本计划填时后的摘要，再运行一次本批脚本。新例不证明实物可用或已获实取授权 [C709][C708][C505][C700]。

```claims
C700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CONNECT_MTR_SPEED_ONCE_PC_20261227.md | dea9a3319bc809e2917ab40de0411301b61ed22a3f1cdc640517c535de49e3d2
C660 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\HANDOFF_SPEED_PC.md | 9e71edefb059f3b14dc43c20dff0269d4ce8702d527f74e5d660e857b8c63830
C701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CONNECT_MTR_SPEED_ONCE_PC_20261227.txt | 9becf7b14cabcdae3668eaea9c77bf6458a31f0264951f8f0106abc3029e5d78
C702 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\step0_join.py | d8142f12017be573c5e26c55dfe352928a32227db323762930ce4664ae538ed7
C703 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\step0_join.txt | 17a5b668e640608ccb83a694644cd4e87548de9bbbc333b63ed45adcea810d73
C630 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\speed27.py | 40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0
C640 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\segments.py | 2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09
C505 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C216 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C704 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\build_join.py | d25f76c5f5737255ccaefc95095ccc06f826338d165687630cef3f4bf988351f
C705 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\build_join.txt | f4e7dbfdd3b786e4991fe9f61fc42a2d343cee4c838964e822569026e17deeb6
C706 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\reduce_join.py | 1deacf02b8945df96654d2b7e52a79e94a626953beb49937bdaa8d1780b8a29f
C707 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\reduction.diff | 6d88dcadc0fcbf53b0cf13b1b2a8103b9e049b7ce863112a3d28da2874769414
C709 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\check_join.py | 51ca82b463aea7df246927bb53e6ce2b367f68306febc5256dff303e4dc94e97
C708 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\join27.py | ced961086992e4bfd9d5887b623d532d075e183f16beab7b97577035e1d37e13
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
```
