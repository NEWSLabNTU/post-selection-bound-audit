# 29H　两格四世界新增接口验收计划 [C3090][C3092]

Tier 1 - 错误的支持或目标会在共用组合里混入另一世界。独立手算与两个新人工输入只验交接 [C3090][C3105][C3106]。
Action: none

## 1　第零步与范围 [C2902][C3090][C3091][C3096][C3097][C3100]

两单、原接口及 r4 交接的相邻回执与填后身份相符。两格既有投影和 r4 单一世界的已验界限与派单一致。新接口原件与旁证先交。旧验收及两千抽均不运行。仅从新人工投影接到原分块准备，不求解或调用正式生成、原格训练及重抽 [C3031][C3075][C3079][C3084][C3092][C3093][C3094][C3101][C3102][C3104][C3105][C3107]。

## 2　计划与原期望 [C2952][C3090][C3105][C3106][C3107]

各行检查件均为 cl1329_keyan11/primary_29a/p12_29h/link_h/verify_link.py，SHA-256 取各行 C3107。先按本计划记录摘要及验证旁证，再执行一次。输入为 two_inputs.py 的两个全新手例。量为毫米，帧取三十。AB 五窗，第二窗不可换，人工列二十。WF 六窗，第五窗不可换，人工列三十六。宽度只据既有投影格式选取。两格均各用正式名称 F0，特征值全造 [C3039][C3094][C3105][C3106][C3107]。

|性质与脚本 [C3107]|预期及独立依据 [C3090]|单错反例 [C3107]|
|---|---|---|
|生成及主视图 verify_link.py [C3107]|各格一读，空白、修正、位移、两者皆有各造一次。每帧起点为一千与五百，假修正为五百与负三百七十五，假位移为三百七十五与五百。AB 从零计修正位为零一二，位移位为二三。WF 修正位为一三四，位移位为零一五。直接列四个向量答案逐帧核对 [C2952][C3106]|只改视图、世界或一个锚，分别拒 view、generator-scope、anchor [C3107]|
|同窗目标与支持 verify_link.py [C3107]|按颗、外折、原序对齐，全保留。AB 折零至四，WF 末窗再归零折。每格四世界核六十块。全窗训练排 a 和接收折二，稀疏另取假修正位，全窗效用只排 a，菜单效用另限可换。校准可单独接十五块七十五行 [C187][C3092][C3101][C3106]|只将第三颗改用同值副本、打开一个训练留出位或效用留出位，分别拒 target-ref、train-outer、utility-outer [C3107]|
|共用组合和下游 verify_link.py [C3107]|手算见下。每世界交 AB 十二行或 WF 十五行，按颗及可换原序。四数逐组逐颗及合并对比，绝对限沿 r4 一百亿分之一。零分母保留未定义 [C2952][C3004][C3075][C3079][C3106]|只改一个原位赢家、撤一行拟合量或漏一个留出增量，分别拒 pick-score、missing-arms、held-support [C3107]|
|异常与计量 verify_link.py [C3107]|每格读入、四世界各三段和整格共十四条，单调钟整段不短于各段之和。起止、状态、树峰值字节和缺失齐全，沿原计量 [C3040][C3090][C3105]|只改修正世界标识，整格在该造数段结束，无后续阶段。再次传已使用的报告字典拒 new-report，两格另起各自独立报告 [C3107]|

组内有位移时，记 G 为六百二十五乘该组位移出手窗比例。三颗执行长度分别为一、二、三倍六百二十五。底误差为 G，本窗误差为零。学生位移分别取本颗实际位移的零、一半和全部。加学生的示例系数为本窗系数两倍，故学生误差依次为 G、零、G，同权重替换为 G、G 的一半、零。合并恢复比三分之一，合并模仿降幅为一减去二除以十四，即七分之六。无位移时两比均无定义，两项差均零。只检组合对接，系数由手例显式给出，不当作重拟所得。两个信号向量均有双坐标，未假设原格可分 [C2952][C3105][C3106][C3107]。

## 3　前提与扫描 [C2902][C3097][C3100][C3103]

静核见上级 records/zero_link_29h.txt 与本级 records/sources_link.txt。新程序和例子另存，旧件不动。输出写入 records/verify_link.txt，命令底单与差异随终交 [C3096][C3097][C3099][C3100][C3103][C3105][C3106][C3107]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 沿原签定第九版支持 [C187][C3090]。

```claims
C187 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C2902 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2952 | sha | T5\cl1329_keyan11\range_a04_28e\CONDITIONAL_REGISTER_28E.md | 2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328
C3004 | sha | T5\cl1329_keyan11\primary_29a\block_29g\blocks_29g.py | f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4
C3031 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CONTRACT_P12_29H.md | 9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c
C3039 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\intake_h.py | 6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf
C3040 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\meter_h.py | d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce
C3075 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\r4\entry_h.py | d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c
C3079 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\r4\records\verify_groups_h.txt | d4b0bdac46dae89b82bcc19e88d566ec347c3d27b048eb179b64267ac46ea8c8
C3084 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\HANDOFF_P12_29H.md | 32903089f0da9ea5a4fca641427a09f32e6304765839c5d4a800e09deb501096
C3090 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_COMMON_LINK_29H.md | cb74de472afea145c095bdb5e52d54ea196aab50b797f6fde3164139a758d60f
C3091 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_COMMON_LINK_29H.txt | ca921e6ea012716a22f59e38b9907f81d3abe82c32127ab143bd37517f84a3cf
C3092 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIT_LINK_29H.md | 31c04314f3b7d64bf6bf32517b40895b7f9c410ede2aca680b3505fa00a63849
C3093 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_FIT_LINK_29H.txt | 1cfc15ff2cba76ad583f02a4daf9790060aba8d7acb46836a1aa065838a05d83
C3094 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\p12_two_ports_29h.txt | b7e76c6b83411bb5bb900ccfde3c80ef3853aa1a961e57d035e266fd175b5dab
C3096 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\zero_link_29h.py | 3f3349a4fdb2d472b88e674e1356cfd11354f28a549b4058389ceadd90c21814
C3097 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\records\zero_link_29h.txt | 8fa89c0970db9166969fc1ba8e697be3312ec0f859098f71e23d2916b6924252
C3099 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\sources_link.py | e1246828851247e64562cd475f67633e757d7175ee0d4409fa443a9d0a9eec3d
C3100 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\records\sources_link.txt | 293fd5fe549d14b37766a8edbe6bc6319715e25571a9f817e47a42e8b3e16076
C3101 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\FIT_PORT_29H.md | 16e1cf7c8f915d18145e3f8c54027bf1ca38949c07cbf910a02d5d520a2c8512
C3102 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\CLAIMS_FIT_PORT_29H.txt | d3d7eafc3c2394af27d7d7d1f331cc01a6be34a79720e810c1ab3f5bd02d9480
C3103 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\gate_link.py | 8a4e7d03cf71baf05b5d6737f1faef64a65be7dba165d7cb4ad631edbe3d715d
C3104 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\records\gate_fit_port.txt | e9970db608dd0ef648901394912f51bab9cdd043b6de401c3c182e45ed240f8c
C3105 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\common_link.py | 78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae
C3106 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\two_inputs.py | 5fef92d177f641320fa55fb782e6a9448fcbb1d0f0ee52524f9620d8dda52346
C3107 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\verify_link.py | 3ded07e26012054f633bcfc4293c39277413eda16ee462939baf51cab057731e
```
