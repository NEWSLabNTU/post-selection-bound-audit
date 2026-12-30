# P09 29Q 第四项独立核收与保管端交接 [C2701][C2774][C2776]
Tier 1 - 软件字节及分进程装载条件已对齐。未实装，未证明现场有效撤读或独立归档 [C2752][C2770][C2779][N01]。
Action: none

## 0 第零步 [C2701][C2702][C2703][C2706]
生效派单、前件、原申请、持有人交接、原边界决定与修订后主机交接均核相邻回执和填时摘要。未见与第四项要求矛盾的原件。沿第七版两技能与纪律 v4，仅本机普通程序及虚构消息。原管道拒绝和旧主机软件拒绝保持。未接站、开业务输入、使用实权、改权限、激活业务、登录或外发 [C2707][C2708][C2709][C2710][C2711][C2712][C2713][C2714][C2715][C2726][C2739][C2774][C2775][C2779]。

## 1 账户条文与独立服务 [C2714][C2716][C2727]
原申请第 19 行规定独立保管与监督职责。原边界决定第 5 行明载“五个不同系统账户是本版选择，不把账户数写作业主条件”。同等强度必须有当次独立监督和记账、原操作者无权改写、整件读回后有效撤读、首锁、独立归档及实际退出。只分进程或同账户自行写回凭证不足。custody2.py 第 27–33、47–53 行仍按五个不同 UID 校验，本版未删此检查。主机安装者 UID 不代表所有角色都需同一 UID。单账户能先做软件字节核收和独立装载准备，直接启用本版 Channels 仍不成立。若现场只有同一 UID，需由原域出具等效不可自改的隔离及核权机制，并另交对应的受托通信实现 [C2710][C2714][C2716][C2717][C2741][C2776][N01]。

独立服务入口 vault_q3.serve_one，SHA-256 925078110241562c413796003de544be94003bd25ab25d650e77e38a8cb373c3。用原受托方已接通的本机有界报文通道，按操作核对端、请求字节、作用域、进程及一次性标记。原写方在 joint_o.py 第 88–108 行仅一次排他写入并读回整件。新服务按独立计数、实际读回摘要、代次及关闭事件核回，保留原首锁移动与独立确认。真实退出后才接两账、归档读回和独立持久性确认。新服务不重开私件，缺证停，不将请求自报作为权源 [C2716][C2717][C2718][C2719][C2720][C2721][C2722][C2725][C2727][C2776]。

真实撤权、禁止重授、受保护原始事件发布、服务端进程及目录隔离、进程失联时的持续拒绝、实际不可变存储仍由原域提供。新服务执行消息和文件操作，不自行改变操作系统权限。服务进程独立加载 CL812 版本，禁止将持有人同名版本交给该服务 [C2714][C2717][C2727][C2776][N01]。

## 2 主机与独立软件交叉核收 [C2743][C2744][C2752][C2774]
仅用 step_q3 修订请求，SHA-256 4fed8012d7a9539705d4df8e7f13b22a35b2506f299b9bd2954b06991ea86565。离线解码并逐件比对主机二十件的名称、长度、摘要、嵌入引导与索引，根为 /home/thsxw/wf_cg_dev_29o_a01/software。主机与独立清单共用十六件，各有三件独有，另有唯一同名异版。旧目录同名原稿不是修订入口，不得重发旧命令。原二十件平铺安装工具不可对两个分根直接使用 [C2723][C2724][C2736][C2739][C2740][C2741][C2742][C2743][C2744][C2752][C2757]。

| 原文件位置 | 实载名称要求 | SHA-256 |
|---|---|---|
| 主机 program/live_q2.py [C2758] | live_q2 | 590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d |
| 独立 oversight/live_q2.py [C2759] | cl812_live_q2 | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632 |

主机侧以 live_q2_r2.py 生成上述第一件。第二件与本岗原件一致。仅在每个已核进程内装一套共用对象。保留 holder 仅本侧、source 持原批、parent 独立监督、child 单颗启动的分工。核对解释器为 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python，参数 -IBS -X utf8。修订代码预期二进制摘要 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8。历史行政输出第 130 行仅给比对布尔值，本轮不把代码常量当实测。现场仍核解释器、版本、包目录、真实起源及角色身份 [C2709][C2722][C2735][C2740][C2741][C2752][C2756][C2757][C2760][C2761][C2762][C2763][C2776]。

软件核收仅在另令后由原安装者按 PORT_INDEPENDENT_Q3 第 2 节先 read_image，再 read_addition，最后 concordance。独立软件绝对根与实际安装回执须从原域取得，禁止拿本机目录或自填摘要替代。主机、独立两套清单之外的启动和服务程序须单独核准。安装本身不依赖本颗真实运行结果 [C2741][C2756][C2757][C2774][C2776]。

## 3 加载顺序与增量验收 [C2764][C2765][C2770]
分根接法以 routes_q3 和 prelude_q3 为准。启动补件 SHA-256 37975398c884322c07748ccbde76f1360634214200e698f8cd0a50494ee99f39。早先冷启动草案 roles_q3 与 spawn_clean 只保留作诊断，均不部署。原 Member 导入 bounded_q 时依赖 local29p 和 cg_supervisor_o。普通冷启动若先解析目标，会碰到别名缺失或主机预载检查。采用主机岗补件指定的受托 __mp_main__，先验身并装入两端模块，再反序列化原 Member 和独立 _boot。父端只在成功装载后恢复原模块搜索路径，不删除已加载模块。只走 sup.parent、独立子端与原唯一等待，禁止并行再调用持有人 worker。实际启动器、外部实参、依赖延迟装入及完整进程隔离尚待原域验证 [C2720][C2722][C2741][C2745][C2746][C2747][C2755][C2756][C2757][C2764][C2765][C2776][N01]。

- 服务增量首跑退出 0，错误流空。22 项观察含五种操作路由、异角色拒绝、重复读写和错代拒绝、请求与回执关联及失败留痕。未运行现场服务或新连接 [C2728][C2729][C2730][C2731][C2732][C2733][C2734]。
- 软件交叉核对首跑退出 0，错误流空。37 项观察含文件摘要、主机清单、解释器声明、冷启动与就绪字节。新增本机空子进程只观察启动命名空间 [C2748][C2749][C2750][C2751][C2752][C2753][C2754][C2755]。
- 主机分根补件到达后核实际本机副本的一致性及上述预载次序。9 项观察符合计划。独立模块定义先载入，子进程正确解析原 _boot、Member、loader 三个对象引用并退出 0。仅传引用，未调用真实启动目标或模拟独立权源。未执行真实 Linux 装载器 [C2766][C2767][C2768][C2769][C2770][C2771][C2772][C2773][N01]。

## 4 前提和扫描 [C2777][C2778][C2779]
三组前后分别核对 29、49、67 件，均一致。底单按本段 Codex 记录归一，补列主机清单中的具名软件。扫描十二组命令和本次源码直接调用，未覆盖系统内部及未运行的站点服务。主机请求只解码未执行。文档门按设计读取显式绑定 [C2744][C2777][C2778][C2779]。

```claims
C2701 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_ASSEMBLY_29Q.md | dc1a3ca99df1510bb4f46e10c0ae3f44efb33641c4209ec1e770deaec375e2ee
C2702 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_ASSEMBLY_29Q.txt | e99287d880c67f0daf88fd670ed5f37889dd53e40a9150ad737822e189188af9
C2703 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2706 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2707 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/HANDOFF_LIVE_CL812_29Q.md | 38e32b3a6031b9cd3a58e3f43c6947e0ddc07584bee20665b1a0921d5617c29b
C2708 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/CLAIMS_HANDOFF_LIVE_CL812_29Q.txt | 7f1e12420b103de9a8e3d1e916be6a90c845ff36a78e4da42042670d51498301
C2709 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/PORT_LIVE_Q2.md | e76e36c4f77d0cf640b9c2f0ec7b2b41cb50b779c76c8eae09748d81c388d56c
C2710 | sha | cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C2711 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C2712 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/HANDOFF_HOLDER_29Q.md | 8f291ff997198c0f1bc0b47a423609b2a60d5e402db1a771b172c0eafc324abd
C2713 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/CLAIMS_HANDOFF_HOLDER_29Q.txt | db05ccc909127bf771f42947abe3c67b63f85ae444f94ab8f68742b6d889eb64
C2714 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C2715 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C2716 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C2717 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/INSTALL_READY2.txt | cf91276404edec5d41f250761d0bed3c1319bb1602fceb362ac3041603c66316
C2718 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C2719 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C2720 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C2721 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/linux_q.py | 462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa
C2722 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C2723 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/software_q2.py | a66566fbd7142f1c3d1874293b1a83d44c35efa11565bf978121adde4c17c122
C2724 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/MODULES_Q2.sha256 | 09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f
C2725 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/PORT_Q.txt | 458877904a6f778773413cacb0ae7db44f1df7c256acca3df578a93241e679d1
C2726 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/STOP_CL812_DIAG_29P.md | 4bd65dca1e0716ebf5cb37ef9610cbf3b02f531724540ad380bb379d139f37fc
C2727 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/vault_q3.py | 925078110241562c413796003de544be94003bd25ab25d650e77e38a8cb373c3
C2728 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/check_service.py | b1c0e94495b11dac76b551e67a329674406f3db56544a2c2a7697520dbf12445
C2729 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/PLAN_SERVICE.txt | 44ef06d74c704dd451c2906859f0f5a8a56a4d2ead9593a58a00b6b60adae2fa
C2730 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/pre.txt | fb9fb0f61ac32590c67052ca61f8e48c909998785e13fa444dccc0264f0a390d
C2731 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/post.txt | fb9fb0f61ac32590c67052ca61f8e48c909998785e13fa444dccc0264f0a390d
C2732 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/first.txt | 87326942115509dfa3ce13184b2c2ddacb778920cae4ad77eed0727ef3e6446f
C2733 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2734 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/rc.txt | 13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354
C2735 | sha | cl_mainline_coord_resume_20261226/takeover/records/check_env_12849.txt | 7b0bee5861fe50e06c6e1daa572f68e4fbe9b03863c803cce2281b4585fd7461
C2736 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/live_q2.py | 1f45e916bf3445d1eb1a6bfd776498ee64736e3321c6838f0f25871b428c6a00
C2739 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/REASON_Q3.md | 76a6fe5f6117c625152a99d68fb03763b00aa35fd599ff9cb9f96295dd220698
C2740 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/live_q2_r2.py | 590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d
C2741 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C2742 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/compose_q2_r2.py | e7cc3e1ce9531bb9494f742a2b0d9ca141344db4e5ce90385c1faa4541405ed5
C2743 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/install_only_q2.sh | 4fed8012d7a9539705d4df8e7f13b22a35b2506f299b9bd2954b06991ea86565
C2744 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/MANIFEST_Q2.json | 47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542
C2745 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/bounded_q.py | 12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3
C2746 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/roles_q3.py | 6aa31cd186e28e89b767c08a755f9fb182d19afc2558f559e5bdb2124242a037
C2747 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/spawn_clean.py | ab1562b3f9ad974ebb7d4d4a343f0c552bb25e492ee0e432ceb52a6da31ba556
C2748 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/check_assembly.py | b285049aaeb20e2de6476d7633e559b01b3031fdcf9c1b78c7348108d3216135
C2749 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/PLAN_CROSS.txt | 0faf4e26b3d0e945201ef21ed9fabceb5c5a654ea4e4bee5dffed434347598e8
C2750 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/pre_cross.txt | 7774dcc376f07ca5d1f9dee1852e96098fd12e8e69b65f59170ce54bd851ba6e
C2751 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/post_cross.txt | 7774dcc376f07ca5d1f9dee1852e96098fd12e8e69b65f59170ce54bd851ba6e
C2752 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/cross.txt | 13ee01287fd0a20dd1141320a84e8ad0f7243bec0ba8d152c0523554d0ae8a86
C2753 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/cross_stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2754 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/cross_rc.txt | 13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354
C2755 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/boot.txt | a5338d955b09046ec0b16f3a9625b7955c763aae07dc722e474e6078745f932f
C2756 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/routes_q3.py | de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec
C2757 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/PORT_HOST_Q3.txt | dc213393ad1c680ddebfecedfba3343befcf550cc55e7b5b791c1dfc108a8828
C2758 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/live_q2.py | 590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d
C2759 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C2760 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/MODULES_Q2.sha256 | 09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f
C2761 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C2762 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/bounded_q.py | 12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3
C2763 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/linux_q.py | 462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa
C2764 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/JOINT_CHOICE.txt | 087695219ae56a7184e22169e5b23766c55d03170a030a058d9bf2716c4fc21c
C2765 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/prelude_q3.py | 37975398c884322c07748ccbde76f1360634214200e698f8cd0a50494ee99f39
C2766 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/check_prelude.py | c7d8b71140a048829eebfff317f80c8e6d51928286f9a89ba676440e083c3c11
C2767 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/PLAN_PRELUDE.txt | bab8be29fea68ce9944aa09e613971ada67efd4d79d108a322cfd1f735c1b1e6
C2768 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/pre_load.txt | 6935066ae7cf70d8a80e0e806e4b98536b8aa048c7b8f7ef6de9ef4009f421dd
C2769 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/post_load.txt | 6935066ae7cf70d8a80e0e806e4b98536b8aa048c7b8f7ef6de9ef4009f421dd
C2770 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/load.txt | 561dbade8abf08ef90f0fa61da8d1d01cfe370f349c832ef75923e9aebc6f313
C2771 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/load_stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2772 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/load_rc.txt | 13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354
C2773 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/resolution.txt | ca4a016eae14ab0c7ebb935a6e24ae8b512958f25c788f11eb99566d066b7957
C2774 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/HANDOFF_HOST_29Q3.md | 85ff0816fe7a3cadd4bbf56a72e2385cdd6120afcd073210e7fb5c7c7f28ba71
C2775 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/CLAIMS_HANDOFF_HOST_29Q3.txt | 4ad5ebde3820ce5f607130c5237240e7c7f8cbcda5f4e1b1e0ad6e50651fba68
C2776 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/PORT_INDEPENDENT_Q3.md | 863891165342c1aa949fdcd9f5f9d23f00980e74e33776ad09d72cda7cd35999
C2777 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/ledger_service.txt | c8da5b7c619166e4c7a1f6749484e0abc310e76da0e488e25069a926f54abff3
C2778 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/audit_service.py | ad1d37b4713545f91ce6b9a07ce4a000ca6457f0a9762bba8b57071bc9ccf540
C2779 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/audit_service.txt | 08cbe1030f0b6460de85f2d857deea49b82d57018c137ff62fcf24bbed04f342
N01 | nocode | 离线一致性和引用解析不证明实际安装、同账户有效隔离、撤权或归档已经发生。
```
