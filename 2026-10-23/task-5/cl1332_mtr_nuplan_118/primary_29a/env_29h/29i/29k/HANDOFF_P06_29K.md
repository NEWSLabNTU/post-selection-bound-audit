# P06　29K 开发 06 首步的安装基准与独立加载见证 [C6400][C6401]
Tier 1 - 若把同一运行的自报当预期，会错误确认环境。保留分支原证，缺独立依据就停在备审 [C6451][C6452][C6454]。
Action: none
台北 2026-12-29 11:55。仅在 T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k 交本机第 1 项。第 07 版 research-core、research-analysis 和纪律 v4。只用普通软件、行政件及内存手例。新增本地代码、记录和文证，未接站、发令、部署、实测、访问共用日志、处理研究件、评分、转发或产生费用 [C13][C27][C1800][C4038][C6450][C6567][C6568][C6577]。

## 0　第零步和权限 [C6400][C6401][C6404][C6405]
原 118 岗承接 241 环境测量，统筹独立核基准并负责真实批准、操作和原日志。step0_29k.py 的 records/step0_29k.txt 核七件，三份正文与相邻回执的填时摘要和末行相符。basis29k.py 的 records/basis29k.txt 核 39 件，既有静态定位和双卷只沿交接，旧 81 项只收通过凭据。原 29J 的首拒仍留存。派单与已有观察未见矛盾。开发 06 判定、06 评分、07 判定、07 评分仍分别待本人独批，首步双卷在临发时另测 [C6454][C6455][C6456][C6457][C6458][C6459][C6460][C6402][C6403][C6000][C6001][C6406][C6407][C6408][C6167][C4617][C4618][C4960][C4961][C6566]。

## 1　一次新增验收 [C6413][C6414][C6415]
先核 PLAN_29K.md 填时后 e257d6584f3aded01ac31bd6132d31abf0d25fb878da7938b766ccdaa39dc6de [C6413] 和 CLAIMS_PLAN_29K.txt 6d261b8af0d8fb0ae83374730062d3246f2ad084db51fb84c05be30abd5dbfec [C6414]。脚本 accept29k.py 2a0e98bc89badb9e8651782ad9d198f2ec9ab247e5489fba82b3ee39e36d8604 [C6412] 前后摘要相同。首次本机输出 records/accept29k.txt c547cf1e8d25c29c45f9d74f543a0f1a2e87207f6f757b5b121da147adef3509 [C6415]，98 个不同手例均符合预期。原程序、模板与组装器后核仍同版 [C6503][C6504][C6505][C6535][C6536][C6537]。
- R1 共 12 项。比对原历史锁与四件静态记录。隔离副本读取 13 个虚构对象各一次。原锁直接拒绝手造解释器字节。R2 共 30 项。逐项缺件只报所缺。文件替换、重复清单、版本或内容漂移、链接和打开后身份改变均拒 [C6582][C6583][C6497][C6498][C6506][C6507][C6508][C6509][C6510][C6511][C6512][C6513][C6514][C6530][C6531]。
- R3 共 22 项。只在内存构造虚构审批和基准，单交候选、借用首件作部署证、拿测量来源当预期、环境差异均拒。R4 共 15 项。两支原文或组装手例对原口两条限制表达式均无命中。工作目录、导出、前缀及七件缓冲相符。见证调用替身一次，原接收格式相同。R5 共 19 项。只收同环境短进程手例，超时或越称评分进程加载均拒。无目标库或业务导入。未运行 Bash、真实 Linux 读数、真实组装命令行及原通道 [C6584][C6585][C6586][C6499][C6500][C6501][C6502][C6515][C6516][C6517][C6518][C6519][C6520][C6521][C6522][C6523][C6524][C6525][C6526][C6527][C6528][C6529][C6532][C6533][C6534]。

## 2　给统筹独核的两个程序及调用顺序 [C6451][C6452][C6453][C6454]
以下是从 T5 调用的候选，供另单核准。原口 a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2 [C3895] 以脚本原字节给独立 Bash。两笔各拟 90 秒，只为便于审定。均首条 nvidia-smi --help，禁卡，单线程。须分号保留各自请求、stdout、stderr、meta 与本机退出。先核原字节和站点、归属、时间、两流、远端实退及无异常。包装器自身返回 0 仍可能记录远程失败或超时。任何缺件或不明保持原证停报 [C6483][C6484][C6560][C6561][C6565][C6415][C1800]。

### 2.1　先审 A，独立安装基准 [C6409][C6451]
原件 P06_BASE_29K.sh e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7 [C6409]。命令 `python -B cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh --timeout 90` [C6483][C6538][C6560]。
取 os.uname 主机名及原 bin/python 别名实址。固定 bin/python3.10，以 -IBS -X utf8 走标准库。只取解释器、安装头文件、两库入口、NumPy 原扩展、两库各自的 METADATA 与 RECORD、四件包外软件，共 13 个文件。逐分量约束实际路径及文件身份。无目标库导入，不以待验进程的版本输出生成独立预期 [C6461][C6462][C6463][C6464][C6465][C6466][C6467][C6474][C6475][C6476][C6485][C6486][C6488][C6509][C6538][C6542][C6543]。
请在将来的范围中明确五个安装文件。以原解释器前缀 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128` 为根，取 `include/python3.10/patchlevel.h`，以及 `lib/python3.10/site-packages/` 下 `numpy-2.2.6.dist-info/` 和 `h5py-3.16.0.dist-info/` 各自的 METADATA 与 RECORD。按字面位置核 Name、Version、清单列名、长度和摘要。h5py 旧观察只用于指定候选位置，若不符即停，不搜索替代目录 [C6539][C6540][C6541][C6485][C6488][C6469][C6467][C6476]。
正常仅回 INSTALL_CANDIDATE_ONLY，实退 0。普通列名文件缺失按 MISSING_INSTALLATION 列键，退 4。身份、格式或哈希不合等按 HOLD 退 5。解释器本身或前置命令失效还可能无帧。只接完整候选送独核 [C6487][C6490][C6544][C6545][C6409]。
**待补依据**　历史锁涵盖主机、解释器别名与字节、NumPy 版本和两件字节。独核仍需确认主机与当前安装的对应、别名实址及补丁头和解释器属于同一安装、两库安装记录的真实出处与完整性，尤其 h5py 版本和入口。安装树内记录不能单独证明来源。包外 cl149_gate、cl131、cl131.common、cl131.scoring 的既有四组位置、长度和摘要只供比对变化，须另有原部署或签发依据。包内 15 件有登记，仍须独核实际部署、控制根及软件范围。未在本单给出独立证明，未断言文件不存在 [C6452][C6468][C6469][C6470][C6471][C6472][C6473][C6489][C6569][C4063][C6402]。

### 2.2　独核后才在本机定稿 [C6411][C6454]
组装器 bind29k.py 2df5f3238662ef0346817e91a0c9e31c581e05e7a1a246fb9f493a5519037066 [C6411]。未来仅接本目录下两个单独核准的文件。BASE_STDOUT_29K.json 为 A 原始标准输出，逐字节保留。REVIEWED_ENV_29K.json 由统筹核原安装与部署后独立给出，含 base_request_sha256、base_stdout_sha256、deployment_sha256 和 environment。后者含 scope、独立 origin 和 runtime。scope 固定为 step 01_s06_f3、seed 20261006、purpose minimum_usability_gate。runtime 含 host、python、versions、modules。三个版本键为 python、numpy、h5py。解释器与 21 个模块各给 path、real、sha256。两文件均用 UTF-8、键排序、紧凑 JSON、末尾单个 LF [C6546][C6547][C6550][C6551][C6563][C6564][C6493][C6481][C4063]。
统筹先独立鉴定原出处、部署证明和摘要。程序只能比对两个已核输入和固定原件。deployed=True 表示已从外层核准的条件进入，该布尔量、摘要形状或手填来源均无授权效力。若实际部署未证，即使能造出相同结构也不得生成。不得把 A 或 B 回传改名充作独立签认 [C6452][C6454][C6546][C6547][C6548][C6565]。
未来从独核单取得两个原始文件的 SHA-256，分别用 PowerShell 变量 $BaseStdoutSHA 与 $ReviewSHA 传入。候选命令 `python -IB -X utf8 cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py 2df5f3238662ef0346817e91a0c9e31c581e05e7a1a246fb9f493a5519037066 $BaseStdoutSHA $ReviewSHA` [C6411][C6549][C6550][C6551]。
组装器只新建 P06_LOAD_29K.sh，逐字节读回后给长度和待核摘要。须再核生成件、原命令限制和当次批准。此刻没有真实输入，未生成最终请求，不能拿模板摘要代填。模板带入七个固定普通缓冲，包括 01_s06_f3.in 的未发文本。该文本只用于模板身份、成员和原工作环境校验，不执行其中的业务命令 [C6494][C6552][C6553][C6554][C6562][C6522][C6018][C3206][C4607]。

### 2.3　再审 B，同环境短进程 [C6410][C6020]
P06_LOAD_29K.sh.in 模板 ad96cf9205f8c56ec23c45ef1260b4afdff12afaafd5d8ff3dd05de5dafcec9d [C6410]。最终件经另核后的候选命令 `python -B cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_LOAD_29K.sh --timeout 90` [C6483][C6552][C6555][C6556][C6560]。
沿首步控制根、原 PYTHONPATH、原解释器 -B、线程、优先级和 CPU 范围。加载器用原 sibling 与 measure。导入 NumPy、h5py，核两者对象、版本及入口。其余 15 件包内和四件包外只定位并核字节，不导入业务。原 Python 启动和库依赖会按自身设计读取，真实范围由统筹另核。回传 SIBLING_ONLY，内含 runtime_observed，保留两库与 19 件定位之分。失败保留 HOLD 或无帧实退 [C6477][C6478][C6479][C6480][C6491][C6492][C6521][C6525][C6555][C6556][C6557][C6558][C3201][C4607][C6020]。
在原通道核两笔后，用 bind29k.accept_load 依次给同一十件文件名到字节的映射、A 原字节、独核件原字节、两份外给摘要、B 原标准输出、B 原请求和 B 的 meta。复算组装值，核站点和远端实退 0、请求与两流摘要、回传集合和原包。只收 SIBLING_PAIR_ONLY。真实评分进程实际加载仍无证明，后续原凭据与四笔授权不变 [C6482][C6484][C6495][C6496][C6526][C6527][C6528][C6559][C6565][C6411][C4231][C6454]。

## 3　前提底单和本会话扫描 [C1800][C6416][C6417]
原样附 scan_29k.py f5d7dffba0cacad943cd8f0c9d6b77f06848140a490b8ea1d6c0d6cf97d6b75b [C6416] 与 records/scan_29k.txt 55524518dc345929f283164575c0c0ed7cdd71cea0b8aa177c5d7bc256ec6bc5 [C6417]。从本会话本单首次定位字节 201041414 到快照长 205716614，36 条工具输入，三条字面命中。第一条为本机阅读原口的检索式，第二条为内存反例去掉一个字典键，第三条为原包装器限制表达式名。无实际远端命令、删除文件、改写原件或应附站端行段 [C6570][C6571][C6572][C6573][C6574][C6575][C6576][C6579][C6580][C6581][C6577]。
底单按文件名首次提及和人工映射逐行区分第 0 节派单及旧据、第 1 节计划和手例、第 2 节程序和接口、第 3 节扫描、背景和工具。扫描不追踪系统文件打开事件。另列组合路径、绑定工具内部读取和扫描后的本机原文复读、交接写作、文证与摘要核对。缺的是真实独核输入和后续批准，本单无可据以断言站点文件缺失的目录查询 [C6417][C6577][C6578][C6454][C6568]。

SUPERSEDED-OK HANDOFF_P06_29J.md 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C6402][C6400]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29J.txt 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C6403][C6400]。
SUPERSEDED-OK P06_VOLUME_ORDER_29J.md 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C6000][C6400]。
SUPERSEDED-OK CLAIMS_P06_VOLUME_ORDER_29J.txt 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C6001][C6400]。
SUPERSEDED-OK HANDOFF_P06_OUTER_29I.md 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C4617][C6400]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_OUTER_29I.txt 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C4618][C6400]。
SUPERSEDED-OK P06_FIRST_29J.md 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C4960][C6400]。
SUPERSEDED-OK CLAIMS_P06_FIRST_29J.txt 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C4961][C6400]。
SUPERSEDED-OK accept_29j.txt 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C6167][C6400]。
SUPERSEDED-OK P06_REFERENCE_29H.json 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C4063][C6400]。
SUPERSEDED-OK request_r2.sh 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C4416][C6400]。
SUPERSEDED-OK receive_i.txt 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C5059][C6400]。
SUPERSEDED-OK software_primary29i.txt 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C5302][C6400]。
SUPERSEDED-OK ssh_log.py 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C3895][C6400]。
SUPERSEDED-OK check_outer.txt 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C5809][C6400]。
SUPERSEDED-OK PREFLIGHT_241.in.json 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C3323][C6400]。
SUPERSEDED-OK sources29j.py 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C6018][C6400]。
SUPERSEDED-OK load29j.py 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C6020][C6400]。
SUPERSEDED-OK runtime06.py 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C4607][C6400]。
SUPERSEDED-OK admin_link.py 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C5046][C6400]。
SUPERSEDED-OK receive06.py 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C4231][C6400]。
SUPERSEDED-OK witness.py 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C3201][C6400]。
SUPERSEDED-OK 01_s06_f3.in 本单第 1 项沿原交接限定版本复用。仅据其历史登记、观察或接口，不延续旧许可 [C3206][C6400]。

```claims
C6400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d
C6401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_P09_ORIGIN_29K.txt | e5e12d6a1463b42bc95a655ee35fb5fa426c2d38b76dc8d2e177b03efeb1379b
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C6402 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\HANDOFF_P06_29J.md | ec926f50191aeb736cdf75e31973bfa66388add07952360fd0ebfca47bd2f020
C6403 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\CLAIMS_HANDOFF_P06_29J.txt | df95837a5e023deebe1437d403eaae5ad749f98b2f0dad8ca8e228439f972f38
C6000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C6001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_VOLUME_ORDER_29J.txt | 5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4617 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d
C4618 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\CLAIMS_HANDOFF_P06_OUTER_29I.txt | 114c8cb451922e7f8fb175e112209660efefbc08ece255d0964eb4c43d50cc20
C4960 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\P06_FIRST_29J.md | 6ef9c31d20d6f874342c49438dd2f5c2cdd8b0270f686fa04de323b9fba914b7
C4961 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\CLAIMS_P06_FIRST_29J.txt | c4cd4e050faa59f4a3ac14deb2b5a0a94a19890f0a77031b7b9103d77d9fac94
C6167 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 79ce04d4628c44a2e080b362628203c34b284203e45653e2e1dc9beaba7486f3
C6404 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\step0_29k.py | 9e1d80531e7490718ef57bb34077bd779d0d4b20e6edd5be83be40ca940447c5
C6405 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_29k.txt | 6ca8cc4d6c24a1e313a06fdbcac9cefb95bea6abc21c4194cb7d7dcb08f86327
C6406 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\ORIGIN_29K.txt | 20360b4f71366858caa7350e79d0f9441ddcd2683afe705b2eb9e1d8b9c71f66
C6407 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\basis29k.py | f383820ba751a9df81ee3c018adc64a445ee4cd52a4dcb136c7a5c203ae4bd7a
C6408 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\basis29k.txt | 712d45070bb67250c4e274cf09b3dc1e7b4b8582cf3ee383b143c90c9c754d66
C4063 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C5059 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_i.txt | df34fe1bc41ffd070a7d449d2efd4f8c18e5254b7d4c339948cc70563893d518
C5302 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\software_primary29i.txt | 0ff93c0bba3eb695c5c58c69bb44de3df0cbbc3dc45db9f7ccec00ae11762b64
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C5809 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\check_outer.txt | b198c8d884d393b9ca129751170b1bef6b62b661e9f26a0e4b32dfd9c495b241
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C6018 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\sources29j.py | c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043
C6020 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 4b6904cefb17ace292db3bffccfb18981b280dabe7b4c392b669e2200bb185fd
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C4231 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C6409 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7
C6410 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_LOAD_29K.sh.in | ad96cf9205f8c56ec23c45ef1260b4afdff12afaafd5d8ff3dd05de5dafcec9d
C6411 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 2df5f3238662ef0346817e91a0c9e31c581e05e7a1a246fb9f493a5519037066
C6412 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\accept29k.py | 2a0e98bc89badb9e8651782ad9d198f2ec9ab247e5489fba82b3ee39e36d8604
C6413 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\PLAN_29K.md | e257d6584f3aded01ac31bd6132d31abf0d25fb878da7938b766ccdaa39dc6de
C6414 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\CLAIMS_PLAN_29K.txt | 6d261b8af0d8fb0ae83374730062d3246f2ad084db51fb84c05be30abd5dbfec
C6415 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | c547cf1e8d25c29c45f9d74f543a0f1a2e87207f6f757b5b121da147adef3509
C6416 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\scan_29k.py | f5d7dffba0cacad943cd8f0c9d6b77f06848140a490b8ea1d6c0d6cf97d6b75b
C6417 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29k.txt | 55524518dc345929f283164575c0c0ed7cdd71cea0b8aa177c5d7bc256ec6bc5
C6450 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 4 | contains "在原本机 29i 下另开 29k"
C6451 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 5 | contains "独立基准采集器"
C6452 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 5 | contains "不能把被验运行的自报值当独立预期"
C6453 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 5 | contains "独立进程和各自输入范围"
C6454 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 5 | contains "所有真实核准、操作和原日志由我另办"
C6455 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_29k.txt | 2 | contains "last observed RESULT: PASS"
C6456 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_29k.txt | 3 | contains "draft sha256 after fill"
C6457 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_29k.txt | 54 | contains "received observed 7 expected 7"
C6458 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\basis29k.txt | 53 | contains "pinned source count 39"
C6459 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\basis29k.txt | 56 | contains "81 receipt only observed RESULT: PASS"
C6460 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\basis29k.txt | 60 | contains "RESULT: PASS"
C6461 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 18 | contains "envs/unitraj_cu128/bin/python"
C6462 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 19 | contains "EXE="
C6463 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 45 | contains "pin(p,"
C6464 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 46 | contains "_multiarray_umath.cpython-310"
C6465 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 60 | contains "newslab-server-241"
C6466 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 68 | contains "numpy_version()"
C6467 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | 14 | contains "python_path"
C6468 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | 92 | contains "unresolved_external"
C6469 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\software_primary29i.txt | 55 | contains "h5py 3.16.0 expected independent source unverified"
C6470 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\check_outer.txt | 38 | contains "static cl149_gate"
C6471 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\check_outer.txt | 40 | contains "static cl131 "
C6472 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\check_outer.txt | 42 | contains "static cl131.common"
C6473 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\check_outer.txt | 44 | contains "static cl131.scoring"
C6474 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_i.txt | 75 | contains "python position"
C6475 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_i.txt | 79 | contains "numpy position"
C6476 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_i.txt | 83 | contains "h5py position"
C6477 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 63 | contains "原业务模块只按既有搜索路径定位并核源码摘要"
C6478 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 23 | contains "def measure(bundle)"
C6479 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 21 | contains "OUTER ="
C6480 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 131 | contains "def sibling("
C6481 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 35 | contains "def runtime_reference"
C6482 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 72 | contains "recipient=RECEIVER"
C6483 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 33 | contains "bash --noprofile --norc -s"
C6484 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 52 | contains "meta.update("
C6485 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 111 | contains "def distribution("
C6486 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 135 | contains "def collect(reader)"
C6487 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 147 | contains "MISSING_INSTALLATION"
C6488 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 151 | contains "PY_VERSION"
C6489 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 157 | contains "continuity checks only"
C6490 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 162 | contains "INSTALL_CANDIDATE_ONLY"
C6491 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_LOAD_29K.sh.in | 33 | contains "def observe("
C6492 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_LOAD_29K.sh.in | 43 | contains "scoring_process_attested"
C6493 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 107 | contains "def verified("
C6494 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 151 | contains "def render("
C6495 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 160 | contains "def accept_load("
C6496 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 176 | contains "SIBLING_PAIR_ONLY"
C6497 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\accept29k.py | 145 | contains "Fake reader"
C6498 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\accept29k.py | 204 | contains "Isolated POSIX descriptor"
C6499 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\accept29k.py | 240 | contains "Separate, non-persistent"
C6500 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\accept29k.py | 293 | contains "No shell or transport call"
C6501 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\accept29k.py | 323 | contains "Interpose only at sibling()"
C6502 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\accept29k.py | 357 | contains "R5.no_release"
C6503 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 1 | contains "self observed"
C6504 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 3 | contains "last observed RESULT: PASS"
C6505 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 4 | contains "draft sha256 after fill"
C6506 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 27 | contains "R1.host_exe_alias observed True"
C6507 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 29 | contains "R1.outer_continuity observed"
C6508 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 32 | contains "R1.unmodified_lock observed python_bytes"
C6509 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 34 | contains "R1.exact_reads observed (13,"
C6510 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 47 | contains "R2.absent.header"
C6511 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 49 | contains "R2.absent.h5py.RECORD"
C6512 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 61 | contains "R2.body_hash observed record.h5py"
C6513 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 67 | contains "R2.link observed header"
C6514 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 68 | contains "R2.inode observed header"
C6515 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 71 | contains "R3.only_candidate observed release_pins"
C6516 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 83 | contains "R3.deploy observed deployment"
C6517 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 85 | contains "R3.observed observed independent"
C6518 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 87 | contains "R3.runtime observed independent_difference"
C6519 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 93 | contains "R4.base.guard observed []"
C6520 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 96 | contains "R4.example.guard observed []"
C6521 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 98 | contains "R4.context observed"
C6522 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 100 | contains "R4.buffers observed True"
C6523 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 105 | contains "R4.calls observed 1 expected 1"
C6524 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 106 | contains "R4.original_route observed True"
C6525 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 107 | contains "R4.limits observed (2, 19, False)"
C6526 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 108 | contains "R5.no_release observed SIBLING_PAIR_ONLY"
C6527 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 113 | contains "R5.meta.rc.timeout observed transport"
C6528 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 117 | contains "R5.scoring_process_attested observed witness"
C6529 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 126 | contains "R5.no_target_import observed True"
C6530 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 127 | contains "GROUP R1 12"
C6531 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 128 | contains "GROUP R2 30"
C6532 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 129 | contains "GROUP R3 22"
C6533 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 130 | contains "GROUP R4 15"
C6534 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 131 | contains "GROUP R5 19"
C6535 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 132 | contains "TOTAL PC cases 98 unique 98"
C6536 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 138 | contains "self observed"
C6537 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 139 | contains "RESULT: PASS"
C6538 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 4 | contains "python3.10 -IBS -X utf8 -"
C6539 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 44 | contains "h5py-3.16.0.dist-info/"
C6540 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 45 | contains "include/python3.10/patchlevel.h"
C6541 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 49 | contains "'METADATA','RECORD'"
C6542 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 73 | contains "os.uname().nodename"
C6543 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 76 | contains "realpath(LOCK['alias'],strict=True)"
C6544 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 173 | contains "else 4"
C6545 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 178 | contains "return 5"
C6546 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 112 | contains "deployment_sha256"
C6547 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 145 | contains "need(independent==dict("
C6548 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 148 | contains "deployed=True"
C6549 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 181 | contains "self_pin,first_pin,review_pin"
C6550 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 186 | contains "BASE_STDOUT_29K.json"
C6551 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 187 | contains "REVIEWED_ENV_29K.json"
C6552 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 189 | contains "dest=here/'P06_LOAD_29K.sh'"
C6553 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 190 | contains "dest.open('xb')"
C6554 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 193 | contains "PC_ONLY_REVIEW_REQUIRED"
C6555 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_LOAD_29K.sh.in | 3 | contains "dev0607_control/01_s06_f3"
C6556 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_LOAD_29K.sh.in | 5 | contains "ionice -c 2 -n 7 taskset -c 0-7 nice -n 19"
C6557 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_LOAD_29K.sh.in | 42 | contains "loader.sibling("
C6558 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_LOAD_29K.sh.in | 59 | contains "sibling_unverified"
C6559 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 164 | contains "meta['rc']==0"
C6560 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 9 | contains "10.4.42.241"
C6561 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 59 | contains "return 0"
C6562 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 54 | contains "MODULES ="
C6563 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 59 | contains "minimum_usability_gate"
C6564 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 77 | contains "def encode(obj)"
C6565 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 161 | contains "Original channel separately verifies"
C6566 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 5 | contains "原双卷按首步，临发再测"
C6567 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 5 | contains "只交本机可审运行件与新增边界替身"
C6568 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 4 | contains "禁止探测 241"
C6569 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | 15 | contains "inner"
C6570 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29k.txt | 2 | contains "201041414 to snapshot length 205716614"
C6571 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29k.txt | 45 | contains "call count 36 lexical flags"
C6572 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29k.txt | 9 | contains "powershell"
C6573 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29k.txt | 30 | contains "del bad.data"
C6574 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29k.txt | 31 | contains "del cut"
C6575 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29k.txt | 34 | contains "DENY"
C6576 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29k.txt | 35 | contains "patterns"
C6577 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29k.txt | 104 | contains "Only definitions and in-memory substitutes"
C6578 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29k.txt | 105 | contains "Later readback"
C6579 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\accept29k.py | 188 | contains "del bad.data[k]"
C6580 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\accept29k.py | 290 | contains "del cut['installation'][key]"
C6581 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\accept29k.py | 296 | contains "('DENY','RM')"
C6582 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\PLAN_29K.md | 11 | contains "R1"
C6583 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\PLAN_29K.md | 12 | contains "R2"
C6584 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\PLAN_29K.md | 13 | contains "R3"
C6585 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\PLAN_29K.md | 14 | contains "R4"
C6586 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\PLAN_29K.md | 15 | contains "R5"
```
