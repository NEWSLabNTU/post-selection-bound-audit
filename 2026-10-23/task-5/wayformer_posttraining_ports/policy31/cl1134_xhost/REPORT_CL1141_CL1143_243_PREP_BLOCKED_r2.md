# CL1134 交付｜补充 02 与 03｜243 备料及起跑前核验

Tier 1
Action: read-only

**交科研（8）走查，当前禁止起跑。** 243 上三颗权重的 CPU 严格装载通过，三颗配置、九个账本实现文件的合成摘要均与正式账本相同。源码身份未通过。原生产绑定包含包安装记录，243 的 15 个指定包版本均相同，12 份 RECORD 与生产记录不同。三颗的源码摘要均受影响，X-1 仍未成立。[C03][C09][C15][C16][C17][C18][C21][C59]

请优先提供符合生产绑定的环境副本或其合法来源。不能靠回填历史摘要放行。若科研（8）另拟判据，须先单独裁定。现有脚本按原判据拒跑。未启动 GPU 计算、未挂等待程序、未读标签或留出、未删除文件或向其他进程发送信号。CL1143 撤销 118，本轮未连接 118，前次只读盘点保留。[C01][C03][C06][C10][C36][C37][C38][C52][C54][N01]

## 第 0 步

CL1141、CL1143 的实际摘要均与转发值和各自相邻回执相同，末行均通过。没有发现与补充派发排卡理由相矛盾的直接证据。负责人同意其他账号进程不单独阻挡，仍受空闲显存约束。补充 03 之前，用户已在本会话准许具体 PC 只读补充及 243 两个可编辑包的只读导入。批准记录随附。生产交付目录仅读取，未在其中写入或运行程序。[C01][C02][C03][C04][C05][C06][C08][C51][C54][C75]

## 1．检查点与路径

142 仅一次请求 2842。按通用条款先查 GPU 编号，nice 19 单进程仅打开指定三份第 150 轮原件，每份 182,659,484 字节。远端边读边算，PC 从回执还原，243 再逐文件读回。三处 SHA-256 与身份表全部吻合。未在 142 写入，未访问其他生产文件。取回台北时间见 SSH 底单。[C03][C09][C11][C12][C13][C45][C52][C73][C74]

243 工作根为 `/mnt/disk1/thsxw/cl1134_wf_xhost`。三份权重位于 weights 下，以八位种子加 .ckpt 命名。PC 经审计工具直达 243，三份上传含包装器处理合计约 155.6 秒。仓库代码与配置也经 PC 传送。241 全程只读，家目录分区读数见 7422，未用到该机写入目录。[C13][C15][C40][C50][C52][C65][C70][C72]

## 2．运行环境及 X-1 判据

243 实际解释器为 `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`，Python 3.10.22，PyTorch 2.11.0+cu128。全库版本见 7426，逐包路径、版本及双侧摘要见 RECORD41.tsv。已查的三套 Miniforge 环境无一满足全部生产安装记录。版本号相同，未重复安装同版本包。使用任务私有的 source、entry、wfledger 与 bindings，原环境及原仓库未改动。[C15][C16][C17][C18][C19][C20][C50][C52]

- 生产算法依据 CL788 的 model.py 和两个 production_ledger 文件。启动配置取本会话历史 PC 回执 2829 第 5 至 10 行，先结合头四行核对片段，未取后续记录。三份原始配置的摘要与生产归档内绑定一致。配置摘要按原启动文件摘要与解析完的 OmegaConf 内容合算，保持原配置语义。仅把两个 YAML 的加载位置指向已核验的任务内副本。账本实现按同目录 Python 文件名排序，将名称与逐文件摘要组成的序列规范化后再散列。[C14][C17][C21][C22][C23][C24][C45][C60][C61][C62][C75]
- 243 现有 UniTraj 的 base_dataset.py 与训练绑定不同，未使用该版本。PC 的 CL471 历史副本中找到 17 份逐项相符的源文件及 13 份训练入口文件，实际使用的是传到 243 的这些副本。57 项配置、源、入口、导入、pth 和实现核对没有差异。CPU 装载采用 nice 19、最多四个 CPU 核，每进程数学库设为单线程，三个独立进程均严格载入 15,184,685 个参数，未初始化 CUDA。首轮字体缓存生成时有彩色字体信息提示，退出码为零。[C14][C15][C17][C18][C50][C52][C59][C67][C75]
- 源码摘要由实际加载的模块记录、17 项源文件、19 项包内文件和 15 项包元数据共同决定。账本要求 `f9152a398b76…`，三颗实测均为 `02ce0360e982…`（完整值见 C18 的 DIGESTS 行）。单独诊断固定前三项，只把最后一项改用历史包记录即可精确复现账本摘要。该诊断未用于放行，亦不能证明各库执行行为相同。[C09][C16][C17][C18][C21][C59]
- 不同的 RECORD 属于 h5py、matplotlib、metadrive-simulator、numpy、omegaconf、pillow、scenarionet、scipy、torch、torchmetrics、tqdm、wandb。实测一致的是 einops、hydra-core、pytorch-lightning。具体文件及差异值逐项列在同目录表内。[C16][C17]

## 3．开发输入和参照

- 缓存经 241 单进程只读压缩、PC 中转、243 回读解包。8 包共 366,608,906 字节，审计传输计时合计约 303 秒，未含全部 PC 打包开销。243 逐片按冻结索引核验 2915 份 NPZ，连同 INDEX 共 4,559,505,374 字节，压缩件保留。按 PC 端首尾时刻算，包含批间处理共 310 秒。[C15][C26][C27][C52][C70]
- 241 以 nice 19 顺序读取三份已存正式账本，逐个核对 INDEX、分片、窗口与动作批次，对轨迹、模态概率、Top-1 三个数组分别做摘要。每颗 2915 窗、2,563,170 行，三颗的逐窗输入和动作元数据一致。refs41.json 共 3,566,803 字节。243 只预放该表和指定子集的原数值，全量的其他窗在摘要不同后再补数值。[C28][C29][C30][C35][C36][C39][C69]
- 子集在 GPU 运行前固定。三颗均取第一个最多槽窗与第一个含非满尾批的多批窗，按正式顺序从头补到总批数的 2% 后排序，结果为索引 0 至 30。每颗 31 窗、54,354 行、437 批，最多 32 个已占槽位，包含 56 行尾批。PC 独立复建 31 窗输入、动作及切片摘要，三颗均逐窗相同。子集和参照表完整 SHA 见 C31、C29。[C31][C32][C33][C34][C36][C53]
- 末次 7567 在 243 复读 12 个子集包，三颗各 31 窗、54,354 行的三数组逐一符合参照摘要。工作根实际分配 6,663,467,008 字节，逻辑量 6,657,799,093 字节。盘剩 2,967,698,886,656 字节，未建立比对目录。该次 GPU 空闲 10,042 MiB，低于起跑门槛。 [C35][C52][C57][C58][C70]

## 4．待走查脚本和验收计划

三个程序位于本报告同目录。工作流为 PC 等待程序在另行核准后才可送入比较和起跑脚本。当前未启动，也未建立自动任务。起跑脚本在 243 再核对摘要、资源和 CPU 身份。等待程序在 PC 协调按需补取差异窗。辅助传输依赖 reference41.py 与 put41.py，绑定在等待程序及计划中。[C36][C37][C38][C39][C40][C42][C52][C54][C68]

|用途|文件|SHA-256|
|---|---|---|
|比对|compare41.py|ef591273b1ee5fa2f33973e3d426501221c786bd002169ad90f725340c562e8f [C36]|
|起跑|start41.py|aef55d5f99e5de20a3f169ed839a5028fd5158867a701d71a85fec8ddeb41b1c [C37]|
|有界等待与差异窗补取|wait41.py|68a27ab896ba947bb6ed32d627e59fa830e3dd9c84eb31d399477b8fa55f405a [C38]|

验收计划 PLAN_CL1141_A01.md 与程序摘要在第一次执行检查前记录。37 条本机检查输出通过，包括负例被检出。无 WSL、无 GPU。真实自有子进程仅休眠并自然退出，两次间隔约 15 秒的观察都在时未触发，退出后连续两次观察才触发一次本机标记。显存和磁盘使用离线门槛用例，未在服务器试起跑。本机演练不代替源码身份与卡上数值验收。[C41][C42][C43][C44][C54][C55][C68][C70]

243 起跑要求两读间隔 15 秒，本线 NDPNet 08 已退出，其他账号仅记录。实测依据为 142 上 06 正式前向的峰值保留显存 26,620 MiB，另加 2,048 MiB，门槛为 28,668 MiB。尚无 243 卡上实测。盘余量至少 80 GiB，覆盖近 58.2 GB 参照规模及子集临时件、日志余量。起跑轮询间隔 120 秒，首次等待以 12 小时为上限，覆盖凌晨交接并避免延至下一晚。初始排队上限与实际运行时间分开。[C01][C03][C08][C25][C33][C37][C38][C42][N01]

逐位判据覆盖轨迹全部五个通道、六模式概率和 Top-1，最大米制差仅用前两坐标。相同子集在各自独立进程中运行两遍，分别对已存参照并互比。数值差异不取消全量段。全量按原次序逐窗重建，批量 128，保留尾批，核对动作和逐行输入摘要，差异窗逐字节比对并汇总四项及按窗分位数。分位点及插值方式列在计划中。遇缺件、身份不符或未覆盖所有窗不报告完成。[C06][C07][C21][C23][C36][C37][C42]

## 5．时间与限制

06 原正式 21,815 批，前向 3,669.32 秒，墙钟 5,023.82 秒。按批数线性外推，三颗子集各两遍为约 441 秒纯前向、604 秒墙钟，三颗全量约 11,008 秒纯前向、15,071 秒墙钟。仅作同吞吐量参考，未含额外环境检查和差异窗中转。两台显卡、负载和 I/O 不同，未测 243 真实前向速度。[C25][C32][C33][N01]

子集原始数组合计 1,178,286,012 字节，经 PC 中转的 12 包实测首尾 542 秒。[C70] 若非子集所有窗都需补取，原数组另有 54,386,113,248 字节，按相同吞吐量约另需 25,017 秒，还未计轮询。[C70][N01]

此为压力情形，不能据此预测差异比例。当前保留两侧审计副本、PC 压缩件和发送脚本，粗按原数组五倍估算约 272 GB，而 PC 当时仅余约 154 GB。当前实现不能保证在该极端情况下完成。PC 低于保护线时停止新增传输，统计缺窗不得宣告通过。[C38][C42][N01]

启动前需同时解决环境身份，并给大面积差异时的中转留足空间或另行走查更省空间的路线。 [C35][C38][C39][C40][C42][C70][C71][N01]

## 工程记录与前提文件

- 本件 r2 仅修正草稿标注。两处合成摘要改为前缀并指向原始记录全文，耗时与空间段拆行补标。未改判据、数据及脚本。首稿及拒绝回执保留。[C76][C77][N01]

- 首次提交完整缓存传输被自动审批拒绝。原文保留于 C66。已告知风险，收到用户明确批准后按同一脚本提交并获准。未通过其他路线绕行。早期一次本机工具编排取不到尚未返回的函数，未发出远端请求，补齐函数后执行。[C26][C51][C52][C54][C66]
- 7467 因缺父目录只写入首份配置。7471 修复递归建目录后，在空包文件处遇到空元组编码错误。7473 将三个空文件以零字节编码传输，原已写入文件仅核对相等，全部逐项通过。两次原始输出、改动原因和差异分别保存。未改预期摘要。[C46][C47][C48][C49][C50][C52][C63][C64]
- 底单按 P1 至 P4 对应第 1 至 4 节，context 为背景，tool 为工具。PC 授权目录内实际读取的生产文件、历史片段、归档与所取成员及 SHA 见 records/pc_files41.tsv。2829 仅读取头 10 行，单列片段摘要。SSH 原始请求、标准输出、标准错误、起止时间、退出状态、逐项摘要及行范围见 records/ssh41.tsv，行数为零即空流，有内容均从第 1 行开始。服务器与 PC 时钟有差异，跨机用包装器的台北时间。清单记录缓存和子集传输各次调用。已知缺项是满足全部包身份的环境，探查结果见 C19。当前不主张任何跨机数值结论。[C16][C19][C45][C52][C53][C55][C75]
- 破坏性命令扫描为 Codex 自扫，原样见 records/scan_full41.txt，范围见首行。词表、被查源码和变量名会触发字面命中。扫描不展开变量，实际请求由传输脚本及回执底单补齐。共核 60 次 SSH，142 一次、241 共 23 次、243 共 36 次。两次有明确原因的传输报错列在上面。扫描截止后仅在本机汇总核对和过闸。未接触 118，142 无第二次访问。[C01][C51][C52][C53][C54][C55][C56][C70][C71][C74][N01]

```claims
C01 | sha | T5\cl1143_supp03_cl1134_code_dir_owner_243_and_118_withdrawn\SUPP03_CL1134_CODE_DIR_OWNER_243_AND_118_WITHDRAWN.md | 567297f90d73df79b02807b6f4d49ab56cb2b3e62eda17b09116f57748bd40b3
C02 | sha | T5\cl1143_supp03_cl1134_code_dir_owner_243_and_118_withdrawn\CLAIMS_SUPP03_CL1134_CODE_DIR_OWNER_243_AND_118_WITHDRAWN.txt | 4a7454b094eb1f6051dab94ae8e553b68cc9e058495cd732ba8f9be304140ba0
C03 | sha | T5\cl1141_supp02_cl1134_checkpoints_142_and_all_preconditions\SUPP02_CL1134_CHECKPOINTS_142_AND_ALL_PRECONDITIONS.md | 699ab09e51423ba464a3c75bbd4361b45d083a53860c297bdadd53bd4f9f8d97
C04 | sha | T5\cl1141_supp02_cl1134_checkpoints_142_and_all_preconditions\CLAIMS_SUPP02_CL1134_CHECKPOINTS_142_AND_ALL_PRECONDITIONS.txt | b122b3579ee0692fef5fffd38947a2f9b68f06d21f163c284233cad74cfa7158
C05 | sha | T5\cl1139_supp_cl1134_route_118_and_243_first\SUPP01_CL1134_ROUTE_118_AND_243_FIRST.md | 0d7188bdd5d064e5b0df8894020dfa3e695a1beba1b473d0d11f99be46b60dd9
C06 | sha | T5\cl1134_dispatch_wf_nuplan_xhost_step2_118_243\DISPATCH_CL1134_WF_NUPLAN_XHOST_STEP2_PREP_243_118.md | c70d04a9fcdf07e39e81936d0d49a43ca46482235342bbd805433d48a8235c1b
C07 | sha | T5\cl1116_dispatch_wf_nuplan_cross_host_forward_check\DISPATCH_CL1116_WF_NUPLAN_CROSS_HOST_FORWARD_CHECK.md | 1321b49abb88b4eeb6f2f22fd039e13d8a7b0ff1696992d21488baaf6738d2f4
C08 | sha | T5\cl1143_supp03_cl1134_code_dir_owner_243_and_118_withdrawn\USER_INSTRUCTION_20261214_0008_243_OTHERS_DO_NOT_BLOCK.md | 46009831af31298d8b0722f18e8d914423ade8b254d90ebc90e1f9b080ec1992
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv | 84bf45e3fc3afb7d2ead2cf377bcaf07903c6c9f1dce167c89da093fc6492579
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1139_118_SURVEY_243_SOURCE_STOP.md | 5e630c5ebda9a33cea97cd22824a9aba5e1f0a4a31452de6a833afe7b5fe20d3
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\ck41.sh | 17a7a7b954fab7cbb71a59ab5da4492296ee45ff90bf95c05f983955d32db512
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\ck41.txt | 4d04e4cd43af139845bca9348bc178c207a62322ee95de92121e4d3ac2348078
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\put41.txt | 164adb2401fb846542302ddad1925984bb74765de5a5a0f23d495e707a485838
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\bind41.txt | 8799da36d78e5f44e3cbceafddc77409084ed2d90f44ec6ff40e332ad12ce269
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\inputs_audit41.txt | a071eaa42b72658273cf4dcb8105297e2f81f5fb3b79c28b31997b3916264d61
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\RECORD41.tsv | c1e509c5f2728f8b2628f6576fd6033d97afb714476db52ec55028a715d74a51
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7474_10.4.42.243\stdout.txt | 30579a022e89d7acc01a07edfd3e28f34e708d3b908e32cc8114eef3d339cf32
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7481_10.4.42.243\stdout.txt | 33320123c077dfa10e5a6a2d2d13f872263c1637e95e21c8b13e9dfb5737c088
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7528_10.4.42.243\stdout.txt | 063096ef6b1fa67bb165f5d06c32bcd604063d04d84b0702e7ccc63ac7034482
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7426_10.4.42.243\stdout.txt | a2b80dbc0e485a4a916d14ed56becfe5b7b66b0199543783d438ec4d7d69bc3f
C21 | sha | T5\cl788_wayformer_ledger_stage_b\code\model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C22 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r6.py | dcfb0157d67b7987fcac7b2269bc6ea279c29220bff9163b76a737eb34e627d9
C23 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r3.py | cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6
C24 | sha | T5\cl788_wayformer_ledger_stage_b\code\run_stage_b_r6.py | 0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4
C25 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_gpu.json | 454abe58bee86252fa9da18dc5c5849aa22b258539d76b551051d8c9c76d866b
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\cache41.txt | e9e4c20d0098d925c1957f9267ca0a16dac2103e15866ba1008abf626177ee72
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7485_10.4.42.243\stdout.txt | 92ec86364ac9ba49d06c1418c12272b13f706b1f00af023893f45beafd0baeb9
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\refs41.sh | 3afb18899c48dfd89c42ae9dcbcf259f3c2551c0cc8deb2faccf544bd63798ec
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\refs41.json | 5f6f20f21511a36312864bd66fe227e49e9cced4b1781807867d6f9b1bc14296
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7463_10.4.42.241\stdout.txt | b4d612d2a8b40f3d097474d95ae73d367a357e1e74671e1ba2acc8562cef4cb1
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\subset41.json | d05d409a2a011e1f6e81ae22d40f0ffb8e6a72645afdc7553167fde5ec751026
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\subset41.py | a1eea835bea8fa5f74fd486d68f64af9471c092fc474e14c61ef49a679ac8851
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\subset41.txt | a9f69601bc33294289cf4ceacab4ec375241c2074e0663d613cdfd98967f7658
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\meta41.txt | b859b90567c607b4e94e71567f84c53d6c7d81d38205cf34dd4f0d95102dfef0
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\sample41.txt | d4b2ff0abac41bf6bd13ae14c7bc431f3ccb53a8ae590818ea271496ce0d08be
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare41.py | ef591273b1ee5fa2f33973e3d426501221c786bd002169ad90f725340c562e8f
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start41.py | aef55d5f99e5de20a3f169ed839a5028fd5158867a701d71a85fec8ddeb41b1c
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait41.py | 68a27ab896ba947bb6ed32d627e59fa830e3dd9c84eb31d399477b8fa55f405a
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\reference41.py | 682f722372148abfcdccb07ec8819d306db86a3c35a6e7b05c14724ecda7800b
C40 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\put41.py | 62b941a5ef58d2009ca2fc8c83a8785ab15a9eb02a7be1ef61efd816a8eb491e
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\test41.py | 57b5313ec966498510082d684e64890515ab6f2a2ea1ca168b8f9a8f3fbd18c8
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\PLAN_CL1141_A01.md | 231e3fb9b224334d2fcf7cc95a0b869c2fdc98f2d3fde714fd3b4b424609f91c
C43 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\before41.txt | faf3c6f66e35ce76503a3b909e5f5b26446678445e6658d8b720650fb053418b
C44 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\test41.txt | f8686223012bdf15998008e508e95052b4eb52b0c9e633d9c90fd816af3efb39
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\receipt41.txt | 2fb47eedd05e49c00a9f7cbbf695b0c6dfebf1479b21d07c9191f853623915c1
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\stage41.txt | 29ab8f3d10773af96fbca01e0e7bf71fd241b3430f26d15bb6afb3ba09f780a3
C47 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\origin.diff | c27ef9c0cc260b89023e82fff8121ce5b6e836922931b6d9ed8ba62ff74ed283
C48 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\origin3.diff | 8784cd2686baec98ba1652d39fbc035652e1497c643287653c9319482ca86592
C49 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7471_10.4.42.243\stderr.txt | 65f9cba6c6f8ffdf348a98baea27da3d124f0e7406f1bf169003bb61f49a439c
C50 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7473_10.4.42.243\stdout.txt | 08d0978a03f43687ce6bf87bcfc5f002c576153f68abad0a1c1e151d76afe663
C51 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\approvals41.txt | 178d7d591e44257968c927abcf2f2d7d7b7748fe01469e28184ade2b82706d06
C52 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\ssh41.tsv | 86ce4b721ef25919ae5ba7cfcfe5e70c1daac9547e609d02476fe51bf65c21a6
C53 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\inventory41.tsv | e33c7d766b7d8ace485fa84c6c1532f401a2b8ed9f17ec08ccec0d41555be700
C54 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\scan_full41.txt | c4dec62e6499fed2b6e4a1f427d43f880b986b8b1ca06a09e0573683eed65428
C55 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\close41.txt | 19ccf7fe4717e55c550533ca68a344c3b9cb8eec0d0b2cc8c63b06ed6af761d5
C56 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\close41.py | 91529aa62cd6828347a8d2482ffe5517eb4e18fae22594c9b587e9b992cfdbb7
C57 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\final243_41.sh | dbcbca5650603b5445cbcbc34259f728e50913b142b40ec1148090b0088bf2d9
C58 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7567_10.4.42.243\stdout.txt | 7fa1cdf61214bf835d492bf4fc4a7a2d74f03d4e934cab00577980633001373d
C59 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\cpu41.sh | 989af98e0d98d20ab6cd0f34e6ac4efcb491cb6f120ef67ad3d77ebea12e9bbc
C60 | sha | T5\cl471_wayformer_training\entry\train_entry.py | 84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955
C61 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C62 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C63 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\stage41_repair.txt | b88239f014ab40e824e83b9c9974cf859085114cdecc52300f3b4c1a2e2c1a83
C64 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\stage41_empty.txt | fe23f321d2c08222a720a9dd08c69a541ce85ed16a056236143ff654e427a308
C65 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7422_10.4.42.241\stdout.txt | bea4d8040fd78e3844544f5749782a45855bb506e7175d22c30dccecd86deb9b
C66 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\rejection41.txt | 403b3608896f0321327d4d93987c917c54d30b3c4f8a8c565b6341a226e1e0db
C67 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7456_10.4.42.243\stdout.txt | 77dc8411a6129d32b678246a47fc4ed00455326c6ae84491c341567a6e9a15d1
C68 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\testpins41.json | 9a9397edfa497db911ac32ab1cf2f23ab749d6efcb510237f3ad046ddca795c9
C69 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\table41.txt | 45e0bf994ec58038dbfb1ed1e7c7c8c25f5679addd8276ce5c4739330fb421e1
C70 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\transport_stats41.txt | b6cc4f96e5e3a02bb76e8c5153a5da946adf69a3c803393d0d9c959fc62adafb
C71 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\transport_stats41.py | 81abaeb3ab22d5d649f6ff8e6bf2418d1ce615727b26cc5cb9b19deb3be346c6
C72 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C73 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C74 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C75 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\pc_files41.tsv | 757f392f7ea32782209e9e08ea5b4dc38a68c8c88e88005a292592dba955ac9f
C76 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1141_CL1143_243_PREP_BLOCKED.md | 7331e8dce4a2b6e8c298b4770cef8091bbfffcf591e0761f8ca83095c284c899
C77 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\CLAIMS_REPORT_CL1141_CL1143_243_PREP_BLOCKED.txt | b127aa3f59da03baed6b66033368a500aa289ab90777969b91c1c35621447c47
N01 | nocode | 待裁定事项、限制、设计依据、吞吐量外推及交付边界
```
