# CL1036 丁段合成验收计划
Tier 1 - 只在 PC 使用合成输入，保留首轮输出，按检查纪律处理异常。[C90][N01]
Action: none

各行脚本均为本目录 candidate/accept.py，SHA-256 9f77c511ade38af8810dea84345e64381b6f60cc95ab0bdf04ae7f01da0bdef4，表中写函数名。被测候选、原夹具和兼容层依次见 C02、C03、C04。首轮目录 records/run1。R-1 至 R-7 沿用丙段的判据及来源，更新路径和调用接口。R-8 至 R-11 据补充 01 第 3 节，算例绝对容差均以 mm 表示。[C01][C02][C03][C04][C90][C91][N01]

|项|脚本与期望来源|正例|单处改动的反例|
|---|---|---|---|
|R-1|baseline，原 dev35 同输入输出|固定合成时钟和兼容层，比较全树文件集合及字节摘要|状态添一字节即不等，另核错槽数 [C01][C04][C91]|
|R-2|verify_scene，物理键和 31×L|逐格核替换，含 L 为 0、32|转置一张矩阵，另改一处槽号 [C01][C03][C91]|
|R-3|single，主读取隔离|不带噪声输入，三颗完成|注入一次噪声路径打开，监听拒绝 [C01][C91]|
|R-4|scan_product，增订 04 第 557 行|白名单和逐层扫描|添一个标记，另加一条逐帧向量 [C01][C91]|
|R-5|execute，增订 04 第 559 行|回调前已有专属记录|回调中断重入，仍只一次回调 [C01][C03][C91]|
|R-6|verify_scene，原夹具及对比定义|收益 1000×((i−16)/64−j/1024)，种子差 125，C、N6、S 取 7、11、8 时 W4 为 4、W2 为负 3|一处反号，另换一颗或一窗 [C01][C03][C91]|
|R-7|check_products，原联合规则|三颗齐，场景配对均值相等，独立重抽 20000 行，带端点绝对误差至多 1e-9|只缺第三颗则拒绝 [C01][C91]|
|R-8|isolated、only_main，据补充的用途次序|主、噪声、曲线各三份不同记录，旧字节不动，联合仅读主目录九件|提前曲线，另测缺主、重复、缺第三项清单，各拒绝 [C01][C90]|
|R-9|before、single，据补充的先后|完整输入先预检，回调时有记录|重复一个窗号，零文件零回调，另测校正切点、Top-1、CV [C01][C90]|
|R-10|before，据三颗先齐|完整三套可启动首颗|只缺第三颗最后一窗预测，首颗零记录零回调，另测错索引 [C01][C90]|
|R-11|signal_case，折内平衡构造及校正收益公式|每折四窗，S0 横向坐标固定，x 误差 1.5 或 2.5 m，几何无区分，权重可分正负残差，逐颗和联合的权重 W4 高于几何 W4 超过 1e-9。校正 x 减 0.25 m，逐窗 W3 恰为 250，均值容差 1e-9，带为 [250,250]|首颗拟合前交换矩阵须反向且判不过，另单独置零首颗训练表须得 0 且判不过 [C01][C02][C90][N01]|

R-11 的位置取 x 轴，方向由合成算例指定。只用视图差的方向判别接线，W2 同列报告。未给真实分布设门槛。[C01][N01]

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\accept.py | 9f77c511ade38af8810dea84345e64381b6f60cc95ab0bdf04ae7f01da0bdef4
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | b9c10bb6ab9f589e8e1fef1ee29e253ec9e42b71eb30a14b5aab8685abea3efd
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\fixture.py | 59a51d360120bce2e1312a5ec17d979c355ac7d11e47424e0ad24b2a5c0ba430
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\legacy_pc_r2.py | 1c7b064298b811d1a8f5fcca4884fc262650950acf6097ffa7f86b72e42d490a
C90 | sha | T5\cl1036_gate_cl1027_k31_reader_pc\GATE_CL1036_CL1027_READER_AND_SUPPLEMENT_01_r3.md | 69614c1a5fb013d940930a4ec4fccf0eade32a41277cda345dd4767dfbfe113f
C91 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\ACCEPTANCE_CL1027_r2.md | 7b8c7200c12048341fff4a92c2f52b5216ee0344a8ebc8541a6135169d6c5ff9
N01 | nocode | 本次设计、估计、边界与待查事项
```
