# MTR nuPlan 六套账的本机暂存与分卷
Tier 0 - 如果判断错误，损失本机工程准备。保留本件和输出，另行修订。
Action: none
写于 2026-12-29 12:32，仅交原统筹。输入为点名说明、程序和自造账，写入 mtr_cache_29m，未接站、开实账、开标签、做评分或动旧程序。本机 CPU 测试，无正式执行权 [C01][C13][C19]。

**建议先落实足够的本机空间，再把压缩视为节省余量的手段。** 保留完整六十四路时，原格式抽取后的最坏正文为 466392012930 B。上次两盘合计 361018445824 B，连正文尚差 105373567106 B。示例可在原两卷各放一套，另用一个有 320 GiB 可用的本机卷放四套。此卷是否存在、是否获准均未知。若两卷按实测能放下，无需增加卷 [C01][C16][C22]。

## 第 0 步与范围

已核指定决定和相邻第二份回执，填时摘要相同、末行通过。未见与本机准备相抵触的证据。走查和候选口径页只用于追溯接口，真实接入、留存清单及权限不由本件决定 [C01][C02][C03][C04][C16]。

## 1. 为什么不能只留首选

- v2 的原账读法校验每动作 64×30×2 个 FP32 坐标、64 个 FP32 概率、最低号最高概率查询、六个有序保留编号及其坐标副本。逐动作概率加权不重归一，六条最小值按原六号取，换赢家还用原生赢家。证书与正式都要完整，最低号首选可因并列落在六条之外 [C05][C06][C07]。
- v3 接线预留完整输入。供体重选、交叉拆分和 N6 位移可复用首选；N6 采用正式账的原生首选和冻结起点。加权、最小和严格界仍可取完整缓存。改变证书查询、臂参考系或运算顺序不在本件内 [C03][C05][C07][C08][C09]。
- 原 Ledger 按原索引核头、动作、批次和输入摘要格式。原分片从核摘要的缓冲解析。校验六路副本后，保存全部查询和原概率，七个编号压为字节且按原 dtype 还原。保留原索引和头。正式块按相邻动作位异或，证书块按同窗正式块位异或，拆字节后无损压缩，长度不降就原样保存。证书另绑正式缓存回执。没有浮点差分和概率变换 [C06][C12][C16]。
- 按颗先正式后证书。stage 每窗从原账读一次，核每窗写回的四字段形状、类型和字节，持久化后生成回执。外部保管人还须绑定原索引、回执和真实权限。CachedLedger 初始化校验本机头、索引、块长度、顺序及各块双摘要，取块时重新验证。同机可跨卷引用正式块。需要 v3 的打开账本处接入，继续做原动作包、模型、车辆日、三颗同窗和盲检查。禁止缓存故障切回远端。当前代码是接口候选，不代替原身份检查 [C05][C12]。

## 2. 空间账

走查所引六套原账约 533 GB 源自开发外推。以下改以估算脚本的 4817 窗、4975485 动作乘六计，不把估算动作数当作 MTR 实账计数 [C03][C10][C11]。

|項|字节和范围|
|---|---|
|原样正文|每动作 15360 坐标、256 概率、7 编号。单套 77732002155 B。六套分别 458540697600、7642344960、208970370 B。核完再省的重复六条约 42988190400 B [C06][C12][C16]|
|随件|每套四文件，一个目录。索引、头、回执随实际身份和动作数变长，计分配块并另计目录。合成六套 24 文件共 4134907 B，含刻意相近的正式与证书，不能外推 [C12][C16][C18]|
|输出|v2 六列 FP64 净 1432939680 B。若逐动作留四个严格界，上限另 955293120 B。N6 只对 R 有义，试验版的全长含缺失列 238823280 B，两个窗汇总 462432 B，另有偏移。每动作每新增双精度列 238823280 B，每窗每列 231216 B [C05][C08][C09][C26]|
|v3 预留|每个臂四项双精度净 924864 B。两菜单各二十抽若用每抽一个八字节索引，需 9248640 B，动作键映射、缺失码、控制、供体值、行表、包、日志、私存、临时和封装开销另核。不是对留存格式的决定 [C03][C26]|
|内存|六套首选共享数组 7164698400 B，偏移 231264 B。另计原索引展开、单窗原件、解压、臂、工作进程、评分与临时表。此数不代表峰值 [C09][C16]|

## 3. 分卷、缺口与下一步

- placement 按独立卷号枚举六套整账，单套四文件按卷分配单位上取整，再计目录、未在采样体现的承诺、输出临时和余量，字节与 inode 分别过门。已写入的不重复扣。仅看总和可能错判 [C18][C20][C22]。
- 演示采用历史 home 和 evo 样本，假定 08 两账各预扣 46 GB，每套随件预估 3 GiB，目录一块 4096 B，另在 home 给输出和临时留 32 GiB，三卷余量依次 6、6、4 GiB。06 正式放 home，06 证书放 evo，07 和 08 四套放第三卷。三卷示例需 167755422720、133395684352、328107900928 B。若另有可用 512 GiB 的独立单卷，同样示例含目录需 537259008000 B。所有预留都是工程假设 [C01][C19][C20][C22]。
- 如能在另获准的预备过程中取得压缩实长，可按六份实际文件量重新分卷。演示 27 GiB 正文每份时两旧卷各三份可放，未证明实账有此比例。没有可靠实长时按原样上限安排，不能边接标签边腾盘。若需扩卷，由原岗核实际可用卷和权限后再定。无外部认证、验收或空间时停在开标签前 [C12][C18][C22]。
- 现场还缺本机盘的实际可用量和配额、其他未兑现承诺、实际索引和动作量、全流程输出及内存峰值。后续另获准后先用真实开发账与原读法全覆盖逐位比，再按正式程序和模拟目标演练全量。此处没有运行判定、评分或留出读数 [C01][C03][C13][C19]。

## 验收计划与原输出

两方案均先记录摘要再执行，各一次退出 0 [C13][C14][C15][C16][C17][C19][C20][C21][C22][C23]。原开发格式合成正式和证书各三套，每套三窗合 99 动作。四个原预测字段及首选投影逐位对上。另以 08 合成证书核原样模式。身份、篡改、重复落盘、空间等十六个计划反例被拒，布局增量覆盖六个拒例。未重跑首验 [C14][C16][C20][C22]。

## 前提文件与工具

v4、现行环境和 v6 见 [C27][C28][C29][C30]。本机技能 research-core 2c40ce9e、research-analysis c1a08d44。按本子会话可见调用手录命令头及路径，脚本扫描及底单见 [C24][C25][C26]。扫描截至两轮测试完成与扫描脚本写入，仅查手录命令头，不声称自动导出完整会话。其后工具为本机扫描运行、原输出取摘要、撰写本件、v6 核对及读回。无服务器命令。第 1 至 3 节各据所标前提，未读取的真实件和缺项见第 3 节，未检索其目录。

```claims
C01 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1
C02 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt | facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69
C03 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 7adefbf80f80fe0c14a836c785dda13177f34f435b7189b5ac3ed7bde4008ac4
C04 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261225_DRAFT01.md | c9d52c6e4bd1d0f533581b6ad0700332d98e97928072e220c4d05e63f0a1681b
C05 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | f95ae347b719480fb94897030a7b4099864e3919fe457c85409745017ddfea75
C06 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C07 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\wfledger\scoring.py | e0ebe722bf1861dc9e1d5b383eb99248f703571f7384df78f393dabba40b84ac
C08 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\wfledger\radii.py | d528264fd298ca8728b451a0ef90c602ae8c0ef643981b6d8eae494d6cb9ddfc
C09 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_n6\supplement_n6.py | 8fda71c3573a1be0ba5393f33392ccfe891857d11ece057282f6d455d21b3dd7
C10 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\estimate.py | e1589a90ea9455588afd6995077f5f13d27f4b384f4fcfd1a7e776de94bbe6b3
C11 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\ESTIMATE_01.txt | 53ea8e4e89860c7c06333de37c00b3e5e6bde9ad2e7fe7aa3aadb84517e9c907
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\cache.py | 6dd054a5a71d8170683c3ef313a9a08d2cc1e7dbae43a4dbd80986d70801e418
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\ACCEPTANCE.md | a43fd95a4f08db2b62594ea13a8d4f8b9a8540d0e0cb5beb32d04b52e8a89786
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\accept.py | 8459377ef22f8d741691b3674db82e7e70fbc447c686e42e1905f87f979aacee
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\records\pre01.txt | 840e86c7c9fa287c87bfad5f66c25a67f03d06f928e5b89d0623a98485dee9ff
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\records\accept01.txt | df4d3f9459c34fa32795a215b689abb6fa5238fe8e9507fa38f6ebc8de632d76
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\records\rc01.txt | 5c26234d431079b7be42d1b71d7ca849fc2bdaf901d9e32751cd99df20a79e0f
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\placement.py | 1d768f2ff0b51e5abec2c4ee05e230e4670e03629d836c520c9bcdb14adbdb2d
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\LAYOUT_PLAN.md | d71c480b9b0ff89ff3fb50bbdc0b256c6c24afacc2fe039c0a307e804273f8e6
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\check_placement.py | 51fe08fb069bf3f31dbf2177d3215122bf042e0875d31b6b3ee4c76d7e775182
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\records\layout_pre01.txt | e119615af91ecc3c8bf9601adfa9211675e3100f7e7568c74175d14597c93d21
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\records\layout01.txt | caeba83b4ec078acf7a2e5eb75f3e0684045eacd8152b95583ec85fbc1995688
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\records\layout_rc01.txt | 5c26234d431079b7be42d1b71d7ca849fc2bdaf901d9e32751cd99df20a79e0f
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\tool_scope.tsv | 0f5fab3af835be6d9bb238a8c3cb6c78dc0ac3e5e8a0ae4a752e15c53f94e443
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\scan.py | 328722d443294d29f788abdc32d1d4d1d48d76a91672184bf2bd6d472ed86f05
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\records\scope.txt | 1ee9add74165deb300cc5e665a41b4a23ccf9915820107a203e0e28ddae37dd2
C27 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C28 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C29 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C30 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
```
