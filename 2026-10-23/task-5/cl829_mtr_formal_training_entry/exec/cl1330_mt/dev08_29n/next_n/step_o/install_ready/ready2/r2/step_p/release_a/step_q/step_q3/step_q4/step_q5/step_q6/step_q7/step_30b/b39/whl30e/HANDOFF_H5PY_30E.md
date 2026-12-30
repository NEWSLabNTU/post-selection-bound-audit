# P06 版本岗 h5py 官方成品核定与原号交集 [C1010][C1011]
Tier 1 - 来源错配会误验后续环境，原包与原号分开保存，只认静态书证 [C1010][C8300]。
Action: none

**交接结论**　h5py 3.16.0 对应 cp310-cp310-manylinux_2_28_x86_64 的官方轮包与 #12875 已声明的 28 项全部相合。入口一项、元数据两项、扩展二十五项。两侧相对文件名、每项摘要与字节数均相同，未见单侧独有项。可据此接续库的独立发行审核。未根据声明判定实际装载或必需模块集合 [C1022][C1023][C1024][C1025][C1026][C8223][C8224][C1033][C1034][C1035]。

## 0　原派与依据 [C1010][C1011]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。第四版核对纪律。已核本单相邻回执、末行及填时后摘要、版本岗前令、环境岗与本岗上次交接。前令允许库与解释器分开办理，先独立确认发行，再比回原观察。旧软件回读不等于本号的实载，且本次未扩大开发权限。与各项依据未见文件或状态矛盾 [C7012][C7014][C7015][C1012][C1013][C1014][C1015][C1016][C8310][C8311][C8300][C8301][C8308][C8309]。
只向官方索引和其指向的原始文件域各作一次 HTTPS GET。未发送任何本机或站点文件，未安装、导入、执行或解出下载代码，未连接主机或接触研究材料。未用其它开发线实权 [C1010][C1018][C1022][C1037][C1038]。

## 1　独立发行和第一份验收计划 [C1019][C1020]
- 程序 wheel_e.py d200745823043e6e800e8452d3b060a462195d5089cbf99ec99c649d5297f2f2 [C1018]。运行前按 PLAN_WHEEL_E.md d2ec67261867a87dedaa622f51f76142c794ec7a15c26ceb2fcb62fe36a4b7c2 [C1019] 固化三条，用原门核回。底单第 17 项本机退出零，records/wheel_e.txt 第 1 至 93 行含 82 行比较，架构、域名、包摘要和成员长度四项单改均按计划拒绝。未运行下载件 [C1018][C1020][C1021][C1022][C1037][C1038]。
- 台北二〇二六年十二月三十日 11:19:19 至 11:19:33，原发布页 https://pypi.org/pypi/h5py/3.16.0/json ，原件 records/release.json。名称为 h5py-3.16.0-cp310-cp310-manylinux_2_28_x86_64.whl，唯一匹配。文件原链接载于 records/wheel_e.txt 第 42 行与 REFERENCE_E.json。为控制本机路径长度，本批按原字节另存 official.whl。官方标示和实收均为 5065352 字节，SHA-256 8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d [C1024][C1022][C1023][C1026]。
- 先凭发布值核整包，再以归档 RECORD 逐项核 h5py/__init__.py、METADATA、WHEEL 及 h5py 包内扩展，标签相同，构建号空。records/members.tsv 逐行给成员与字节。独立 REFERENCE_E.json 22020d0df36f2d83f8925f6db9c13bf94e3f5208794b930b83f15fccdf277543 [C1026] 于 11:19:33 固定。第 18 项留摘要，之后才在本批第 21 项读取原号回传。未用回传中的成员信息来构造发行基准 [C1018][C1022][C1023][C1024][C1025][C1027][C1028][C1037][C1038]。

## 2　原号对照和第二份验收计划 [C1030][C1031]
- 程序 join_e.py 3248626421288a041a97921fb50c69b1bfdd9a1ef43a2db840cb9d7f24ffb749 [C1029]。运行前按 PLAN_INTERSECTION_E.md 168374e98cee8a7c0fb38362ce2e8c5610a923ef2d2516df4483d61c1b0bea76 [C1030] 固定三条，原门回执通过。底单第 31 项本机退出零。records/join_e.txt 第 1 至 159 行含 155 行比较，含成员换名、错签、长度和标签四项单改拒例。路径参照只由第 1 节和原模板导出 [C1031][C1032][C1033][C1037][C1038][C9813][C8928]。
- 原号台北 10:50:28 至 10:50:30，本机于 11:21:29 对照。只取 #12875 元记录第 1 至 10 行与原输出第 1 行，内退零且绑定原输出，版本目录、轮包标签、构建及成员集合均核回。第 93 至 152 行列交集逐项原值和预期。INTERSECTION_E.json 7990e2082dfca8788804a9914a07f9c039bf5946e15aafae01031ac6d722383e [C1035]。本岗未复取原请求、错误流或成员文件。未将安装后 RECORD 自身摘要与归档内清单自身作等同检验，核定对象为双方明列的软件成员 [C8223][C8224][C1028][C1033][C1038][C8300]。
- ROLES_E.json 800942eb15304bfc1cafb6165662515753f806327c0a9a9f2906923621707508 [C1034] 按 release_q4.build 的原模板生成入口和全部可选扩展的模块名、期望路径及摘要。available 是发行成员目录，required 留空。路径与实址是模板期望，未作站端实测。原统筹可先独核官方原包和成员表。经独立确定必需集合后，才把选定条目交原审核投影的 native，并由独立方绑定原包及投影摘要，按 build_contact7.independent 和 compare 接回。未代作此批准、解释器锁或原进程装载证明 [C4811][C9813][C8928][C8300][C1024][C1026][C1033][C1035]。

## 3　N10 原稿与实际缺项 [C8300][C8301]
已有交接可定位。环境岗 HANDOFF_ID7.md 第 40 至 42 行指向 HANDOFF_N10_LINKS_29Q.md 第 22 至 27 行。已引用的计分入口仍会计分，源流摘要不能替代成表。依目前交接，两张同版 CSV 的原生成稿与格式规则、CL152 生成及 CL168 消费契约仍未定位齐。仅报已查位置，未再追旧稿或研究件 [C8300][C8301][C1016]。

## 4　前提文件与破坏性命令扫描 [C1036][C1037][C1038][C1039]
Codex 自有扫描器 scan_e.py a7fe0633227330877171ad384202630373c201d07fff9253cc816651a4bbfcc3 [C1036]。原样附 records/calls_e.json、records/scan_e.txt 和 records/premises_e.tsv。来源为本线程从本单接入至交集出件的工具输入与当时保存的实际展开命令及新增文件名。共 32 项操作，44 行分类底单，逐项标记第 0 至 3 节、背景或工具。七处壳命令提示均为向新记录输出的 Tee-Object。两次官方 GET 的原始地址、时间和摘要已列，未发现新服务器命令 [C1022][C1037][C1038][C1039]。
尾项补列扫描器和底单本身、本交接、相邻 CLAIMS 及 records/handoff_e.txt、原门和摘要核回。门依自身设计读取所列绑定件。未逐项追踪系统、标准库、网络栈或文证门内部访问。无本单应收却缺失的库角色原件。尚未证明的必需集合、进程装载和 N10 缺项不作不存在认定，未搜索额外目录 [C05][C1017][C1036][C1037][C1038][C1039][C8300]。

SUPERSEDED-OK gate_all.py 第七版既定本机文证门 [C05]。
SUPERSEDED-OK DIRECT_30E.md 本单仅第一项的版本岗 [C1010]。
SUPERSEDED-OK CLAIMS_DIRECT_30E.txt 本单相邻回执 [C1011]。
SUPERSEDED-OK ticket_e.py 第七版原文证工具入口 [C1017]。
SUPERSEDED-OK release.json 本次 PyPI 官方发布原页 [C1023]。
SUPERSEDED-OK official.whl 发布原字节，仅按摘要绑定不加载 [C1024]。
SUPERSEDED-OK members.tsv 由轮包独立生成的成员表 [C1025]。
SUPERSEDED-OK REFERENCE_E.json 本次已独立固定的发行参照 [C1026]。
SUPERSEDED-OK frame_e.txt 只用于观察格式，不作发布依据 [C1028]。
SUPERSEDED-OK build_contact7.py 先前同岗指定原接口，只读源码 [C4811]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单沿用第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本单第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 既有分工 [C7014]。
SUPERSEDED-OK owner_primary29h.json 原行政界限 [C7015]。
SUPERSEDED-OK stdout.txt 本批只取原号软件声明，不追成员路径 [C8223]。
SUPERSEDED-OK meta.json 只核本号元信息 [C8224]。
SUPERSEDED-OK HANDOFF_ID7.md 同版构建接点和已查位置 [C8300]。
SUPERSEDED-OK CLAIMS_HANDOFF_ID7.txt 原环境岗交接回执 [C8301]。
SUPERSEDED-OK HANDOFF_PREOPEN_30B.md 本岗开发入口现行依据 [C8308]。
SUPERSEDED-OK CLAIMS_HANDOFF_PREOPEN_30B.txt 开发入口相邻回执 [C8309]。
SUPERSEDED-OK P06_CLOSURE_29Q7.md 前令版本岗范围 [C8310]。
SUPERSEDED-OK CLAIMS_P06_CLOSURE_29Q7.txt 前令相邻回执 [C8311]。
SUPERSEDED-OK CURRENT_O_NUMPY.in.json 原通用环境和待补字段模板 [C8928]。
SUPERSEDED-OK release_q4.py 原发行与导入核对接口 [C9813]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C1010 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DIRECT_30E.md | a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7
C1011 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DIRECT_30E.txt | 40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d
C1012 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\intake_30e.py | 4eca8f7d315335b497b4d26751ada581c88b3fe532aa305da92ae81edd883257
C1013 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\intake_30e.txt | 9c3148d10c084da81af8935798c586ea74aa12acfbf6850de64bd6ff443e6996
C1014 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\basis_e.py | 79cffd37b29607db4d5dfd9ec02d1da819e121fb18c23ce06e93ff20c22b82fd
C1015 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\scope_e.txt | 90ed5ea6fc1d64561b6467c411d72d4b2d37ae904947183923e0b9662a53b89f
C1016 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\basis_e.txt | f3073a2d9f7b081aa67b0c959f5f296736ae48569030bfb8839b54fc3d894e68
C1017 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\ticket_e.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C1018 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\wheel_e.py | d200745823043e6e800e8452d3b060a462195d5089cbf99ec99c649d5297f2f2
C1019 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\PLAN_WHEEL_E.md | d2ec67261867a87dedaa622f51f76142c794ec7a15c26ceb2fcb62fe36a4b7c2
C1020 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\CLAIMS_PLAN_WHEEL_E.txt | d3ae35cf88c962ffd4161be4c9b27bdb7a816f29b16f5174365b5ab9f8112eae
C1021 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\gate_wheel_e.txt | bd638431bd3826c971d9fcbc83dfef4416622ff0c52cc76d42e7a8a3d571218a
C1022 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\wheel_e.txt | 535cd3e8b4d923e9ea782a3af0628828100c87b80a9c44ba40b4bf96fcd7e651
C1023 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\release.json | acf09e71f9b25db02081a260399e4e9020da7bec56d291d1f597d01b52f4b760
C1024 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\official.whl | 8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d
C1025 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\members.tsv | b9dd95ec330d9ad2fcfa1b566fce09079f6cd04318830960b49c366a8aedbcb5
C1026 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\REFERENCE_E.json | 22020d0df36f2d83f8925f6db9c13bf94e3f5208794b930b83f15fccdf277543
C1027 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\frame_e.py | f017e1688ff43060f500b1daa74473a667e637452264ae2a9d39267398f5f293
C1028 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\frame_e.txt | 719a91fee19243922617f22039160f2aec4526b6cc90fdb3ad377e3dbc80e76a
C1029 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\join_e.py | 3248626421288a041a97921fb50c69b1bfdd9a1ef43a2db840cb9d7f24ffb749
C1030 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\PLAN_INTERSECTION_E.md | 168374e98cee8a7c0fb38362ce2e8c5610a923ef2d2516df4483d61c1b0bea76
C1031 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\CLAIMS_PLAN_INTERSECTION_E.txt | 28592d5b94917a135d1cb58cb7f2d71900c80e3558e6beef640e9829956a14b7
C1032 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\gate_join_e.txt | 1b17bc05fac79be1bc5c6d1c07ecd37ddf164d5616e57a03fc6fc34c2d5c558f
C1033 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\join_e.txt | 1f28fc33e0a5ccc93c3afb223a7dc16d313dbfdc02d30fa979a0139ec62fd1d7
C1034 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\ROLES_E.json | 800942eb15304bfc1cafb6165662515753f806327c0a9a9f2906923621707508
C1035 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\INTERSECTION_E.json | 7990e2082dfca8788804a9914a07f9c039bf5946e15aafae01031ac6d722383e
C1036 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\scan_e.py | a7fe0633227330877171ad384202630373c201d07fff9253cc816651a4bbfcc3
C1037 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\calls_e.json | 1ce214c5c3695c338f7a090b24dfc5bc44ef9b623f261d11b299411777acbc76
C1038 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\scan_e.txt | 088a3bc8014b9dc56dcea8355ff6f17beb42c7f0a2e5c2cb627addac04ccae8f
C1039 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\records\premises_e.tsv | 5be38f475aeea00fcbed344ea275bccfe7a07e7da368d9bba16761f7f8c6b38f
C4811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C8223 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\stdout.txt | f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e
C8224 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\meta.json | 0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0
C8300 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65
C8301 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\CLAIMS_HANDOFF_ID7.txt | 989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d
C8308 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\HANDOFF_PREOPEN_30B.md | feffcd9646887406f4253fd4bcbc767a1e5917967ea617e27780b14c5ddcfd3f
C8309 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\CLAIMS_HANDOFF_PREOPEN_30B.txt | 3fb918ac6e22153d6cc63110f5ffc9836256e6c1d8fb3a7c4a82e1a80161e092
C8310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf
C8311 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CLOSURE_29Q7.txt | 3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d
C8928 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\CURRENT_O_NUMPY.in.json | a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf
C9813 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c
```
