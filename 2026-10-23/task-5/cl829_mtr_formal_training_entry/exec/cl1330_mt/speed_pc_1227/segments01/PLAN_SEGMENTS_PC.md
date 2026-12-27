# MTR WOMD 各折速度分段附录的本机验收 [C618]

Tier 1 - 错折与错分母会改变描述性结果 [C618]。
Action: none
台北 2026-12-27 01:19。只用本机新造小例，不使用原记录或实物 [C618]。

## 第零步 [C618][C619]
已核补单、便条、对应回执与转交凭据，未见本件理由与所据材料矛盾，不展开便条引文 [C620][C621][C600][C614][C615][C622][C623]。
事先页漏列的层号由本次补明，时序依便条，判据不改 [C600][C618]。
原三项已留首跑输出，增量独立检查，不复跑原三项 [C609][C611][C618]。

## 首次运行前固定两项 [C625]
本目录 segments.py 仅使用同一次在内存中已核的向量、切点和抽号，指标及空项沿用原归约 [C505][C624]。
两行共用 records/check_segments.py，SHA-256 7851b4c89a54abf1e054a1d8b4bcfe667e29647ad5b77b93fb5fff2ce61a166f，原始输出独占写入 records/check_segments.txt [C625]。

|性质与出处 [C618]|通过例和预期 [C625]|单字段反例与拒绝点 [C625]|
|---|---|---|
|层界和支持 [C600][C618][C505]|五折共五十窗，第零折第七切点为十分之六十三，其余四折为六。速度六在第零折落入第六号层，在其余折落入第七号层。中段十七窗、高段十八窗，与其余七层同集，固定组保持原值 [C625]|只把第零折一窗从第六号层改到第七号层，停在 layer。另换切点折序停在 cut-identity [C625]|
|同抽带与贡献 [C600][C618][C505]|四种指定抽号各重复五千次，每抽用当次计数。中高段均值分别负十八、十七，带为负二十至负十六、十四至二十，两项贡献为正负三百零六各除五十后相抵。空段与单个空抽分别留缺，原量不动 [C625]|只把一个重复抽的分母从四改为十七，停在 mass。另把组均值之和代替贡献、漏窗、错抽号时各拒绝 [C625]|

比较插值与不同归约方法时只在小例用十的负十二次方，实际接入沿原已核容差。手排抽号只为辨别重复和遗漏，不替代日后原登记抽号 [C625][C505][C618]。

```claims
C618 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SUPP_SPEED_SEGMENTS_PC_20261227.md | 32a4361c6470d766d3793fc7a824867101ce9e1be954a436bdd3bdfe79c57a0f
C619 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_SUPP_SPEED_SEGMENTS_PC_20261227.txt | 79f324344e42fc026d37233f29048fa83f9ccb0e3e8b09efe05107267fc5e471
C620 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\step0_segments.py | 01cff8035cc099d218befcb975ff06fde7b4d5b11b65f59a91ce617c16215d3b
C621 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\step0_segments.txt | ebe90024f4aa24a57fec40be095e705810001108860f89298ab4004c795ec257
C600 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.md | 669e149db333ed828645131323c3c5a42ac302526b03716ac6144d6213c15e3d
C614 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.txt | 2b16b7e014794c80b3b5a586eeed176517ec5ff356311b4daebd9fb5772d49fa
C615 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_SEGMENTS_20261227.json | ae055be8b06688021fd719d229c3c3d81ea575b95c64f3f710a146122b808d85
C622 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\records\note27.py | ae6bd44dc9a6844cb553b2138eb7841ab8b5cece045b6b7aad0245679216e661
C623 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\records\note27.txt | 39820a43bed83eb31375c936fff36f32b0e2e5be9fc37dbf03a26470eb067817
C609 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\PLAN_SPEED_PC.md | 05b5c476a2b015b3d6e2ee2acb56698796d0ea5e225e7bfb0d6ae869e1b599bb
C611 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\check_speed.txt | 254321b10bd096ebb5bd59947af014a34230f7b7d3d76e8b202e26be6a0ca519
C625 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\records\check_segments.py | 7851b4c89a54abf1e054a1d8b4bcfe667e29647ad5b77b93fb5fff2ce61a166f
C505 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C624 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\segments.py | 2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09
```
