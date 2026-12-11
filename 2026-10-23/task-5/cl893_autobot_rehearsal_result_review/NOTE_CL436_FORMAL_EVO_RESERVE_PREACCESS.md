# CL436 · 正式读取前的磁盘条件披露与核对交接

Tier 1 - 本地准备记录。错误会使正式前置材料误述生效阈值或中止后果，读取前可更正。
Action: none

收件方 CL298 与正式访问审查方。按 research-core、CL635 与提交检查 v5 记录。依据本次负责人转来要求，按 20,000,000,000 字节准备正式入口。负责人对裁定句的确认状态与实际放行分开记录；本记录不签发放行、不写共享日志。此项随读取前材料披露，不另起科学规格修订轮次。[N01]

**供负责人确认的原句**：“正式读取时 /mnt/evo 的启动检查按 20 GB 执行，方式与演练 A 相同，候选字节不变。” 此处“方式”限于进程内设置常数。正式入口和部署的实际身份须由执行方提供绑定证据。[C01][C02][N01]

**理由和适用条件。** 现行候选在每个种子及 joint 的环境建立阶段检测 EVO；若目录存在且可用空间低于常数，进程停止。该判断并非运行中连续监控；其他作业可在相邻阶段之间压低余量。代码约束运行根与临时目录在配置的任务根内，关闭 Python 字节码写入，本身没有把任务根硬编码为 /home。正式布局应将任务根、产物、临时目录及启动器历史、审计和重定向都落在批准的 /home 设备，输入按原绑定只读。用实际解析路径与设备号支持“本任务对 EVO 零写入”；独立设备上的 /home 仍需满足配置的磁盘预算及 1 GB 留底。零写入是这一布局的要求，正式运行尚无实测值。[C01][C03][C08][N01]

**给 CL298 的准备要求。** A 的整个包装器不能原样用于正式入口。其 install_override 在验证环境模块路径、摘要及原常数后设置 EVO_RESERVE，随后还替换 Writer._capacity；外层绑定 A 专用目录、standin 模式及演练容量规则。请仅在候选外的正式启动路径准备等效的单常数覆盖；在每颗种子和 joint 的独立进程、Writer 实例化与环境检查之前完成。保留原 Writer、预算检查、真实模式、释放与访问协议。返回入口文件及差异、加载模块与原值/生效值的绑定方案；若现有正式入口无法做到这一点，报告具体分歧并保留候选原件。此次仅授权准备，不启动正式进程。[C01][C02][C05][C06][C08][N01]

**WALK。** 逐阶段列出正式入口、唯一运行根及设备、覆盖安装、环境检查、存在检查、首次状态写入、持久访问登记与真实查找的次序。种子一已访问后，后颗若在环境容量检查被拒，保留前颗占用和已有产物，后颗本次未到首次状态写入和访问登记；以外部启动历史、阶段、PID、退出以及已有状态/访问证据记账，证据不全则记不确定。不得记作全轮干净拒绝。控制器停止整轮，禁止恢复后颗、换根重来或重开 joint；若拒绝发生在 joint 启动，保留其有界停止证据，同样终止。依实际阶段归因，不能把容量拒绝归为科学过闸结果。[C04][C05][C06][C07]

**EVIDENCE。** 对上已接受的 dev35.tar、完整成员清单与实际部署成员，单列 cl298/cl298_core.py 和 cl298/cl259_core.py。把正式外部入口及其摘要、实际加载的环境模块身份、每个进程只改 EVO_RESERVE 的差异、实际阈值和输出布局证据与 WALK 对应。候选第 98 行错误文字仍写 70 GB，若发生拒绝，按实际绑定常数与容量回执解释。候选归档与本机两个核已核；部署端与正式入口生效证据仍待 CL298 交回。沿用结案 A，无需重跑。[C01][C02][C05][C06][C08][C09][C10][C11][N01]

阅读范围为候选环境与写盘容量段、种子和 joint 入口与拒绝路径、A 包装器、设计 E 段以及签署版 D/F 对应条文。本次仅本地核对，不读取标签或共享访问日志。共享日志排队和正式放行均由负责人另行处理。[C01][C02][C03][C04][C05][C06][N01]

```claims
C01 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/environment.py | de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1
C02 | sha | cl436_womd_reader_implementation/s12/records/cl889_a_241/attempt02/cl888_rehearsal_capacity.py | 55d227ae9cd0fbd235706b66ff8a8f589e58b35ef104edfff12d6b969cf37a75
C03 | sha | cl436_womd_reader_implementation/s12/src/SECTION_12_ITEMS_A_TO_F_r6.md | c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f
C04 | sha | cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C05 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C06 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/joint_main.py | e2547ec8907933bf18fec7f066ecb37785a5c6919312cb0f0102242a87973710
C07 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/entry.py | aaefbc08459321f54a004c98cda12024cbecc8f9de0dc953e4c174ee2a72e17e
C08 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/writers.py | 6a3935a6f2884f3500d3f1f0b91ab1e1b2ac3a15ed96b0f3569cded4b408caba
C09 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar | c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b
C10 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C11 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
N01 | nocode | Owner communication, review scope, readiness and preparation responsibilities.
```
