# 科研（11）28J　四支接线首次验收 [C1900][C1901]

Tier 1 - 原序错位、分母改变或门位误认会使分组与配对失效 [C1900][C1909][C1911]。
Action: none

## 1　第零步与适用范围 [C1900][C1901][C1902][C1903][C1905][C1909][C1911][C1914]

新单及回执和四份前件正文、相邻回执核过，十三件摘要相符。旧函数已交，A25 以复合标识修正件为准。旧交接与派由未见矛盾。补充线索另核 [C1900][C1905][C1909][C1911][C1914][C1936]。
按第 07 版及 v4。仅本机自造，逐支独立调用。原程序只按绑定读取普通源码或在新小例中调用已交内存函数，不运行旧验收，不开实物，不补签收 [C1900][C1902][C1903][C1641][C1714]。

## 2　运行前固定的比较 [C1900][C1943]

目录 cl1329_keyan11/aux_nd_28j。下表各行均使用 verify_j.py，完整路径与 SHA-256 见同行 C1943。命令为 python -B -X utf8 verify_j.py 加单个支号，各有独立原输出。脚本逐条打印观察与预期，手例为精确相同比较。反例各改一项，须命中所列原因。每支核前后源码摘要。计划文证和填后摘要先于首次运行 [C1900][C1942][C1943]。

|支及脚本 [C1943]|来源与正例 [C1909][C1943]|单改反例及拒因 [C1943]|
|---|---|---|
|A25 次序、门和全窗分母，verify_j.py [C1943]|旧 Cell 原动作行对 N6 非零代理，五窗两颗一过，去掉无关列仍直算。单 S、双开、单修正、差、D_A 依次为 6/5、7/5、负 1/5、12/5、13/5，未给 G 不匹配。CG 缺位留缺，给真位后双开为 2/5 [C1611][C1617][C1714][C1937][C1943]|改复合窗内类型、颗门、S 来源、代理一位、CG 增量列为总量，分别 window-order、seed-pass、origin-sact、proxy、CG-baseline [C1714][C1937][C1943]|
|A26 原 H 两组，verify_j.py [C1943]|直接接原掩码，无 nR 或臂位仍可算。两组各两窗，依 CG 减 N6、S 减 CG、S 减 N6 顺序为 5/2、1、7/2 和 3、0、3。两抽用各组重复次数，第三差组间带两端为 6。原同集条件下旧投影与直接结果逐字段相等 [C1611][C1626][C2006][C1936][C1937][C1939][C1941][C1943]|组轴逆序、改投影一位、改一层、改一菜单数，分别 group-order、old-split、H-layer、H-count [C1937][C1939][C1943]|
|A27 层号和出手来源，verify_j.py [C1943]|浮点整数转旧计数，原层零含组外，按资格剔出后三层窗数为 2、1、1。小层 S 真位率 1，CG 只计数，N6 代理率 1/2。大减小的 S 减 CG 为负 1。去一颗 N6 位，小层 W2 仍为 3 [C1611][C1641][C1937][C1943]|单颗同例只改小数计数、窗资格，分别 nR-integer、own-vs-nR。双颗只逆颗序或改层为 seed-order、H-layers [C1937][C1943]|
|A24 原生行与替换物理键，verify_j.py [C1943]|原生在前，第二个替换最远，原记录 maxdisp 指第 2 行，原生误差减动作误差。两窗只支持一窗，贪心、锁首和 H 均为 5 [C1630][C2060][C1938][C1943]|逆支持、逆轨迹键、缺 actual、错首行、改单个动作误差，分别 support-order、R-order、actual-required、maxdisp-row、native-check [C1938][C1943]|

## 3　前提文件 [C1900][C1914][C1936][C1941]

原稿到旧函数的出处及版本见下列声明。取页、逐项前提和命令扫描随本轮交接合并附。行政追至出具处和实际签收单列，不给研究判断 [C1900][C1909][C1911][C1914][C1936][C1941]。

```claims
C1611 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C1617 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\B3_CROSSWALK_20261226.md | e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0
C1626 | sha | T5\cl1329_keyan11\four_tables_28g\old_g.py | 23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec
C1630 | sha | T5\cl1329_keyan11\b2_1226\null_core.py | 0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1714 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C1900 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PARALLEL_28J.md | 50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8
C1901 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PARALLEL_28J.txt | e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408
C1902 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1903 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1905 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28I.md | b196adf8f934f7ed1f4fd98c8c6984d11e9de96dbc8f3ea6ec2e9444004796ed
C1909 | sha | T5\cl1329_keyan11\aux_28i\HANDOFF_AUX_I.md | 5afef24b5a29abb6bb25f7730c3203d7fab1f8c1a0ac986c2a71339dc10a6479
C1911 | sha | T5\cl1329_keyan11\aux_28i_key\HANDOFF_A25_KEY.md | 6cc334e629fe78bba3af072205c9c581f7cc5546563de567d010f87966a8c497
C1914 | sha | T5\cl1329_keyan11\aux_nd_28j\records\zero_j.txt | 237db7a6e62cf9e0f64cff10a999def8e72c1f67f3cbbbfe7cd695e3f85c5177
C1936 | sha | T5\cl1329_keyan11\aux_nd_28j\records\supp_j.txt | ed3f8feff4381fd5dcc9ac14c7b9e531b95ff784f25f3f96cb31bb45fbdf62d6
C1937 | sha | T5\cl1329_keyan11\aux_nd_28j\cells_j.py | 8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825
C1938 | sha | T5\cl1329_keyan11\aux_nd_28j\menu_j.py | 17f9857c05ecc3365e583967a4f02e6e919bfa9dcd122ca3079189fb4b6f9245
C1939 | sha | T5\cl1329_keyan11\aux_nd_28j\reuse_j.py | 1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0
C1941 | sha | T5\cl1329_keyan11\aux_nd_28j\records\last_j.txt | b3fe5a5d3a115078b6152c48a532561d25a048093da75a487457895b22397411
C1942 | sha | T5\cl1329_keyan11\aux_nd_28j\gate_i.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C1943 | sha | T5\cl1329_keyan11\aux_nd_28j\verify_j.py | 1dcb30894b6dbbb07a46c79a4f59f94ce128cad4578fd01646ad96942cfdff1f
C2006 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C2060 | sha | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0
```
