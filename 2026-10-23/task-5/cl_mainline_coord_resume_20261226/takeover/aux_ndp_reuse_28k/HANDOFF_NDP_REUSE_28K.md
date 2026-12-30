# NDPNet W18、W20　生产键到共用接收函数的本机接点 [C01][C07][C15][C20]

Tier 1 - 错接槽序或原赢家会使配对失效。本件仅复用已核对的计算接口 [C01][C05][C06]。
Action: none
2026-12-28 23:39 台北。只用点名普通程序与虚构结构，写入本机新目录。未接站、查日志、开任何模型实件或执行真实评分。W15 和既有权限不变 [C01][C25]。

## 第 0 步 [C01][C02][C12][C13]

新单及两份原交付相邻回执核符，填时后摘要与末行通过。已核本人指示和本单十三项绑定及本岗入口，沿第 07 版与纪律 v4。既有生产程序可给键和顺序，共用接口需要评分后材料，派发所述缺口成立 [C01][C02][C03][C04][C12][C13]。

## 一　已接通的字段 [C07][C08][C15]

- [ndp_keys.py](ndp_keys.py) 第 10、38 行起按外部给定的最终窗原位置、场景名、生产窗 ID 和场景 ID 对回原名单。原序沿 T1，不拿流编号或选后位置代替。去名单首位自车后核物理槽和槽外顺序。各件核 NDPNet 生产元信息、种子、方法、原幅序和原产品来源。对应关系及签收真伪须由原域独立保证 [C05][C07][C08][C09][C10][C11][C15]。
- 第 52 行 translation_cells 复用原 keys 和共用 draw_keys，按键恢复抽次顺序。N1 把从一开始的槽号转为物理 ID，N1b 直接保留连续抽号。T3 仅交两种小幅平移，T4 仅交原具名曲线子集，交 ports_j 第 53–69 行。N1b 移动名单来自共用 symbol，键对应不证明实际各角已核 [C05][C07][C08][C10][C15]。
- 第 94 行 n2_cells 复用完整原动作核对，先核原生、删除和逐槽逐候选换入顺序，排除 O。对两档各取原种子及该档索引的已有包，按原出槽位、原入选索引和物理身份核账行，交 ports_j 第 72–101 行。原配对行透传，不重造增益、赢家或比较表 [C06][C07][C10][C15][C16]。

## 二　实际使用的首缺与边界 [C05][C06][C07][C08]

- 首缺为原受托端可独立绑定的 T1 最终窗对照、主账与同次材料。ports_j 第 23–50 行 from_main 接原最终窗、主读记录、原重抽和 U32。按规格第 11–12 行，仅最终评分且槽外数至少 32 的窗用原 U32 及原区间。shared_j 第 174–198 行按 N1 每槽前 32 抽、N1b 前 992 抽回指。当前未验证实际 U32、抽号或区间 [C05][C07][C08][C15]。
- r4 第 414–421、491–494 行给世界坐标米和原生模态分数，取第一个最大值。模态分数不是 ADE。原生 J_S0_mm、H_w_mm 从主读端来，平移及 N2 的逐动作 ADE 从各自获准评分端来。接口只接受明确声明的毫米值，无法识别被错误声明的单位。生产端不产生这些评分 [C05][C07][C09][C15]。
- step1a 第 29–96、161–175 行对每个目标颗和每个幅度使用各来源颗的原赢家或弃权登记，并核原正增益最大替换、并列和物理身份。两幅目标各有自己的扰动账，不能拿目标赢家反填源赢家。仍需原来源独立赢家、同次配对包、原产品与路线、适用模型门及相应许可登记。未重构原表或转用其他模型凭据 [C01][C05][C06][C07][C15]。

## 三　验收与底单 [C14][C16][C17][C18][C19][C20]

[验收计划](PLAN.md) 先定。首轮 36 项新增观察符合预期，退出码 0。前后摘要一致。手例直接调用共用 translations 与 from_n2，不含 from_main、统计汇总、实际评分或运行时验权。原手例未重跑。见 [首份输出](records/keys.txt) 及 [运行记录](records/run.txt) [C14][C15][C16][C17][C18][C19][C20]。

[前提底单](records/register.txt) 及 [扫描](records/scan.txt) 对应本轮内存保留的十三条命令，打包尾段另列。命中仅有创建、重定向及语法符号。文证工具按自身设计核绑定 [C21][C22][C23][C24][C25]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NDP_REUSE_28K.md | 0630b749482c409983ecf8bf2d1a000d57b96289eb30812990c95895a1f1d7f3
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_NDP_REUSE_28K.txt | e8023b2c4aa6e208f3fe37557437714df0c51b6e85454040782cec21c3ccbb4a
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\HANDOFF_NDP_28J.md | 244efe8f3919edb7c024d2a35f008d31b9b01ee74deb7d9ed1c1b8fe7d9861c4
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\HANDOFF_NDP_28K.md | 3e6518aeab82c72d78bbc7c5d23ede69f234134a68f10f2250de365ca5a568b5
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C06 | sha | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_dt_28j\ports_j.py | c84dd3448341aff8e2e82c0e038fe0b6b9ae3ef6ab6d7d41147b08913929120f
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_dt_28j\shared_j.py | 81c8150c3e85995b9471211db2c39877a520c8821882825bc4eb98fe540c85bb
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\bridge_occupancy.py | 7c6ec73bfbdfaee2df6d4bb78b6eaa49af2304c476afd85bd22b9364aa51dfe8
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\schedule.py | cb273c3c1faf452a2296ab964ef911a9316cdb0057715710210a0ee31189f922
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\pre.ps1 | 4e475a79f3083c82ea247e230b0cd6dea887fe510fc6f9410c6c62c23b32a4f0
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\records\pre.txt | eedcd428b5d9c438002acf41c8ba9550ab42732ff99b80a23937873c5dc7de09
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\PLAN.md | 5d924f7ea832ef3861a1a55f886724ebfb986f7e05db3af45339d1f65efd6f4e
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\ndp_keys.py | f2533e9d54a89421e38906faecb307e862d7e83a74786fa0cb1cf8819a73016e
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\verify_keys.py | 2a23b9a55f7606833b16fb76375186635b265c36c9fd68d08462bd167c6315ed
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\records\pins.txt | ea28fbdc446a42242d97240143d2674ef465f8c30c4bb65d1467fb0e64b5bd5e
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\run.ps1 | b95afdbb44c9f40f23e3de100a4d021b1b0ad260869315424640c96b1e4c05ad
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\records\run.txt | 56c4c71d4288a820de2ffdc9f111efcdb46a7973e5344c37e0393541ec6d4755
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\records\keys.txt | c75ec1cfaf8538ede921d22f51029e7bc9ceba3044c7ef8577ecb3ae9e6f0014
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\scan.py | e80c7a08ce7ed2aacd8247d4e0f134928204dbf17c894bc1c394454f3b579454
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\records\commands1.jsonl | 5c6b68bc5b44eb4eae580000bb89691894316065d609beed843f6f44c9560261
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\records\commands2.jsonl | 1bea70841a4b0536b09da84d34b03fa7306d88378d3accccb626bbaa0401f4fa
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\records\scan.txt | e0306bba5a4c61cc9341d2a7ff9c814f400f399ec7a6d6d7b3ba43a0eb381345
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ndp_reuse_28k\records\register.txt | 4f755d046694d3bdb50276c61e0e17e94dddd28aadff8f2c9bd7b91c7c75acbb
```
