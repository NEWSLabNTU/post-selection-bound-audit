# MTR WOMD 末版记录的阶段目录接入　原岗本机交班 [C800]

Tier 1 - 合法名称与正确摘要仍可能对应错误目录，必须在整批请求前把每件绑定到本次交接 [C800]。
Action: none
台北 2026-12-27 01:47。一条本机专项通过，九件路径逐项相符，十二个单字段反例均为零请求。只交工程候选，旧版仍禁用，新版没有现场许可 [C800][C814][C721]。

## 0　第零步及原因 [C800][C801]
为定位本单指定的写入目录，先查看旁证开头及派发中的目录行。正式核验先确认旁证存在、文件摘要、末行通过与填时后绑定，再核派发原文。另核十二份点名文件的摘要及上一交接的旁证，原始观察与预期均留存 [C802][C803][C804][C805][C721][C722]。
common41.py 第 81–86 行给出主根、备用根下的本次运行目录及种子目录。seed41.py 第 164–185 行还要建立阶段目录并把它放入 folders，store41.py 第 81–88、201–205、218–231 行将末版名写在该阶段目录下 [C19][C690][C691]。
旧 join27.py 第 126–135 行与旧手例第 99–108 行直接在种子目录拼名，少了一级。原交接已披露，派发原因与原件一致，未发现相反原证。本次未改前件或验收标准 [C708][C709][C720][C721][C800]。

## 1　新件与确切接点 [C806][C807][C808][C809]
在本目录另存 join_route27.py，SHA-256 530648fe458c794d691cef6cb0e0bcb5f40fb20bf21abfe22b9337e785fb2841。仅替代旧候选的路径接法供审，原件留存。records/route.diff 是与上版的完整差异，生成前后旧件摘要一致 [C708][C806][C807][C808][C809]。
候选第 99–187 行 _route_files 在 projection 内先生成整批的每颗每臂三元组，即末版名、确切绝对路径和原摘要。原 fetch 只在投影和整批身份核验后消耗该三元组。迁到并列目录后，原 reduce_join.py 引用显式指回原路径，原摘要不动 [C808][C809]。
第一项目录必须是主根下本颗 records_种子对应的 stage_XX。后续项限已交的同颗完成目录。第一阶段对应 finish_XX，其他阶段对应 finish_XX_of_YY，其中 YY 必须与首项所属阶段完全相合。按原最少两位十进制格式，不假定连续号 [C690][C19][C808]。
末版名按原交接 receipts 的合法最高版本核定。首版无数字，后续从二开始，按长度再按字典序比较。逐件核对 F_statistics、F_acted、F_product 的名字、摘要、唯一份数、已交目录及归属证明。完成目录号与文件版号无推导关系 [C18][C505][C808]。
未改变一次性计次、原序、速度与支持缓冲共用、两次实际分析和确认后才进入正式批的接线。这里只按差异核范围，未运行整套封装、速度、统计或前单手例 [C708][C809][C810][C800]。

## 2　一条计划和首次原证 [C812][C813]
计划与脚本均在首次运行前固定。records/check_route.py 的 SHA-256 为 54a040f812a0a9255ac51eb4d7d3f8665a9d5394d5d0e29a96e6e965724ffde0。计划正文填时后 SHA-256 为 9dec879b078807517aca1a4f6285500f3d39a45a24bbc3d5861493ad2e1f60e0，原文证与旁证均保留 [C810][C811][C812][C813][C815]。
仅从已核候选语法树抽取上述路径函数，未装入其他入口。内存手例覆盖单阶段、第一阶段后分存、第二阶段和独立获准的备用完成目录。九个请求逐件比对手列路径、末版名与假摘要，例如第十版统计件落在 finish_01_of_02。核验脚本和候选前后摘要一致 [C810][C814]。
只把最后一件改到未交的 stage_03，末版名与摘要均保持，按 not-handed 停止。改到另一个已交但不属该件的目录则按 ownership 停止。再分别单改种子父目录、串颗、阶段归属错或缺、重复目录、缺逐件依据、错批备用授权、异摘要、非唯一副本及旧名。共十二例都没有请求任何成员 [C810][C812][C814]。
所有路径均来自手例字符串，没有文件访问来验证实际位置、属主、链接、存在性、数据或现场权限。首次输出为 records/check_route.txt，不用这份通过凭据替代原域核验 [C800][C810][C814]。

## 3　可信外层须证明的事实 [C800][C808]
原域先把本号已认证的放行、角色、主根、末次交接及检查与原批投影核同。外层从 HANDED 同级的 folders 和 handed 分别取目录序列和种子、原索引及 receipts，核对同次 CHECK 的目录范围和验收身份。候选按既有投影摘要验整批，x.evidence 必须由保管端绑定到这颗原交接 [C690][C18][C331][C708][C808]。
只有一个已交目录时，已认证的末版名、摘要、验收范围及唯一性才能把位置限定到该目录。多个目录时，folders 只列范围，receipts 只列名称和摘要。STORE 的 sealed 行在第 196 行只记录事件、臂名、摘要及字节数，外层另附时间。相同磁盘上的多次完成不能凭此行定位。通过验收、目录顺序、命名后缀、最近时间或单方声称一份也不能分别证明逐件归属 [C17][C18][C19][C690][C691][C805]。
多目录须由保管端依据已认证且同时包含确切目录、成员名、摘要和唯一性的逐件留证，或另批的等价最小投影，提供 lease.location_pins 按角色及种子十进制字符串索引的独立绑定。该证明须覆盖全部本次已交目录内的唯一归属。原验收第 124–135 行会跨目录定位，但此处不调用它，不列目录、不试开、不寻找副本 [C17][C800][C808]。
本次选用 members-v1 的顺序数组摘要。依次绑定版本标识、批次、种子、交接摘要、原序 folders 及三件固定顺序的臂名、末版名、原摘要、目录和唯一份数。批次由角色、主根、放行摘要、行政摘要组成。编码沿函数的紧凑 UTF8 JSON。独立依据先于待核对象，禁止把待核路径自己算的摘要充作凭据 [C808][C810]。
备用根只在原批准的 spare_root 与 run 合成确切运行目录，且外层另给 lease.spare_pins 对应角色的独立授权绑定时可用于完成目录。spare-v1 绑定同批、备用基根和运行名。无此权限或无法核同则停。新绑定仅为接口，实际可供证明及授权均未核，不预先取任何后批资料 [C19][C690][C800][C808]。

## 4　前提文件与破坏性命令扫描 [C816][C817][C818][C819]
前提底单 records/premises_route.tsv 逐行列前提、背景或工具和所支持章节。原始调用记录 records/calls_route.tsv 及原样扫描 records/scan_route.txt 随交 [C816][C817][C818][C819]。
仅本 Codex 会话此单第 29861 行至快照第 29998 行，共十七条工具输入及本机包装函数。两处词法命中在第 29928 行，均为 Python 长度大于一的比较。无破坏性文件命令或服务器命令，无 SSH 号和机时 [C806][C817][C819]。
词法扫描未展开文证工具的内部依赖或解释任意脚本。快照后只整理本批原证、新增本交班和运行原绑定文证工具及核收相邻回执。本机本单未发现应有而缺失的交付前提，第三节的外层资料本次不在实查范围，未为此列查目录 [C800][C811][C816][C818]。

```claims
C800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_SPEED_ROUTE_PC_20261227.md | 07fca56d25913d954a31f72edbfb1513e02b191711ed16be2d71229e27f30c14
C814 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\check_route.txt | 2743ad25438a6ca0e0783d1750346f34c9927ccbf1367ac02ae87fb782498b75
C721 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\HANDOFF_JOIN_PC_r2.md | 22b9f4aea3336636b06d6799b047cf332537a9caec97080522cfab1701fd47d4
C801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_SPEED_ROUTE_PC_20261227.txt | 38c19e833ee509feb8870bc026d28f53ebf35f8eeec85b736665b04393d97f3a
C802 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\step0_route.py | 013c961649de702e8c32fdedd62cdb78ff8147be72a70021ad6f5bbb2b02a34a
C803 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\step0_route.txt | 0424326f3ea7502d7d2faa577c77f10ebdfca121dd3c7097321d821f480962c6
C804 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\source_route.py | dd5ec64c1a67c084c32660cd4addc5e76a6be358ee331ca9f405d3d724b45bbd
C805 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\source_route.txt | 50ab4f650ab5a507c899b10cf053619acb0f6546140359a18b70138d8768afc6
C722 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\CLAIMS_HANDOFF_JOIN_PC_r2.txt | f8450bfb875bc4c18c09b1db73ad55c0cfec350fd4e648917d27d4312aed8d69
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C690 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76
C691 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\store41.py | a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669
C708 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\join27.py | ced961086992e4bfd9d5887b623d532d075e183f16beab7b97577035e1d37e13
C709 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\check_join.py | 51ca82b463aea7df246927bb53e6ce2b367f68306febc5256dff303e4dc94e97
C720 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\layout_note.txt | 50ddd3f390e9d6dfcf8e54068e1ddce1a8465fd8d250c170aa525030a08a4f32
C806 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\build_route.py | 5c7f2bbfd603efd66168b5731c4c0f54cf4503512b8f486efa4ee4fbd8400076
C807 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\build_route.txt | 5e95991882bfa45ed79aa493c637c6f30f6bd618b4d7ba42ab28deba39b6d4f7
C808 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\join_route27.py | 530648fe458c794d691cef6cb0e0bcb5f40fb20bf21abfe22b9337e785fb2841
C809 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\route.diff | 22d175ea6130a1e26971f61d7917f16cb3435516b5540e0443b02b02fb16c199
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C505 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C810 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\check_route.py | 54a040f812a0a9255ac51eb4d7d3f8665a9d5394d5d0e29a96e6e965724ffde0
C812 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\PLAN_ROUTE_PC.md | 9dec879b078807517aca1a4f6285500f3d39a45a24bbc3d5861493ad2e1f60e0
C813 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\CLAIMS_PLAN_ROUTE_PC.txt | 869ce1774125d6f9b2a398924e45d6986da19351401b05efe3157c481d059a7a
C811 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\doc_route.py | 47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c
C815 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\doc_route_PLAN_ROUTE_PC.txt | 0128eca07ab59d2b1c48a3090cf068ca06b720364ecf9c1d3157ae339f195f1c
C331 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\read54.py | 7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C816 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\scan_route.py | ff84537252401efd4f99ad17b80546af19816f12f118fa6f4bfb4961c3e9bed3
C817 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\scan_route.txt | add1fb5ef2c6e7136844d868f6baba54c80d18cccd2d40ea538f05cdefa07507
C818 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\premises_route.tsv | c7255dee01f66e1715732d43b3fcdb6e0e84e89f6c6604334b9a0187830492eb
C819 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\records\calls_route.tsv | ea8c8d316c5c1a2172acc7b0ffb63e020b1a6760420a02bcd703d6784c6b3c5a
```
