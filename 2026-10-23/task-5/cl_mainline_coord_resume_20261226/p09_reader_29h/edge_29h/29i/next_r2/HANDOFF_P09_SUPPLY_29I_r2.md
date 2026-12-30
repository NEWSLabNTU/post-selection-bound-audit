# P09 独立读端供给与确认　29I 修订交接 [C501][C508]
Tier 1 - 误取确认字段会中断回执核对。保留首错，按原类型和原预期复核本机修订版 [C501][C503][C504]。
Action: none

供统筹接入的读端为 next_r2/supply29i.py，取代 next 中的失败候选。四用途读出通过，完整人工父端投影确认通过。真实登记、认证、原域回读和评分均在本次验收范围以外 [C501][C506][C510][C524][C525][C528]。

## 0　第零步及首错

六件点名输入摘要一致，修正派发和原第 2 项相邻回执的填时正文摘要及末行 PASS 均相符。第 07 版两技能和纪律 v4 按同摘要沿用全文。核原类型、原计划与首错，未见与修正依据相反的证据。原轮完成四用途和十六次取样，首次确认抛出 AttributeError。两个同源文件名引发的文稿门拒绝亦保留 [C501][C502][C503][C504][C505][C506][C507][C508][C509][C512][C513][C514][C518][C519][C532]。

## 1　字段与保管方接点

先记录 FIELD_BASIS.txt。service_link 的 Binding.package 和 Binding.keys 由 Outputs.read 依次传给原父端 Receipt 第三、四项。只在 finish 第 80 行将读取改为 actual.package_sha 和 actual.key_sha。其余字段、顺序和核对逻辑沿原件。差异及逐字节复核见 C523、C532 [C503][C507][C510][C522][C523][C524][C532]。

受信读端按原名装入 file29、service_link、reader_edge29h、registry29i 及修订供给模块，共用原类型。调用 load(principal=独立主体, take_once=一次领取, source=实时投影, confirmed=确认投影, receipt_type=原父端的 Receipt 类, clock=可信纳秒时钟)，返回读端端口和由保管方持有的 finish。仅端口的 identity 和 lookup(auth, kind) 接原调用者 [C503][C507][C515][C516][C517][C524]。

保管方的三个无参回调分别交付本号既有 Activation、每次新取的 Snapshot、原父端完整返回后的同号与有序回执字典二元组。初始登记含引用号、完整绑定、固定目录及设备与 inode、有效区间。实时来源须在原父端比对确认后才准下一用途。进程内防重覆盖同一装载实例，跨进程一次性、不可换址、时钟、撤回、独立凭证和确认来源均由原保管方保障。人工例未证明这些现场条件 [C503][C508][C515][C516][C524][C525][N01]。

## 2　复验

在新目录 next_r2 按原计划执行 python -IB -X utf8 check_supply.py 一次，退出 0。检查脚本与首版逐字节相同。计划只更新目录和供给程序摘要，原预期一致。运行前后八件摘要逐一相同 [C511][C513][C525][C526][C527][C528][C529][C532]。

- 读出通过。primary、prior、forced、bilateral 依次核对人工预置五元组，四次读出共十六次实时取样。确认前取证次数为零。同号再领、同号错误重交、用途跳级和重复均拒绝。末次投影撤回或换号均未采纳，重试及确认均被拒绝 [C515][C516][C524][C525][C528]。
- 确认通过。完整同号人工投影返回 True，确认来源只取一次，重复确认被拒。部分读出、缺投影、异号、改主件摘要、少末件均未确认。人工源直接构造原父端回执类型，本轮未运行父端业务流程或写端 [C503][C524][C525][C528]。

## 3　前提与扫描

records/commands.txt 归一记录本次 Codex 修正指令至复验输出回读，列各项角色及所支撑节号。records/scan.txt 为原始扫描结果。所列直接命令及两件程序直接调用未命中所查破坏性或远端操作。未展开解释器、导入库及间接调用。快照后仅制作扫描、交接、相邻回执并核读，门工具按设计读取普通绑定。无站端命令、实物、真值或评分 [C505][C530][C531][C532]。

SUPERSEDED-OK parent.py 取修正派发 C4339 指定的父端及原检查程序实际导入的 Receipt 类型 [C501][C503][C525]。
SUPERSEDED-OK first.txt 首轮标准输出与 first_stderr.txt 同次互补，修订轮输出另存于 next_r2 [C504][C512][C528]。

```claims
C501 | sha | cl_mainline_coord_resume_20261226/takeover/P09_READER_FIELD_29I_r2.md | 1a3d53784da6668b067dde4e60f25429b41472b40da330d469a2551df58159b0
C502 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_READER_FIELD_29I_r2.txt | 01904e10764f3d39d82a853b0cfd15f48571a9f0b0301546177e3ee79e6fbdf2
C503 | sha | cl1331_wf_nuplan_142/pc_parent_1228/parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C504 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next/records/first_stderr.txt | 5a31a91462a4985af579542e0c0e48e369757b5b95365d93591d05411fadb082
C505 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C506 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C507 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C508 | sha | cl_mainline_coord_resume_20261226/takeover/NEXT_PRIMARY_29I.md | e4cdc053d492daef8f03737f259643afdd72de0c5ba9da80adb9bf5ce7eeff31
C509 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_NEXT_PRIMARY_29I.txt | 80e85a22fadbc76571a408fe5179f2dde9a1a9a528ba1a9eaeebd7be66d1c2c3
C510 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next/supply29i.py | ca4ad19714031b96ea14b558bb4e36e03bb0ca9cd6758bb750441bd24c534cdb
C511 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next/check_supply.py | 190b22c9bc14c9f80d2078f945f2c615ef8282faec90e3ed08bb75b8fefdd3df
C512 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next/records/first.txt | 8c24b4187b0169fc53b5d488e213e1a4755c8feec57ca2634639e0a95765a978
C513 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next/PLAN_SUPPLY.txt | 45ac235fec209f1f4fac2265d34d2491ca655ee129665a92a6e8adcc4ccb11ff
C514 | sha | cl_mainline_coord_resume_20261226/takeover/records/reader_review_first29i.txt | 0787c979b08d279ebf66dbd3087535a7a8213a9347fdf1180006b6ff14eb547c
C515 | sha | cl_mainline_coord_resume_20261226/takeover/reg29i/registry29i.py | 6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722
C516 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py | bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5
C517 | sha | cl1331_wf_nuplan_142/primary_29a/file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C518 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C519 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next/records/stop_gate_first.txt | b2789b106187b1de41aaf68da3659db2006cf26e08aaed36626e39445b4a3eeb
C522 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/FIELD_BASIS.txt | 95155dc8c14cfaf5f24f8d3e6683067d58bb5db420d456f72ed430a11f1c99f3
C523 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/field.diff | 8b40545a64227f63cf315b3b64c117ef594db7ba1567c8718b9e60d7bb8bef97
C524 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/supply29i.py | ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f
C525 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/check_supply.py | 190b22c9bc14c9f80d2078f945f2c615ef8282faec90e3ed08bb75b8fefdd3df
C526 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/PLAN_SUPPLY.txt | 7026503cfc9c2470002d15668f46fdd068a8115d8fef534746a8839feef0959d
C527 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/records/before.txt | c68887ee146fdeaaf0bb8ab094d6d361c27071ca4907453cef67cbb033a5ea30
C528 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/records/first.txt | 321c26248a49a3358fe8b7342b4dd93cfddd8bb55a37dd36a8be437de2008b21
C529 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/records/after.txt | c68887ee146fdeaaf0bb8ab094d6d361c27071ca4907453cef67cbb033a5ea30
C530 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/records/commands.txt | 9b6645b4f1f7b4b7c7a12f091bc68d05e9f41c34f900a1b5d76ad9f63b7a6ebe
C531 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/scan_r2.py | 9a64f8588f0add4f6dc0bc4bfe86f5c236e93302df7cdc986b631423631238cb
C532 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/records/scan.txt | d5fc458ea7219898c49106adcded1f8755d1cbeedb5f8fb35d2782e1c2f400bf
N01 | nocode | 现场信任、凭证和跨进程保证仍由独立保管方提供。
```
