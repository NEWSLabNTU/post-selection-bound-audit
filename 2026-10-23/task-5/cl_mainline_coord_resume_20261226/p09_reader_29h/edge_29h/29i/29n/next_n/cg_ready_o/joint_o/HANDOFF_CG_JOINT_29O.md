# P09 开发 CG(F0)　第 1 项独立监督与原程序单次接合 [C1601][C1630]
Tier 1 - 两条拟合入口叠加会造成重复读取。已在本机逐颗观察原行与原游标只进一次拟合，现场未启用 [C1601][C1632][C1635]。
Action: none

交统筹 joint_o.py 和 PORT_JOINT_O.txt。只新增一个实际接合模块。生产候选保留原 142 端 prepare 和 run_one，只复用原独立监督的父端、占用、核身、私域写回及受理函数。原单独子入口不再接入。夹具及验收程序禁止装站 [C1604][C1605][C1613][C1627][C1630][C1631][C1632][C1641]。

## 0　接令、原证和范围 [C1601][C1602]

新单及上次监督交接的相邻回执末行 PASS、填时摘要与原件相符。按第 07 版两技能及纪律 v4 原全文，两个技能摘要见扫描第 24、25 项。原单与补充指令指向同版。统筹静核和两边原程序均显示各有一次独立 fit_one 调用。原监督 56 项与本次新增交界分开，未发现派发理由与原证冲突。本人原批与第三版仍限核齐后逐颗执行，本单未核发现场实权。原目录下 joint_o 初查未用，本次保留全部原件 [C1601][C1602][C1605][C1609][C1610][C1611][C1612][C1613][C1615][C1616][C1617][C1620][C1621][C1622][C1623][C1626][C1629][C1638][C1640]。

## 1　入口、原操作者接口及待补原证 [C1604][C1627][C1630]

1. 原 inspect_241.sh 第 15 行拟议新根下分 admin 和 private。由原保管人确证空位、两处实际目录身份和权限后交 Root。脚本仅静读，未建站端目录。父端调用 joint_o.supervise，原参数另加 archive。先核已结颗归档，再沿原父端验前序、排他落 slot、由受托 launch 启动独立子进程。启动前仍需逐颗核工程号、共同 Plan、原批、新票、占用、同代版本及当前授权撤回 [C1601][C1603][C1604][C1608][C1613][C1614][C1616][C1617][C1627][C1630]。
2. 原域子端用 joint_o.worker_exit。由独立受托装载者提供同一解释器实际核过的原模块、原始普通版本依据及本颗绑定。子进程先落 consumed 才调用 launch_ready.prepare。它通过原 port.confirm 验输入前和投影后身份，构造原 Prepared。监督核跨颗共用项、键序和差异项。将同一个 Prepared 直接交 launch_ready.run_one，后者以原行元组和同一 DevelopmentCursor 调原 Cohort.fit_one。禁止再调用 cg_supervisor_o.run_member、旧 worker_exit 或 launch_one [C1603][C1604][C1605][C1606][C1607][C1613][C1618][C1619][C1627][C1630]。
3. 开发来源由原操作者提供原 snapshot、cache、仅 S0 的同代分片核身、组表映射、已准 split 和原只读描述符及 reader.get。原 check 逐阶段交独立登记源核 envelope，首次开发打开前另落 opening。原游标在同一描述符做一次整件核验。原 confirm_key、confirm_closed、close_receipt 同步核实，含中止关闭。新增 audit_source 从独立操作记录取实际次数、同代五元组、唯一数和原序摘要。与首次取窗逐笔记录及关闭证据核符后才落 access。不得由游标自抄计数，也不重读开发源复核 [C1604][C1605][C1606][C1607][C1614][C1627][C1630]。
4. 保留 START、CLOSED、BEFORE_PRIVATE_WRITE 和 RETURN 的原核身。完整独占写和读回、原引擎验证、返回核身后才交原 seal 撤读封存。父端实等同一子进程退出，核原首锁及双方对账。新增 archive 必须按实归档当次私域行政记录，交其原始规范字节摘要。父端核符后才记归档及原 closed。只有完成全部前序方可推进。实端还须独立证明不可替换存储、进程和输出隔离、首份成功撤读、归档留证和受托接收身份。摘要一致本身不证明归档发生 [C1605][C1611][C1613][C1618][C1627][C1630][N01]。

本次所核原普通件给出了以上接口、调用点和原版本参照。未给出可直接信任的真实逐键审计、原 reader 关闭证明、现场原批与运行票核身、保护装载环境、实际撤读及独立归档受理原件。实际出具程序和身份由相应保管人另证。旧保护拒绝保持原状。不得把测试中同进程的人工操作者视作实端独立来源 [C1601][C1603][C1604][C1611][C1616][C1619][C1627][C1631][N01]。

## 2　新增验收与补充反例 [C1628][C1629][C1632][C1633]

先定双方接口和范围，再纳入第三次 get 异常与关闭确认失败。原脚本均未重跑。本目录 check_joint_o.py 按计划首次运行退出 0，87 项观察与期望一致，标准错误为空，33 件前后摘要不变。使用原 _prepare 的 PC_SYNTHETIC 分支和自造六窗，未调用需现场核身的公开 prepare，未绕改其条件。人工普通字节流仅测同一描述符和访问时序，不是开发 H5 读取证明 [C1605][C1606][C1627][C1628][C1629][C1631][C1632][C1633][C1634][C1635][C1636][C1637][C1638][C1640][N01]。

- 06、07、08 各一进程实退零。逐颗观测到一次 run_one、一次 fit_one、一次数值流程，原行和游标按对象身份相同，六次顺序 get，含一个无菜单窗。验证完整读回、封存替身、独立确认、对账、归档顺序 [C1631][C1632][C1635]。
- 两个中途异常均在第三次 get 中断，三次尝试、两次返回。原 run_one 对同一游标调用一次 abort，同一 reader 收到中止关闭，文件也关闭。拒绝关闭确认时错误为 close proof。两例均实退 1，未数值拟合、未核收、无下颗占用 [C1605][C1606][C1629][C1631][C1632][C1635]。
- 启动、取窗、关闭、独立计数、写前与返回核身分别拒绝。独立计数不符止于数值流程之前，返回拒绝止于封存前。归档错回即使实退零仍不核收。九个反例均未推进 [C1631][C1632][C1635][C1640]。

## 3　前提与扫描 [C1638][C1639][C1640]

按本轮 Codex 操作归一成 records/commands.txt。1 至 26 为权限、程序和行政依据，27 至 37 为接口、增量、计划和首证。audit_joint.py 生成 records/scan.txt 与 records/addition.diff。扫描覆盖直接命令、三个新增程序调用、合成行政标记及双流指定字段。仅一个 launch.run_one 调用，未见直接拟合、旧子入口及所查破坏性或外联调用。动态编译只用核过的原单臂字节，进程跟踪仅限合成子进程，结束时解除。未展开依赖、间接调用及外部实际隔离。门按其设计核普通绑定。无站端动作、实读、真实拟合或转发 [C1618][C1632][C1638][C1639][C1640][C1641][N01]。

SUPERSEDED-OK first.txt 监督首证与本次接合首证分别保存 [C1615][C1635]。

```claims
C1601 | sha | cl_mainline_coord_resume_20261226/takeover/P09_JOIN_P12_ADMISSION_29O.md | 941485d5b9cf1d1cd0bb1289a1d9fdc15f8cce89b130094b708f9514cb365005
C1602 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_JOIN_P12_ADMISSION_29O.txt | 992c8d2e157851982a181418b91a7a8082ac34987cab62de03da721daf97c81a
C1603 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C1604 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/PORT_READY.md | 7d25bad04fd1e2730c98405872277ebcfeea556f13f7f95938ec6a832d90a1d5
C1605 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/launch_ready.py | 391a95bae8aeb1f44e6cd664db8fe697260d8298fc75eeec053f6d7a268f307e
C1606 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C1607 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/projection_ready.py | fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49
C1608 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/inspect_241.sh | 8fe1b831365faa6fe6ada4647f9479e1c2860a38c241efe3c00e8dbefd3aec1b
C1609 | sha | cl_mainline_coord_resume_20261226/takeover/accept_cg_link_29o.py | 65026f0298e96b1cddcab3e972726a396c6044d47ba66311508e70503189d717
C1610 | sha | cl_mainline_coord_resume_20261226/takeover/records/accept_cg_link_29o.txt | 6259826b338df1798fb447d3f46c5993193fffddb7be61adc3e8a267082f0ebc
C1611 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/HANDOFF_CG_DEV_SUPERVISOR_29O.md | 71ccf4850e733a8e5959dfd6339d5fb1ef4b762b0aaacfdafc5a4379731a52e9
C1612 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/CLAIMS_HANDOFF_CG_DEV_SUPERVISOR_29O.txt | 3507e5c0f9aa049397aadc36211e6be9c70ae5aac2ebd2b24be0b34e0681e2bc
C1613 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C1614 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/INTERFACE_O.txt | 129959834cd4c29c6d17cdf009cc378bca2e436752b466bef1963d4b8c6cb8ff
C1615 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/records/first.txt | 682fb7ac669d068688bbaa3a56c1944e1b2b902e2cbad41d3e172bda97af7462
C1616 | sha | cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C1617 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C1618 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/step_o/cg_single.py | 7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6
C1619 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/step_o/INPUT_CONTRACT_O.json | 222eacbd10c7a0e6c4b6fcf7e061d70f276714c61d5eba0a60e70e867633d979
C1620 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1621 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1622 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C1623 | sha | cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1626 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1627 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/PORT_JOINT_O.txt | 2bd5874761beea2e8772b11867474c505c1d8476f6073165d99cb2bf6bce4e92
C1628 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/SCOPE_JOINT.txt | 30a24b6748af91e36f01be5977ff468f9bbcd6b20ecdaea56c9162efe101467b
C1629 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/SUPPLEMENT_GET.txt | c826a6af040e9ea0f1c65d5a09d4d5fa2dfcb22044af37939c57e70264457da8
C1630 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C1631 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/fixture_joint.py | 996bc459b39f6b7492422fd593e727dd81ed474e225fb4f3a23b2f53521a4c76
C1632 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/check_joint_o.py | 9f193a604370eb3286a6df02ff9439c56d9dee53731b6472e095667c32d26dbb
C1633 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/PLAN_JOINT_O.txt | 78c7dcc2295b67fc6034e47ba023c255a69edcfc85f829a715900f9bac03b013
C1634 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/records/before.txt | f109e26c271b083cab51b523d3d5494d01ecda7b0bdc0aae05321e4469190ddb
C1635 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/records/first.txt | 5a3774996d7e13efde85644dca0612bc476bb059446e9973c9d1ccc2e32930c3
C1636 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/records/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C1637 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/records/after.txt | f109e26c271b083cab51b523d3d5494d01ecda7b0bdc0aae05321e4469190ddb
C1638 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/records/commands.txt | 9dfce5818318c504bdfe1124d55e969da8a08d22e4e7c829ef3d17c52ebe5d3b
C1639 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/audit_joint.py | 0504b13b63cc4e56d509cd78210da5b7441d78a40b7fa83b6766b06939db8f1e
C1640 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/records/scan.txt | f24e6d3daf4dbc1099c8e5516448a5011f7204ff6c8b53f0f7b94055d4b114f5
C1641 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/records/addition.diff | 60a22869c2bd2c54e5c4efc754346c191d08165b7463a3623d79b4f73ba9e9b4
N01 | nocode | 本机合成证据不证明现场来源、真实身份、撤读封存和归档效力。
```
