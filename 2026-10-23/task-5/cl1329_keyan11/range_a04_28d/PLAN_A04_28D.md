# 科研（11）A04 历史范围共用程序事前计划 [C01][C02]

Tier 1 - 若把缺史当静止或把预算当资格会误述评测范围。首错保留，退回原始契约和手例定位 [C01][C1800]。
Action: none

## 第 0 步及任务边界 [C01][C24][C25]

派发及回执字节、登记摘要、末行 PASS、历史便条与回执、本次两答、第 07 版两技能及纪律 v4 已核。旧便条只沿历史定义，本单仅 WOMD 和 nuPlan 开发。新答限定范围，未见与本次审查理由冲突的原证。原 AN 停点不解。本计划只核甲的本机合成，不读真物、不读原日志、不采既有研究读数，乙只登记 [C01][C02][C24][C25][C27][C28][C570][C571][C572][C1800]。

## 先固定的选择 [C20][C21][C22][C26]

method28d.txt 是共用约定。时间轴、有效位和粒度须有独立历史支持，锚点时刻 0，位置米，时间秒，航向弧度。段中点速率取相邻有效点弦速，纵向用相邻段速之差除中点间隔。航向差以 [−π,π) 环绕。同段弦速乘横摆率，取侧向幅度峰。缺段不跨接，缺导数量为未定义。原锚速单列，不从段速回填。最近距离取各对象最后有效位置与历次有效位置到统一锚原点的长度，再跨对象归约 [C20][C21][C26][C29][C570]。

所有模型按自己的原序和原候选清单核对。完整合法替换集合为空、非空、证据缺失三态分列。对象数按排序全集去掉自车、截断前计数。每格列全窗、可换、近静止和近静止可换四组。WOMD 按两条边界再分列，nuPlan 开发保留实际计数。只允许固定结构汇总，独立口径不同或原序不一致不得合表 [C01][C20][C21][C22][C572]。

量和格点沿便条第 24 至 35 行。各量独立报有效、缺失、最小及最大和七个线性分位；分位索引 (n−1)p，格点占比分母为该量有效窗。二维表含两轴各自缺失，以及按速度档的累计格点。开发记录和车日按最高百分之一向上取整、边界同值全纳后去重。没有有效窗时相关分位、占比与覆盖保留未定义。判断格点不用浮点容差，手算连续值绝对误差不超过 1e−9，时间网格绝对容差 1e−10 秒 [C20][C22][C570][C572]。

## 验收计划 [C01][C23][C1800]

下表沿原三条，检查脚本均为同目录 verify28d.py，完整路径及 SHA 在每行的 [C23]。核对对象 history28d.py、summary28d.py 见 [C21][C22]。每项独立预期只用手算、派发和签定历史定义。反例只改一个字段，表内分号分隔的例子独立处理。轨迹手例与分档元数据各自独立指定，刻意使锚速与末段弦速有别 [C01][C20][C23][C26][C570][C572]。

|原性质与来源 [C01][C570]|正例及事前预期 [C20][C23]|单错反例拒绝依据 [C21][C22][C23]|
|---|---|---|
|1 历史与几何 [C01][C20][C23][C26][C570]|未来旁路一帧改变后整表同字节。半秒网格 x=8t+t² 纵向峰 2，制动 0。单位圆每半秒四分之一圈，弦速 2√2，横摆峰 π，侧向峰 2√2π。跨界不跳角。缺中间一点不算纵向，单点无导数。CL162 对象在锚前两帧距原点 2、3 米，锚帧无效，故末距 3、历史最小 2|只将时间间隔改 1 秒；只将加速度读成千倍；只把横摆率换成度；只用同步末距 4 或同步最小 0。另拒混存标志、未来时刻、锚无效、原点改变及空对象轨迹 [C23]|
|2 支持与资格 [C01][C20][C23][C572]|七窗全体、可换、近静止、近静止可换依次 7、2、2、1。对象数 14、15、31、32 逐界核，三档按可换、不可换、未知得 (0,2,0)、(1,1,1)、(1,0,1)。相同 15 个对象可换性不同。开发例 15 作为原计数，101 窗|单改未知为空集不能仍得原表；混入自车、截掉尾部轨迹、提前改计数、换模型、填非法换入或换开发域各自拒绝 [C23]|
|3 汇总与边界 [C01][C20][C23][C570][C572]|纵峰排序 0、1、2、2、3、4 和一缺，四档累计 5、4、2、1，近距累计 2、3、4、5，速度档 3、2、1 和一缺。1/100 分位为 1/20。101 窗最高速度边界并列后取 3 窗、2 个记录及 2 个车日。独核线性分位、两轴表、空分母和规范汇总|只以最近秩改一个分位；只倒排历史或菜单；缺一次车日；汇总各加一个逐窗、身份或受限字段均拒绝 [C23]|

## 前提和扫描 [C24][C25][C26][C1800]

前提为本单两件、历史定义和两答，CL162 及原尺子结构仅作来源比对。两技能、v4、核对脚本和 v6 属工具。完成后随交接给出本轮命令底单、原输出和未覆盖项。三格实物支持及执行资格独立列缺，均非本次本机合成前提 [C01][C24][C25][C26][C27][C28][C29][C1800]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C20 | sha | T5\cl1329_keyan11\range_a04_28d\method28d.txt | dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e
C21 | sha | T5\cl1329_keyan11\range_a04_28d\history28d.py | 03103cf2898edc3775238fed83ad4abed58282e128b2eca85310bd1c7357dc04
C22 | sha | T5\cl1329_keyan11\range_a04_28d\summary28d.py | 06cdbb97d8410f152819d544cc55ca18406de517c30dc75eca838006f108fa59
C23 | sha | T5\cl1329_keyan11\range_a04_28d\verify28d.py | 357c703ffa2ec8ac4247c4313c613bbb7172231ee5ccb8c30646c1a36a66f0b1
C24 | sha | T5\cl1329_keyan11\range_a04_28d\records\start28d.txt | 972fd621719b459c45970aca6775fa9a21b5ae9b1cec587e5956ea928c5ff028
C25 | sha | T5\cl1329_keyan11\range_a04_28d\records\scope28d.txt | d72950ed3cb02aefdf9fa1dd41ecb71327387b5ae54561ec254b1489629f4c00
C26 | sha | T5\cl1329_keyan11\range_a04_28d\records\sources28d.txt | 0ade2de07f75ad0b44abecb40e44f2cfda689a52a2873b719419d501638f17a7
C27 | sha | T5\cl1329_keyan11\range_a04_28d\start28d.py | 87a32f94b08394e3752e19186a864f6ffd4b7cd392eeb0fc67e0b484f463e606
C28 | sha | T5\cl1329_keyan11\range_a04_28d\scope28d.py | 278f45e6367423c7c756bd168992030e3d7945cef2f59575e10eac28b721ee67
C29 | sha | T5\cl1329_keyan11\range_a04_28d\sources28d.py | 73e70e44cbcb3c31295064e97c296fbd4b1baf3d66f214c6d8259f6d9e2a0636
C570 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C571 | sha | T5\cl_mainline_range_table_20261224\CLAIMS_NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.txt | dc63a752b72a89f0ca8b952ba2ab0a2ce7d8ddd7f3c1b76fe5dc7c01720eef67
C572 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_A04_diagnostic_28d.json | d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
