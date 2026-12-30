# P09 独立读端部署前件　29I 第 5 项 [C301][C306]
Tier 1 - 接口存在容易被误作现场服务已可用。按独立登记和装载证据复核 [C301][C316]。
Action: none

交统筹的本机只读接点为本目录 locate_reader29i.py 中的 locate(*, registry_type=None, loader_records=None)。完整文件身份见 C319。原业务接点为上层 reader_edge29h.py 中的 Reader(service, registry, principal) 和 lookup(auth, kind)。定位只在既有读端解释器内调用 locate。业务接点留待单独授权 [C301][C304][C312][C319]。

## 0　接收

九件点名材料与给定摘要相符。29I 修订派发、29H 任命和读端增量三份回执均核填时后正文及末行 PASS，另核写端交接及旁证。第 07 版两技能与纪律 v4 沿同版全文，实测摘要见审计。原批复四处修改适用于四格造数。本岗仅接 P09 读端。未见与派发理由相反的原证 [C301][C302][C303][C304][C305][C306][C307][C308][C309][C310][C311][C315][C327]。

## 1　已知接点与现场缺项

| 前件 | 已有依据 | 原域仍待提供 |
|---|---|---|
| 运行环境 | 读端取当前 Python 可执行路径、版本元组及平台。29H 的装载顺序为 file29、service_link、reader_edge29h，三者只用标准库。完整预期逐件见 C313、C314、C312 [C312][C313][C314][C317][C318][C319] | 241 独立读端解释器及实际模块位置、对应装载记录。未指定主机进程或站端目录 [C301][C316][N01] |
| 版本与类型 | 原装载器按固定源码缓冲核摘要再编译。Reader 与上层应共用同一 service_link.Binding 类型，Permit 来自同一读端版本。29H 已核合成衔接 [C308][C310][C312][C314][C316][C317][C318] | 可信装载者按导入名给普通字典，每值为实际模块对象与当时编译字节的二元组。只读定位核对象同一性与摘要。缺当时缓冲留 NO_LOADER_BYTES。单凭路径不能认定版本 [C319][C324] |
| 登记服务 | pair_services_29h.py 第 257–279 行用局部类和人工登记，current 会追加判定，locate 返回夹具目录。公共类仅供静态核无参调用形状。两个签名满足时仍标 service_availability 为 UNVERIFIED [C317][C319][C324] | 独立保管方已有登记实现的普通版本与无业务副作用的可用性证据。所核材料未给现场位置或独立健康接口。缺类报 NOT_SUPPLIED。禁止用授予、查址或试读作探活 [C301][C306][C316][C317][N01] |
| 业务条件 | 本号授权、用途、批次、世代、双方身份、三成员、包、软件、外部版本、有序键和日期绑定均来自独立源。目录以规范绝对路径、设备和 inode 核回，两次登记夹住原件读取 [C306][C312][C313][C314] | 独立只读身份、认证回传、有效租约、原号排他和全程目录稳定性、读端资源及单独批准均待原域。现场分时及确切命令由统筹另核 [C301][C304][C306][C316][N01] |

定位函数仅看当前进程已有三个模块及受信方提供的普通类定义和装载记录。新解释器中的 NOT_LOADED 只说明当前进程尚未加载。实际服务状态不能由类名、手例或原开发环境推出。未创建服务，未接站、开实物、日志、凭证、账本或标签，未评分、未重跑联调 [C301][C317][C319][C320][C325][C327][N01]。

## 2　增量验收

本目录以 python -IB -X utf8 check_locator.py 执行一次，实退 0。运行前固定计划、程序和三件依赖，前后六件相合。首次输出保留本机解释器与三件已核普通源码的装载位置，编译输入逐件 MATCH。缺记录、加一字节、换同名模块对象分别得 NO_LOADER_BYTES、MISMATCH、UNBOUND_RECORD。人工类正例仅得 SIGNATURE_ONLY，增加必填参数得 INCOMPATIBLE，以属性替换得 UNVERIFIED。方法体和属性访问均设为触发即失败。缺类分支独立保留 [C319][C320][C321][C322][C323][C324][C327]。

## 3　前提和扫描

records/commands.txt 为本次 Codex 调用归一底单，至首跑回读，逐项记前提、背景、工具及节号。records/audit.txt 为原扫描输出，所查直接命令和新增两程序未命中所列破坏性及远端操作。检查程序的动态执行仅限固定三件逐一核过的同一源码缓冲。未展开解释器和库内部。其后仅制备底单、审计、差异、交接与回执。门工具按设计读取普通绑定，无站端命令或读数 [C303][C320][C325][C326][C327][C328]。

SUPERSEDED-OK PRIMARY_STATUS_29H_r2.md 只取第 2 节当时的合成联调范围，接续以 29I 修订派发为准 [C301][C316]。

```claims
C301 | sha | cl_mainline_coord_resume_20261226/takeover/RESUME_PRIMARY_29I_r2.md | 28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180
C302 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_PRIMARY_29I_r2.txt | 97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460
C303 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C304 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C305 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_resume_29i.json | 1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02
C306 | sha | cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C307 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C308 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/HANDOFF_P09_READER_EDGE_29H.md | 08054aaa82d4016ade347477f1b8b5372eee163c7a69a72f8c9fcad0dfa110e7
C309 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/CLAIMS_HANDOFF_P09_READER_EDGE_29H.txt | 9d5526e874d615053775e16abbbdd789dac06598996f8a1f820b8522cd6a8d4f
C310 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/HANDOFF_P09_EDGE_29H_r2.md | 5d89f680ec7027e23ded90a81ec77673790d390cbc94a853a4d313bec75876f5
C311 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/CLAIMS_HANDOFF_P09_EDGE_29H_r2.txt | 64a9c6536b89c644a918a3d71134afb6ef156f531b60c7196490ff21e05c072a
C312 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py | bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5
C313 | sha | cl1331_wf_nuplan_142/primary_29a/file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C314 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C315 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C316 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_STATUS_29H_r2.md | 276aa5195df2b8f01cb6bf0f637d6532cf5af1d599e6455f7296d925d64b0b20
C317 | sha | cl_mainline_coord_resume_20261226/takeover/pair_services_29h.py | 55f88327c7777a759120cf79f5dc9f1cd73ae869639faef64feca5b2bef3715a
C318 | sha | cl_mainline_coord_resume_20261226/takeover/records/pair_services_29h.txt | 962151cc1c9b0aca03cc480647cd2cc43005299fa1190af5acce26fcb87b4d69
C319 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/locate_reader29i.py | 83e710a159119f9e7e0b07b5e57f3166f34d43c5c861c577fbb11005b7bf1a75
C320 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/check_locator.py | 584f26e00c93a99a62f2cfb6395ce3fc9f206ad10ca50628f74d139b86a19c73
C321 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/PLAN_29I.txt | 7b906968de6bf85e3ba92e30bb9f1220571507f5c096996f21b5b2204b116152
C322 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/records/before.txt | 55264fbc0afcaf1f1c1364c8c00123eae15232cf4a50b51f4136b061d25fd07d
C323 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/records/after.txt | 55264fbc0afcaf1f1c1364c8c00123eae15232cf4a50b51f4136b061d25fd07d
C324 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/records/first.txt | 1d067c5c5d5c6f8f165a295819e404cf5f5faab034d11da3391ad643dd97ac3a
C325 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/records/commands.txt | ca005acfef0d00b59f3112890c3525e8618fc0d6a730969f074d1fcf9e6322c0
C326 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/audit29i.py | 231b69850374b33dd9d11a3cc7e9b43a5a929044a0cb601ffad74c1e866226ea
C327 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/records/audit.txt | 4d8346e1f3cded1e1d105742d2de945cb141c2c7c8e737cd9ebed510244e36cc
C328 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/reader29i.diff | 1f2bef6be5adfbfb1f9c45a6f559d0daa126e209ccb9e3d997da1eaf6dde9924
N01 | nocode | 原域缺项限本岗现有材料，未判断现场文件存在性或可用性。
```
