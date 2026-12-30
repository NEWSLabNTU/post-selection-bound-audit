# NDPNet 29L　从生产批次接到原窗和原赢家 [C01][C16][C21]
Tier 1 - 接错来源会翻转比较方向。仅验本机接口，保留原件和首份观察 [C01][C21]。
Action: none
2026-12-29 12:01 台北。本次只用人工键、人工标量和既有普通软件。未接站、用卡、打开真实账本或轨迹，W15 原判及停点不变 [C01][C06][C17][C26]。

## 第 0 步 [C01][C02][C05][C06]
核 28K 收据和两项交付的相邻回执、填时后摘要、末行及本次用到的原程序，未见派发理由与原件相抵。按第 07 版两技能和核对纪律 v4 办理，版本摘要在 [前提核对](records/premises.txt) [C01][C02][C03][C04][C05][C06]。

## 1　合用接点 [C07][C08][C16]
原编排按生产次序只交计数及流坐标。原转换按终窗和产品读键，两者尚缺生产名单与消费行的同批核对。新 [combine.py](combine.py) 的 planned 从原索引准备已给作业的投影，同存选窗前场景、含自车名单和槽外次序。join 用各臂已给回执、独立对照及计时核批次、源版本、全序和窗口覆盖。先接原 from_main，再交原平移与 N2 消费函数。T3 单独接四臂，T4 只交具名曲线 [C03][C04][C07][C08][C09][C10][C11][C13][C15][C16]。

目标颗自用原赢家核两幅配对的方向与原头部。其他入向独立核源颗原账及原赢家，按目标颗及幅序路由，少来源保留少来源的结果，不拼平均。原配对行、共用重抽矩阵和适用的原 U32 对象沿用。上游须独立提供同次认证的产品与对照、最终窗对照、路线、真实幅序和各自原动作迭代器。排程与消费各取自己的输入，不重用耗尽的迭代器 [C10][C11][C12][C13][C14][C16]。

## 2　仅收合成接口 [C17][C18][C21]
[验收计划](PLAN.md) 与两份程序先固定，运行前后四项相同，首跑退出 0。共 12 项正向观察与 16 项单处拒收，原两套验收未重跑。保留 [首份输出](records/first.txt) 与 [运行记录](records/run.txt) [C17][C18][C19][C20][C21][C22]。

07 两批轮转合为一次首批输入，选后窗序与最终窗序相反。06 有三项并列，照原槽号与换入编号的字节序取原赢家，两幅在 07 上的手例分别保留负与正。08 弃权。单独曲线只接一件，未混入首批配对。错种子、错槽、抽号错位、幅序相反和串用源赢家均被挡 [C12][C16][C17][C21]。

手例从原 step1a 文件的语法树只取两个纯函数和相应常量，异常类为替身。未运行完整读取器。接点核给定键与标量，不能证明签收、真实角度及分数、跨进程身份或实际可读性。还需独立验证原输入及许可。未测全量、统计汇总、模型门、原域或实机。W19 生产与 W18 读数分开，W20 保留各自原前件 [C01][C12][C13][C14][C16][C17]。

## 3　前提与工具 [C23][C24][C25][C26]
[前提底单](records/register.txt) 与 [扫描](records/scan.txt) 截至本次 14 条命令。前三条据本次工具输入转录，其余为保留参数。命中为新建本目录与新输出重定向，打包尾段另列。文证工具按自身设计读绑定 [C23][C24][C25][C26]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28K_r2.md | af7014d38578c747a7ceea8d3ec8321b8ff21c32e8503ef8d1fe190586d74ec3
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AUX_28K_r2.txt | c1b6d567230fe2a77ea8861aa159a7b946cde0aa4cb22a1573bb0f81047d2ce3
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\HANDOFF_NDP_28K.md | 3e6518aeab82c72d78bbc7c5d23ede69f234134a68f10f2250de365ca5a568b5
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\HANDOFF_NDP_REUSE_28K.md | f7d65f0cab1d801d293ab83fa3912d384159446e7751672159ed542d01e409dd
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\premises.py | 50f52fa52d3e14b800c6762e94a602d34715e970c06385e6de7bb07d76e6e2c4
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\records\premises.txt | 967cea01acae136ca3bfb68fd2d5f595245f91d746af0db28cfa9f861975f206
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\schedule.py | cb273c3c1faf452a2296ab964ef911a9316cdb0057715710210a0ee31189f922
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\ndp_keys.py | f2533e9d54a89421e38906faecb307e862d7e83a74786fa0cb1cf8819a73016e
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\bridge_occupancy.py | 7c6ec73bfbdfaee2df6d4bb78b6eaa49af2304c476afd85bd22b9364aa51dfe8
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_dt_28j\ports_j.py | c84dd3448341aff8e2e82c0e038fe0b6b9ae3ef6ab6d7d41147b08913929120f
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_dt_28j\shared_j.py | 81c8150c3e85995b9471211db2c39877a520c8821882825bc4eb98fe540c85bb
C12 | sha | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\combine.py | ed4d86cb8912bc84205566f382172c3380c6f99891600b2604651c7a04716321
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\verify_join.py | f0e81d50e2ab53a231bf94d93c36c11daa3415680513dba922cd40e10c8f84bf
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\PLAN.md | fcabdfa5ef3af494fe62f3aabca54c8a799bfed1fac61789e7ab659fab2f2d54
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\run.ps1 | 7bad22addc32479abe47884207bc5e4ea620304ec6ba9ac30d3a336b33089a4c
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\records\pins.txt | 7db482955ec73f460d99c884c189c785be375f7594f10d8daffa5a97f9c3b9b1
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\records\first.txt | 5d391f4b6342fff323c8fd6277966bb9bef9025a6ac4cec98b8c3e8606a3c0ca
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\records\run.txt | d26247f6db65a57b3c3e1454de16c855e218a0d307df868339657fba0ab7238a
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\scan.py | fb473fa3968a7a30b37b88f035be3262e4e926b350005dc58d2880244ac3560c
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\records\commands.jsonl | 8d184185d68560c88ad18892e4988c6283e39f608f9762a92bed5b9821610271
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\records\scan.txt | 5318926497a692dd4d248a1afe06bca38151438c71e97463847b9f594b2e33cb
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\records\register.txt | 85446e3e98f51468b9e1bf6622d40a86c1bd965a28cf2a619487bd9e22b26e19
```
