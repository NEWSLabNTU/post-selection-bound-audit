# P09 开发单臂保管与监督单入口接线 [C2001][C2034]
Tier 1 - 两个退出入口会重复交接。本版只保留原监督退出链，交本机程序及接口约定，未启用现场 [C2001][C2016][C2017][C2019][C2034]。
Action: none

## 0 接令与原件 [C2001][C2002]
本单、边界单、三票交接的相邻回执末行 PASS 和填时摘要已核。沿第七版两技能、纪律 v4 全文及原分工。统筹交界核对与源码一致，未见派发理由矛盾。原保管端 prepare 交三元组，原监督 bindings 收原字节。原 child_exit 与监督子端各能进同一 worker_exit。原绑定及程序均保留 [C2003][C2004][C2005][C2006][C2007][C2008][C2011][C2012][C2013][C2014][C2015][C2016][C2017][C2019][C2020][C2023][C2024][C2044]。

## 1 交给统筹及程序岗的唯一接法 [C2034][C2037]
只新增 junction_o.py。各端参数、导入文件及摘要见 PORT_JUNCTION.txt。本轮以第 1 项替代原接口草案中独立调用 child_exit 的接法，其他原保护要求、原票和行政记录范围不改 [C2001][C2018][C2022][C2034][C2037][C2045]。

1. 原保管进程独持 Batch。prepare 的三条依次为颗号、issue 和绑定原字节。监督端 review 逐颗对照完整 Plan 和独立的 prior 四项投影，核颗序、号、原预授权及排他预记摘要、票据摘要和用途，禁止从绑定自行填回 prior。仅把规范计划字节交回保管人，母进程不接收快照、队列或 Batch [C2015][C2017][C2020][C2021][C2026][C2029][C2034][C2037]。
2. 仅原保管进程调用一次 accept_at_source，核同一计划后调原 Batch.accept。逐颗父入口 supervise 只读已发生的独立接受记录，核批名、完整计划摘要、接受位和原事件引用。核符后才将依序三个原 bytes 对象交给 order2.supervise。此处的 accepted 是原见证记录的内存投影，不能用本机返回值或自行拼装的字典代替。仍须两账核批史及单颗实令 [C2016][C2017][C2018][C2020][C2021][C2034][C2037]。
3. 唯一子入口 junction_o.worker 调 order2.worker。原隔离、占用及单颗转交核实后，回调只接本颗一次。用实际 PID 和原绑定计算地址，endpoint 按地址与占用事件核身，仅给本颗 receiver 与 attestor。独立原保管端在子进程仍在时交付。调用 child_o.receive_one 接原快照，复核同代和承诺后，交新版 holder_o.bind。原投影 proof 与记账 journal 分开，后者传给持有人接口的 proof。原 Port 原样交回，沿 custody2.worker 到 joint_o.worker_exit。禁另调 child_exit、另开读取器或再拟合 [C2016][C2017][C2019][C2020][C2021][C2025][C2027][C2028][C2030][C2031][C2032][C2034][C2037]。

本岗选用独立的批接受只读投影及按地址和事件取端点两处接法。原保管和装载者仍需实证这些端点、当前操作身份、当次排他、持续隔离与独立见证。账户配置沿原客户端，未新增要求。无实端证据时不接入 [C2004][C2016][C2018][C2037][N01]。

## 2 验收和底单 [C2033][C2035][C2036]
计划先冻，首次退出零，标准错误空，37 件前后不变。仅新交界，父端 13 例、子端 5 例，含静态核对共 58 项。用了原 transfer_o 的绑定和地址函数、虚构待接受状态上的原 Batch.accept。对 order2 两端、接收和绑定采用原签名约束的本机替身。未运行真实加载、帧传送、原拟合或退出，唯一退出链按原源码静态确认 [C2016][C2017][C2019][C2020][C2021][C2035][C2036][C2038][C2039][C2040][C2041][C2044]。

- 父端正例只交三份原字节且对象身份不变。十二个反例均未调用监督入口。子端正例一次接收、一次绑定，交回相同 Port。错颗及无效占用未取端点，重复接收无二取，错代未绑定。子端各例均未调 child_exit [C2035][C2036][C2040]。
- Codex 本段归一记录、逐件前提及原样扫描见 ledger_junction.txt 和 scan_junction.txt。核命令和新增程序直接调用，未见所查破坏性命令。未展开间接依赖、实际信道或权限。门按设计核普通前提。未接站、未用真实研究材料、未签发、未运行现场业务、未另转 [C2042][C2043][C2044][N01]。

```claims
C2001 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_LANDING_PORT_29O.md | e05909e8759366dbe0ce07905695242b4da26950921ca11a80ec93a71226db6f
C2002 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_LANDING_PORT_29O.txt | 47c183e670a46a58fadd64a25cf0156cd554f4673e1ffa50b6c4a026749384ad
C2003 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2004 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C2005 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C2006 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/HANDOFF_CG_ORDER2.md | f9ef3aea457c0b5660bc361ebd2304184e9544c94a536be546159f86827526c6
C2007 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/CLAIMS_HANDOFF_CG_ORDER2.txt | 397fbc00ebcdf4bd73f2df23b01def639e1c15a1eee96d19794ace15f70f39e7
C2008 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2011 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C2012 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C2013 | sha | cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C2014 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C2015 | sha | cl_mainline_coord_resume_20261226/takeover/CG_DEV_SOURCE_ORDER_29O.md | ba8a9efdb53f55c45d7f5d88a6fe45aad05c4d59e4b8a371c1ae79e207090988
C2016 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C2017 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/order2.py | 9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b
C2018 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/PORT_ORDER2.txt | 61cb3a52fb2c8c482d9e25db7eef3204ed8b1919466351f1048b45425d6cb77b
C2019 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/child_o.py | 3e716f2f3196689fe3bbf69330f983092a1f7746d1dfa6e2a940ecf756c5cd29
C2020 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/source_batch.py | 11d986dafe67467751b269399d5b97c3c1552a8f0fb0b4bede6773514e383a60
C2021 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/transfer_o.py | af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019
C2022 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/INTERFACE_ORIGIN.md | 5765f98ac5ab07b1f450e26e6a25a802aace4b495b78282fb8e912690ff9bdf6
C2023 | sha | cl_mainline_coord_resume_20261226/takeover/records/edge_check29o.py | efcf93d60feffda8eeb3fc56eb6cb265a73c046cb7685552904a09c1f6862489
C2024 | sha | cl_mainline_coord_resume_20261226/takeover/records/edge_check29o.txt | e4ef61e36b1e0fc4efb5945570c48f9560f7243decdaaac6a939dd3bdbaae429
C2025 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C2026 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C2027 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/native_s0.py | a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094
C2028 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/access2/holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C2029 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C2030 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/launch_ready.py | 391a95bae8aeb1f44e6cd664db8fe697260d8298fc75eeec053f6d7a268f307e
C2031 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C2032 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/projection_ready.py | fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49
C2033 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/SCOPE_JUNCTION.txt | b65c27f26609e5d6df8d297274a103244a739579c74f10533d8ecbe2dfb43b04
C2034 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/junction_o.py | 4686837e3d6e2ccb287c47debf01eb5392bfe6ed6b835e7603f3b871fbd3967b
C2035 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/check_junction.py | d2bda9f8d45f444194334692bcc64c515def924162c34a8572cbaf92b4635420
C2036 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/PLAN_JUNCTION.txt | cf5eeac9a3c0e06edaeb33aeb5b3765bc4b78b72d4ff65d51aa8260aa84805e9
C2037 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/PORT_JUNCTION.txt | 02206e7c8d3ba8488732bfd920e8363314322da5af45595653768be3b07336de
C2038 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/records/pre_junction.txt | db5093f751a5225de34fbc12ea89881c8a6b22767f4e9a7c480e80ed4b1938c9
C2039 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/records/post_junction.txt | db5093f751a5225de34fbc12ea89881c8a6b22767f4e9a7c480e80ed4b1938c9
C2040 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/records/result_junction.txt | 447b0b9ff768c57565dc586e763be0b7296135550c8d7efa0c1ed99a02d5d828
C2041 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/records/errors_junction.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2042 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/records/ledger_junction.txt | 0ed96b4aaf4a78b6cca46c7b42dcfe0c2a24885dc78143bf211fef45f2d9cb89
C2043 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/scan_junction.py | 82dd2a6e6b82116dc60e7c94d516574f31b3e6689e17c7e6a5b2c0d8635980d9
C2044 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/records/scan_junction.txt | c269d22791ad58908a7c62d7367ffb6082379ef7ec5aeb492894a9393ed2e22b
C2045 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/records/addition_junction.diff | a8ed6f8bf5f54b54aeb705fb0b111be8056f807e53421ca960951add0534d388
N01 | nocode | 本机程序接线与原签名测试不证明原域出具、授予、隔离或现场运行。
```
