# CL965 留出集无标签套用入口第一阶段交付

Tier 1 - 本件记录开发无标签输入与合成替身的可重做演练。
Action: none

## R3 交接物够用

三个系统的冻结 v5 替身交接物分别通过了 **56 项数组存在性、类型和形状核对**。C-med 的 P10 与 P3 形状分别为 `(10,30,2)` 和 `(3,30,2)`。N6 与 S 的两个独立系数矩阵均为 `(36,60)`。F0 和 P_diff 顺序元数据各为 36 和 20 列。M1/M2 的继承记录通过逐字节核对，N6-1se 状态与相应字段一致，八组 P_diff 权重／偏置布局均符合冻结格式。每份交接物都用单字段缺失用例复核，三个用例均收到缺 `n6.mu` 的拒绝。逐字段类型和形状在 SSH #5842 原始输出，规格 §3 对应关系见接口说明。第 6.7 项 CL231 参照按补充 02 另行绑定。[C01][C03][C04][C07][C08][N01]

## R1 冻结部署与拟合

241 上新目录 `cl449_v5_frozen` 的 48 项实测摘要全部符合冻结清单。以 `unitraj_cu128` 在 GPU 0 顺序运行，选择冻结生成器 A 族、种子 1。三个公开回执均为 `SUCCESS`、退出码 0、`h5_sha256` 为 `null`。R1 计划摘要在启动前写入记录。回执通过后按原权限读替身交接物并恢复权限，R3 暂存副本只在本任务目录内供 R2 使用。[C01][C02][C05][C06][C07][C09][C10][N01]

| 系统 | 台北时间起止 | 用时 | 回执与读回共同 SHA-256 前缀，完整值见 SSH #5842 |
| --- | --- | --- | --- |
| 20261006 | 15:50:35–15:57:40 | 7 分 05 秒 | `1a0ce68f8111` [C07] |
| 20261007 | 15:57:40–16:06:44 | 9 分 04 秒 | `1d71dd0b5094` [C07] |
| 20261008 | 16:06:44–16:17:49 | 11 分 05 秒 | `d7b043dff99c` [C07] |

第 1 步盘位读数为 15:38:25 的 `/mnt/evo` 可用 51G、`/home` 可用 2.3T，主机内存可用 82 GiB。R1 启动前 GPU 0 可用 14,873 MiB。证据分别为 SSH #5819 与 #5823。部署、R1、R2 的远端写入均以本任务 `/home/thsxw/cl131/cl965_apply_entry` 为根。[C05][C10][C11][N01]

## R2 与验收

初次 R2 于台北时间 16:19:23–16:34:21 运行 14 分 58 秒，合并位 0、退出码 3。SSH #5859 将故障定位到 PyTorch 延迟初始化中的 Python 暂存探测。初版隔离允许在私有区创建文件，缺少删除自己刚创建的探测文件所需的访问位。重试在新的 `stage1_r2_retry` 根开展，仅为 `private/runtime/` 授予暂存清理权限，并把同一个 PyTorch 初始化提前到隔离生效后、批次读取前。R3 已核对的输入副本经 `cmp` 保持一致，冻结文件和判据沿用原字节。工程重试于 16:37:30 启动。原运行目录和输出保留。变更及比较范围见 `RETRY_CL965_R2.md`。[C13][C14][C15][C16][C17][N01]

重试于 17:02:04 完成，用时 **24 分 34 秒**，合并位 1、退出码 0。开发无标签批与每车日一个录制的合成批均完成接标签前演练。随后只读复核两套演练包的字段与摘要。开发批及合成批的总清单 SHA-256 前缀分别为 `33dde58b90f7` 和 `fc8fb86eb888`，完整值见 SSH #5883。[C18][C19][N01]

| 性质 | 期望 | 观察 |
| --- | --- | --- |
| P1 | 运行读集只含绑定程序、运行库和无标签输入，受保护替身不可读 | `strace` 分到白名单的不同非运行库路径 14,697 个。预定的受保护路径探测拒绝 1 次，预期 1 次。运行入口启用 Landlock，并关闭继承的额外描述符。[C19] |
| P2 | 参数取自冻结交接物，替换为批内重算门槛会改变已核动作 | 三系统各 56/56 项字节一致。合成批六个 N6/S 用例各与冻结门槛一致，批内中位数门槛的变体被拒绝。 |
| P3 | R3 所需字段、类型、维度完整，缺项拒绝 | 三份各 56/56，元数据列数 36、20。每份缺 `n6.mu` 均拒绝。 |
| P4 | 原索引、同三档、跨车日和各系统的有效供体掩码一致 | 开发批三系统原索引分别为 2,915/2,915，与冻结 `first_donor` 在全合格池的输出相同，所有配对仍逐条核对跨日和速度档。合成夹具另演练受体残差不全有限和同日变体。[C21][C22] |
| P5 | 系统与录制内匹配按各自有限候选池、UTF-8 同分顺序和缺额规则 | 开发批每系统核对 294/294 个配额及选择决定。合成批录制内与车日内匹配一致。本机并列、非有限分数和 type-7 分位用例通过。 |
| P6 | Float64 三级权重、单一合并位，输入错误与三项核对分类分别保存在私有包 | 两批 M2/M3 合并位为 1，本机等权反例被拒绝。公开状态实测为合并位、退出码及两条运行时刻，插入成员数的反例被拒绝。 |
| P7 | 合成录制的候选键独立枚举，去重，双向覆盖并逐键核对 30 位 | 期望与观察均为 4 个候选，3 个合格，1 个因部分有效排除。各侧分别拒绝多余键与缺键。 |
| P8 | 两套完整的标签前演练包、各系统 M2 映射摘要与替身暴露字段可读回 | 两批各 8 件摘要逐项匹配，总清单见上。各系统的 M2 原索引摘要通过读回。缺映射摘要用例拒绝。 |
| P9 | 24 个原版资产与清单一致，二进制资产另与 selection 交叉核对 | 24/24 个远端字节摘要匹配，12/12 个二进制件的 selection 摘要一致。跨系统权重互换被拒绝。CL224 核心另验 1/1。 |
| P10 | 预算与门槛来自原选择，正无穷全弃，负无穷只在有限分数出手 | 原选择按系统绑定。三位测试向量得到正无穷 `[0,0,0]`、负无穷 `[1,1,0]`，正无穷回退到默认门槛的用例被拒绝。[C19] |
| P11 | 在同一开发合格全集上逐窗比对 H_cv τ=0 的 `window_id,act,o,i` | 三系统四列投影各与原存档一致，摘要前缀均为 `e839a36d5739`，完整值见 SSH #5883。全部拒绝反转槽位选择的变体。[C19] |
| P12 | 只生成无标签动作和标签前演练包，标签接入次数为 0 | 实际 0 次。运行读集在 P1 核对。未计算开发收益、收益比或表现。 |

各性质的审计实测见 SSH #5883–#5885 和本机 `records/synthetic_verification.txt`、`records/reference_preparation.txt`、`records/r2_public_output_check.txt`。计划与已执行的原版及重试入口摘要在 `SHA256SUMS_CL965.txt`。R2 仅对任务演练包做私有目录读回。目录权限为 0700，同一账号可读演练产物，实际 7b 保护环境与封存另行绑定。[C09][C19][C20][C21][C22][C23][C24][C25][C26][C27][C28][N01]

## 前提清单与命令扫描

| 角色 | 文件或证据 | 支撑范围 |
| --- | --- | --- |
| 前提 | CL965、CL968 补充 01、补充 02 及其最终 PASS 回执 | 部署身份、演练授权和首轮参照范围 |
| 前提 | 盲终拟合 v0.2 §3、§6，轮次登记 v1.0 与冻结位移补充件 v1.1，CL949 接口 | 交接字段、动作、匹配、位移和输出边界 |
| 前提 | CL231 own/MANIFEST.json、运行清单及 9 份最终 selection，CL224 core.py，H_cv τ=0 的四列投影 | 第 6.7 项资产、预算、数值门槛和标签无关的动作核对 |
| 前提 | SSH #5819、#5822、#5823、#5829、#5841–#5843、#5858–#5862、#5882–#5885 | 盘位、部署、拟合、参照摘要、交接字段、R2 原运行、重试和验收 |
| 工具 | `exec/` 的入口、接口说明、验收计划、验收脚本、提交检查和 SSH 包装器 | 复现与留档 |
| 背景 | 前一停止记录及本轮收到的补充 02 | 前一轮的本机越界检索已独立留档。本轮按补充 02 明列的无标签参照路径继续。 |

Codex 手工扫描覆盖本轮实际脚本、文件补丁及上述 SSH 请求。远端变更只发生在 241 本任务目录中的新演练部署、替身拟合和替身保存区。未发进程信号、提权、删除产物或访问真值、留出集。未使用子代理。真实 7b 绑定仍需实际录制枚举和场景配置及暴露管线，受保护构建只在合成时网上运行。R2 的策略网络使用 CPU 四线程。[C01][C03][C08][C12][N01]

报告初稿提交检查有 10 处标注拒绝。已把 R1、R2 清单和 P11 的摘要展示改成前缀并注明含完整值的原始输出，在 P1、P4、P10、P11 行就地加证据标签。原始回执保存在 `records/CLAIMS_REPORT_CL965_REFUSE.txt`，验收判据和实测结果保持原样。[N01]

```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.md | aec31af47f2812f91c8d6f2cfe824dcc905ebbd056a5b7e0a84b81af24c93257
C02 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL965_DEPLOY_V5_TAR.md | 1b36d723a2e0de591ec90641b8f3417f9d80c6ce7226d6695753e539b91fa201
C03 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_02_CL965_FIRST_ROUND_REFS.md | 657e68790d81f2570392c39e6ab74e25a15f561fededfde33f5c346fd952c0bd
C04 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5822_10.4.42.241\stdout.txt | f1d391126ba85da1b3305af747c7bbcfdfd926b1b97006c049188a5c940d8489
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5841_10.4.42.241\stdout.txt | 17a0c0a71b7da9fec45f1113be6762273b784e0c7c1b4cfb88dd5c5ceab77f5b
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5842_10.4.42.241\stdout.txt | a73ba52b47358f558f27c3c7e1d668841b075ce8ba12a235bacb0069c3a4c4e2
C08 | sha | T5\cl965_heldout7b_apply_entry\exec\INTERFACE_CL965.md | 8bed3cd0ee21c884987bfc8680cc65bd4a0160dca485d2b1b88283fb111545c1
C09 | sha | T5\cl965_heldout7b_apply_entry\exec\ACCEPTANCE_PLAN_CL965.md | 9eb6f77112d9be55947a8e966f99fa555c351b45124aca2534f98cf58507aaa3
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5823_10.4.42.241\stdout.txt | a65a493bcb9562a080f2dcbc773b44075e436c15518dbbb972398501683fd5f2
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5819_10.4.42.241\stdout.txt | de4a296dedd732557fadbe6e472123c40fede68860eecc68bd096427903fc9de
C12 | sha | T5\cl965_heldout7b_apply_entry\exec\STOP_CL965_LOCAL_SEARCH_SCOPE.md | d87e7c1fce8b9b242b37ca545a48f4514c612c1a6957da1d898a4788c2cb6b58
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5858_10.4.42.241\stdout.txt | f98dd5abd845998f65b40f9cb15faf5f4b4343bcf1f284e0b8297431d5de59e3
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5859_10.4.42.241\stdout.txt | 62d332b12ff81dc364fda8a52d945f5094c13488cedce29409f89454cda99c25
C15 | sha | T5\cl965_heldout7b_apply_entry\exec\RETRY_CL965_R2.md | 6c3f9a1214f1ccb130d9db483d0275545c7efeddf415382fffa44957d8812986
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5860_10.4.42.241\stdout.txt | f817175b4f6330726cc17475c2b673357cdcda7ef6a24f764c56c67f088ebcf9
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5862_10.4.42.241\stdout.txt | 878fd07039cebe254732024cc2a4df4207960838ed3b13ba4b230c77903105d7
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5882_10.4.42.241\stdout.txt | b7747fd58cb2041c27f025057e948e7eb02fb1408b59cad2fb873e395c565e20
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5883_10.4.42.241\stdout.txt | c75c1e2f85b07ec68b436965f1be89bf09a6da9e4a47dae7f50fcdb7d8d8f273
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5884_10.4.42.241\stdout.txt | c4512fd4e77dc9631ee4e9562c58d8d2f88d9f3518d978c9be5577a232a78a59
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5885_10.4.42.241\stdout.txt | 19c082063b550ad59fd35a65e69a28633c9224e8d947ab854fc760f91f4dacad
C22 | sha | T5\cl965_heldout7b_apply_entry\exec\records\synthetic_verification.txt | 6e0ef1ab8d9a8fbb7199d72fb3f89e8564d726913d7d123b8a1bc0f78d164660
C23 | sha | T5\cl965_heldout7b_apply_entry\exec\records\reference_preparation.txt | 203e60451bd7dc80b4aa28d97b50256dda49ddc70b34df1fdd3b0b3344ac17dd
C24 | sha | T5\cl965_heldout7b_apply_entry\exec\records\r2_public_output_check.txt | 7b8baa5a95dc6ac27e8c5b18cea68e7e40564ac62cd830dd5941d575ec991bff
C25 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5829_10.4.42.241\stdout.txt | 82287cb0d443df00a790f5005e3deecf87e9c6f9bb47848c9b374fb2bc565dbf
C26 | sha | T5\cl965_heldout7b_apply_entry\exec\ACCEPTANCE_PLAN_CL965_R2.md | 9d705e0e8a95c2ee9db2616109e57311a1d368b1dcb5ef9f166d583c43412698
C27 | sha | T5\cl965_heldout7b_apply_entry\exec\SHA256SUMS_CL965.txt | d1cb1eb56c3b145de077234e0cdbe4307e193dca9f8cc7a2291a7be6259dc46f
C28 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5882_10.4.42.241\stdout.txt | regex ^R2_PASS 1$ | exactly 1
N01 | nocode | 本轮实测和范围记录，无新设计或放行
```
