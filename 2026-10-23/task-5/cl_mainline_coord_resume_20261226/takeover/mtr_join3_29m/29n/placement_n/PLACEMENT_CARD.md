# 29N 留出暂存空间申请稿及接盘核验单
Tier 0 - 本机条件测算。如假设有变，保留此版，另做评估。
Action: none
写于 2026-12-29 13:32 UTC+08。第 07 版两技能与 v4。三单和两项前序报告均已核原摘要、相邻回执和通过标记，未见妨碍本机测算的矛盾 [C01][C02][C03][C04][C05][C06][C08][C09][C11][C12][C14][C21]。

**现状**　行政记录 #12828 两处均为 no_write_access，没有确认可用的额外卷。尚无本次配额、现时实余、新卷或六套无损实长的证明。本件未外发、采购、改权限、接站、写现场卷或开研究件 [C07][C08][C11][C21][N01]。

## 一、给原岗的申请措辞，尚未发送

请为 241 原账户的 MTR nuPlan 留出本机暂存提供一块独立私卷，按原保护等级隔离。请核实扣除其他未兑现承诺后，普通账户实际可支配空间至少 512 GiB（549755813888 B），可用 inode 暂列至少 4096 个，并明确配额、保留期限及使用限制。用途为三颗正式与证书共六套完整无损账、索引、回执、输出与工作区。若核实需求更大，按新量申请。此申请稿不涉及授权搬账、读取或评分 [C08][C11][C13][C15][C18][N01]。

算例以每套 4975485 个动作外推，每动作 15623 B，保留完整 64 路和七个编号。正文每套 77732002155 B。按 4096 B 分配块，每套三份随件合 3 GiB 并各自整块，另计一个目录块，每套占 80953233408 B 和 5 个 inode。再给六套合计的输出、管理、控制及峰值暂存留 32 GiB 和 4066 个 inode，另留 16 GiB 余量，共需 537259008000 B 和 4096 个 inode。按净申请量还余 12496805888 B，inode 余量为零。此为容量预算，动作数、目录开销、随件长度、额外工作量和 inode 数均需复核 [C10][C11][C13][C15][C17][C18][N01]。

## 二、两旧卷备选

采用 #12823 的历史上界，home 为 194048991232 B，evo 为 166958366720 B。以 06、07 原支出全留、开发 08 两账各占一卷 46000000000 B 为条件，home 另扣 32 GiB 控制和暂存，两卷各留 6 GiB。示例假定配额不低于历史上界，08 其他工作及另有承诺为零，开发占用 inode 为测试占位。未核实可释放前不预支回收量。H、E 分别代表 06、07 选择 home 或 evo 作为主卷 [C08][C10][C15][C17][C18]。

|06、07 主卷|单独一套的正文上限，home / evo，B|放一套原样还差，home / evo，B|六套等长时每套正文上限，B|分布 home + evo|
|---|---:|---:|---:|---:|
|HH|39643168768 / 68178206720|38088834048 / 9553796096|14628626432|2 + 4 [C18]|
|HE 或 EH|50141913088 / 57679462400|27590089728 / 20052540416|14566481920|3 + 3 [C18]|
|EE|60640657408 / 47180718080|17091345408 / 30551284736|13579419648|3 + 3 [C18]|

在上述条件下，两卷各自均放不下一套原样账。06F、06C、07F、07C、08F、08C 在本例随件相同，单套独占上限相同，逐套见 C18 的 individual 行。已有可靠释放证据或 08 承诺不同，应换入真实状态。旧卷方案需另获准取得实际六套无损长度和随件大小，逐套按整账分卷。相同总量 72 GB 的两种分布一过一拒，不能仅据总量、平均压缩率或等长上限启用 [C08][C10][C13][C17][C18]。

## 三、接盘时逐项核验

1. 由原岗在相应权限内核对主机、原账户、私有目录、实际读写资格、独立卷身份、分配单位和目录开销，记录时点、可用字节及 inode、相应配额余量与保留期限。别名不能算两卷，未知额度不当无限额。旧记录不足以代替当次核验 [C07][C08][C11][C13][C16][N01]。
2. 每卷两项分别取实余与有效配额余量的较小者。扣未反映在样本中的 06/07、开发 08 两账与其判定评分、同卷其他承诺。已占不重扣，预留存续和临时重叠分别核。保持六套和随件整个使用期内同机可用。不能承诺时停在开标签前，不靠删账、跨网回取或丢弃查询节省空间 [C08][C11][C13][C16][N01]。
3. 本机 capacity.py 读标准输入的一份数值 JSON。格式见 C17 的 disk 和 request 及 C18 首个 private synthetic terms 后的示例。disks 填 private 或 home、evo，available、quota 和五类 liabilities 均为字节与 inode 二元组，overhead 含本轮全部控制、输出、临时、日志和额外目录。block、directory、margin 按字节。actions 填每套共同动作数，files 六键依次给每套正文、索引、头、回执四个长度。私卷可填原样上界 uncompressed_limit，旧卷只收 measured。材料来源、实长证明和分卷身份另由原岗核，字符串本身不作证明 [C11][C13][C16][C17][C18][N01]。
4. 查 fit_under_inputs 和 plan，按 used 核每卷总扣、inode 总扣、余字节和余 inode。主方案另核 private_target。逐件上取整，保留完整正式与证书依赖。缺证、分卷失败或实余变化均待复核。即使判表可容，仍需另办真实接入、验收和授权 [C11][C13][C16][C18][N01]。

## 四、本机证据

先定 C15，再用 C17 按摘要绑定 C16 和 C13。增量首跑退出零，标准错误为空，起止时刻与脚本摘要见 C19。净额相等、少一字节、少一 inode、配额不明、08 新负担、三组等长上界及越界、收据扩块和分布反例符合预期。旧验收未重跑 [C13][C15][C16][C17][C18][C19][C20]。

第零步至本机测算的会话记录含 9 次命令与 3 次增件，命令均退零，直接危险或远端命令词命中为零。随后仅做本机日志留存、扫描、来源复核、文字与回执。扫描不替代上列原岗核证 [C14][C21][C22][C23][N01]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_EXTRA_29N_ORDER_r3.md | 539d5f954e8040e9edf8de2e38ad9704754bc423185b68f2497a74382d25f9a9
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_EXTRA_29N_ORDER_r3.txt | 5c810071668ab54d3d35c98c1867cdb6981c54ec52ad749da70865aa00afe46d
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_DELTA_ACTIONS_29N_r3.md | 5cc339bff63849380bac0f21a34e133dadb02115fb4f61933949ad4c2e0ae661
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DELTA_ACTIONS_29N_r3.txt | f9d8a393b8e22961eedc188de99f5e68f794cbd6bf6d725fa0deb9bd38101d8f
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\env_and_disk_29n.txt | 4f956d705aa1821143e5b8b49eecc0c8e5b73445b038d8951a7a3cf9dbc5d596
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\WORKSPACE_29N.md | ba581b92880a4e7f096b65eeff67ee8f6da7256dafea603edf41dae2df8a1e3e
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\CLAIMS_WORKSPACE_29N.txt | a894ddc851baa9d421217c9628de3e186a02a3f5d21a31daf1ec27db10fdacc6
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\records\current01.txt | de6c2f9a26a38a4afafe5e74a95f0afef54dc2523ab0c6158e7199a5ba7ee6df
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\REPORT_CACHE_29M.md | dcb0e2fa27ddc5f792d5cccb539bdf0d4f5476b8ee1891c1f5776827be47a0b7
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\CLAIMS_REPORT_CACHE_29M.txt | 734a8309c37d3736b5036716aefd1cc6f20168c51195e4cc3fe3556d77b2943b
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\placement.py | 1d768f2ff0b51e5abec2c4ee05e230e4670e03629d836c520c9bcdb14adbdb2d
C14 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\PLAN.md | c82c8ef64ad8b0c820c49f5ce5e3a617bfd1a08e51f87106644626e50ba3c15b
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\capacity.py | e90ceda30106d43005427a97679005e931730e62fd8f415c726a4a52791a8cb8
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\check_table.py | b805211fb7d7b66e06fafd5a6eff58067d07902473188ca3ae2b1bca99042da8
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\records\check01.txt | d35928411ed0b589bb1906468f2405ad199f2b82468bdfe7ee6f25d7d53d8352
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\records\check01_status.txt | 848afaa815d55db59a6e6e75de99cca4a2640aeff7ce6e09c78ae987ebf920a5
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\records\check01_err.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\records\session.jsonl | 1dfbae4c6d75657f7a4ed8d712138f18fb19f4c9d4a159012475f1fe05e3d6e5
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\scan.py | 531c36cb5712ad08673529835862694315c2538b637d7a455c75adba52714a0a
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\records\scan.txt | 2ea8943b1d4c4288f19d393b020f4285986f9e3b51e22da05ed6dd70fe1d8401
N01 | nocode | Analytic conclusions, limitations and handoff boundary.
```
