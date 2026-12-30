# 241 MTR WOMD　原发件行政证据与中途独立确认 [C3400][C3401]

Tier 1 - 仅限本机。原发件全摘要与实发身份尚未接上。独立确认已有本机受理接口及自造验收，未取得实际独立对照和部署身份 [C3252][C3253][C3314][C3315][C3400][C3433][C3438][C3442]。
Action: none
第 07 版及核对纪律 v4。原拒及已用实次保持。没有接站、实发、重开任何原交接样本、空白、主表、借菜单、研究输入、标签、工作流旧会话或混合实录 [C27][C1800][C3400][C3446][C3447][C3448]。

## 一　第零步 [C3400][C3401][C3402][C3403]
1. 先核同目录回执存在、末行通过、填时正本摘要及两件实摘要，均相符。核对派发理由，前次已核三份脚本确实都传同一批根下的一层 run，现有原证只到程序文本。前台的受理和批间确认有单独原证，能与发出身份分开核。未见反驳这两项理由的证据。未复查三份原发件、重复登记、重跑目录或接入验收。原门只用来核本次文证 [C3188][C3189][C3252][C3253][C3314][C3315][C3403][C3444][C3446]。

## 二　实际发出仍缺哪一环 [C3404][C3405][C3428][C3429][C3432][C3433][C3441][C3442]
2. 新查原 first_read_pre06 的 records 与 records/site 各一级名称，分别见到七十二和四十八项，目录清点不读内容。另取原层行政封面与程序的题名。只处理点名类别。原用途核对限三份既有前提底单和八份本机工具输出。记录与定位见本目录 records/locate_issuance28.txt、index_dispatch_source28.txt [C3404][C3405][C3406][C3407][C3408][C3409][C3411][C3420][C3421][C3422][C3423][C3424][C3425][C3426][C3427][C3428][C3429]。
- DESIGN_ORDER_2.txt 与 FILL_LOCK_20261225.txt 仅见名称。八份输出及下述程序、封面均未给出可独立证明这两件纯行政用途的依据，因此两件未开、未取摘要。b02.txt 和其他混合记录只到获准的一级名称，不开、不取摘要、不看首尾。未查混存正文，不据此推断其内容 [C3400][C3405][C3429][C3433][C3442]。
- 新看原发件软件 make_sign.py 第 7 至 11、36 行，核的是传入文件及其文书约束，没有原发件选择记录。follow.py 第 1、20 行的 b01 用于配套预取及进程识别，不能还原 b02 发送。两份程序只静读。第二版交付确认封面末行通过并绑定派发所指的原交付。两版封面均在第 28 行出现 run.sh、第 47 行出现 b01，都不能由此认定发出者、实际调用或空白角色 [C3420][C3425][C3429][C3432][C3433][C3434][C3435][C3436][C3441][C3442]。
- 对两份程序和两份行政确认封面，按前次原件的三个完整请求摘要分别定位，十二处组合均未命中，四件也均未检得 b02。早版封面只作历史范围说明，未把其正文或结果引入。未从相近名称、目录、压缩包或局部摘要推定实际身份。此次仅能断定这些来源不能接全，没有认定其他证据不存在 [C3252][C3432][C3433][C3439][C3440][C3441][C3442]。
- **最短接点**　原 pre06 的 241 端 b02 发出岗是待接出方。最后能定位到的本机原发件为其 site241 内三份 b02_run 脚本，见上次交班第二节及原比对记录。确认封面锚定的是原交付。个人身份、实际出站号、采用的整件和实际装载没有由这四件独立证明。请统筹向原发出或签发人索取一份既存纯管理凭据，能在同一次签发下指明原号、所发整件全长和完整摘要、实际启动目录、对应批号及两角色。再由原发布或保管登记者将部署清单、实际解析的生成位置和两角色交接位置核到该次。原最小请求仍是 records/admin_contract28.json，未发出。此处无需新增科学裁定，未以旧号补证 [C3231][C3252][C3314][C3400][C3433][C3440][C3442][C3447]。

## 三　独立确认与原验收计划 [C3226][C3227][C3228][C3229][C3230][C3241][C3314][C3315][C3437][C3438]
3. 这里只补执掌与定位，没有新的程序动作或验收。两个版本分列。原接点在 RELAY_AND_PATH_28 第四节。新版 speed_root_pc_1228 的变更范围见 ROOT_VERSION_HANDOFF_28 第三节及差异。原接点的正反例沿用，未把它记为新版现场通过 [C3226][C3252][C3314][C3328][C3329][C3330][C3400][C3438]。
- 出具方为独立复核方，使用独立登记与自身预先留存的期望。受托通道在 admission28.py 第 35、49、90、106 至 114 行绑定批次、原例、行政投影、历史和前批回执。front28.py 第 112 至 115 行只向独立方索取对照。不能从当次待验摘要填出独立期望，工作端不得兼任出具方 [C3327][C3328][C3438]。
- 核验方为受托主管和独立 Peer。AdmissionDesk 第 126 至 134 行、Office 第 25 至 47 行和 Peer 第 42 至 57 行分别核位置、先后与独立引用。工作端 Holder 第 152 至 165、196 至 210 行沿相同缓冲和前批凭据，核回函匹配才继续。已取管理件不再读第二次。缺独立凭据或回函不符不得进入下一批 [C3320][C3321][C3322][C3327][C3328][C3438]。
- 原事前计划 PLAN_INGRESS_28.md 和同目录回执均留存。检查脚本 records/check_ingress28.py 1f02f89766b7a3c056934be40e80ed107fec578d38244f4b105b1673a2d1df8f 。来源、单字段反例及原预期按原计划逐项保留。原始输出 records/check_ingress28.txt 第 27、36、45、55 行对应四例。正例两次确认，空白九份自造管理消息各一次。仅换独立登记或所属目录的两例均在消费前拒绝，分别为 archive-identity 与 not-handed。仅换前批回执一例按原预期在九件各一次后拒绝 reference-history。三个反例均只有前批获认，均未进入正式。分权模拟未证明真实独立部署或数值来源 [C3227][C3228][C3229][C3230][C3241][C3314][C3315]。

## 四　辅助工具首错 [C1800][C3412][C3413][C3414][C3415][C3416][C3417]
4. 用途索引工具首跑退出一，原输出 records/purpose_index28.txt 第 70 至 80 行。编辑时把第八份既有工具输出也拼到了续办目录。原值见 purpose_raw28.txt 和 purpose_invocation_raw28.txt。前者列本目录同名项为空，后者仅取本会话工具元数据。第 35103、35137、35143 行为生成时的原目录，第 35444 行才更换工作目录。未读其他会话 [C3412][C3413][C3414][C3415][C3416][C3417]。
先存 purpose_reason28.txt，按 E 条另名修复。只把第 52 行的 scope_front28.txt 定位恢复为生成时原址。逐行差异见 purpose_change28.diff。还原后与首稿摘要相同。原第八份摘要及三份底单、八份自有工具输出和比较项未变。index_dispatch_source28.py 运行一次退出零。无验收程序、研究输入、实办用次或预期改动。names_issuance28.py 是未运行的草稿，首查采用单独定址的 locate_issuance28.py [C3404][C3405][C3410][C3418][C3419][C3427][C3428][C3429][C3430][C3431]。

## 五　前提文件与破坏性命令扫描 [C3445][C3446][C3447][C3448]
5. 本机自有 Codex 会话第 36661 至 37010 行，共四十九条工具输入。附原始 records/scan_issuance28.txt、calls_issuance28.jsonl、premises_issuance28.tsv。第 36709、37001 行的 SSH 出现在前件交班和本件扫描说明中，第 36907 行的写入方法名为源码检索词。无服务器命令、读数、实际联机或新原口日志。底单逐项列出前提与陈述号、背景及工具。第 4 节的错误拼接处另列，非应交缺件。实际发出凭证尚未证得，未知其具体文件名，未给出缺失断言 [C3415][C3417][C3432][C3445][C3446][C3447][C3448]。
词法扫描不展开外壳变量、V8 助手、程序内部文件调用和截点后动作。已由原工具、输出及底单补列。截点后只读回本机摘要、编制本件并以原文证工具核验本件和相邻凭据。文证门按其规则核绑定件。原计划与验收未重跑，原受理边界不变 [C3012][C3015][C3400][C3445][C3446][C3447][C3448]。

```claims
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3012 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\document28.py | 42be6fd97cae783dac21841f0528b6b9afcced8f1e3f6c86bd257be0b1affa42
C3015 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C3188 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CUSTODY_AND_ROOT_CONTINUE_20261228.md | 20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b
C3189 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CUSTODY_AND_ROOT_CONTINUE_20261228.txt | 8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce
C3226 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\admission28.py | f21271d1f40c0227b0bace3353a77a05008bc77bf4890f6a71f887094535796c
C3227 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\check_ingress28.py | 1f02f89766b7a3c056934be40e80ed107fec578d38244f4b105b1673a2d1df8f
C3228 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\PLAN_INGRESS_28.md | a2db7c98a266e9160e757466635bb4052bec044f4178dcc873ba231578df66a3
C3229 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\CLAIMS_PLAN_INGRESS_28.txt | b23046a9fbdf872ed2edc360b69102af5c44399c4ee8fba7b5aa15df250173df
C3230 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\check_ingress28.txt | 7e74a7321c6cdbb01fd35b1571eebcba5db1e26992a57147608bd5a21b9196ae
C3231 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\admin_contract28.json | 8b7fbec7ac5ce04c3cafbfff53569e2278587f221f9788e4751d25b436f930fa
C3241 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\document28_PLAN_INGRESS_28.txt | 53dc4f87443a9009cce4655cd97feb4630ba75230cf7ac6f75e6a452ecfc469a
C3252 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\ROOT_VERSION_HANDOFF_28.md | 264f021164b08259ae0e468b570f5d454122164f715cb3c43b432dffc119fda3
C3253 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\CLAIMS_ROOT_VERSION_HANDOFF_28.txt | a68e60a9e4853481e2c3aceda53af54f65a64f49e2c8fcf68d7d4450ca685f35
C3314 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\RELAY_AND_PATH_28.md | 3397e9f51d306ee42c98b30b1b5b9d532fad74633e8879cb1e5c55607dfe880f
C3315 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\CLAIMS_RELAY_AND_PATH_28.txt | 6709752846b30a5cd100870ef085b13528f5ca4b2ee5e49b05c150a7605f7aab
C3320 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_root_pc_1228\custody28.py | 55ae2af573fa8d39379e0f16d5bbe347d0ef3ed57be7eea1a2972a40793b96e4
C3321 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_root_pc_1228\office28.py | c60acf4c748a4835b95e4b062e8ce27beb94ba481d2987c9545b5df1c654c1f7
C3322 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_root_pc_1228\peer28.py | 64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d
C3327 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_root_pc_1228\front28.py | e27e167ddd843421d998cb9af0af08fa13330df17a91b499606db2aa519a929c
C3328 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_root_pc_1228\admission28.py | 24e5523562707e714e17ab09f33a317a634ce36ed827894e0ce05b737ad62ae0
C3329 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_root_pc_1228\records\root_chain28.diff | 3ca48a8807cef93339d8b914b0179bbf1aa1a7bb6336ffd3f508ca17ea073028
C3330 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_root_pc_1228\records\root_versions28.json | 460ea2c8ddb3159a4af705d02d840bd5413f7d418e4bbb98a6a501b68dc734fe
C3400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228.md | 029141929ed4619c60b17e59a42274c6a8c8a79ddd25872e3d2ec50a9c28ed7b
C3401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228.txt | d7de77cfd9a31ef12b6f6c04e20b250982cb9887c81fe6648c4dcd9998230945
C3402 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\receive_issuance28.py | a4c059766f322068079a55da5184e5657a76e6b2f31cebb555f9ab85c9086ff4
C3403 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\receive_issuance28.txt | 94315bb4f7161b163e008f699226bacb316f03f7408e8f284edf20c02201e5b6
C3404 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\locate_issuance28.py | 869d7816dbe2567ce8e1807b39b69391c2ac4124d9e78b4073a45db64158ef0e
C3405 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\locate_issuance28.txt | e106fa535ddae74f67db5a80f8d9b9a80367e06b78d8bcdd14bfe0213a6c3f32
C3406 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\premises_directory28.tsv | 6f7fb2e3c6268fe2069f7ed98e872bbcb122ad8a5e5f780776b28a5ef1151cc1
C3407 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\premises_root28.tsv | 3ad01833fc35bfd6f3e206e4f27863d539a07a5251b8c84c5a45259eeaed6c11
C3408 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\scan_continue28.txt | 5f770248e5ee80356f328fb8f2a398ed421df83cca94c221ffdfcf3f672b635d
C3409 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\scan_directory28.txt | 2ad36012d6d9529c7c08ada04a26eab32dccb8863a128b9293e5365ae8b0f817
C3410 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\names_issuance28.py | ae85af356079e5c0e447ec848d4c5aac6dff16024faceef57b042ebfd9d6cc89
C3411 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\premises28.tsv | 6b1085525f17e51592ef2f7d4fa0a7a29edc8fd26101367a3e6430067898c5c7
C3412 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\purpose_index28.py | 46082aec91a874f25c92d66a7f9815f0ec340ca317e5af45d233db8ea408ebd3
C3413 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\purpose_index28.txt | a059cd0865670e8d72abc65e700d106c61b4b4e90656ba8e7487147b2f686c3f
C3414 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\purpose_raw28.py | a3b68519d4ee373c9db5b5c459f738bca23488e9a86dce9a28838953bfa058ce
C3415 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\purpose_raw28.txt | 30fd4df500534ef9e6df89c65362a48fe08f056b7be92ae80041a7c6443d12d3
C3416 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\purpose_invocation_raw28.py | 9414efd05a2a5c4f7cf8f332b3d252cca3b63c799b34b8c4f9b8d97e8ebf775d
C3417 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\purpose_invocation_raw28.txt | 2cd1b42fb8e5614f04ed3e903f9578b5546fe41b76f6e6e1201343e880099469
C3418 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\purpose_reason28.txt | f0826ad5004962b2a8e600dfbb6439d40ff470df9eb92f49874208fec5bb2d33
C3419 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\purpose_change28.diff | 809b0fba59f27d5955e08ab6f3c476ca1b7ba6261d23508a4f2115793ab4306a
C3420 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\admin_source28.txt | 5a417d03e31bc17cff85b9f7fba2bedf562cffabef14d24146b842a478856437
C3421 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\source_chain28.txt | 39c6c60ad867f841d87b165d286ef64ce6811eec727c948cbfdebc9b8ca1985f
C3422 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\setting_directory28.txt | 39dc963cb3133ae94babe164c4978dcd70c398258f4f0a709005c95db56424dc
C3423 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\launch_source28.txt | ca5072164c146766c7b9a32935266aa72720f2d9e6cede3cc453c8953c694118
C3424 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\context_dir28.txt | e4c9ac875922c160288b6d91562b21f665c0434e34a25324f44951f6047bf165
C3425 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\independent_dir28.txt | 59a3e3c12d5fae1be719827cbeea01da0f2845a4cdd5fbfb49fe6768288d768c
C3426 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\authority_scope28.txt | 317e792c31a5bc9c313aee79a51e3491756770c2016610b8cf511640b1d72cc3
C3427 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_pc_1228\records\scope_front28.txt | 866f417fbf46f7a04ed478e0709f5871d160fe5d3a195e6d107df4da1eebf57f
C3428 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\index_dispatch_source28.py | 0f35ca0eb5b70b215aa1ab55819ca056e63160b3c5cc8c98fefdd9bd15cfcf19
C3429 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\index_dispatch_source28.txt | bead4a36ca5f9603d47ec1f728c64e4bf52b634a8468bf9c87bced13b3258382
C3430 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\restore_original_reference28.py | 48a052f47ada218665c9e9d62371094467bf3507db7a8b33db8ea1868b057d3f
C3431 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\restore_original_reference28.txt | 2e5768c3c43538f1c95ace5bb4b95462015328133dc38be2baaecd6bf66bba5b
C3432 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\issuer_cover28.py | d4bca1a9915850aefa22a8ca008a496d775fb792b6db724c0f36834b767e6903
C3433 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\issuer_cover28.txt | 3d5fb97c4b9e18ac44f4e023bbadb305915bdb9fb724d0e143ff93b2fe647a26
C3434 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\site241\make_sign.py | 48dff91aa6ff6d2562ba0e5696a16f2c9ccb0d493672798218a3afc6fb5bab37
C3435 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\site241\follow.py | 40f290171b10e13e6b6291a82da0fbbc426b6b3290af3d12b2643281cf4577d2
C3436 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt | ae511986df02db2ac3dca0bcec888533ea15f03f14be0dfe6d50f867f18faab8
C3437 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\confirmation_roles28.py | 9429dbdee7d297ebdfd2075227807d99314b4757705cdbd966fe92edcfbb93e9
C3438 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\confirmation_roles28.txt | ad440d9d8d02f20229ad26c778de1909002f8e6225d9154029197c8ad119230e
C3439 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\registry_root28.txt | 12f14b091834c7c27ef5beadc812f0561bfb9d3f99b9e53c649b2e9aefeabd3a
C3440 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\issued_root28.txt | 694317a7a530521cce7c8bd8f7e874947f6f3324bb1d3dfba30c59b7dc69b586
C3441 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\cover_history28.py | b66313afbe02ec579080948c67c6fd35b756fbae574a6b9c13791a7aca2cb608
C3442 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\cover_history28.txt | 6c62237db82fab6db4ca377fa03d4b42cbe6b448b8ed39c9f196ffedcb62610f
C3444 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\document28_ROOT_VERSION_HANDOFF_28.txt | 90eaadd61516dff24f59677313976c79dcdebbe8dc36d925f0ad6a275a63d836
C3445 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\scan_issuance28.py | d6f241289b6f6fbc27c7950d3c53f1645a3f68cdc643ab8160f7baa1dec53312
C3446 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\scan_issuance28.txt | d5dd0871dffaec494f12401c9da52512b1ae9b598949b15a22fc68ee964b2b62
C3447 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\calls_issuance28.jsonl | 2aab4df3427bac3ff5a366d80d9f681d653790ec0008f21503abb2da87884c70
C3448 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\records\premises_issuance28.tsv | 3b76562600500f63a1a529c4ee30c9a6c1c3535534301e42c4d1285b40760263
```
