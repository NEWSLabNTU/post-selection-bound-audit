# A24 29M 三格本机增量验收计划 [C3980]
Tier 1 - 错误的首步或原序会改变对照。仅本机人工窗口，旧实物和旧验收不动 [C3800][C3980]。
Action: none
## 第零步 [C3980][C3981][C3982][C3983]
已核相邻末行、绑定、两技能与管辖件及来件原址。旧入口已有首步锁定和单窗反例，未见与本次增量理由相反的原证。只补三格从已绑定字段或独立首选轨迹到同批归约，既有验收不重跑 [C3983][C3984][C3985][C3986][C3987][C1938][C1943][C1947]。
## 验收计划 [C3988][C3989]
下列每行均用本目录 verify_a24_m.py，路径和完整摘要见末尾 C3989。三颗各有 A、B、无资格窗。人工替换数依次为八、十四、三十一。令 d 为替换数减一，两可换窗倍数取过门颗均值二。贪心命中第二窗，另六席命中非锁定唯一赢家的概率为 6/d。固定两种人工抽行各一万次，先按可换重数作分母再取带。只验接头，不将玩具规模当作原域资格 [C3989][C1641][C1630][C3980]。
- 原生与布局用 verify_a24_m.py。三格保留原生零号与连续合法物理段，单改总长报 block-size，单改原生位置报 physical-rows，压缩编号冒充物理首位报 locked-row [C3989][C3988][C1611][C1624]。
- 首步与对照用 verify_a24_m.py。按原列和首选轨迹两路同值，贪心、锁定随机、全部上界依次为 2d、18、3d。首步为赢家的变式依次为 21、19、21。单改合法行序报 physical-rows，单改末席使重复报 rep-order，缺选择列或错路报 field-kind [C3989][C1938][C1630][C1641][C3988]。
- 同源用 verify_a24_m.py。同一批次、版本、颗、键、原折与菜单可入。单改折报 fold，改菜单报 menu-binding，改误差颗号报 field-source，改过门位报 seed-gate [C3989][C5251][C2441][C1714][C3988]。
- 支持与原抽用 verify_a24_m.py。两可换窗，差为 2d 减 18，两个比值分别为 2/3 和 6/d，带端点为 (4d 减 48)/3 与 4d 减 24，失效零。单改资格报 support-flag，改分母报 denominator，改矩阵承诺报 draw-commitment，倒排抽号报 binding-draw_ids [C3989][C1641][C5251][C5411][C3988]。
- 轨迹输入用 verify_a24_m.py。原生和各替换各三十帧双精度二维米制首选轨迹可入。仅留模式号报 top1-frames，单改精度报 top1-precision [C3989][C1630][C3988]。
## 前提与命令扫描 [C3987][C3990]
本次只用普通程序及行政件，前置底单见核对输出，完整命令扫描随正式交接。无真实核验或现场发令 [C3980][C3983][C3985][C3987]。

```claims
C1611 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C1624 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C1630 | sha | T5\cl1329_keyan11\b2_1226\null_core.py | 0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1714 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C1938 | sha | T5\cl1329_keyan11\aux_nd_28j\menu_j.py | 17f9857c05ecc3365e583967a4f02e6e919bfa9dcd122ca3079189fb4b6f9245
C1943 | sha | T5\cl1329_keyan11\aux_nd_28j\verify_j.py | 1dcb30894b6dbbb07a46c79a4f59f94ce128cad4578fd01646ad96942cfdff1f
C1947 | sha | T5\cl1329_keyan11\aux_nd_28j\records\A24_j.txt | 778395337e7747e267116dbcdde054c668f951039a17c15b3da11c9251f72b65
C2441 | sha | T5\cl1329_keyan11\aux_nd_28k\cell_k.py | 3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea
C3800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C3980 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A24_29M.md | 2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27
C3981 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A24_29M.txt | 48fbedf4fba0b85f6bf272e79822a31501813c034225a775cea36aa6e22ad7d4
C3982 | sha | T5\cl1329_keyan11\aux_29l_site\zero_a24_m.py | d2f50789c2dfcebb2f020fe611dd141aaa71a4c1e1450c2bfaf8a7094d28aa8d
C3983 | sha | T5\cl1329_keyan11\aux_29l_site\records\zero_a24_m.txt | f3d751ad77f87eb258d4fa862906a2aa288a73c2bedf681beb90e2393cd839f2
C3984 | sha | T5\cl1329_keyan11\aux_29m_a24\basis_a24_m.py | be9cf64ff7526e6f755fd36205714189c2dc07e7bdf4a3799dc4b80b884fe5ae
C3985 | sha | T5\cl1329_keyan11\aux_29m_a24\records\basis_a24_m.txt | b922a53b78fe7948c8076bcbecf1cae7821c4d19a35808cad82b23e0ead18232
C3986 | sha | T5\cl1329_keyan11\aux_29m_a24\sources_a24_m.py | 67fce571086669f19fb2a7d0134674499cf677b6a16de8408019e4c81f1ee7ff
C3987 | sha | T5\cl1329_keyan11\aux_29m_a24\records\sources_a24_m.txt | c8e8416b6a558a6b04f946d38be673f64a4ffc257cb21584678cea7545304ec8
C3988 | sha | T5\cl1329_keyan11\aux_29m_a24\a24_m.py | ad0811a118e97030bc5a90d8bb6abd40abd9934eb6346adf2031dc7cf48e7702
C3989 | sha | T5\cl1329_keyan11\aux_29m_a24\verify_a24_m.py | 1ce7bf963fd833ed49b458135ce92aa1d202801fd37a8d11ac4865082644f601
C3990 | sha | T5\cl1329_keyan11\aux_29m_a24\gate_a24_m.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C5251 | sha | T5\cl1329_keyan11\aux_29l\entry29l.py | fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a
C5411 | sha | T5\cl1329_keyan11\aux_29l_site\axis_nd.py | 3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4
```
