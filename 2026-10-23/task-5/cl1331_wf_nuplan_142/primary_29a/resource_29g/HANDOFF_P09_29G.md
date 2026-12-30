# Wayformer nuPlan P09　29G 两岗资源接入 [C701][C704]
Tier 1 - 资源重复计入或错误抵扣会误导容量判断，保留旧版本、逐阶段原数和手例供复核 [C701][C703]。
Action: none
台北 2026-12-29 00:45。**补充分析，非登记终点。** 已将 29D 分项接入两岗的资源计算。本机新增手例通过。真实驻留、工作区、承诺、核回端及权限尚无本次实证，维持未发。未接站，未取真实凭据、日志、账本或标签，未运行评分、前向或原有演练 [C701][C704][C720][C727][C730][C732][N01]。

## 0　第零步、既有接口和验收计划 [C701][C702][C703]

六件点名文件的摘要相符，29G 与 29D 两组旁证的填时后摘要等于相应正文，末行均为 PASS。沿第 07 版 research-core、research-analysis，核对纪律 v4 全文。29A 交接的原摘要和旁证相符。未发现与派发理由相反的依据 [C701][C702][C703][C704][C705][C706][C707][C708][C709][C723][C732][C733][C734]。

**复用范围。** 检视本岗原交付。29A 处理一次提交、独立核回与同一代借用。29D 的 capture 可按已知动作数抵扣，profile 第 212–213 行把主机、服务、旧结果、释放滞后与工作区列为待补项。LengthMeter 只计四次编码与核回长度。这些接口中未见同时核同源占用、两岗共池、在途承诺及分阶段余量的计算。旧数组、写回、跨进程和故障例均只引原据。本次没有改原接口或分析口径 [C704][C708][C710][C711][C712][C713][C714][C715][C716][C717][C728]。

**验收计划。** PROPERTIES.md 与 PLAN29G.tsv 先存九行性质、预期、来源、检查脚本摘要和单错用例。records/before.txt、after.txt 十件逐一同版。执行限本机 python -IB -X utf8 加 cases29g.py，首跑退出 0。检查程序只装入所绑定的旧计量模块和新资源函数，手例只构造整数与字段。新增两件的源码差异见 delta29g.diff [C720][C721][C722][C724][C725][C726][C727][C728][C730][C732]。

## 1　可直接交接的函数和口径 [C704][C713][C720]

入口为 resource29g.py 第 153–230 行 estimate(scope, shape, host=主机包, reader=核回包)。同进程沿 29D 的 budget29d_py39 模块及 Shape，原模块装载示意见 cases29g.py 第 19–25、59–64 行。第 28 行 hand() 给出字段齐全的两份纯造输入。此函数只收标量和行政代号，不自行寻找服务、读取快照、获取凭据或发出操作 [C713][C720][C721][C727]。

**计费。** 同一范围、同一基准时点、同一物理池只建一张底账。按原 15 个阶段逐池计算。阶段新增等于当时的原列项减同源已计数组，加本阶段主机剩余项、临时工作区、同池读端新增和同阶段其他承诺未体现量。原列内存含当次正文与回体，已计的父端回体不再计入读端。主机和读端在异池时分开算。原号占用、已写体和标记在卷上持续占用，逐件取整后累计。临时报文仅计原用途，不能将不同阶段的读端和主机各自最大值相加 [C704][C713][C714][C716][C720][C721][C727]。

**抵扣。** base 为本池已占，free 为体现 base 后的有效剩余预算，单位均为字节。charged 是 base 中与本次可能重叠的项目清单。数组源代号 source、类型 kind、原三颗串联动作顺序下从零起的 first 和 count 必须与主机独立列出的 reuse 相同。tp 只含轨迹与概率，p7 只含三指标。重复源、同类区间重叠、越界、错源、已计项合计超出基数均拒绝。原程序只抵已证明属于同一底层的字节，较大底层分配的余额留在原驻留中。仅相同尺寸不作抵扣 [C704][C713][C720][C727]。

**承诺。** 每池 promises 只列其他未结承诺的 source 和 total。同池 charged 中 kind 为 other、同 source 的 bytes 才可扣一次。未提供期间时覆盖全程。若原域已证只覆盖部分阶段，可给 during 阶段列表和同一 timing_scope，缺对应依据则拒绝缩短期间。本号不能作为另一承诺。时间代号只用于对应，原始时序和独立来源须由原保管端核实 [C701][C720][C727][N01]。

**输出。** 每池保留逐阶段 original、credit、new_listed、extra、pending、subtotal、with_base 和 missing。条件齐时才算该池 peak_added、peak_with_base 和 margin，依次为逐阶段新增最大值、加基数后的占用及 free 减新增峰值。负余量原样返回。缺项时 largest_subtotal 仅为计入已知项后的小计最大值，不能替代峰值。未知抵扣按未抵展示，故小计也未必是净增下界。工作区等只有下限时用仅含 lower 的对象，缺数用空值，已核为零才填零。角色缺失时仍保留可算写端项，所有情况下 issuance 均为 NOT_ISSUED [C720][C727][N01]。

## 2　手例和反例的实测范围 [C721][C724][C727]

以下全部为虚构字节，不能迁用到现场。两窗共 64 动作、31 个替换，三颗共用 60 字节掩码。主件阶段列项 288262，原驻留中两行轨迹概率和三行指标只抵 3000，本段新占 285262。其他承诺中 3000 已体现 1000，另 700 全部已体现，只加 2000。加主机余项 500、工作区 120000 和独立核回端 2000 得 409762。含原驻留为 419762，余量 40238。读端最大的 forced 阶段只与当时的工作区共存，合计新增 388146 [C721][C727]。

读端换到独立内存池的手例中，主机新增峰值 407762，读端为 94000，后者剩余预算差 4000。共享卷手例中九个文件最终逻辑量 2273，按 256 字节单元逐件取整为 3584。同卷其他承诺仅在主件阶段时，新增峰值为 4778。仅撤去阶段限定后全程计入，新增峰值为 7594，余量由正 1222 转为负 1594 [C721][C727]。

原始输出 records/cases29g.txt 含 53 行观察与预期。十个单错冲突分别覆盖重复池、重复承诺、本号重复、错源、错区间、二次抵扣、超出基数、缺时序绑定、跨快照和同一主体。工作区仅知下限时主件小计 309762，未给峰值或余量。缺读端、覆盖清单、承诺、卷预算、分配单位或单一体长时保留缺项。缺 prior 体长时当阶段留两倍未知量，末阶段卷上仍保留该缺口 [C721][C724][C727][C732]。

## 3　原岗最少参数与未证范围 [C706][C708][C720]

- **241 原评分主机保管岗。** 提供同批次、版本、世代和同一观察时点的 scope、独立角色代号 operator、内存及卷的物理池代号 ram 和 disk、对应 pools 的 base、free、charged、promises 及主机 reuse。另接原 Shape、指针字节 ptr、卷分配单位 unit、原三类日数和 days、四用途编码体长 lengths、逐阶段 workspace、ram_extra 和 disk_extra。ram_extra 只含未列的服务、容器、历史输出和释放滞后等，disk_extra 只计本号九件之外的本段实增。旧长度计量要在成功返回后才可取，事前缺长度须留未知，禁止为补长度调用原程序 [C704][C706][C713][C714][C720][C721][N01]。
- **原域独立主件核回保管岗。** 提供同一 scope、独立 operator、本端 ram 和 disk、逐阶段 ram_extra 和 disk_extra。包括读端自身仍在使用的缓冲、临时工作量及存储增量，排除已包含于父端和原有基数的部分。共池只引用原池，独立池才另给 pools 同口径底账。无残留才在该阶段报零 [C706][C708][C717][C720][C721][N01]。
- **尚需原域证据。** 上述代号不验证真实身份、租约、时序、可用量或当前权限。原服务 S 项的同批次、软件、三颗、写端及独立读端实装和回执权限仍循原分工。没有从工程签收推定主体或服务指定，也没有以手例代入真实预算。两岗可各自对照原来已持的参数定义，真实取证和使用均在本件之外 [C701][C706][C708][C715][C717][C720][N01]。

## 4　前提文件和破坏性命令扫描 [C730][C731][C732]

本次 Codex 会话从接单到输出 C724–728 摘要。records/commands29g.json 按前提、背景、工具及支撑节号列 27 项、两技能、两处目录名清单、16 次直接命令及退出码、六次文件新增。audit29g.py 首跑退出 0。records/audit29g.txt 原样保留。命令头和两件新增程序调用未命中扫描所列破坏性或远端调用。手工核 cases29g.py 第 20、24、167 行只按已核摘要装入两件本机源及排他保存手例原输出 [C703][C720][C721][C730][C731][C732]。

扫描不含解释器与旧模块内部，也不含快照后底单、审计程序与输出、文稿、门回执和输出的制作与核读。门工具沿原设计读取所绑定的普通材料。无新站点命令、服务器读数或受限文件查找。第 3 节所列均为未获实证，不判断现场缺件 [C701][C718][C730][C731][C732][N01]。

```claims
C701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_RESOURCE_INPUTS_29G.md | 55131542be5734cc86194d2e8f2efd2fac82918176c16d26bc47dbb949046efd
C702 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_RESOURCE_INPUTS_29G.txt | b1ac2a701abe06b958d6b1ae0fcdb139ae325544af40bfad0b4958d64c6fe5b9
C703 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C704 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\HANDOFF_P09_29D.md | 8558a3c5e1a1c53d51236657ed463cc0af3ed9630c6d52163bd5f180c2ed4cd5
C705 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\CLAIMS_HANDOFF_P09_29D.txt | 457cae1609b9a7e88559f88a3c3967c2bf42335e6f3bb79eb352d1478fbde848
C706 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\REQUESTS.json | 4ae4701eb877e493c89fd344908e1849752d4248bb20abbbacf742ca2b7a14b7
C707 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C708 | sha | T5\cl1331_wf_nuplan_142\primary_29a\HANDOFF_P09_29A.md | 9d28590e250b80f4eec0f9692a05fa2979a29b4aa8c1b6af6a9334655cf1839d
C709 | sha | T5\cl1331_wf_nuplan_142\primary_29a\CLAIMS_HANDOFF_P09_29A.txt | 84f52ecdb7efc51ea78e63100b828c0d605d3782ccb68f1540e1f8f369263445
C710 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_FOLLOW_ON_29D.md | cc7deb3fff338cfb0c22d0c5b7ca625222d39a9467ae3739d15739f868e6eed8
C711 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\records\count29d.txt | 86cab1be86d1895cf7e159505ff7600dd1ae98809148a66f63d3505b5604b53d
C712 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\records\write_case29d.txt | e900f86ea61c437ccfedab7d2e7f8ffe314c209a5c9cdfc21dbf90079ed1270c
C713 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\budget29d_py39.py | 6d1ecf5474cf1f77145e2670c9839ace08a583064b5101cf7a390f7b2ce6d4fa
C714 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\writer29d_py39.py | e6b345e1fb1efdd564a9cc0429123964cf693f930b5e9031082eae24eefbc300
C715 | sha | T5\cl1331_wf_nuplan_142\primary_29a\connect29.py | 60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623
C716 | sha | T5\cl1331_wf_nuplan_142\primary_29a\file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C717 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C718 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C720 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\resource29g.py | 5a200bfd044055cb382b8ca0497634c81e1d0b4a62ba526a903f37efa67d37f5
C721 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\cases29g.py | 5b06e1c0f43909edb1189961575f4c36fa48392e4a9a777a12881513285c9895
C722 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\PROPERTIES.md | da521e21ed4e7568d3c3a17bcf57fb0a1622f88dbe6e83fe705753dc8ef08298
C723 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\records\step0.txt | 808722664204c406e419d87a5219e628e21c3e3dc8a21c873e2fd676f7feceef
C724 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\PLAN29G.tsv | 01d18f5d66ce2c00e6015accf77feb45a7511de10a44a0e7e169d0bde5a3842f
C725 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\records\before.txt | 57b0e992bd729541e877efc98636e50149f74844a12e388c7ef6c83481061ed5
C726 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\records\after.txt | 57b0e992bd729541e877efc98636e50149f74844a12e388c7ef6c83481061ed5
C727 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\records\cases29g.txt | 2605e4c0531a8c2cdc1017f6625805c36f2ec2e14d1ad3021ae3af7c34258284
C728 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\delta29g.diff | b25682546e7922ea72d2095126b94472a27dd43c4353e6447501c71e81fff732
C730 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\records\commands29g.json | 70a49614139741d425662a9d109c3ee40e6b1af4fe9cda96ad14d715b66431b2
C731 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\audit29g.py | cce0ca0ab89fd028cbe77edcf72053dc765c5e0528a9ea6068d1fde0db92a4c7
C732 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\records\audit29g.txt | 348da64dea131b0fb4608a72946faa05a81e6a8ae633206a11cc979695fdbd3d
C733 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C734 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 原岗已经核过的来源和时间关系属于外部前提。真实权限、主机、独立读端、当前容量与现场时序均未证。
```
