# CL1303 · AutoBot 多对象留出 · 一次性无标签全菜单核查的前置核验与汇总 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-15 23:47 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C002][C003][C004]

## 结论与放行边界 [C001]

**可审查程序差异，暂不提交启动。** 这项工作检验输入选择相对同信息修正的额外收益能否被摆放差异解释。H 是历史原输出，O 复原原批，U 统一为单行。固定选择和重选在同一工作量内。无标签只能核验身份、数值、出手与选择，并为点估计偏移给上界，不判符号、区间或方向。[C001][C005][C006][C007][C008]

## 旧权限与实际缺件 [C009][C010]

本机实核旧回执、程序和历史摘要。CL1183 第 12、20–31 行针对当次准备，A49 第 1–10 行是已经完成的一次封存，A27 第 6 行是历史组合清单，均未签这次打开。A42 第 27 行禁列的 sealed 切分始终排除，决策封存包与该切分分开。保管域内读取也须有本轮明确依据。旧签发方、原执行方和桌面日志保管人均不能据其身份推定取得投影权。[C011][C012][C013][C014][C015][C016][C001]

KEYS 绑定 42 项本机可核的既有摘要和程序身份。第 42–44 行的配置指纹不替代实际 YAML 或加载库。缓存头的文件摘要与写账时规范 JSON 摘要不同，依 A25 第 137 行分开核。旧组合只存实际首选轨迹与决策字段，不能还原旧六路分数及可靠赢家编号。旧锚缺一项即在占卡前停，不能把 O→U 称为历史结论敏感性。[C017][C018][C019][C020][C013][C010][C021][C009]

## 原参数与选择先核 [C022]

原 policy 第 19 行调用的是完整校验。原 handoff 第 64–109 行只负责完整字节、布局和身份结构，第 112–128 行还在比对 M1、M2 各三项继承值、N6 的三个参照、N6_1se 七个字段及 P_diff 更新数。共 17 个键，含参照。原 actions 第 124–134 行另核 alpha 和 P_diff 均值与离散参数。仅交 N6 和 S 数组会缺键。副本先在受控域内核原装载器要求的 56 个字段、门、空值、身份和来源，再复制决策必需的 23 项。逐项说明在 FIELDS，不传原底层缓冲区，不执行 M1、M2、N6_1se 或 P_diff。[C023][C024][C025][C026][C022][C021]

原 policy 第 86–107 行先做全部单动作前向才恢复 H。本次 policy 第 87–110 行先核三颗各 4,817 窗、每颗 3,139,908 行，逐动作核槽位身份、历史张量、动作序、首选和原侧件，重建 36 列、S 单换、N6 及所有组合前缀和每臂最终轨迹。单换只在出手时取封存行。经核对 H 全部相等后才进入 GPU 阶段。组装模型输入、O/U 六路变化、首选切换和 U 新键只能留在获准前向内查。自然单行不复现则停。[C027][C028][C029][C030][C023][C019][C031][C018][C032][C033][C034][C035]

## 受限进程与独立复算 [C036]

原 observe 第 48–75 行假定同一进程持有三颗轨迹。现由独立受信父端控制每颗一个进程，三颗无卡前置核验均齐，确认 MTR 释放后才依次给卡。每颗一对受控本地套接字，不反序列化子端对象。父端按授权、种子、独立名单、窗序、版本和五臂顺序收固定二进制块，另核 H 摘要、尾部、进程身份与退出。传输上限为 14,451 × (49 + 12,000 + 32) 字节，约 174.58 MB。只在受控内存短驻，授权、临时计算及汇总均不得另开周期。身份核验、独立签发、保管和故障清收须现场提供，私有摘要链本身不认证发送者。[C037][C029][C038][C039][C036][C040]

同域父端和复算端要独立验证两份同源名单的录制与车日映射，按窗、录制、车日、系统逐层等权。两项对比各三个 k、三颗及均值，每套 24 个上界。复算端从最终坐标及整数见证重新证明每帧向上界，独立展开权重。不证明原网络计算、名单的生成过程或真实评分舍入。自然 O 自选批次缺同伴时该全窗对照不出数，历史 H→U 直接界另核。[C039][C041][C042][C027][C014][C005]

## 申请材料和资源 [C036][C043]

独立副本 runner、transport、fields 和算法调用分解见 CHECKS 与 CHANGE.diff。仅本机静态核验，无导入运行、实机测试或部署。接受器的字段与落位在 SCOPE 和 PHASES，否定条件见 ACCEPT。拟定输出根仅为路径候选，未探测、未新建。必须补实际投影实现、宿主及三颗解释器和加载库、保管者与可核身份、最终树和隔离写端。旧申请以相同证明范围沿用，须把本次程序与部署摘要回填后才可呈签。[C009][C010][C036][C029][C038][C026][C044][C030][C043][C021][C040][C007]

前置三进程同时留存增加主存需求。三份原账与三份缓存按历史字节约 81.40 GB，若共享只读缓存可少约 7.97 GB，另计解压、对象、模型、工作区及内存传递。旧逐颗 48 GiB 不能直接作为三颗并驻的容量承诺。历史可用量是旧时点，未核当前余量。若无需额外打开也不能在授予内存内完成，则先解决驻留方式，不借落盘规避。[C029][C036][C045][C007][C017]

**下一步** 是确认有权在域内办理上述核验的实际保管主体和可交付的最小投影。若已有设施，接入和独审按原约 1.5–3 人日估，跨进程与峰值验证另预留半至一人日。原 9,446,433 对及 U 最多新增 36,729 个动作，20 ms 每原组合批与 10 ms 每单行的假设为约 30.38–30.48 卡时，核验及通信未测。64 卡时仅规划，不另测速。241 GPU0 仍须 MTR 06 实际释放。[C046][C045][C007][C001][C036]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

I00 [C001]　H91 [C002]　H92 [C003]　I03 [C004]　X11 [C005]　V77 [C006]　X16 [C007]　X17 [C008]　K01 [C009]　K02 [C010]　I34 [C011]　A49 [C012]　A27 [C013]　A42 [C014]　H16 [C015]　A54 [C016]　A21 [C017]　A25 [C018]　A31 [C019]　A32 [C020]　K10 [C021]　K19 [C022]　X02 [C023]　I09 [C024]　Q07 [C025]　K06 [C026]　K14 [C027]　K15 [C028]　K04 [C029]　K08 [C030]　G16 [C031]　G17 [C032]　G18 [C033]　A40 [C034]　Q03 [C035]　K03 [C036]　X09 [C037]　K05 [C038]　K16 [C039]　K11 [C040]　K17 [C041]　K18 [C042]　K09 [C043]　K07 [C044]　X07 [C045]　G04 [C046]

```claims
C001 | sha | T5\cl1303_keyan10_mainlines\OWNER_CL1303.txt | 066c8986bc2cbfac6aec2be5a727f1693d5fb8b0066495d6a3d60b4b7284aea9
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1303_keyan10_mainlines\RULINGS_CL1303.tsv | 97c9a4a982fff6e320b2a78f1d05097a2682a1f3a7217abc21f5f896dac1920b
C005 | sha | T5\cl1302_keyan10_preparation\auto\DESIGN_MENU_20261215.md | 852ef12bf08a230d47fa78475145f5cdefe1f5f625a970074cd0099bb85e7288
C006 | sha | T5\cl1302_keyan10_preparation\auto\CLAIMS_DESIGN_MENU_20261215.txt | 94c0d36f781761298df646d85da7c04fdafa4d8d0d7bca5bcb0450d87ac411b9
C007 | sha | T5\cl1302_keyan10_preparation\auto\FORM_CL1302_AUTOBOT_r3.md | d013ea4af9f6dce32c2ac96af8911a98482ce45e6d44426216b49a11305aa03d
C008 | sha | T5\cl1302_keyan10_preparation\auto\CLAIMS_FORM_CL1302_AUTOBOT_r3.txt | 6046b31349de6e8930b5bac67509a67d53a795ada5db039a1829376659db92e8
C009 | sha | T5\cl1303_keyan10_mainlines\auto\SCOPE.tsv | 04ec510aba2446664a6048fce97d574b7bdfa3328eca0e6cfb5297c0f5b60d29
C010 | sha | T5\cl1303_keyan10_mainlines\auto\KEYS.tsv | de5d0239ee48b3d383dc93f170c7d72ee31f5066e4e950d99846b1bed5046d65
C011 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\DISPATCH_CL1183_MULTIOBJ_HELDOUT_LABEL_FREE_PREP.md | 697fc48ce8a478c0bc860790f77d0abc9b285650ad746f1ce9129200b01b0374
C012 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\REPORT_CL999F_APPLY_FORMAL_RUN.md | 81ff46cc8762f8fe03199aff9299feebbbe69e750f99c65ad51e438d3ca61f13
C013 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\P1_END.txt | 3cd607aed54cff24a7f858f5026a9aba8f0aa0d7c67d638ab9870ed400f3da36
C014 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C015 | sha | T5\cl1235_q6_owner_record\OWNER_CL1235.txt | e54b331e8bd5579c1d7c632c65e3ea0a4a926deb00aa54cda355d00fb0d2cc98
C016 | sha | T5\cl1230_cl253_q6_interfaces\SIGN_CL1230_Q6_COUNTS_r4.md | 849c61725e61a191da18fd304ae5487341f9ad1376c011be3fce4e206b3037b1
C017 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\H1_READONLY.txt | 461ab5454ae5dce97a88108256c3767b4a50a973ac4f43c85def8d4a4f89a336
C018 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C019 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_prelabel.py | b0b47e51338bd8196dcba36c3ef74fc972db330b23ba985a00ebb13b62ece4dc
C020 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_common.py | f3d6c0d5fa915f66c881dd671d3697b759a699796f79b26f08870afe7603408b
C021 | sha | T5\cl1303_keyan10_mainlines\auto\derive.py | 27af1fd2696a8dd3ff68994e1a60460503bc105b1a9dfafe27f79c7881ed97d6
C022 | sha | T5\cl1303_keyan10_mainlines\auto\FIELDS.tsv | d7b1fdcc0cabdad8777da47957f71609f91172330f65a1ce029c869b5a03101a
C023 | sha | T5\cl1302_keyan10_preparation\auto\policy.py | e4bd6603fd75806b7d8eb921569522bd844d70c3f05971f5f27556522190c006
C024 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\handoff.py | 0f01d7a8cab65443ca26f3a21c983cc41cce66003dfb0555d9dfbafe802e6978
C025 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\actions.py | 32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4
C026 | sha | T5\cl1303_keyan10_mainlines\auto\fields.py | b4af39b100e2f6f299f7d79439c994c143f9a42d9bf44383213d3af58b3dddfb
C027 | sha | T5\cl1303_keyan10_mainlines\auto\policy.py | 8f3a7604d8345d2278a0f06f4bc7a0030b2018d27ec7c3e7cd35551a1433dfca
C028 | sha | T5\cl1303_keyan10_mainlines\auto\pair.py | a4a650def0c12882662193dbe2a3be4825b5949cd1d566dbc3b62badb6c0eb83
C029 | sha | T5\cl1303_keyan10_mainlines\auto\runner.py | 1658f90a065610c944cf75508712b4afa876037e4dbb4536c08dac0eecffa883
C030 | sha | T5\cl1303_keyan10_mainlines\auto\CHANGE.diff | 0a5249fd423b80cabb7049268eedd18b540f81bd8323c1df4ed73eb9d297f7c9
C031 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\load_heldout.py | 04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300
C032 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C033 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C034 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\cl1005_core.py | 4bd5962d8070742bd8bf9eb389ae7df68d7370163b019cf241fd49084a8abae4
C035 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C036 | sha | T5\cl1303_keyan10_mainlines\auto\PHASES.tsv | 76da354f5489ad7b3bb4d2264c84bb7f2bfcb46f01fbbfc027dd9e62a0940819
C037 | sha | T5\cl1302_keyan10_preparation\auto\observe.py | 40501ad0559324df3a4b06dbffc49338ac490410695a301615d9688716d27148
C038 | sha | T5\cl1303_keyan10_mainlines\auto\transport.py | cebe670acc79207b28861f44d8377cc407ff9a52bea999b66cffff773e43a892
C039 | sha | T5\cl1303_keyan10_mainlines\auto\observe.py | 82685928036edaf8bb99958cb8fcbe4a7bf2743f47861613d1739881e752d015
C040 | sha | T5\cl1303_keyan10_mainlines\auto\CHECKS.tsv | 7ac126514c83a6a531158c9c99058fe3d84fa5ade8f160d95c5c9a40119726b2
C041 | sha | T5\cl1303_keyan10_mainlines\auto\bounds.py | a35e8f4040eea376da33bd30395ca3ca4bbd523c546e5feea96b49ce9103b9d6
C042 | sha | T5\cl1303_keyan10_mainlines\auto\independent.py | 458e1f1f09fd874615bdcde2962932e0b80538e67f71158e1225f5a579ba51f6
C043 | sha | T5\cl1303_keyan10_mainlines\auto\ACCEPT.tsv | f626a06a44d92f08f52e991b0b55802b28286973afa512b3528d555129349012
C044 | sha | T5\cl1303_keyan10_mainlines\auto\prepare.py | 1378240505773a415812c283266702bc0ea2a54343f3546f9a18cad49bb61d72
C045 | sha | T5\cl1302_keyan10_preparation\auto\BUDGET.tsv | cb0b90206310ddbeb940d108ecc04fdab4effa912faef96b73eefbd5bdc4e001
C046 | sha | T5\cl1301_keyan10_mainlines\autobot\SCALE.tsv | 1725728c4b22e67ebc166283ae0563331ae1e3567bf2e485aafdad57cc68b6d0
```
