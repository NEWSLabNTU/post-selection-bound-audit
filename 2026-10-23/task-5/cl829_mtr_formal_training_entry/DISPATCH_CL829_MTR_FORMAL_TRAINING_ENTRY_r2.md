# CL829 派发 r2：MTR 正式训练入口、确定性验收工具与意图点重聚类（nuPlan 与 WOMD）

Tier 1 - 写错的代价是 MTR 的六次正式训练（两个数据集各三颗种子；nuPlan 一路约 11.6 天，是关键路径）建在不合登记的配置、没验收过的卡型或不是同一批的训练记录上；恢复途径是本派发只建入口与工具、跑短段验收与聚类，不启动任何正式训练，正式启动另走启动前把关（WALK、EVIDENCE、跨模型族终审）。
Action: run [cl471_wayformer_training/entry/train_entry.py]
写于 2026-12-01 11:55，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5）。收件：新执行会话，负责人命名为“MTR正式训练入口执行”。本文件取代 r1 [C77]（r1 未发出）。r2 按负责人 11:52 的意见改三处：训练成员按物理身份对照；S1 通过线在任何 S1 实测前另行写定；两种卡上各报严格与非严格的步时。另按会话（2）的回复写定 GPU 1。发出本派发即批准第 6 节列出的运行；不批准任何正式训练、守护进程或在会话结束后仍占卡的运行。本派发没有永久删除。可能的花费：118 一张 4090 与 142 的 GPU 1 各若干小时的验收（估计，段长由你在验收计划里先写定）；两个数据集各两次 CPU 聚类。

## 0 这份工作支持的论文句子

MTR 是设计页第 1 节那句话里第三个 UniTraj 内的模型，由我们自己训练，做法照 Wayformer 次要复现计划：同一批训练记录、同三颗种子、逐项并列 [C02]。MTR 的全部读数都建在这六个检查点上。训练不可逐位复现，检查点的身份只能靠启动前指定、逐张量摘要与两份存档来确认 [C03][C04]。

## 1 绑定文件（第 0 步用脚本核 SHA-256，不符即停）

- 设计页 r10（_r7），负责人已签字 [C02][C05]：第 2、3.4、5、6、8.7、10、11 节。
- MTR 确定性偏离草稿 r2 [C03] 与补充 01 [C06]。负责人确认了草稿第 2、4 节与 S1–S8 [C07]。
- 10-30 训练入口裁定 [C08]。偏离只改它第 1 项里的两处，其余照旧 [C09]。
- CL824 r2 卡型与分训的决定 [C10]；负责人 12-01 09:57 与 10:02 的裁定 [C11][C12]。
- 入口模板：CL471 的 Wayformer 正式入口，本机两份副本 `T5\cl471_wayformer_training\entry\` 与 `entry_v2\`，差异登记 [C13][C14]。
- 试训与 118 短测的代码：训练步 [C15]、加载类 [C16]、118 版短测脚本 [C17]、读取配置 [C18]。
- 仓库聚类脚本 [C19]。
- 工程情形的分类写法，照 CL812 补充 06 第 1、2 节 [C20]。

## 2 科学约束（不可改）

1. **配置。** 方案乙：768 条折线，对象上限 32，微批 64 × 梯度累积 4 [C21]。40 轮，AdamW，LambdaLR，学习率、衰减节点与梯度裁剪照 UniTraj 的 MTR 配置 [C22][C23][C24]。精度 `32-true`、matmul `medium`，与 AutoBot、Wayformer 的正式入口相同 [C25]。LambdaLR 的 verbose 适配是唯一已登记的工程改动 [C26]。
2. **数据次序。** 不打乱、`drop_last` 为假，与 AutoBot、Wayformer 的正式入口相同 [C27]。UniTraj 自己的训练加载器也不打乱 [C28]。次序由冻结清单给出（第 7 条）。
3. **种子。** 20261006、20261007、20261008，与 Wayformer 相同 [C29]；`data_order_seed` 与 `PYTHONHASHSEED` 照 Wayformer 入口的同一规则。
4. **确定性：严格模式开启，两个注意力算子用原核。** 偏离只说明两个自编注意力算子不受严格模式管辖 [C30]；“绑定软硬件版本、精度、随机源与环境变量照旧”，宣称范围是“两个算子之外的部分复现” [C09][C31]。所以 MTR 的正式配置开严格确定性模式，`benchmark` 为假，并设该版本所需的环境变量，与 AutoBot 相同。**这与 Wayformer 的正式入口不同**（Wayformer 是 False / True [C32]），派生时要改回来。严格模式若对两个注意力算子之外的任何算子报错，停下报告，不关严格模式、不加例外；这会改变偏离的宣称范围 [N01]。
5. **意图点各自重聚** [C33][C34]，负责人已采纳 [C07]：
   - 聚类种子登记为 **20261201**，写在本派发里，先于任何聚类运行；不用三颗训练种子 [C35]。
   - 输入是该数据集的正式训练成员（第 7 条），按冻结次序。
   - 聚的量与仓库脚本相同：中心对象最后一个有效未来位置，车辆一类 [C36]；64 类 KMeans [C37]，sklearn 版本绑定。
   - 同一输入跑两次，产物逐项相同才算固定；不同就给聚类器显式设 `random_state=20261201`，记为对仓库脚本的一处改动 [C38]。
   - 写到新文件，正式配置改指它；两个自带文件的摘要不变 [C39]。
   - 描述量：自带锚点与自聚锚点的距离比，以及被至少千分之一样本选为最近锚点的锚点个数。两个数据集都报，不设门 [C40][C41]。
6. **三项条件与重启** [C42][C43][C44]：
   - 每个数据集、每颗种子在启动前登记运行身份；续训沿用同一身份，每次启动记入运行记录；
   - 检查点发布时存逐张量摘要，带时间戳，两台主机各一份；
   - 指定运行之外的同配置运行不做任何打分。
   负责人另加“不得依据训练曲线决定重启” [C45]。重启理由在重启前写进运行记录 [C46]。入口要从机制上支持这四条，不靠操作者自觉。
7. **训练成员（冻结清单）。按物理身份对照，不按记录键。**
   - **为什么：** UniTraj 写 H5 时，组名是“数据集名-进程号-场景序号-场景内序号” [C78]。它表示位置，不表示是哪个对象。两套构建只要某个场景多出或少了一个预测对象，场景内序号就会错位：键全对得上，对应的对象却不同。所以身份一律用 `(scenario_id, center_objects_id)` 对照 [N09]。这两个字段不是标签。
   - **WOMD：** 构建出 486,991 行，比登记的 AutoBot WOMD 训练集 486,484 行多 507 行 [C48][C49]。我按原始输出逐分片数过：46 个分片多出，没有分片少于参照，54 个分片相等。构建只“报告”行数差，不像 nuPlan 那样强制键集合相等 [C50]。
     - **决定（负责人同意）：** MTR 的 WOMD 训练成员等于 CL211 那 486,484 条记录所对应的物理对象，次序照 AutoBot WOMD 正式训练的实际次序；多出的对象不进冻结清单；构建产物不重建、不改。依据是设计页第 1 节的“同一批训练记录” [C02]。
     - **用现成的工具连接与归因：** `supp06_womd_train_extra_keys_241.py` [C79] 按这两个字段把 MTR 产物与 AutoBot 的 WOMD 训练缓存连起来 [C80]，并把多出的对象归到 CL211 跳过的场景 [C81]。照它原样在 241 上跑（它自己检查运行范围）；它跑不起来，先按纪律 E 诊断，不改它的连接字段。
     - **停下：** CL211 一侧有对象在 MTR 产物里找不到（`cl211_only_keys` 不为 0）；或任一侧同一物理身份出现两次 [C82]。
     - 归因结果作描述，不做处置。冻结清单写的是 MTR 产物里的组名，但必须由物理身份映射得出，映射表随交付。
   - **nuPlan：** 705,832 行。构建时比的是记录键 [C47]，同样有上面的错位风险，所以用同一种做法再核一遍：每批按 `(scenario_id, center_objects_id)` 与 Wayformer 训练 H5 对照，两边集合相同、各自无重复才通过；任何不符就停。这项用你自己写的工具，可以照 WOMD 那份脚本改，连接字段不变。冻结次序照 Wayformer 正式训练的实际次序（根次序与根内次序），经物理身份映射到 MTR 的组名。
8. **卡型** [C51][C52]：
   - WOMD：118 的 RTX 4090，三颗一次一颗；验收也在 4090 上做 [C12]。
   - nuPlan：**142 的 GPU 1 整卡 A100（非 MIG）**。GPU 0 的 7g.40gb MIG 由 CL788 证书与 CL807 占用，二者的准入都绑在这张卡上 [C53][C54][C83]。Wayformer 打分线已把 GPU 1 交给 MTR，并收回了此前“第三颗训练结束后，GPU 1 也可以使用”的许可 [C84]。
   - 同一数据集内不混卡型，也不中途迁卡型 [C56]。
9. **不读：** 任何开发集、留出集与 WOMD 评估的标签与 H5。训练标签只在聚类与训练里按入口读取。无 dev 依赖照 10-30 裁定的做法 [C57]。
10. **不改** MTR 的模型代码、构建代码与已建好的输入。

## 3 要建的东西（我写性质；怎么建、怎么测由你定）

**A. MTR 正式入口。**
- 从 142 上实际部署的 Wayformer 正式入口派生。做法照 CL471 从 AutoBot 派生：逐处精确替换，每处必须命中一次，另写差异登记表 [C13]。哪一份是部署的（`entry` 还是 `entry_v2`），第 1 步只读核对后写明。
- 沿用入口家族已有的机制：配置与环境绑定；样本身份清单及其与冻结清单的成员核对（10-30 第 3 项 [C58]）；逐轮检查点与恢复主链；保存额度守卫（10-30 第 4 项 [C59]）；无 dev 依赖；拒绝即退出的各类退出码。
- MTR 的改动：
  - 路由换成 MTR 的数据集与模型，链文件含两个算子的源码，以及按卡型编译出的扩展的摘要；
  - AdamW、LambdaLR 加适配，累积 4，40 轮，严格模式开、`benchmark` 关；
  - 断言注意力版本为 v2（S6 [C60]）；
  - 意图点文件按摘要绑定；
  - 每轮检查点的逐张量摘要与第二台主机上的副本；
  - 运行身份与重启理由记录；
  - 118 上的挂载检查（见下）。
- **从检查点续跑是硬要求。** 118 读 lab drive 用的是负责人的密码挂载，断线不会自动重连 [N02]。中断后用恢复流程从最近一个完整检查点续，沿用同一运行身份。续跑的语义由 S3 核过（下面 B）。
- **挂载检查（118）：**
  - 挂载不在，或读数据出 I/O 错误时，训练停在可续跑的状态，并写出“lab drive 挂载断了”的状态记录供负责人看到；
  - 不跳过、不替换任何样本，样本身份清单保持完整；
  - 不自己重挂，不碰口令。
  怎么做（在加载器里等待，还是干净退出再续跑）由你定，用演练证明。
- 第二份检查点放哪台主机由你按实测的检查点大小提出，写在交付里。要求：两台物理上不同的机器，两份的逐张量摘要相同。118 本地盘只剩约 224 GB 且是共用盘 [C61]，不放三颗种子的全部检查点。

**B. 确定性验收工具**（偏离草稿 S1–S6 [C62]，CL824 r2 第 1 节 [C63]；每个卡型各做一套）：
- **环境记录：** 软硬件版本、驱动、卡的 UUID 与分区、编译出的扩展摘要、环境变量。
- **S6：** 入口断言注意力 v2。
- **S1：**
  - 两个算子的确定反向写成慢而简单的 PyTorch 参考实现，不新写 CUDA 核；
  - 换上之后，前向输出与原核逐位相同；
  - 四个梯度输出对双精度参考核对。**通过线不在本派发里。** 它先送 Codex 与 Fable 问询，我写定后以补充发给你。四个梯度输出在原核里都经 `atomicAdd` 累加 [C85][C86]，求和次序不定，所以通过线要事先定，不能看数后定 [N10]。
  - **在补充到达之前：**
    - 可以做参考实现的正确性测试，但参考实现与基准都用双精度算，只报是否一致；
    - 不在单精度下计算参考实现或原核对双精度的误差，任何输入上都不算，也不看这类数 [N11]。
  - 补充到达后再跑 S1 的单精度比较；不过就停下报告，不放宽。
- **两次独立启动（验收配置，即换上确定反向）：**
  - 预先固定的短段，段长在验收计划里先写定，至少含两个完整累积组与一次检查点保存；
  - 逐项比较：样本身份与次序、初始模型状态（逐张量）、未舍入的逐步损失、检查点的模型、优化器、调度器与随机状态（逐张量）；
  - 全部逐位相同 [C64]。
- **S3：** 确定反向下的短段恢复测试，用正式流程实际使用的恢复边界，逐项通过。
- **S2：**
  - 正式配置、微批 64，同一状态、同一批，原核重复反向至少 5 次；
  - 首个不同的节点须是两个算子之一，且其输入相同；
  - 参考实现太慢就缩短段长，不缩批 [C65]。仍放不下就停下报告：改批或改累积是改训练本身。
- **正式配置上的样本身份、次序与初始状态：** 两次启动，逐项相同。
- **S5（描述，不设门）：** 原核同种子短段两次启动，记录首次分歧的步，以及指定步上的参数距离。
- **另报：**
  - 正式配置（严格模式开）下的每步时间与显存峰值。WOMD 在 4090 上的峰值以这一步的实测为准 [C66]。
  - 在两种卡上各测一次严格模式开与关的每步时间，配置其余相同，附测量时该主机的负载读数（CPU、I/O，以及本账户的其他作业）。只报数，不改配置 [N12]。

**C. 意图点聚类工具**（第 2 节第 5 条）。每个数据集跑两次，比较产物。

## 4 顺序与各步的前提

0. **第 0 步：**
   - 对第 1 节每份文件核 SHA，CLAIMS 回执须以 `RESULT: PASS` 结尾，并记下你收到的字节的摘要；
   - 对本派发的每条理由，列出与之矛盾的文件或观测状态，有文件或原始输出支持的矛盾就停下。
1. **第 1 步，只读，一次报齐：**
   - 142：部署的 Wayformer 入口逐文件摘要，与本机两份副本对照；GPU 0 与 GPU 1 的占用；第三颗 Wayformer 训练的状态，只读它的状态文件与结果行，不从步数推 [C67]；`/tmp3` 余量；nuPlan MTR 输入的落地目录与已核批数。
   - 118：两张 4090 的占用；CL823 的环境与算子构建目录；挂载状态。
   - 241：CL211 身份清单的摘要等于绑定值 [C68]；MTR WOMD 产物目录；AutoBot WOMD 正式训练次序的来源。若 CL211 清单就是那个次序，写明依据。
   - 243：nuPlan MTR 产物目录。
2. **建入口与工具。** CPU 能做的在本机做；在服务器上跑的代码在服务器上测。冒烟用 118 一张空闲 4090 与 lab drive 上的 `cl820_sample1024`（1,024 行 nuPlan 训练子集 [C69]）：走一遍训练、续跑与短段流程，以及挂载检查的演练。冒烟不是验收。
3. **聚类与 WOMD 成员核对。**
   - nuPlan 在 243 的产物上做（20 批已建 [C70]）；
   - WOMD 在 241 的源产物上做；
   - 都在 CPU 上，nice 19、idle 类 I/O。
   - 先做第 2 节第 7 条的物理身份对照（WOMD 用现成脚本，nuPlan 用你的工具），再聚类。两个意图点文件、冻结清单与身份映射表的摘要写进交付。
4. **WOMD 验收（118）。** 前提：我对 CL722 的 WOMD 落地证书出了接受的把关记录（`T5\cl722_mtr_trial_dispatch\` 下以 `GATE_CL722_SUPP08_09` 开头的文件）。验收读 lab drive 上 `mtr_womd_lzf_v1/` 的真实分片 [N03]。
5. **nuPlan 验收（142 GPU 1）。** 前提有三：
   - 第三颗 Wayformer 训练的结果行为 finished；
   - 我对 CL722 nuPlan 续传的把关记录接受 20/20 批在 142；
   - 第 2 节第 8 条的卡型没有被补充改掉。
   不在 MIG 上跑。
6. **交付并停步。** 可以分两次：WOMD 一次、nuPlan 一次。交付里附正式启动所需的配置草稿（每个数据集三颗），供我写 WALK 与 EVIDENCE。不启动。

## 5 执行方所需清单

- **主机与包装器：**
  - 142 用 `T5\cl471_wayformer_training\remote\ssh142.py` [C71]。写只在新建的 `/tmp3/thsxw_mtr_formal/` 下；只读 `/home/thsxw/wf_train/entry/`、Wayformer 训练 H5 `/tmp3/thsxw_wf/repack/lzf/` [C87]、MTR 源码副本 `/tmp3/thsxw_cl722_mtr_trial_20261128/src` [C72]、nuPlan MTR 输入目录（第 1 步查明）、第三颗 Wayformer 训练的状态与结果行；不碰 `/tmp3/thsxw_wf/` 的其他内容，以及 CL807、CL788 的目录。
  - 241 与 243 用 `T5\cl131_post_seed2_tools\phase_b\ssh_log.py` [C73]。241 只读 `/home/thsxw/cl722_supp06_20261129/`、CL211 身份清单与日志，以及 AutoBot 的 WOMD 训练缓存 `/home/thsxw/cl417_evo_relocated/womd_train/cache_v2/` [C80]，写在新建的 `/home/thsxw/mtr_formal_241/`；243 只读 `/mnt/disk1/thsxw/cl722_supp06_20261129/`，写在新建的 `/mnt/disk1/thsxw/mtr_formal_243/` [C74]。
  - 118 用 `T5\cl823_118_mtr_short_test\exec\remote_io_r2.py` [C75]。写在新建的 `/home/thsxw/mtr_formal_118/` 与 `/home/thsxw/labdrive_home/mtr_formal/`；只读 `/home/thsxw/labdrive_home/mtr_womd_lzf_v1/`、`/home/thsxw/labdrive_home/cl820_sample1024/` 与 CL823 的目录。lab drive 上 `cl815_readtest`、`Drive` 不碰。
- **本机检索范围：**
  - 本任务目录 `T5\cl829_mtr_formal_training_entry\`（你的产物写在其下 `exec\`）；
  - 只读：`T5\cl722_mtr_trial_dispatch\`、`T5\cl471_wayformer_training\`、`T5\cl823_118_mtr_short_test\`、`T5\cl649_three_model_tech_survey\repos\UniTraj\`，以及第 1 节点名的文件。
- **数据性质：**
  - `cl820_sample1024` 只是 1,024 行 nuPlan 训练子集，只用于冒烟；
  - 验收用该数据集的真实分片或批次；
  - 训练标签只在聚类与训练步里读。
- **可预见的情形，按纪律 E 自行处理、事后单列** [C76]：
  - 只读或摘要命令写错；
  - SSH 断线或超时；
  - 你自己的验收或诊断脚本因环境报错（依赖、路径、编码）；
  - 118 上为 sm_89 或 142 上为 sm_80 编译算子；
  - 包装器拒收你的命令格式；
  - 冒烟脚本自身的错。
  每次都满足纪律 E 的四个条件：只涉及自己的工具；诊断打印原始值；修正另存新文件、只重跑一次；被比较的对象与期望值不变 [N04]。
- **仍须停下：**
  - 严格模式对两个注意力算子之外的算子报错；
  - S1 的通过线、S2 的归因、两次启动或 S3 的逐项比较不过；
  - WOMD 有 CL211 记录在 MTR 产物里找不到；
  - 微批 64 在某卡型放不下；
  - 任何绑定摘要不符；
  - 需要读开发集、留出集或评估标签；
  - 写到点名目录之外；
  - 两张 4090 都有人用（不等、不排队）；
  - lab drive 挂载断了；
  - 需要 sudo、挂载或卸载；
  - 需要改期望值、通过线或段长；
  - 纪律 A 的其余各类 [N05]。

## 6 批准的运行

- 118：每次只用一张、开始前没有任何计算进程的 4090；第一条命令是 `nvidia-smi`。跑完确认本任务进程全部退出、卡上没有残留 [N06]。
- 142：只在 GPU 1、只在第 4 节第 5 步的前提成立之后。
- 241、243：CPU 聚类与只读核对，nice 19、idle 类 I/O。
- 不批准：正式训练、守护进程、会话结束后仍占卡的运行、删除本任务新建目录之外的任何文件。

## 7 验收（我列性质，你写验收计划）

每行写：检查脚本（路径、SHA-256）、期望值及其来源、一个必须通过的情形、一个单字段违反的必须失败的情形。第一次运行前记下计划摘要。可以再加至多三行“未列性质”，各写明它防的损失。

| # | 性质 | 保护的约束 | 必须失败的情形 |
|---|---|---|---|
| P1 | 入口相对模板的差异只落在第 3 节 A 列出的几类，差异登记表逐处对应 | 第 2 节第 1、3、4 条 | 差异登记表之外多改一处 |
| P2 | 正式配置的每个数值字段等于第 2 节第 1–4 条，严格模式开、`benchmark` 关 [N08] | 第 2 节第 1–4 条 | 把累积改成 1、轮数改成 39 或关严格模式 |
| P3 | 实际加载的样本身份与次序等于冻结清单，每根与全局无遗漏、无额外、无重复；冻结清单的每条经物理身份映射得出 | 第 2 节第 7 条，10-30 第 3 项 | 清单里删一条，或把同场景两条的场景内序号对调 |
| P4 | 两个数据集的冻结清单按 `(scenario_id, center_objects_id)` 分别等于 CL211 的 486,484 个对象与 Wayformer 的 705,832 个对象 [N13] | 第 2 节第 7 条 | 一个对象换成同场景的另一个对象而组名不变 |
| P5 | 意图点：两次运行逐项相同；正式配置指向新文件；自带文件摘要不变 | 第 2 节第 5 条 | 正式配置仍指自带 6 秒文件 |
| P6 | 运行身份在启动前登记；续跑沿用同一身份；重启理由先于重启写入 | 第 2 节第 6 条 | 续跑时换了运行身份，或没有理由记录就重启 |
| P7 | 每轮检查点有逐张量摘要，第二台机器上的副本摘要相同 | 第 2 节第 6 条 | 副本里改一个张量的一个元素 |
| P8 | 续跑后的样本次序、模型与优化器状态与不中断时一致（S3） | 偏离 S3 | 续跑从错一轮的检查点开始 |
| P9 | 挂载断开时不跳过、不替换样本，停在可续跑状态并留下状态记录 | 第 3 节 A | 断开后加载器返回别的样本或空样本 |
| P10 | S1：前向逐位不变；四个梯度过补充写定的通过线（补充到达前，只报双精度下的正确性） | 偏离 S1 | 参考实现的某个梯度换错一个下标 |
| P11 | 两次独立启动逐项相同 | 10-30 第 1 项（验收配置） | 两次启动用了不同的数据次序种子 |
| P12 | S2：首个不同节点是两个算子之一，且输入相同 | 偏离 S2 | 在算子之外注入一个非确定操作 |
| P13 | 训练与验收不读任何开发集、留出集与评估的路径 | 第 2 节第 9 条 | 让进程打开一个开发集根目录 |
| P14 | 全部写入都在第 5 节点名的目录之内 | 第 5 节 | 命令记录里出现写到点名目录之外的命令 |

## 8 交付

写在 `T5\cl829_mtr_formal_training_entry\exec\` 下，可以分两份（WOMD、nuPlan）。每份包含：
- 纪律 C 节的三节（前提、范围、破坏性命令扫描）；
- 入口与工具的路径、SHA-256 与差异登记表；
- 第 1 步读数；
- 两个数据集的物理身份对照结果与映射表，WOMD 归因脚本的完整输出；
- 两个数据集的意图点文件、冻结清单摘要与描述量；
- 每个卡型的验收计划、计划摘要与逐项结果（含 S5 描述、每步时间、严格与非严格的步时对比及当时负载、显存峰值；S1 在补充到达后另交）；
- 第二份检查点的存放提议；
- 正式启动配置草稿。
交付后停步。

## 9 授权

- 工程问题在第 2 节约束内自己解决，事后记录（第 5 节的分类）；子代理与工作流可以用：代理的结论不直接采用，进交付的每一点由保存的脚本重新得出，交付附代理工具调用的范围记录，代理同样受纪律 D 与服务器安全约束 [N07]。
- 不碰别人的进程，不 sudo。拿不准是否触及停下类别时，停下问。
- 核对纪律：`T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md`，从 `---` 一行到末尾全文适用 [C01]。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C03 | sha | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 817b12b48eae0f3a8e67216b0c354189c57f58da7bd71abbe4f2624f77630de4
C04 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 53 | contains "检查点靠存档与摘要确认身份"
C05 | sha | T5\cl783_mtr_design_r10\SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md | 8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5
C06 | sha | T5\cl676_supplement_01_to_deviation_draft_r2\SUPPLEMENT_01_TO_DEVIATION_DRAFT_r2.md | f303b76e33f695aa9ba76ea797eef8adbed84989bf7b9bcb649eefdcf786b2da
C07 | line | T5\cl676_supplement_01_to_deviation_draft_r2\SUPPLEMENT_01_TO_DEVIATION_DRAFT_r2.md | 11 | contains "第 3 节 S1 至 S8 全部为已裁"
C08 | sha | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | d516e78159d0d75a4ed412b8e44a1f90f27c49e838e44c30ed5bf49a784e16ca
C09 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 28 | contains "绑定软硬件版本、精度、随机源与环境变量照旧"
C10 | sha | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 499bdc0515d07922206719ae98b7fc9ddd2a4acf32831b0d3f3b5c01f2071d46
C11 | sha | T5\cl823_118_mtr_short_test\RULINGS_2026-12-01_0957_118_close.md | 0d88b3d04f8f5c7d12d0c5ca1fd8f6437236f03fdd9d91463316158edbf5c5f8
C12 | ruling | T5\cl823_118_mtr_short_test\RULINGS_2026-12-01_1002_118_one_seed.md | 14 | contains "一次只训练一颗种子"
C13 | sha | T5\cl471_wayformer_training\ENTRY_DIFFERENCES.md | 32d59fc0a0666d78303054c33f7fcfc32e280f402e70265bfb51439af9c17cb1
C14 | exec | T5\cl471_wayformer_training\entry\train_entry.py | 84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955
C15 | sha | T5\cl722_mtr_trial_dispatch\trial_train_r5.py | 4f844dc4d0bbeea09893cea77dd27deb0a92f53e777a5742bab086be12994b7a
C16 | sha | T5\cl722_mtr_trial_dispatch\trial_data.py | 3d6af5d10f212456a44d0daf58eb6ee7c7d8b57883e2dc4b8c21f0ffffa3a393
C17 | sha | T5\cl823_118_mtr_short_test\exec\supp04_train_118.py | 742738314760d46c9a423f17ed0623755709c7b7da4650797c054cd2785aef18
C18 | sha | T5\cl823_118_mtr_short_test\exec\mtr_read_config.json | c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b
C19 | sha | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\k_means.py | 35ff03c4e690a8cd398124d6ad3f19773e40cca4259bb77543950a51aec3df5b
C20 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\SUPPLEMENT_06_CL812_RESUME_AND_STANDING_ENGINEERING_CLASSES.md | 9b7abe5ef158e7d5ebee934ff6389af5367e9c409d4d0393cacdc479fb16d50b
C21 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 306 | contains "微批 64、梯度累积 4 步"
C22 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 41 | contains "max_epochs: 40"
C23 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 43 | contains "learning_rate_sched: [ 22, 24, 26, 28 ]"
C24 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 46 | contains "grad_clip_norm: 1000.0"
C25 | line | T5\cl471_wayformer_training\ENTRY_DIFFERENCES.md | 47 | contains "32-true / medium \| 32-true / medium"
C26 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 308 | contains "LambdaLR 适配（工程改动，披露）"
C27 | line | T5\cl471_wayformer_training\ENTRY_DIFFERENCES.md | 51 | contains "128 / false / false / auto / [0] \| 相同"
C28 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\train.py | 43 | contains "drop_last=False"
C29 | line | T5\cl471_wayformer_training\ENTRY_DIFFERENCES.md | 54 | contains "20261006、20261007、20261008"
C30 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 26 | contains "严格模式的报错机制不起作用"
C31 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 29 | contains "入口与两个算子之外的部分复现"
C32 | line | T5\cl471_wayformer_training\ENTRY_DIFFERENCES.md | 48 | contains "False / True"
C33 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 57 | contains "意图点（已裁：两个数据集各自重聚）"
C34 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 58 | contains "每个数据集聚一次，三颗训练种子共用，训练前存档并记摘要"
C35 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 62 | contains "聚类用一个单独登记的种子，不用三颗训练种子之一"
C36 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\k_means.py | 35 | contains "vehicle_last_pos_list.append(final_gt[inputs['center_objects_type'] == 1])"
C37 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\k_means.py | 43 | contains "kmeans = KMeans(n_clusters=64)"
C38 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 61 | contains "同一输入上跑两次，产物逐项相同才算固定"
C39 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 59 | contains "聚类之后两个自带文件的摘要不变"
C40 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 64 | contains "被用到的锚点个数：作描述量，两个数据集都报，不设门"
C41 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 100 | contains "被至少千分之一样本选为最近锚点的锚点个数"
C42 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 46 | contains "中断后的续训沿用同一身份"
C43 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 47 | contains "按张量逐项的摘要"
C44 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 48 | contains "指定运行之外的任何同配置运行，不做 dev 及其后的任何打分"
C45 | line | T5\cl676_supplement_01_to_deviation_draft_r2\SUPPLEMENT_01_TO_DEVIATION_DRAFT_r2.md | 15 | contains "不得依据训练曲线决定重启"
C46 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 43 | contains "重启理由在重启前写进运行记录"
C47 | line | T5\cl722_mtr_trial_dispatch\supp06_build_train.py | 57 | contains "if only_ours or only_wf or len(set(ours)) != len(ours)"
C48 | output | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\241_stdout.txt | regex "records": 486991, "reference_rows": 486484 | exactly 1
C49 | line | T5\cl722_mtr_trial_dispatch\supp06_build_train.py | 156 | contains "full_sample_identity_manifest.jsonl"
C50 | line | T5\cl722_mtr_trial_dispatch\supp06_build_train.py | 136 | contains "'delta_rows': len(produced) - spec['identity_rows']"
C51 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 29 | contains "卡型指 GPU 型号加分区方式"
C52 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 41 | contains "同一数据集三颗种子同卡型、同一份环境记录"
C53 | line | T5\cl807_wayformer_noise_production\code\cl807_gpu_admission.py | 102 | contains "CL788 certificate occupies the same bound card"
C54 | line | T5\cl788_wayformer_ledger_stage_b\WALK_CL788_REHEARSAL_R5_STOP_20261130.md | 12 | contains "GPU 0 的 7g.40gb MIG 空闲"
C55 | line | T5\cl788_wayformer_ledger_stage_b\GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | 22 | contains "第三颗训练结束后，GPU 1 也可以使用"
C56 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 42 | contains "包括中途把一颗种子迁到别的卡型"
C57 | line | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | 17 | contains "无 dev 依赖"
C58 | line | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | 24 | contains "每根及全局均无遗漏、无额外、无重复"
C59 | line | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | 30 | contains "每次保存前检查剩余额度"
C60 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 40 | contains "入口断言注意力版本为 v2"
C61 | line | T5\cl823_118_mtr_short_test\NOTE_CL823_TO_MTR_REVIEWER.md | 9 | contains "本地盘只剩约 224 GB"
C62 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 35 | contains "确定反向写成慢而简单的参考实现，不新写 CUDA 核"
C63 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 19 | contains "S1：确定反向参考实现与双精度对照，以原核误差为标尺"
C64 | line | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | 14 | contains "指定检查点的模型、优化器、调度器及相关随机状态一致"
C65 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 36 | contains "参考实现太慢就缩短段长，不缩批"
C66 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 36 | contains "WOMD 上 4090 的峰值，以验收第一步的实测为准"
C67 | line | T5\cl471_wayformer_training\STOP_TRAINING_METHOD_v3.md | 12 | contains "状态只读 `/tmp3/thsxw_wf/formal_v3_2/daemon_state.json`"
C68 | line | T5\cl722_mtr_trial_dispatch\supp06_build_train.py | 25 | contains "CL211_SHA = '9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c'"
C69 | line | T5\cl823_118_mtr_short_test\DISPATCH_CL823_118_MTR_STEP_TIME_r2.md | 22 | contains "/home/thsxw/labdrive_home/cl820_sample1024/"
C70 | line | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_07_STATUS_READBACK_20261201_r2.md | 10 | contains "20/20 批，705,832 笔"
C71 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C72 | line | T5\cl823_118_mtr_short_test\DISPATCH_CL823_118_MTR_STEP_TIME_r2.md | 25 | contains "/tmp3/thsxw_cl722_mtr_trial_20261128/src"
C73 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C74 | line | T5\cl722_mtr_trial_dispatch\supp06_build_train.py | 20 | contains "ROOTS = {'nuplan': '/mnt/disk1/thsxw/cl722_supp06_20261129', 'womd': '/home/thsxw/cl722_supp06_20261129'}"
C75 | sha | T5\cl823_118_mtr_short_test\exec\remote_io_r2.py | 5eb336a846b755f835e8d84f5c622060c24b821abb292e1b6895ea0a9e0a075e
C76 | line | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 45 | contains "可以自己处理、不必等裁定的工程问题"
C77 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY.md | 75bf54765de453708e49bfe97bb833f7ce88c1a230be45d32a2f482d1eb17a3f
C78 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 136 | contains "grp_name = dataset_name + '-' + str(worker_index) + '-' + str(cnt) + '-' + str(i)"
C79 | sha | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | d62cdc9a86c55a10b5af327587859481f41dc0f1baf5585065663a7384f643b3
C80 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 18 | contains "OLD = Path('/home/thsxw/cl417_evo_relocated/womd_train/cache_v2')"
C81 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 124 | contains "result = 'yes' if scene in skipped else 'no' if scope == 'complete' else 'unresolved'"
C82 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 52 | contains "identity = id_field(group['scenario_id']), id_field(group['center_objects_id'])"
C83 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 16 | contains "MIG_UUID = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'"
C84 | sha | T5\cl788_wayformer_ledger_stage_b\SUPPLEMENT_08_CL788_GPU1_RELEASED_TO_MTR.md | 6599480d0cf9cb57d3336569cde1068130e496dfca9cac655035773ff089d685
C85 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\ops\attention\src\attention_weight_computation_kernel_v2.cu | 199 | contains "atomicAdd("
C86 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\ops\attention\src\attention_value_computation_kernel_v2.cu | 204 | contains "atomicAdd("
C87 | line | T5\cl471_wayformer_training\ENTRY_DIFFERENCES.md | 52 | contains "/tmp3/thsxw_wf/repack/lzf/<product>"
N01 | nocode | 停下的要求，不是对现有代码行为的断言
N02 | nocode | 负责人告知的挂载方式，来自交接与补充 09，不是代码行为
N03 | nocode | 对执行次序的要求，不是代码行为
N04 | nocode | 照纪律 E 的条件，不是代码行为
N05 | nocode | 停下类别的列举，不是代码行为
N06 | nocode | 显卡使用规则，不是代码行为
N07 | nocode | 授权条款，不是代码行为
N08 | nocode | 对要建的入口的性质要求，不是对现有代码行为的断言
N09 | nocode | 对照方法的要求；组名的来历见 C78
N10 | nocode | 次序的要求，不是代码行为
N11 | nocode | 对执行方先后与可看内容的限制
N12 | nocode | 测量要求，不是代码行为
N13 | nocode | 对冻结清单的性质要求
```
