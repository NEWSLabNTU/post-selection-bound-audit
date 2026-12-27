# CL1027 预先登记的本机合成验收
Tier 1 - 仅检验程序性质，失败保留并按派发处置。[C01][N01]
Action: none

全部行共用 candidate/accept.py，SHA-256 为 def7908c684db1a5c15ecd618b3559e297b6fe209202c07c79242c90ba9b7d7a。依赖见声明。PC 只运行合成输入，尝试目录 records/a1。基准为 C02 指向的冻结 seed_main.run_seed，调用在 Windows 合成环境兼容层内，两个进程采用同一固定测试时钟、相同输入与 arms 钩子。仅 Linux 环境检查和 shell 路径按测试平台隔离。PC 外部 cl162 使用派发范围内 MTR 路径的副本，不能据此确认正式环境的字节。比较整棵产物树，不滤元数据。[C01][C02][C03][C04][N01]

| 项 | 检查与期望来源 | 正例 | 单改反例 |
|---|---|---|---|
| R-1 | accept.py baseline，派发 R-1 及本次原入口的实际产物 | 文件集合与逐字节摘要全同 | 状态多一字节；另以 31 强读 14 槽必须拒绝 [C01][C03] |
| R-2 | accept.py verify_scene，r3 第 270 行的 31×L 与附表物理键 | 全窗按 i 从 1、j 从 0 的独立公式核每格，含 L=0、32 | 转置一张矩阵或改一个槽位 [C01][C02] |
| R-3 | accept.py single，派发 C10–13 | 无噪声目录和配置，开启 open 监听，三颗完成 | 注入一次噪声路径打开，监听拒绝 [C01] |
| R-4 | accept.py scan_product，A04 第 557 行及派发 R-4 | 枚举输出，逐层查合成标记、禁键和逐帧数组 | 加入一个坐标标记或一个逐帧列 [C01] |
| R-5 | accept.py single、execute，A04 第 559 行及 r3 第 275 行 | 每次源回调已能读到独占的 main 记录 | 首次回调中断后再入同颗，不能增加回调 [C01][C02] |
| R-6 | accept.py verify_scene、check_products，r2 P2、E 及合成构造 | 以米转 mm，S0 减行动，植入增益 1000×((i−16)/64−j/1024)，种子步距 125 mm；C、N6、S 取 7、11、8 时 W4 为 4、W2 为负 3 | 单处反号、换种子或错后一窗均须检出 [C01][C02] |
| R-7 | accept.py execute、check_products，joint_main 第 54 行及 r2 E6 | 三颗齐，按场景配对后抽 20000 行独立复算带，均值相等，带端点绝对容差十亿分之一 mm | 缺第三份完成记录，拒绝 [C01][N01] |

检查器自身或构造故障按原判据保留诊断并另名修复。读法、门槛和已定输入不随观察结果修改。[N01]

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\accept.py | def7908c684db1a5c15ecd618b3559e297b6fe209202c07c79242c90ba9b7d7a
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\fixture.py | 59a51d360120bce2e1312a5ec17d979c355ac7d11e47424e0ad24b2a5c0ba430
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\legacy_pc.py | 871accb5ef15d8384a896593b1663ccb4eb628b2c9728a253aa2f7d82b32205f
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\reader.py | 62556a4b3b28f9fd964525111444e2304d688f43511eddaa1a2c8808d06ac497
N01 | nocode | 本次设计、估计、边界与待查事项
```
