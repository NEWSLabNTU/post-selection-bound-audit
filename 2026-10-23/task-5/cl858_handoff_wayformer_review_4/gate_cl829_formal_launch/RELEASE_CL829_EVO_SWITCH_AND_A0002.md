# CL829：evo迁移与首颗存储改道放行

Tier 2 - 若切换错误会损失训练时间或副本；保留原运行证据和经摘要核对的完整HDD数据，按实际已完成阶段恢复。
Action: launch T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\start_20261006_evo_candidate.sh

收件：CL829执行方。接受提案及本次实际差异。负责人转发本文件和相邻PASS回执后，按下面顺序直接完成迁移并开跑，不再交“已准备、待放行”。本文件由负责人转发，审查方不自行发送。适用research-core、现行CL635纪律与v5；不增加测试、保护框架或科学参数。[C01][C08][C09][N01]

## 本次明确裁定

1. 准许迁出两项旧数据到提案的HDD对应子树，复制内容与链接核对通过、原路径承接成立后，释放已核实的SSD源副本。授权范围包括两项rename产生的aside目录。旧数据在HDD完整保留，不删除数据集、不清理链接所指向的已有缓存；正在使用的cl417_exposure及env不动。[C03][C13][N01]
2. 准许把提案绑定的200个正式输入文件复制到evo新根；原HDD正式输入保留。输出、检查点、控制目录、PC副本和现有接收器继续原路径。[C04][C14][N01]
3. 以“存储供数瓶颈及负责人两周工期”明确处置首颗a0001：在既定stop脚本确认仍无完整checkpoint的条件下，停止并保留这个部分前缀，指定同种子a0002为后续正式被评分运行。a0002从头完整40轮，不把旧前缀扣除，不称checkpoint恢复，不按损失取舍。07、08仍用a0001。[C05][C11][C19][C20][C21][N01]
4. 三颗按本次精确配置绑定新路径；读取器根目录一行及其摘要、application/registration/首颗attempt变更接受。配置中“candidate/unapproved”的说明由本文件授权取代，不为改说明再改字节。科学配方继承原放行。[C02][C19][C20][C21][C22][N01]
5. 若stop执行时已有checkpoint、原PID身份不匹配或原进程已退出，本文件的零轮前缀停止分支不适用，保留实际状态交回；不能先停掉再补称“零轮”。这是候选已有分支，不新增测试。[C05][N01]

## 按已审入口执行

执行前复核源目标的实际空间和当前身份。两项旧数据完整迁存后的空间预算使用实际值；约36.1GB余量是当时算术，不是对共享盘的预留。既有PC接收安排继续由执行会话负责。[C01][C07][N01]

按提案原命令的顺序使用以下入口，均在同一个evo_preparation本机目录：[C01][C10][C11][C12][C15][C17][N01]

| 顺序 | 入口 | 本次权限与继续条件 |
|---|---|---|
| 1 | stage_evo_candidates.sh | 建新控制目录、落绑定载荷 [C10] |
| 2 | stop_a0001_candidate.sh | 限本任务PID1352964，核零完整checkpoint后TERM，等退出并保存runner退出记录 [C11] |
| 3 | begin_evo_copy_candidate.sh | 启动有限复制任务；内部先两项旧数据迁出，再复制MTR输入 [C12][C13][C14] |
| 4 | install_evo_candidates.sh | 复制任务退出0且回执匹配后安装包；三颗实际目标轻量解析通过才继续 [C15][C16][C22] |
| 5 | start_20261006_evo_candidate.sh | 用绑定a0002配置、既定GPU0、原新鲜进程环境直接开跑 [C17][C19] |
| 6 | read_evo_throughput.py | 复用正式训练计时，先2048微批，再完整首轮，报告含迁移和归档的工期 [C18] |

既有SSH包装器与--allow-term-own使用方式见提案。有限复制任务本身没有新造超时；执行会话留意实际进度并保留stdout/stderr、退出码及各阶段回执，不把它当作已完成。[C01][C12][N01]

复制/安装失败后，按已写的实际阶段在本任务范围内解决普通工程问题，保留失败和差异，不盲目重新执行要求目标目录不存在的入口，不重新删除已核对的数据。若需要改被绑定脚本，交最小实际差异，不能静默改包；科学参数、输入内容或指定运行改变另行处置。[C03][C04][C16][N01]

首颗启动后交新运行身份、实际配置/入口摘要、卡与PID、首个微批及更新的简短读回，继续训练。a0001原件保留。后两颗在前颗40轮正常终态与发布链齐全后，沿用原串行接续方式，绑定本次07/08配置；无需再等正常启动批准。[C07][C19][C20][C21][N01]

## 接受依据与限界

独立核对53份清单、22份安装包、6份stage载荷；三颗逐叶差异重放后与候选整文一致。入口除了读取器数据根一行，其余字节与已审包相同。已跟到输入摘要核对和checkpoint路径绑定消费处，确认不能把新路径伪装成旧checkpoint恢复；因此显式另指定a0002。[C01][C02][C08][C09][N01]

本次迁移的实际复制/安装/新运行证据由执行过程产生；不重跑S1、算子正确性或额外训练基准。源释放前已有三次文件/链接比较承接原迁移方法；失败不得跳过它。这里是既定实验的存储变更，不是新增科研实验。[C03][C08][C09][N01]

两周工期尚未由实测确立。以正式冻结次序和完整首轮更新估计，计入迁移、初始化、逐轮传输与回执。早期前缀不足以保证全程；若预测超期，立即报告剩余主要瓶颈和最有收益的资源/供数处置，不自行减样本、轮数或改数值配方。不把10分钟轮询等待写成必须白等的实验要求：有待接收请求即用现有接收器处理。[C01][C07][C18][N01]

## 访问范围

以下是本次新增范围；原训练运行时、模型/环境只读依赖及PC归档范围继承原放行。两项开发/训练旧数据只按文件字节搬迁核对，不做内容解析或评分。[C07][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\
READ | 241 | /mnt/evo/thsxw
READ | 241 | /mnt/evo
NOWRITE | 241 | /mnt/evo # disk_usage reads volume capacity; writes are in the explicitly listed task subdirectories
NOWRITE | 241 | /mnt/evo/thsxw # literal used for prefix/capacity, not a broad write grant; named child WRITE entries govern actual changes
READ | 241 | /home/thsxw/cl722_supp06_20261129/products
NOWRITE | 241 | /home/thsxw/cl722_supp06_20261129/products # copy source opened rb; separate EVO destination written [C04]
READ | 241 | /home/thsxw/cl417_evo_relocated/womd_train/cache_v2
WRITE | 241 | /home/thsxw/mtr_formal_241
WRITE | 241 | /home/thsxw/cl829_evo_relocated_20261202
WRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data
WRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data.cl829_moving_20261202
WRITE | 241 | /mnt/evo/thsxw/womd_train
WRITE | 241 | /mnt/evo/thsxw/womd_train.cl829_moving_20261202
WRITE | 241 | /mnt/evo/thsxw/mtr_formal_241_evo_20261202
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\stage_evo_candidates.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\stop_a0001_candidate.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\begin_evo_copy_candidate.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\relocate_old_candidate.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\copy_mtr_inputs_candidate.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\install_evo_candidates.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\install_evo_candidates.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\start_20261006_evo_candidate.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\read_evo_throughput.py
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\PROPOSAL_CL829_EVO_MIGRATION_AND_CONTINUATION.md | e73aa8d9ea544a0f0fa17f32e8f5a2b10805fb3cadd2eb14dced19b8bc6371eb
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\EVO_REVIEW_VERIFICATION.json | 20e800e8f72309fdb962b7c031124009666a1030e602b82fd71db5b5a1ddcdda
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\relocate_old_candidate.py | 0b9c2f1765c6e3d3654960edc526acae9d517cd61f0c2e25ae6b6814adec9f19
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\copy_mtr_inputs_candidate.py | 743946084e5d0897194f03003d57d79b97344316596b70648ed42d9627e35fe4
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\stop_a0001_candidate.sh | 9e2c089d5a68b483739d31dff8b58e426a2313c27375d2c3281252f42b25f997
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\start_20261006_evo_candidate.sh | 368d45ded20c6ee06b8fbdbf88748cfa550c24db7c58cc57242712320e6e2cbb
C07 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\RELEASE_CL829_WOMD_241_THREE_SEEDS.md | 568c2d55bc8c815b6d46ef301beeaef7e414dec451da2a85acbeb31dcdea562b
N01 | nocode | Review disposition, inherited evidence scope and future operating instruction; not a claim of an unobserved run.
C08 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\WALK_CL829_EVO_SWITCH.md | 1accb1a92acd57f444d7c5b463a1023738581695562a79be9d51fa50fec35e51
C09 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\EVIDENCE_CL829_EVO_SWITCH.md | a30b701bd90f146a749b117f44c26890e68c893a676ffe955d744696ef3d1c87
C10 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\stage_evo_candidates.sh | 8eaf1d529482ef6c8470f6ee96bf1e56f56bf323ff6a2aac56d5134de0698ee3
C11 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\stop_a0001_candidate.sh | 9e2c089d5a68b483739d31dff8b58e426a2313c27375d2c3281252f42b25f997
C12 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\begin_evo_copy_candidate.sh | 4addf46a3de675ac6d0c1bbec0a77fecaec2fd9232774d70139297210ce6886d
C13 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\relocate_old_candidate.py | 0b9c2f1765c6e3d3654960edc526acae9d517cd61f0c2e25ae6b6814adec9f19
C14 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\copy_mtr_inputs_candidate.py | 743946084e5d0897194f03003d57d79b97344316596b70648ed42d9627e35fe4
C15 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\install_evo_candidates.sh | ec5e584ffbac28f65f998de2eba9c41e3014d576d4ab5e64c58d974857e7db64
C16 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\install_evo_candidates.py | 4e4d5f2e5163c5461920e725ae76fdcc4ecdb567b8cba3add44145e6c34bfc39
C17 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\start_20261006_evo_candidate.sh | 368d45ded20c6ee06b8fbdbf88748cfa550c24db7c58cc57242712320e6e2cbb
C18 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\read_evo_throughput.py | d2f792975a45ff06cc6f5aadde907cbdea7cb07c0b22d7cee5a22445793d1e23
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\candidates\MTR_WOMD_S20261006_EVO_CANDIDATE.json | 1cce2e75ce99d819b855370728ba8a7d12893c9e7132e3320e7e1c0fca7f80ae
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\candidates\MTR_WOMD_S20261007_EVO_CANDIDATE.json | 8c7b460ea209ac00fd03fcfbd6654bce19364e1a674091fcfcec7a083b72a094
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\candidates\MTR_WOMD_S20261008_EVO_CANDIDATE.json | a2782e7f87c70e47bdb708ce90fe97243c5b5cc2ae8643e58bf480eb09b9ae54
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\CANDIDATE_INSTALL_PACKET.json | e92fc92d006e87c87e251769b6fc81f44c2988027575bde92508e00974e0b6ed
```

