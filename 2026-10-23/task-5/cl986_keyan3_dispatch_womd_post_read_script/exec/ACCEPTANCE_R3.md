# CL986 演练验收计划

首次分析运行前固定脚本 post_read.py，SHA-256 3dc9ca80e1e63decd5787132eb4d2a35f93c8fceffb9fcd50006f3ee0caa6bf7。输入为演练 A 的三个 ARM_GAINS、演练 A 联合读数、配置绑定的三颗原预测账本。正式四件只作单独的 stat 检查。核对失败按派发停步，保留原始输出。

| 核对 | 判据与依据 | 单项反例 |
|---|---|---|
| W1/W2 | 三颗按共同场景池化的点、A95 两端与演练联合读数差均不超过 1e-9 mm；补充 05 §4.1 | x′ 反号必须触发锚点拒绝；另以其他种子生成 M，带必须不符 |
| 位移 | 对出手场景，绝对 x′ ≤ D′ + 1e-6 mm；补充 05 §2.4、§4.2 | 账本位移相对收益错一行，违反计数须为正 |
| 方向 | G 非空时逐颗核 G 内最小值、其余出手场景最大值和位移份额；补充 05 §4.3 | 替换为等大最小位移组，须拒绝 |
| 安慰剂 | 每颗 200 次、每次无放回、独立于 bootstrap 选假组；补充 05 §4.4 的 PCG64 种子，计算可报告次数与带排零比例 | 不给排零比例设通过阈值 |

重抽矩阵用冻结 draws.py:23 build_matrix(n)，以最终场景数 n 及 common.py:21 的 20261115，先生成 2000 行，再生成 18000 行；每一行由有放回的 n 个场景索引组成。按 compact_ordinal 保持原场景次序，冻结的加权和及分位数归约器用于同一组矩阵。

R2 retains the same numerical checks and uses the rehearsal root. It makes the future root selectable, confines negative controls to the rehearsal, and applies suppression to small diagnostic cells before printing.

R3 also retains pooled support and suppression metadata in a small cohort, records the empty-G disposition, and uses registered descriptive interval labels and reading sentences. All comparisons remain unchanged.
