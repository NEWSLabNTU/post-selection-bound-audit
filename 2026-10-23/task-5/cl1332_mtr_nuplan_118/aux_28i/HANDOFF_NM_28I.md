# 28I　MTR nuPlan 开发补证与 N10 本机交接 [C3111][C3200]

Tier 1 - 误把普通账本或构建记录列成噪声或范围签收会错报覆盖。保留原件，按颗与原交付逐项核回 [C4][C3111]。
Action: none
台北 2026-12-28 22:29。118 原岗只用点名的本机行政文证、方法计划和虚构字段，新增文件限 aux_28i。交统筹核文证与接口。没有现场、真实研究输入、评分或外部开支，原停点不变 [C3111][C3100][C2][C3250][C3254]。

**本轮可接收**　N10 的六组本机校验已按计划完成，A04 新增原构建交付定位 [C3236][C3214]。07 与 08 的噪声专有发令和签收在本岗材料中各自缺证，三颗的噪声评分及影响量均不能据此登记为已收 [C3233][C3236][C3214][C3227][C4]。

## 0　派发和首拒处置 [C3114][C3229][C3262]

采用第 07 版 research-core 和 research-analysis，摘要见本岗第零步记录第 28、30 行。原派发及旁证、前次核收及旁证、总表、原答与 v4 共七件核符，另核本岗 28D 和 28H 两对原文证及原口径。原交付只证明其声明范围，未发现与本格派发理由冲突的文件 [C27][C1800][C3111][C3112][C3113][C3114][C2][C3][C4][C3100][C3210][C3211][C3212][C3213]。

首稿表头第 13 行缺同行出处，原回执第 25–27 行只报这一处，保留首拒。引证补单第 8 行核对了本岗权限，第二次第零步七件核符。新计划只补该行原标签和同步助手引用。助手只改第 8、9 行的计划及回执文件名。反向还原到首次填时前草稿摘要相同，首跑记录此前未占用，方法、手例和判据未变 [C3200][C3201][C3202][C3203][C3228][C3229][C3230][C3231][C3232][C3237][C3262]。

## 1　N08、N09 分颗查证 [C3260][C4]

本次新增核对限八处直接行政名目、两个方法目录的直接标题、两份原账本报告旁证中发令相关的引用名、构建文证与方法计划。范围与筛选式见 C3220、C3222，未按引用打开原账、日志或结果。名称检索只定位原岗可能持有的凭证，不能排除其他名称或未交本岗的材料 [C3220][C3221][C3222][C3223][C3224][C3225][C3226][C3227]。

- **N08 对应 07**。118 原账报告旁证第 5 行 C02 指向 DISPATCH_MTR_NUPLAN_118_20261222.md。仅凭此项及账本收尾无法核到独立噪声生产令或签收。专有签发人、经手人和交接号未知。下一件是该颗噪声专用令和相应生产终态、逐件回读与范围清单 [C3216][C3277][C3223][C3225][C4]。
- **N09 对应 08**。118 原账报告旁证第 4 行 C01 指向 RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md，第 48、49 行标出正式和证书。没有据此把普通账或查因当作噪声发令、验收。专有签发人、经手人和交接号未知。独立接该颗专用令及同批覆盖、终态和逐件签收。无须等 07，原槽序和装批停点照旧 [C3217][C3278][C3225][C3227][C2][C4]。
- 两颗都由 MTR 开发 118 原岗对接各自原生产凭证。补件先区分适用颗、批次、权重、输入、主视图、原序与抽次顺序、各件覆盖，再按同颗原零幅判定核回。未核到的工作保持未知，未用零命中推断未做 [C4][C3260][C3115][C3227][C3116]。

## 2　N10 本机接收校验 [C3233][C3234][C3235][C3236]

- 入口 nm10_i.py 第 145 行 review_nm10 每次只收一颗和一项用途。登记和生产令对应同一清单。各件按登记名核批次与覆盖，原序、噪声序分别绑定。到达顺序可不同。主账只作比较参照，保留的主账、证书和查因标识不可充作噪声凭据 [C3116][C3269][C3233][C3236]。
- 零幅 N2 对 V，N1 对 R。只核同颗原判与对应原件的身份，未重算阈值或扩展到没有登记的判据。原判不通过留停点，缺判留待补。每颗另核专用许可、所准用途和对应正幅清单，终收再验交付身份。评分与影响量分辨，缺许可、缺回执分报 [C3115][C3267][C3268][C3271][C3272][C3273][C3236]。
- 总表 N07 只证明 06 前向的两件零幅与四件正幅。07、08 的清单由各自登记给出，手例特意用不同长度。真实三颗还需分别核适用登记、同批原件、噪声评分许可与该用途的独立回执。07 和 08 还缺第一节两对生产原据。MTR 开发评分岗可接收行政校验接口，现无评分放行 [C4][C3115][C3215][C3233][C3235][C3260]。
- 修订计划和回执先核符，原手例首次运行退出 0。记录第 7–20 行核适用，21–30 行核生产，31–46 行核覆盖，47–57 行核双门，58–66 行核主账隔离，67–79 行核许可和终收，80–87 行单列两颗缺证及串颗。第 88–97 行汇总六组 81 例，7 例仅收结构，74 例按各自缺件、越界或停点分流。每例均核输入未改且无执行权。四份绑定件前后摘要相同 [C3233][C3234][C3235][C3236][C3254][C3270][C3274][C3275][C3276]。
- 该接口不读取文件，不鉴定实际签发人，不从件数计算真实覆盖。输入是外部独立核过的标识投影，完整性仍须由出具方证明。手例无实际令、原签名或研究量 [C3116][C3233][C3235][C3111]。

## 3　A04 构建端证据和接收缺口 [C3261][C3210][C3212][C3214]

- **可补入构建端出处**　原 CL1017 第 20 节交付第 6 行登记出具方 CL829、收件方科研（7）[C3227]。第 20 行记逐窗成员对已验收的窗口缓存，第 22 行记窗口次序、清单摘要及程序与登记相符。第 33 行的 C11 是逐窗清单及每窗双摘要入口。第 36 行的构建程序标识与本岗 28D 的 C6010 对应。只引用原文证，未下追原件 [C3214][C3263][C3264][C3265][C3266][C3225][C3227][C3279][C3210]。
- **仍缺同源签收**　两份 118 账本文证的显式摘要没有直接命中构建稿第 33 行所引摘要。这个比较不判断两端实物是否相同。需 118 评测原岗补该清单到实际同批全选主视图的原序对应，不能用动作调度序或另一种排序代替 [C3227][C3216][C3217][C3210][C3212]。
- **另缺逐项依据**　原构建与历史缓存保管岗需给同键的纯历史来源、双摘要、掩码、录制与车日、锚速来源和缺失。原域需给截断前的有效完整池、原槽与槽外身份、实际合法替换与紧排后同键见证。成员相合本身不能证明全池、原序到岗或逐窗资格。缺资格仍记未知。未复跑 28H 适配或挪用其他格的计数 [C3210][C3211][C3212][C3213][C2][C4][C3261]。

## 4　前提、扫描和工具留证 [C1800][C3250][C3254]

- 逐项前提、背景、工具见 C3254。Codex 本会话从 28I 派发到扫描时点的工具输入原样扫描见 C3250。第 54 行命中的是创建扫描器的词表和说明，65 次调用中仅此一笔命中。后续仅本机回读、底单及文证收尾。未扫描工具内部或其他会话，无服务器动作或读数。缺证项见第 1–3 节。本机手例无缺输入 [C3249][C3250][C3254][C1800][C3236]。
- C3250 第 127 行记录助手曾猜测的文件名，实际独占落件为 records/scan_v4_i.txt。第 130 行的未执行说明仅指首拒时点。续办后的执行状态以补单和 C3236 为准 [C3200][C3236][C3250][C3251][C3252][C3254]。
- v4 E 单列。旧交接展示缓存未装入，补同两件普通文稿后按原范围展示。编辑器反引号误闭合，尚未写出脚本，另稿只将正则字符写成同义转义。手例首跑前另留类型检查草稿差异。首次输出、诊断及差异分别见下列记录 [C3238][C3239][C3240][C3241][C3242][C3243][C3244][C3245][C3118]。
- 扫描器长行触发解析错误，原字节经完整解码有效。角色表另名分行转义后扫描退出 0。读回助手按入口名取错输出名，已只按写入语句取回同一份记录，未重扫。首错、诊断和差异见 C3246 至 C3253，实际落名以 C3252 和原写入语句为准 [C3246][C3247][C3248][C3249][C3250][C3251][C3252][C3253]。

SUPERSEDED-OK AUX_BOARD_20261228_r11.html 只用 28I 点名的开工基线 [C4][C3111]。
SUPERSEDED-OK PLAN_NM10_28I.md 只说明首拒和修订范围，验收用 r2 [C3200][C3202][C3233]。
SUPERSEDED-OK CLAIMS_PLAN_NM10_28I.txt 只作首拒旁证 [C3203][C3234]。
SUPERSEDED-OK nm10_cases_i.py 只作两处计划文件名的原版差异依据 [C3117][C3232][C3235]。

```claims
C3111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_28I.md | 545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7
C3112 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_28I.txt | 6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c
C4 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r11.html | 42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3113 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\step0_i.py | b7369d5b7df1dd6bacb16186a9e59cb0c49a78680558f14408c4c071c13b6111
C3114 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\step0_i.txt | a20bdb38360c3b5aa49a3d23ab32eaef36f6cb12fea5fc135e36acf95862bb10
C3115 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\ACCEPTANCE_PLAN_NOISE.md | 103e8fe8dc8fd0620f4786f42d0b1388071e790a05157d183ed9c24c6c590498
C3116 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9
C3117 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_cases_i.py | 7a978cde853e24cf568dc2d764c363515cec2a1c2cf6781a33c143edb4951f5f
C3118 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\cases_design_i.txt | 6246d468c32eae48400ee581d68c3f71b77e591a2fd37994d29a06a35b4c8955
C3200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_28I_CITATIONS_ONLY.md | 611f5782336294b54941cc6f7b8ea7cce982d8dcf1ff33e5ad7dadbd21d04693
C3201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_28I_CITATIONS_ONLY.txt | 0d3021432699dc0a3e85ee2ca7abc6d5f3a31ef2bf562a852070d8055abc71ab
C3202 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\PLAN_NM10_28I.md | 354d5ed58930e307352fee08fafc5b6d12f0eae6ae8d41f44024bf8c2ae8485c
C3203 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\CLAIMS_PLAN_NM10_28I.txt | 642c7e9208e3deae7311c6d81fc0c4756ae35b3430c0fb3a80f407278863aa17
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28H_r2.md | e387d046e643b515263bd5f7622bf96a6e66f66ab7a11a8e4fcb46eff3a6a899
C3 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AUX_28H_r2.txt | ea42cc7232e3e47aa08c3c6d1a2e7a554d946a6d51f19ed463fc371c7291db50
C3100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_28i.json | 86636aace6cd0e95c5e64c4581c778e8724eac8490e4b810dfcf2b29fa299311
C3210 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\HANDOFF_NM_A04_28D.md | ccc84ef1a9a05135eec8bc3f0b27d7c0c3c50124b83084bda1e4ea4052a14577
C3211 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\CLAIMS_HANDOFF_NM_A04_28D.txt | a3b9052fd12fb93e278e7d049b87108ac01b8ddba951bd6b8b8164b7a0a1e078
C3212 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\HANDOFF_NM_A04_28H.md | 657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f
C3213 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\CLAIMS_HANDOFF_NM_A04_28H.txt | f192fd39d606b3aadb1eb6fe98d47084a9f6e61fa8b51bbe42cc7c06dc54f630
C3214 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | cad55aac5b562b58c556d9511e1d203d6f31f3332a1fab269042aa7a28c5d2ab
C3215 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\ACCEPTANCE_PLAN_SCORING.md | c425496af41111d8c5a08c2ede6ce1ecf54abf6527943044ebfae8ec057aa468
C3216 | sha | T5\cl1332_mtr_nuplan_118\exec\CLAIMS_REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.txt | 538970b31abe55dd58ab5c8461a279bc3e2f68ec9ccd59e43abfe3ecf80f47b7
C3217 | sha | T5\cl1332_mtr_nuplan_118\exec\CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt | b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8
C3220 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\title_i.py | be509d2999e9961b5409bbce4e2464d2e932ff42ed68a97c7829b531131a4d09
C3221 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\title_i.txt | ad93ec99486f8e2926b5f1e553fb98d91a664f2979ac57ef173c6ec9759f1cdd
C3222 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\admin_i.py | d520230510d6533afe465cfe20ba3b657b84878dde798c06638a1075ed36e81e
C3223 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\admin_i.txt | 33e3d7317edd9e238a1b87bc778c58f1fd91487686ab9bce7d1f3064e78cc3a7
C3224 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\sources_i_02.py | 1f514403cdd028e2690f337419818f92accf11503c9a1318219c6ed874c70901
C3225 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\sources_i.txt | e64092f1c2a7c5eaa61b073a8656e76c0547d261a5e37e68e913a0cffdbf2ba6
C3226 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\binding_i.py | 4fd8d4631053fe69ce1a01f29632333f732a26ad01565c3cfc3291d5124ed04e
C3227 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\binding_i.txt | ed188149d3b39a7a4484e435a2823ea8504b7366e6672424410181ab118752b7
C3228 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\step0_citations_i.py | 012c81dcc20906208ff2f85d681a3cbe8f07c21f2ffe8237e372fc2e2d550f1e
C3229 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\step0_citations_i.txt | 0a801693f6f553198aa8d6dbe36e6944f9f9f7cf7b6f043375b96753f725148d
C3230 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\revision_i.txt | d1b1a95ceefcc05f14ce138de29f3a22ed2f3e83a0228e995ce8f6d71a321ea1
C3231 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\diff_citations_i.py | bd4c960df5666b9cc46f3b26893821eadd51b7fedabe4b4c7873470bde71a888
C3232 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\diff_citations_i.txt | 3f36bff6b579420cc59bc8d3f552f8df1339511844f0fbf7fd10fe8321e128f3
C3233 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\PLAN_NM10_28I_r2.md | 23ec2f33beff14a81835760a43124b45a1d1ef53073156c0e5813eed39906f4d
C3234 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\CLAIMS_PLAN_NM10_28I_r2.txt | cb6bc4ee05266fb8790753926982b076ae24547adaf8d22f80db35667969d1d3
C3235 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_cases_i_r2.py | 732dc251196d3d1d66ff0fd7e3d5d21fb5d84edd54874a0f127eb36c4e26c484
C3236 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\accept_i.txt | dabfd5633fe072695fee6df976a0ca4b04499aa7cdf9f146d89c9681964c4d16
C3237 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\first_gate_stdout_i.txt | aca11ec20371a6793ebed56a3455d53ccb498e77608fb469726253cccd7324d8
C3238 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\display_01.txt | 41cd87b8d96fe594f53dc4f85aa3c309a8b522881fe538396af63825fbd98cf9
C3239 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\display_diag.txt | 8af8295b4061196c9f90aa98db6844f2b394cb4139dd61b3fb7b5aec35971681
C3240 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\display_note.txt | 80dc015a3c9620d1efa747bb8e0b206d21325244911bc673d70112efae218042
C3241 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\display_02.txt | e72adf6962190f9843d3c64b494262ef82d5a80488a7fe5144dd3b175010c99a
C3242 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\edit_note_i.txt | a1e61ae97e824a68340a2f773dc49fd24a2ad2de00bd99626060fe4b4cc9261c
C3243 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\edit_diag_i.txt | 9b2308c005a50d379cc770d96079df9d6a2de2fd2ace3e426f72abae8d2c6d55
C3244 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\edit_i.diff | b2226ed279fa693c610f614225f16d0680b6c0091616ddb65201451d479d4b62
C3245 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\edit_recover_i.txt | e4ba19537c2ad97785e39fbbc2030e3ccb1126b03a623c034ed6838405a561cb
C3246 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\scan_v4_i_stderr.txt | d260585cac7c5bb1b567ae8ef5b28075f990a7ce92f5c486f79c7892b0e99f1b
C3247 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\scan_encoding_diag.txt | b743e0a00c6333ec22fcf19951a19855b51b4308845fc8489755054b11981cb8
C3248 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\scan_repair_note_i.txt | d57eb665966e84fc92525a7306ebd27b72386a6b3b351fee3a069d699dfdb6a2
C3249 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\scan_v4_i_02.py | 98abf3430b2e9cc485b070a20b46af7ee70bfcdeadde63df23baca397e6d94ba
C3250 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\scan_v4_i.txt | ef645133dc5dfa4e34e2580598fe0951a6de7f332d8cb2542a76d0d4fa8297a8
C3251 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\scan_readback_err_i.txt | 9cbb03c09c8518184e0ca5ddddf09b80852dffb7566c1ebb653aaa74fec2eb14
C3252 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\scan_reader_i.txt | 78027c72c20d68a654fef4f8f77bcd9a50a8337aa175874e21664207d92a7656
C3253 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\scan_reader_i.js | dde0066496c54116423ab9bf590da56a2d0a4ce7a3ba9e2221cf416143586c10
C3254 | sha | T5\cl1332_mtr_nuplan_118\aux_28i\records\roles_i.tsv | 79f8d683e0137080e5286e724f21127f0b828f302d3294f506dac09c9d21b0df
C3260 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_28I.md | 11 | contains "各自追噪声专有发令和签收"
C3261 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_28I.md | 12 | contains "已有适配不重复"
C3262 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_28I_CITATIONS_ONLY.md | 8 | contains "只给计划第 13 行表头补原对应引证"
C3263 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | 20 | contains "每窗成员"
C3264 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | 22 | contains "窗口次序、清单摘要"
C3265 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | 33 | contains "每窗两个文件的摘要"
C3266 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | 36 | contains "build_dev_inputs.py"
C3267 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\ACCEPTANCE_PLAN_NOISE.md | 13 | contains "零幅 N2 等于正式账本"
C3268 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\ACCEPTANCE_PLAN_NOISE.md | 14 | contains "登记的 R 门"
C3269 | line | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 145 | contains "def review_nm10("
C3270 | line | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 121 | contains "return False"
C3271 | line | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 234 | contains "g.rule != GATES[zeros[g.item]]"
C3272 | line | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 243 | contains "PENDING_NOISE_PERMIT"
C3273 | line | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_i.py | 254 | contains "PENDING_SCORE_RECEIPT"
C3274 | line | T5\cl1332_mtr_nuplan_118\aux_28i\nm10_cases_i_r2.py | 69 | contains "v.may_execute is False"
C3275 | line | T5\cl1332_mtr_nuplan_118\aux_28i\records\accept_i.txt | 96 | contains "total 81 non-accepting 74 PC-only"
C3276 | line | T5\cl1332_mtr_nuplan_118\aux_28i\records\accept_i.txt | 97 | contains "RESULT: PASS"
C3277 | line | T5\cl1332_mtr_nuplan_118\aux_28i\records\binding_i.txt | 27 | contains "DISPATCH_MTR_NUPLAN_118_20261222.md"
C3278 | line | T5\cl1332_mtr_nuplan_118\aux_28i\records\binding_i.txt | 30 | contains "RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md"
C3279 | line | T5\cl1332_mtr_nuplan_118\aux_28i\records\binding_i.txt | 20 | contains "build same explicit program pin as 28D"
```
