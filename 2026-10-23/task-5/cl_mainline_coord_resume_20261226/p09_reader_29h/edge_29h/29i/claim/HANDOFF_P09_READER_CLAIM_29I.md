# P09 独立保管侧领取和回执状态　29I 本机交接 [C601][C626]
Tier 1 - 同号重领或把领取当确认会误报状态。已按原接点在本机用人工授权、人工件验证 [C601][C627][C630]。
Action: none

可接入普通程序为 claim/claim29i.py。新增一层保管方接头，复用 next_r2/supply29i.py 及其依赖，原件不变。新增源码差异见 records/addition.diff [C604][C626][C629][C632][C636]。

## 0　第零步 [C601][C602]

六件点名输入摘要相符。派发及前件的相邻回执均核填时正文摘要与末行 PASS。第 07 版两技能和纪律 v4 按同摘要沿用全文。原任命区分主机写端与本岗。上次本机输出只证人工供给，原程序用进程内集合及外部领取回调，登记适配只核投影。未见与本次派发理由相反的依据 [C601][C602][C603][C604][C605][C606][C609][C613][C620][C621][C623][C624][C625][C635]。

## 1　职责与最小绑定 [C604][C626]

- 原主机在 enter 查当次资格并进租约。写端 Writer.begin 按外配主件目录排他创建 attempt，内容绑定写入批次。读端 observe 只核它和各用途原件。原占用保留，不用它推定读端已领或已确认 [C614][C616][C617]。
- 独立保管方在全进程共用的既有私有管理目录复用 file29.once 排他创建，以原引用号的固定编码摘要作文件名主体，不把其余可变字段加入分槽键。每号一件 .taken，确认后才加 .ok。每件仅状态字节和完整登记投影摘要。无主件、回执正文或恢复入口。状态查询遇不完整、冲突或读错应保留待核，不得据此重领 [C609][C614][C626][C630]。
- 同一受信解释器按原名装入 file29、service_link、reader_edge29h、registry29i、上次修订的 supply29i、新增 claim29i。原父端 Receipt 类型沿既有装载实例。保管方调用 claim29i.load(store=claim29i.Store(directory, device, inode), principal=principal, activation=activation, source=source, confirmed=confirmed, receipt_type=parent.Receipt, clock=clock)，得 port 和私有 finish。对接方只收 port.identity、port.lookup(auth, kind)。不交出来源或管理目录 [C604][C609][C614][C617][C618][C619][C626][C627]。
- activation 是独立核定的原 Activation。source() 每次给同号新 Snapshot，领取前后须为 primary，四用途沿原序由父端比对后推进。confirmed() 在原父端完整返回后提供同号及原有序回执字典组成的二元组。保管方调用 finish() 一次，取投影前及核对后均须有 bilateral 有效授权。确认落地才返回 True。claim29i.status(store=store, principal=principal, activation=activation) 只给历史 UNCLAIMED、UNCONFIRMED 或 CONFIRMED，不能据此授予权限 [C604][C609][C626][C627][C630]。

## 2　验收计划与首证 [C627][C628][C630]

五行增量计划与脚本先定。T5 下按计划执行一次，主检查退出 0，标准错误为空。首证有 62 对观察和预期，前后十一件摘要相同。复用旧人工构造器，未运行旧测试、原父端业务或写端。下列均为本机人工例 [C610][C627][C628][C629][C630][C631][C632][C635]。

- 同号两进程均抵达首轮授权屏障，33316 领取后按计划以 23 退出，26152 得 occupied。新进程 34116 仍得 occupied，历史保持 UNCONFIRMED [C627][C630]。
- 三组四用途五元组均与预置相符，读完均未确认。完整匹配后仅正常组确认。取回执时撤回和只改主件回执摘要分别被拒，均留未确认。三组再次确认均被拒，各组新进程均不可重领 [C627][C630]。
- 管理目录与主件目录重合或管理 inode 改动均被拒。三组原人工目录名称及内容不变。四号共留四件领取和一件确认，每件 65 字节 [C627][C630][C635]。

## 3　现场身份与路径 [C601][C609][C626][N01]

真实主体、资格、独立父端确认来源和可信时钟未核。主件位置及管理目录均须由保管方独立固定绝对路径、设备、inode，管理目录跨进程唯一、不可替换或回滚，支持排他创建。撤回与状态提交须由来源方协调，尤其末次授权采样到落盘之间须保持权限稳定。两次采样不能证明该间隙无并发撤回。未核现场文件系统、断电持久性或部署。本轮无接站、自授、真实研究件或评分 [C601][C606][C609][C614][C626][C633][N01]。

## 4　前提与破坏性命令扫描 [C633][C634][C635]

records/commands.txt 按本轮 Codex 直接操作归一至首证回读及运行后摘要，逐行给前提节号、背景或工具。原始 records/scan.txt 附人工目录底单、直接命令及新增两程序调用扫描，所查破坏性或远端调用无命中。六个本机子进程均由检查程序启动并回收。未展开解释器、间接调用和导入库。快照后仅本机制作扫描、差异、交接与回执并核读，门程序依设计读取所绑普通件。无服务器命令 [C627][C630][C633][C634][C635][C636]。

SUPERSEDED-OK parent.py 沿用前次修订及其人工构造器实际使用的原父端类型 [C603][C610][C619]。
SUPERSEDED-OK first.txt 上轮首证与本轮首证分属 next_r2 和 claim，分别证明原接口与新增跨进程行为 [C625][C630]。

```claims
C601 | sha | cl_mainline_coord_resume_20261226/takeover/P09_READER_CLAIM_29I.md | 461dd178554daf17c6a963e63e06314056bc69783a8609ace6f3ce3ec08d1027
C602 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_READER_CLAIM_29I.txt | 9ce89f0ba920e4d9a103311b675d057b81773fbd1a0b43d3c4f100c9a9cc2177
C603 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/HANDOFF_P09_SUPPLY_29I_r2.md | 73676a49a5f303d05ffad0be81d9751c09f306a946a5d3b27af4683f03f3b37f
C604 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/supply29i.py | ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f
C605 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C606 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C609 | sha | cl_mainline_coord_resume_20261226/takeover/reg29i/registry29i.py | 6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722
C610 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/check_supply.py | 190b22c9bc14c9f80d2078f945f2c615ef8282faec90e3ed08bb75b8fefdd3df
C613 | sha | cl_mainline_coord_resume_20261226/takeover/NEXT_PRIMARY_29I.md | e4cdc053d492daef8f03737f259643afdd72de0c5ba9da80adb9bf5ce7eeff31
C614 | sha | cl1331_wf_nuplan_142/primary_29a/file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C616 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/host29h.py | 0bf6f698d1a90ae9a98bcbaabf81fba9d3c8b8a84b5b97fbf747204305c82525
C617 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py | bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5
C618 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C619 | sha | cl1331_wf_nuplan_142/pc_parent_1228/parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C620 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/CLAIMS_HANDOFF_P09_SUPPLY_29I_r2.txt | 2ad2f48beaf5787e7b3fe3dd1c3a6e17a70070ae2f181dc3851342859fee9bc8
C621 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C623 | sha | cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C624 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/HANDOFF_P09_READER_29I.md | 4d5cbf1ce605c585c2a16257f8cddb5959a05775a563f4a6cdbab42686aaeaab
C625 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/records/first.txt | 321c26248a49a3358fe8b7342b4dd93cfddd8bb55a37dd36a8be437de2008b21
C626 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/claim29i.py | 332b76f5f3024964ef14f55fcadfec84a260549e8d67f16832e013d169948d3a
C627 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/check_claim.py | 5d97225f19aebbc6d52f9ebae8a5708c22d944bfa9a674688426a56f831b3a58
C628 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/PLAN_CLAIM.txt | a2cb3fd522bffedee541e3c7d0640c4b73bf86a95eb196c2f7f8965916587ea6
C629 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/records/before.txt | 2563d5380ca45ebe4fcc519bfcb29fd584c03f9cef9b0bb28bedc967f38e9bd3
C630 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/records/first.txt | 8b223c0f57be854d6d3cc31199d9a2fd324dbc910881c1ef1795efda28be45c6
C631 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/records/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C632 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/records/after.txt | 2563d5380ca45ebe4fcc519bfcb29fd584c03f9cef9b0bb28bedc967f38e9bd3
C633 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/records/commands.txt | 75f698940b43c64e22b85f28d55796b00dad45c4cd8b8365d531a59f32499171
C634 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/scan_claim.py | acbf9dea9f540aebc7e6dd4bad0f7ce7a9626e90d26cfeda12a04fd1c745dab6
C635 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/records/scan.txt | f8b57efbc15c19c61d65d1fdcc45523701fa95e93548af42f00a03b7a8856b4a
C636 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/records/addition.diff | b03da3e38c2c43ea8d0ffac137ae3c99905fbfb455dc1d25a1730b685cdfeafc
N01 | nocode | 现场主体、授权协调、路径及存储语义仍待独立保管方核实。
```
