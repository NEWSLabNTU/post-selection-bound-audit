# 29N 留出空间复核单，先量再排
Tier 0 - 本机情景分析，修订时原件留存。
Action: none
写于 2026-12-29 13:38 UTC+08。第 07 版两技能与 v4。新便条与原单旁证均核对通过。按新便条第二节调整先后，原单的空间申请稿后置，其余实测、权限和保护条件保留。本件无实测、搬运、压缩、联网、申请、释放或读取研究件 [C01][C02][C03][C04][C10][C19][N01]。

## 1. 先量后排的三个节点

1. 只搭未来另批的开发 08 原搬账。建议在批准范围内对全量配对窗随流计数，若用固定 200 窗，事前定同一组窗和顺序。完整 64 路，正式账按原程序独立压，证书账对同窗正式账按位异或再压，逐块长度不降则用原样。按两种账分别记正文实长合计除以原长合计，另记随件与临时峰值。开发比率供预测，不能认证未来留出账长度 [C01][C07][C09][N01]。
2. 终拟合后才有留出账。优先按当次旧卷实余核分卷。取得相应权限时，在开标签前核定逐套体量或采用完整原样上界，逐件整块。旧判表的 old 入口要求六套实长，数值来源需另核。先将真实账齐备、可恢复、同机逐位校验以及各项原许可分别核完，再推进后段。不能边开标签边补账 [C01][C03][C07][C08][C09][C11][N01]。
3. 如仍不足，才按余缺考虑第三卷。原净 512 GiB 私卷是完整独立方案的预算参照，不代表已申请或已获空间 [C01][C03][N01]。

## 2. 不把未来副本加回现在

以 #12823 旧快照为算例基点，home 194048991232 B，evo 166958366720 B。四条历史搬账行政记录合计 183005033708 B。假设当时已占并且最终逐份可回收同额，才在原位置计入该部分。逻辑字节不证明实际可回收量。原日志四条未给卷位，点名目录内按精确程序名定位未命中，以下穷举所有分配。历史验过四份的记录不能代替未来核齐六份原件 [C01][C02][C05][C06][C12][C16][C19][C24][N01]。

未在基点落地的开发 08，尚无承诺则不扣，已有承诺或以后落地仍留则按实际卷扣一次，先落地再完整释放相对本基点净零。不能把约 274 GB 加回该快照。若换用新实余，以新时点为准，已体现的占用和已完成释放均不再调整，另扣尚未体现的 06、07、08 及其他写量。回收是假设，将来要先确认用完、逐份核 Lab Drive 原件摘要与保管条件、本人另批并实测释放后的实余及配额，才能采用新的净量 [C01][C05][C06][C14][C15][C16][N01]。

## 3. 逐卷判表

每套按估算动作量折算原样正文 77732002155 B。分配单位 4096 B，三份随件各自取整合 3 GiB，计一目录块，共 80953233408 B、5 个 inode。home 另留 32 GiB 控制、输出及暂存，两卷各留 6 GiB。三加三时逐卷需 283661889536、249302151168 B，合计 532964040704 B。相对基点需净增 89612898304、82343784448 B。核算示例配额暂按可用量，额外 inode 暂按 4096、100，加六套后此布局共需各 4111、115 个，开发残留另计，均待实核 [C03][C06][C07][C08][C14][C15][C16]。

下表为 06、07 四份按逻辑量回收，开发 08 将来已全退，开发其他费用已无残额、无新增未兑现的条件值。分配数均按 home、evo 顺序。压缩后六套正文等长时列各组合中较小的单套上限，封顶于原样正文。数字不代表实盘 [C12][C13][C14][C15][C16]。

|旧副本份数|可容原样套数|等长正文上限，B|等长分配|
|---|---|---:|---|
|0 + 4|1 + 4|73402171392|2 + 4 [C16]|
|1 + 3|2 + 3|71220559872|2 + 4 [C16]|
|2 + 2|3 + 3|77732002155|3 + 3 [C16]|
|3 + 1|3 + 2|69403279360|4 + 2 [C16]|
|4 + 0|4 + 1|77036728320|4 + 2 [C16]|

旧副本各两份时，各卷回收量介于 91497466214 与 91507567494 B。原样三加三后，两卷余量各自下界为 1884567910、9153681766 B，两个下界来自不同分配。若另留四步控制量 268435456 B，home 最低余量降至 1616132454 B。可将 06 两套和 07 正式放在 home，07 证书和 08 两套放在 evo，保留跨卷同机引用 [C07][C08][C09][C16]。

仍按各两份回收，若开发 08 在两卷各留 46 GB，其他工作无残额，等长正文上限保守取 63026855936 B。若 08 已全退但 06、07 工作区全留，按两步主卷选择 HH、HE 或 EH、EE，等长上限分别取 56899391488、60398972928、59411906560 B。上述情景都不足以放原样六套。若旧四份无回收、08 已净退且开发其他费用无残额，等长上限 47861035008 B。每套实际长度不同要用实际向量，不能用等长结果代替整套分卷 [C03][C05][C08][C11][C16]。

## 4. 核验范围与工具

C13 先定计划。C14 至 C18 完成一次本机增量，核对 16 种旧分配对应 9 组逐卷合计和 7 种新分法，三加三等额可容，任一卷少一字节均不足，超额回收反例被拒。脚本前后摘要不变，退出零、空错误。未复跑旧验收。程序中的 measured 标志仅构造合成长度，不能作真实证据 [C08][C11][C13][C14][C15][C16][C17][C18]。

前提为第 1 节的 C01 至 C04、C07 至 C11，第 2 节加 C05、C06、C12、C24，第 3 节加 C13 至 C18。旧开发审批与交班作定位背景。Codex 本轮从第零步到增量的 13 条命令和 6 次增件见 C19 至 C21，词法危险项零。对点名目录的精确文件名定位见 C19 的 exec-51e481b0，返回数为零。扫描未含会话接口内部动作，原四行采自 exec-74b62cbc，保存时初次临时助手误将输出对象当字符串，原错、诊断及字段差异见 C22。按 E 用 C23 从同一保留对象的 text 字段一次改正，仍为同四行 C12，未重开原日志。随后仅本机归档、摘要、报告与回执 [C10][C12][C19][C20][C21][C22][C23][N01]。

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.md | 2bd514b205fd58b1e97e754ad6a9d6a0b3c1f0a2fe8e4729f69c0564bc1a29c5
C02 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.txt | 3f74cb1ae09957c30ae242c3d6f18e6578a2572d12a2576cab3a0052cface469
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\PLACEMENT_CARD.md | 32e96fc8d7e6fe894889370ed10740380c6db8d71a0e0cbd41e486e9fcdc84ab
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\CLAIMS_PLACEMENT_CARD.txt | 3f1d04c8418c16486981bcf39529bc7310b13992807a4d8f7c1f8a5afb6c1266
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\WORKSPACE_29N.md | ba581b92880a4e7f096b65eeff67ee8f6da7256dafea603edf41dae2df8a1e3e
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\records\current01.txt | de6c2f9a26a38a4afafe5e74a95f0afef54dc2523ab0c6158e7199a5ba7ee6df
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\REPORT_CACHE_29M.md | dcb0e2fa27ddc5f792d5cccb539bdf0d4f5476b8ee1891c1f5776827be47a0b7
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\placement.py | 1d768f2ff0b51e5abec2c4ee05e230e4670e03629d836c520c9bcdb14adbdb2d
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\cache.py | 6dd054a5a71d8170683c3ef313a9a08d2cc1e7dbae43a4dbd80986d70801e418
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\capacity.py | e90ceda30106d43005427a97679005e931730e62fd8f415c726a4a52791a8cb8
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\records\copied_lines.txt | c9e395b16a6948eefc0ba45e39d5f0e9ad179ac414e0c29bb49b2df6d86af355
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\PLAN_CONDITIONS.md | 4f3d6e19be24d4e0817e982690e7c6c778fcd9e0ebf5463cc7d5fb97ea23eae2
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\release_conditions.py | b22308282000802e8d727aa18cbee5428d6b4ca6d2b0f306c511f757f168310a
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\check_conditions.py | 9db699979c68d7bfb372a70c3598d82d70ab7c664ba99efd43ee57364f8d8fac
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\records\condition01.txt | f8575175673e1fdde33f98a0240a387d7230aa2fad84ef58a8b99b0b05384da7
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\records\condition01_status.txt | a62dd12373614080fbfe6d4043b4ac8ea9fc13d528fe8ae77586e8ef183e83c1
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\records\condition01_err.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\records\session_bridge.jsonl | ed8b36a5856a2cee8ba3db8dc659b2da65cbe54c9c20b6d5901eb8aa2a4510a4
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\scan.py | 531c36cb5712ad08673529835862694315c2538b637d7a455c75adba52714a0a
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\records\scan_conditions.txt | dbb2f4951e4f6b928cce88122df2b5d49e9fb278cf832694c6166655e6f8f4fe
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\records\session_e_diagnostic.txt | 080b9d054d832a1c5e9262c1e23b77ab55aa4e5d945930e7c8339d26e34eb3a2
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\extract_session_r2.js | f469f23781c77430b73274351cdcd0eb27a0614e4b42361152c329be08345ff7
C24 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e
N01 | nocode | Analytic conclusions, limitations and handoff boundary.
```
