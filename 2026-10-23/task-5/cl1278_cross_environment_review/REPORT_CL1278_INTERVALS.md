# CL1278 | DenseTNT 两机首选轨迹的全动作均值区间 [N01]
Tier 1 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 15:32 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 可交付的数值
三颗各覆盖 3,299,254 个动作，首选编号变化均为零。每动作取 118 与 133 各自首选轨迹的前 30 帧平面欧氏距离均值 x，再对动作等权取均值。以下是现存记录给出的确定性包围区间，单位 mm。没有把未列行当零，也没有额外读两套预测库。[C01][C02][C03][C04][C06][C07][C08][C09]

种子 | 超限表行数 | 未列行数 m | 超限表显示值之和 / N | 未列行贡献区间 | 全体均值区间
---|---:|---:|---:|---:|---:
06 | 5,071 | 3,294,183 | 0.064607019 | 0.000476402–0.001787725 | **0.065083330–0.066394836** [C04][C07][C10]
07 | 5,794 | 3,293,460 | 0.072793025 | 0.000491162–0.001610874 | **0.073284075–0.074404011** [C04][C08][C11]
08 | 11,416 | 3,287,838 | 0.142771232 | 0.000451255–0.009755389 | **0.143222261–0.152526847** [C04][C09][C12]

08 的全体均值上界低于 0.4 mm。这里只能约束动作等权均值。少数动作如集中被策略选中，其权重会变大，不能用这三组数字替代论文效应的不确定性。精确均值留到正式分析获批后随原读账顺带汇总。[C01][C02][C04]

## 每个分位数的出处
使用全体动作的 first_choice_mean30_quantiles_m。下表原值单位 m，计算时乘 1,000。行号为文件一基物理行，P50、90、99、99.9 依次为第 127、128、129、130 行。大于等于 1 mm 的分位点不参与积分。第 135 行给出严格超过 1 mm 的行数。[C03][C05][C06][C07][C08][C09]

文件 | 127 · P50 | 128 · P90 | 129 · P99 | 130 · P99.9 | 135 · 行数
---|---:|---:|---:|---:|---:
result_06.json | 6.961024606225902e-7 | 1.8339455310062257e-6 | 3.4843447138777346e-6 | 5.978501559466419e-6 | 2,177 [C05][C07]
result_07.json | 7.444977400759422e-7 | 1.7949143874224356e-6 | 3.475168795337846e-6 | 7.123575835064449e-6 | 2,821 [C05][C08]
result_08.json | 6.470291610265908e-7 | 1.7971773837957995e-6 | 3.7540886122619246e-6 | 不用 | 5,331 [C05][C09]

## 上下界怎样得出
1. compare_main_133.py 第 21–23、33、37、44–50 行将六路任一坐标最大差超过 1 mm 或首选编号变化的行写入 over.csv。未列行最小可为 0，且每轴至多 1 mm，故每帧距离至多 √2 mm。仅凭这一条不能写成 1 mm。逐颗核完超限表后，单是已列行中即使向下取整仍严格超过 1 mm 的数量便等于第 135 行全体计数。故未列行 x 均不超过 1 mm，取 1 mm 为积分末档上端。另一张按窗最大值表仍保守用 √2 mm。[C03][C05][C06][C07][C08][C09][C10][C11][C12]
2. 已列值 y 的原始单位为米，打印六位有效数。正数取 ε=0.5×10^(⌊log10 y⌋−5)，下上端分别为 l=1000 max(0,y−ε)、u=1000(y+ε)，零取零。各源表先按报告内 SHA、唯一键、行数和窗数核对。对已列行分别求 Σl、Σu。[C03][C06][C10][C11][C12]
3. 全表升序、从零计秩。线性分位 q 对应 r=p(N−1)，落在 i=⌊r⌋ 与 j=⌈r⌉ 两个顺序统计量之间。因此全表至少 N−j 行 ≥q，至多 N−i−1 行 >q。扣除已列行后，未列行中 ≥q 的数量下界 L(q)=max(0,N−j−#{u≥q})，>q 的数量上界 U(q)=min(m,N−i−1−#{l>q})。严格和非严格的不等号保留并列情形。逐档秩和扣除后的计数见 RANKS_CL1278.tsv 第 2–6、7–11、12–15 行。[C03][C05][C06]
4. 将所用 q 从小到大排列，添 q₀=0、qₖ=1 mm，U₀=m，Lₖ=0。在相邻两端间，未列行尾计数处处至少为右端 L，至多为左端 U。对尾计数积分即得总和。下界为 (Σl + Σⱼ(qⱼ−qⱼ₋₁)Lⱼ)/N，上界为 (Σu + Σⱼ(qⱼ−qⱼ₋₁)Uⱼ₋₁)/N。各段取能证明的低端或高端，不假定档内均匀、独立或正态。最后对总界向外取至小数第九位，不加总已舍入的显示值。[C03][C04][C05]
5. 另一口径按 5,858 个窗口等权，先取窗内所有动作的最大 x，再对窗取平均。下界用已列下端及未列零，上界用已列上端及几何上限 1.414213562374 mm。06、07、08 的上端分别为 10.468516109、9.997010856、12.255284695 mm。此界仅适用于相同窗口、固定动作且采用相同距离定义的比较，不能约束重新拟合后的选臂变化。[C03][C04][C06]

```claims
C01 | sha | T5\cl1278_cross_environment_review\OWNER_CL1278.txt | bea98b445ab72aed35bc62fdfb579c580fe542b5f26394ab9776a60c79046995
C02 | sha | T5\cl1278_cross_environment_review\OWNER_RANGE_CL1278.txt | bd733460b84571100cf1efeab90ea350141bc278e4ef2e2f8842f746caca4e80
C03 | sha | T5\cl1278_cross_environment_review\bounds78.py | 7fd9a805856478538e278379f2311f5ae44d8669aa6a0c3b6bb4757448dde0cc
C04 | sha | T5\cl1278_cross_environment_review\INTERVALS_CL1278.tsv | 5c138a6d9ed67959f271bb093525f0070df0bb64a150c03eef52436f8c71352d
C05 | sha | T5\cl1278_cross_environment_review\RANKS_CL1278.tsv | 510c87fe4377a09b7fedc8bc46a6c5f6df6cf9866ba87af2f7b3af1b0bc6ef2a
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\code\compare_main_133.py | 6435a53b798a02592bf56224a95456d8d78ee5f28a12f8340920db5e2cc50334
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_06.json | f0af7c35fcb2c22522b9d7aa20995a6d7bfd857cd3889ddb374352d97fe4abc7
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_07.json | 51ad9c2e770cad212e494d19350f177ea48be128d00dd783ea6c35c9bfe64d59
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_08.json | 74c8208bf18555368ea7ab9887622e4f84d973de9b0138f3cb5ac22e811c3f0e
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\over_06.csv | 90797427b72f81ffc84f01157bed3d716072cb9971b658452f10cc9d3d53304a
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1278_118_over07 | f883e273753d523784fb75895df5d6a34de452f0da28de5163873d54bb12d559
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_over01 | 815f958bac0b8a5cebc4689bafef307fcbcc02aaf37163aa6cb0807bc5d4bc81
C13 | sha | T5\cl1278_cross_environment_review\read_over07.sh | 2edffe6def1e964cef5b7af26362eec51016704056de9ccfa949dc6ef489fb99
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | 659983f6f193d0ee16ad0c84fc944753670ae2960d53ef280a6ed439bb1dc0e1
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_07.txt | fff5d186d30771637b365f66ce56ca5c6fded456cfc72913746e0d1b983f8ae1
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_08.txt | 1f84d713bf6cd81a2301b0bf4e27b4dc754b23df06e23c7b25d540153e7a4b65
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
