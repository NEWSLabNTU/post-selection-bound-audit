# P09 独立保管侧领取、确认与撤回的临界区 [C701][C727]
Tier 1 - 末次采样后若可撤回，最终登记可能失真。本件仅交本机适配、人工竞争与接入前提 [C701][C708][C731]。
Action: none

第 3 项本机增量通过。新增 critical/critical29i.py，差异见 records/addition.diff。原 claim29i、读端和写端均保留，先前独立回读结论不变 [C705][C708][C710][C712][C716][C727][C730][C733][C737]。

## 0　第零步与原持锁区间 [C701][C702]

新单五件及第 3 项引用的前件核得原摘要，派发和两份独立读端交接的相邻回执均核填时正文及末行 PASS。两技能沿第 07 版同摘要全文，纪律 v4 同版。原角色和授权分开，旧联调四回执及主件后撤回的收件结论与原输出相符。未见与本项理由相反的依据 [C701][C702][C703][C704][C705][C706][C707][C708][C709][C710][C711][C712][C736]。

写端 writer29i.py 第 234–242 行要求物理租约已归还才能正常返回。主机将 release 转交原租约。人工联调 pair.py 第 184–197 行先验归还，后调私有 finish。原 claim29i 的末次 live 与写 .ok 分开。点名程序未提供贯穿最终登记的撤回互斥证明，故补保管侧接头 [C713][C714][C715][C716]。

## 1　最小接法与现场前提 [C716][C727]

1. 原保管方在同一受信解释器沿原名装入既有模块及 critical29i。构造 c = critical29i.Custody(principal, activation, store, mutex, source, confirmed)。前五项依次为独立核定主体、同号原 Activation、原管理 Store、原受托互斥锁和实时 Snapshot 无参来源。末项为已完成父端返回的同号回执投影。不得从写端填入这些信任依据 [C708][C716][C717][C719][C720][C721][C722][C723][C727]。
2. 用 port, finish = critical29i.load(custody=c, receipt_type=parent.Receipt, clock=clock)。给原 run_once 的 reader 参数只传 port。领取锁覆盖初核、排他写 .taken 与复核。常规 lookup 沿原顺序，原父端完整返回后保管方调用私有 finish() 一次。锁从核权限、取回执、原逐项比对，经末次权限与双目录复核，直到 .ok 登记完成。登记状态沿 claim29i.status 查询，异常不得据此重领 [C713][C716][C717][C719][C720][C721][C727]。
3. 撤回方用 with critical29i.exclusive(c) 包围原有撤回更新，释放前须对后继读取可见。其他影响同号登记和权限的变更同锁。锁须由独立保管方预先提供，在所有相关进程间共享且不可重入，acquire() 成功返回 True，保持至 release()，不得途中失效。回调持锁期间不再申请该锁，不等待写端。source 也须能在普通读出时安全取当前投影。程序内另有仅防重复调用 finish 的本地锁 [C716][C727][C728][N01]。

真实身份、授权、锁的来源和全体参与方遵守情况、目录保护及存储语义未核。外部若只提供进程私锁或绕过同一锁撤回，本机结论不能外推。现场锁释放或写入异常须保留待核，不能把异常等同登记未发生。本轮未接站或创建服务 [C701][C708][C727][C734][N01]。

## 2　验收计划及首证 [C728][C729][C731]

四行计划先定。按计划运行一次，退出 0，标准错误为空。52 对观察值与预期相符，十四件运行前后摘要相同。仅借原人工构造器准备新场景，未重跑旧验收或联调。一个本机工作线程与主线程争同一把人工锁，以首次即时取锁失败作为阻塞证据 [C718][C728][C729][C730][C731][C732][C733][C736]。

- 领取先取得锁，撤回等待后见 UNCONFIRMED，后续读出被拒。撤回先取得锁，领取等待后被拒，仍为 UNCLAIMED [C728][C731]。
- 最终确认先取得锁，撤回在回执返回后、登记前争锁受阻，进入后见 CONFIRMED，撤回保留历史。撤回先取得锁，确认等待后被拒，未取投影且维持 UNCONFIRMED [C728][C731]。
- 缺保管对象、主体、锁、登记或管理目录身份不符，均未领取。最终取锁失败、失权、异批、登记目录 inode 改变均未取回执且保持未确认，重复调用被拒。全部场景仅正常确认生成一件 .ok [C728][C731]。

## 3　前提与破坏性命令扫描 [C734][C735][C736]

records/commands.txt 取本轮 Codex 操作至首证回读、复核摘要及取既有扫描模板，按前提节号或工具逐行标注。records/scan.txt 附原始扫描与人工目录底单。所列直接命令和两件新增程序的直接调用未命中所查破坏性或站端动作。未展开解释器、导入库和间接调用。快照后仅制作并核读扫描、差异、交接及相邻回执，门程序依设计读取所绑普通件。无站端命令、受限实物或评分 [C703][C728][C734][C735][C736][C737]。

SUPERSEDED-OK host29h.py 取写端交接固定的 edge_29h 版本 [C710][C714]。
SUPERSEDED-OK parent.py 取原回执类型及原人工构造器所用版本 [C708][C718][C723]。
SUPERSEDED-OK first.txt 统筹联调与本岗临界区首证分属 pair29i 和 critical，两件用途不同 [C712][C731]。

```claims
C701 | sha | cl_mainline_coord_resume_20261226/takeover/NEXT_RUNTIME_PRIMARY_29I.md | d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96
C702 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_NEXT_RUNTIME_PRIMARY_29I.txt | b6892363d3d72a8c12b93ac5d68296b3fcce51341115511f897504a50ec3f72b
C703 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C704 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C705 | sha | cl_mainline_coord_resume_20261226/takeover/records/accept_late29i.txt | d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21
C706 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/HANDOFF_P09_READER_29I.md | 4d5cbf1ce605c585c2a16257f8cddb5959a05775a563f4a6cdbab42686aaeaab
C707 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/CLAIMS_HANDOFF_P09_READER_29I.txt | b0ac793bf0352f55afdc648fb48740a8bc54b0c6238102b6a2f7e9b6c6a708f2
C708 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/HANDOFF_P09_READER_CLAIM_29I.md | ddb7ba61481dd1bf1079f554e0813deba18de2446f68cf877b8844cae2c4d064
C709 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/CLAIMS_HANDOFF_P09_READER_CLAIM_29I.txt | 6d2895cd459a2a8da04a31dab1f06e8b8c829582cc585c5946ca3756b4844266
C710 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/HANDOFF_P09_NEXT_29I_r2.md | 48d4bda2ec370cd14d9c6c8a0e8ca37af84760a70c9251db8ae49989dc565181
C711 | sha | cl_mainline_coord_resume_20261226/takeover/pair29i/PLAN.md | 09811c7689612ca0eec87f73dc23c6ad9605edad2bc1290acfb2ad30b639facc
C712 | sha | cl_mainline_coord_resume_20261226/takeover/pair29i/records/first.txt | 94a549338b03d8ce2e9b036770a3471be6eaa48b29b905973b80621757a15127
C713 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/writer29i.py | a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e
C714 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/host29h.py | 6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65
C715 | sha | cl_mainline_coord_resume_20261226/takeover/pair29i/records/pair.py | 86967342347bd0558c7b3080ffe07bb222f7de2f7ac03ca1e8c5f45e253c0b9c
C716 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/claim29i.py | 332b76f5f3024964ef14f55fcadfec84a260549e8d67f16832e013d169948d3a
C717 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/supply29i.py | ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f
C718 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/check_supply.py | 190b22c9bc14c9f80d2078f945f2c615ef8282faec90e3ed08bb75b8fefdd3df
C719 | sha | cl_mainline_coord_resume_20261226/takeover/reg29i/registry29i.py | 6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722
C720 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py | bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5
C721 | sha | cl1331_wf_nuplan_142/primary_29a/file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C722 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C723 | sha | cl1331_wf_nuplan_142/pc_parent_1228/parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C727 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/critical29i.py | d7c987a67c7f9495278c2035203a89104528634a4671b0f8eba6dc71cc7e8665
C728 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/check_critical.py | fcdd782924885badddb4a49e24ee14ce728a899428e3eacdee5d152c025f6540
C729 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/PLAN_CRITICAL.txt | 1b8758e15924b3cf73cb640c916ff0f93dbb3e11f22a8c192f0738ac3ccf4089
C730 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/records/before.txt | 221e8940d4ffea0974c97b03e2e9c576a2d7c41bd9af7d57654e560d28b8d0b5
C731 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/records/first.txt | a533ade0aa435946c951790113625046f75e92e6726d2bb609576a211414df7d
C732 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/records/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C733 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/records/after.txt | 221e8940d4ffea0974c97b03e2e9c576a2d7c41bd9af7d57654e560d28b8d0b5
C734 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/records/commands.txt | 4b826cbd73ace60528c8d2b055027ef0753f0dc4a509900550d1c9d63e57f3be
C735 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/scan_critical.py | e44ac0af8d4229efa0e570e823c25f2ecb218f95cea9c209f5c9c6428058d946
C736 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/records/scan.txt | 71e99b217a3beed85a89fa586bde9f3b5665a3bc6290fd6f8d5c794d5b8a15d4
C737 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/records/addition.diff | 5c532095be175a8901725837bc91aacc56fe33117c6699a1b88dafcc8532c870
N01 | nocode | 现场身份与锁的可用性、撤回协调、目录保护和存储语义均需保管方独立落实。
```
