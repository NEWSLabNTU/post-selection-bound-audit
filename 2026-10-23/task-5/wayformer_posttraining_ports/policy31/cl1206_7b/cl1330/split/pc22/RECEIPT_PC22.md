# Wayformer nuPlan · 分机收发与独立键回执 [C01][C02][C03][C04]
Tier 3 - An unwarranted release could compromise the one protected read. Keep authorization closed.
Action: none

**仅 PC 合成。** 本次追加范围来自科研（10）本轮消息，原甲项记录只含准备。未接站、重办开发、列读留出、开封、接真值、签发或触发 MIG。第 13 项保持未签。已有开发首锁按原件保留。[C01][C02][C21][C24][N01]

## 本轮增量 [C05][C06][C09]

- **收发**　receive.py 第 31–136 行与 return_bridge.py 第 8 行起。发送端按受限清单排序，每件使用八字节大端长度和正文。接收端独占写 intent，核上限、逐件原始摘要、磁盘回读、尾部、重建清单与语义，再写 ACK。下游要求同号 intent、ACK 一致且无 stop。project_in 接收历史缓存并重建本地控制。seed_in 校验前序和设备标记，保留原件，仅在接收侧重建本地引用。原链的独立认证、持久仲裁和实站目录权限仍由外层承担。[C03][C05][C06][C08][C12]
- **合成收货**　101 窗的模拟比较逐位核对 3030 位，缓存 102 件。三颗有序 CPU 探针每颗 100 窗重复检查、12800 条置换记录、10952 个动作、206 件回传。每颗 25 个窗口出现 128 加 28 的批尾。真实调用原 lock_controls、run04、write_packing、recheck04、verify_cache_against_ledger 和逐片读取，截止到 apply 前序。完整回执在 check01/summary.json。[C07][C08][C11][C12][C14][C15][C18][C34][C36][C37][C39][C40][C41][C42][C43][C44][C45][C46][C47][C48][C49]
- **故障**　收发和边界测试共 42 项按预期拒收，包括错绑、末位、前序、超额、损坏、重放、缺终态、置换见证和同步越界。故障钩子覆盖接收意向前后、COMPLETE 文件、首片和 ACK 前。钩子使用小型替身帧与受控异常，未模拟断电、真实网络、设备或生产阶段锁。合成模型为位置敏感的解析函数，未载入任何训练权重。原 forward142.forward、生产启动器和套用未运行。[C05][C07][C08][C12][C42][C43][C34][C35][N01]
- **键与资格**　另建 243 个合成 SQLite 库，每库一个合格锚点，原 census.enumerate_db 处理，CL965 键序列化独立生成参照。7290 位相符。另 8 项拒收，包括两侧同时写错起时却彼此一致。此组与前述 101 窗分开。未覆盖真实录制的跨分片、整场景转换、真实 H5 写入或分母。[C09][C10][C13][C16][C17][C26][C38]

## 第 13 项最小交接 [C01][C23][C33]

1. **输入范围**　签批时点名 241 既有转换场景与映射、同批 from243/rows.cbound.json、from243/identity_sha256.txt 及来源回执、safe/safe_keys.json。历史程序从独立枚举器生成按序的键、场景起始 token 和起时摘要，旧安全文件仅含 key 和 qualified。keys241.compare_sources 只在内存核对，返回计数和摘要。两件均不能提供逐窗 30 位掩码。须另列独立枚举所需的获批分片或已核同口径的独立逐窗证据。保留原场景、写入器和全位比较。未查任何实件是否仍在。[C09][C23][C26][C27][C28][C29][C30][C31][C32][C33][C38]
2. **科学选择**　沿用登记主分析无新增科学决定。若纳入共同出手窗贡献与整批 W-S 对原 N6 两项配对带，须在揭示前明确修订。现稿不纳入，原十二项及唯一连接次序不变。[C25][C33][N01]
3. **设备与权限**　12 月 22 日总表第 314、320、342 行沿用 12 月 21 日的旧快照。原证 live.txt 第 3–14 行记载 arm-a100、GPU0、MIG UUID 和规格。父卡可用量不代表分区可用量。旧脚本仍查物理卡 1。原岗另核当前实例、运行时 UUID、显存门槛与调度。现有授权可做的 PC 收发验证已完成。未见可直接执行的现场令。前向仍须实机绑定、独立比较回执与单独放行。保留 K31 分析验收、容量及其余原清单未决项。[C01][C19][C20][C21][C22][C24][C33][C34][C35]

## 复核范围 [C11][C12][C13]

SUPERSEDED-OK check.py 该脚本核三路账本收发，check_keys.py 单独核 SQLite 枚举，两者各有独立计划及执行回执。[C08][C10][C12][C13][C16][C43]

原地保留 PLAN_A、PLAN_B、PLAN_KEYS 和全部回读。按计划先后使用隔离 Python 的 produce.py run01、check.py check01、check_keys.py。原 14 个代码模块从 TREE 逐件核符后复制到专用目录。所有输出仅用于接口验证。原目标目录均保留，不重复运行。research-core 与 research-analysis，CL635 v6。[C07][C08][C10][C11][C12][C13][C14][C18][N01]

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\ITEM13.md | 9ce23debb2905ec6a2c88591487327901cd88521903f9b92c7bf34a401eb8bf7
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\CLAIMS_ITEM13_2.txt | 74ae91551fb9e95d8d0169ec9d7e303b64862faab63286a4a594c48c81e0032a
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\split.py | 7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\synthetic101.py | 356b0b355a69494007ae2cd015bf2d91af06bd83be2750a0888b625332233ba1
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\receive.py | e219a97b2543d74b7c6a04a8ae257966948a8179862ab3ee3ec905a36f28bd54
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\return_bridge.py | 1f371df1a8d78c3786f05bfd3818572882dc9ef96403023168613aeee932b1ee
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\produce.py | 9a6496f95f3517abdf1e9ebfd018d06878ee53f59386e5cf781a9dac5249f001
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\check.py | d61878bead8081baed8af5bacad40f8f1ab6fa0af4e383f83f8850bd9f6f6059
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\keys241.py | af3ed499bc1367abe868ebb37b9287c1bc59c5818c27c83fc5f9871dd8ce34cd
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\check_keys.py | b2d812656da5f87d5c72b13a4fcb9280f7a76a2a36985a605a5de7d7438a3186
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\PLAN_A.txt | 207138a2ca604db8825d8b8557cada885a6081ba1d71ff6449d6f69f99d4f5a3
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\PLAN_B.txt | 80e384d447b6b54cbb5578cba38341acad319b10e4f87e92aac3536dfa42764a
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\PLAN_KEYS.txt | b7dd98966057157d33f3ee5af41aa11fb5b6306031b7881ecc7f8989ca983ba3
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\run01\modules.json | cb8a5f35eb19711a2938b87f95694fa7d51fc868ce22e8b514573687c6b13223
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\run01\project.json | 85e10768a780ff7894901816683f2ec0977f73b16d7db828208dd3c831c254f3
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\keys01\keys.json | 0c26abdee5af9a85a728200e3b091679eb52d6709889b95f912ceb5ab72c8b0b
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\keycheck01.txt | c7407d5df65da0511a3ddf90c37f355ff75074cfa7bdbaabf53228b23e4d5b7f
C18 | sha | T5\cl1306_keyan10\nuplan\TREE.tsv | 0b50e750647e09514b75fc96e7b72148fa2321239f4a8d7790bb797fbd350c83
C19 | sha | T5\cl_mainline_mtr_nuplan08_gpu1_20261219\OWNER_MTR08_GPU1_AND_WF_MIG_20261219.txt | 059b068f0c46e80494d7c0b30d79ffa45f160f0f09154bb99e06fa10bc174b0c
C20 | sha | T5\cl_mainline_board_20261221\live.txt | ac5c2d6e910899e64dbbeb7d26787a819bb3f2e8e59e4b94648c59f5ea99174f
C21 | sha | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 281ae9341ae52be08c63a6c7be6043d0c03ecdf70a7a8b3ec708d94b6f8a3189
C22 | sha | T5\cl_mainline_board_20261222\CLAIMS_MAINLINE_BOARD_20261222_2.txt | f80d2080c7a37620741c4ae70282fbc17a9302ee73700ba0d4b177d04726d5d0
C23 | sha | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\OWNER_WF_HELDOUT_BUILD_HOST_20261219.txt | 5eecc9f7043c7e2afc8711fd8278b8ad04453f68a93dc89c6cec05c891eb7d97
C24 | sha | T5\cl1330_keyan10\ndp\DELEGATED_ADVANCE.txt | 44b37f23fc993ba854d185162d39173998f282ee69162ee5e0d81703111f0682
C25 | sha | T5\cl_mainline_k2_20261221\REPORT_r2.md | 442cc2dda737ac522ba2322d06c84e98464da190b2036b9f0e072dff88d872db
C26 | sha | T5\cl965_heldout7b_apply_entry\exec2\anchor_keys_v1.py | 4f8ba77c4cf30c066eadf61521e67a4c8163e0f5a51079e4363d0a6efac9b42e
C27 | sha | T5\cl965_heldout7b_apply_entry\exec2\enumerate_recordings_v1.py | 35e213f754dc977eeac5f8536681b22de6b202104e276e996992f7b12fff462c
C28 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | c4a77316a930dda0447cf4d1e02ce65fba0faa5058212df807eb194176c0b0d9
C29 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 770767f127398c93ce6d3b7a460e146ee6aedf0977642e2aafaa645a708ae908
C30 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\protected_eligibility_param_v1.py | d6881880b6024da25c830df2a4423f9a79986826521c5e4545bffb9cc20dc2b0
C31 | sha | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C.md | 750fae9ae86e30389924f02cbff1b0bc918ee40b221f3916c75470a1696823de
C32 | sha | T5\cl999_heldout_protected_build_prep\exec_build\CLAIMS_REPORT_CL999C_2.txt | e7dca1a74c86901a731be30e6ed892910b90cf6307578dcb8ce286ea4a2553dd
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C34 | sha | T5\cl1302_keyan10_preparation\wf142\r3\host142\forward142.py | d7cef10ff90a03ba3bd946443bac80d4abbf0e7a471ef73d4287e2718e7ed588
C35 | sha | T5\cl1303_keyan10_mainlines\wf142\phase.py | 328448bc0e5207b8d452eb0741169d2a391376a1fb2d58241e9dfa55aef7fef2
C36 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\control04.py | a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00
C37 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\production_ledger_r6.py | ce199539c6a878fa39735cd7f9a83eb405c010e10d061b72fa3b9d05d30bd11b
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\census.py | 234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635
C39 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\preflight.py | bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2
C40 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\producer01.txt | 2739dd506da77087c2726028c5dd73bb66c67644a61ad9e11c2d121f28998f72
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\receiver01.txt | 5b8e10fa8886891ec6d4f308b6a1ab40224c41104710ff7699280c3e268d5b05
C43 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\check01\summary.json | b002838be257fac53da0da35197e896892ab0a6cb9960b29e3c3296ea03ec521
C44 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\check01\home\s20261006.ack | 7f14450cc0d78c9702a18d248113a4af71bd15358f1b46438e95df0dbb5ba547
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\check01\home\s20261007.ack | e1d724d70b6dd0e2e0ea211c93b7580da003f1df60158565d23c6fa98209b0e7
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\check01\home\s20261008.ack | 7ebc089bbefd0820b6da88d9998853039cb046641590557fee222b1f617d70fa
C47 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\run01\s20261006.json | 78b887ddac0e9f7a5b0370ff46b0366af05535e183cd04ab6d018d24145409ca
C48 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\run01\s20261007.json | 84b170a5670dc74ad61aa457fe652ec0adbc825815f25aedfa7374cf9254ee25
C49 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\run01\s20261008.json | 2b209832e968423e8777ddf8a24b3dbd16777a537b0b49acfa84053352f75a4e
N01 | nocode | Scope, allowed actions and outstanding decisions
```
