# CL1295 | Wayformer 142 入口审查稿与下游兼容性 r2 [N01]
Tier 3 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 20:43 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 当前结论 [C01][C02][C29][C30]
保留 CL1287 r1 七件供审，逐行差异和原件及草稿摘要见 C29 与 C30。本轮为静态审查。T5 与同步置换在完整路径上各自能独立阻止写账，历史 True 保留。尚缺新控制协议在交接端的核验、实际版本绑定和留出域扩展签署。建议先补交接验收，再审演练副本。未部署，未执行新入口，未改旧账 [C01][C02][C29][C30][C31][C33][C35][C37][C88][N01]。

## 逐条对应修订 04 r5 [C04][C05]
- C05 第 9、13–14 行和 C04 第 14 行替代旧 B10 只换输入的数值门与首选要求。变批、地图顺序和摆放核对照旧，C06 第 318 行的独立 T5 仍必过。C31 第 57–60、100–105、145–152 行及 C36 第 100–104 行对名单内每个原生输入重复前向，所有输出帧六路平面差最大值不超过 1e−5 m、概率最大绝对差不超过 1e−6、首选相同。任一不满足即停，不能拿同步通过抵消。旧入口与开发历史差异见 C09 第 41–44 行。06、07 旧头和 08 旧模型控制阶段的 True 仅是原相应记录，不推断 08 旧头实值，不改写 [C04][C05][C06][C09][C31][C36][C38][C39][C69][C70]。
- C04 第 16–18 行对应 C33 第 12–30 行、C36 第 12–31、75–85、94–97 行、C31 第 23–54 行。每个域独立按本域共同键、缓存摘要及紧凑槽位冻结名单。正 L 按 L 和注册键字节序排序，均分四层，余数从首层分配，每层按 swap-throughput-v1 与键确定的哈希次序取 25。名单 100 个唯一窗，不齐停报。顺序表与缓存、名单、代码、前序摘要在前向前绑定。06、07、08 各用固定末轮，第 08 颗另核终态来源。不能用开发名单代替留出名单 [C04][C06][C31][C33][C36][C43][C44]。
- 每个名单原生输入含适用的未满槽，及每个单删除后的输入，以身份数计至少两个已占非目标槽才置换，不能按锚帧有效性排除，不含替换。依占位数重置 PCG64 种子 20261111 并连续抽三序，加逆序。原输入槽 0 不动，位置轴 0、1 和空槽固定。C41 第 57–76 行要求有候选时原生槽满，因此正 L 名单并不保证出现未满原生。删后重新按剩余占位计，恒等序记录且不计见证，没有信息序则停。原生未满若在该名单无实例，记录为无适用项，不另选窗口 [C04][C31][C36][C41]。
- C04 第 17–19 行对应 C31 第 62–122、153–202 行。只换输入与原输出的前 30 帧六路最大平面位移和首选同异只作描述。非恒等序仍逐项要求只换输入产生可检出变化；检测不出记为见证不足，不能推断程序未执行。对原输入独立 gather，按键、类型、形状及字节核实原始张量与只换输入不同，且只换输入、独立构造与同步路径相同。前向前核独立副本的位置轴与预期相同，原模型参数和检查点摘要前后须一致。六路按同一序号，前 30 帧 xy 最大欧氏差 ≤ 1 mm 且首选相同，等于线可过。旧描述数值或首选改变均不另拦。开发历史 16 次描述按 C04 第 19 行保留，副本不写入预测账 [C04][C31][C40][C42][C68]。
- C04 第 20 行的开发全账原生距离排序是标签访问前的另一项，覆盖全部输入，锚帧有效者原生距离非降、再无效、再空槽，同距可并列。B10 不能替代全账排序。C09 第 46–53 行历史结果仅归属开发。C07 第 86–87 行规定同正式摆放，但留出证书及读数另定。因此留出域须明签同名单算法、独立锁定、T5、同步与见证、描述、失败和交接范围。若要求另在留出全账核排序也须另列，不假定已有该权限 [C01][C04][C06][C07][C09][N01]。

## 账头与回执消费链 [C85][C88]
C85 第 1–10 行对应六个源码树的 Python 与 shell 静态查找，C88 第 2–50 行逐件列路径、实读摘要、命中行号、角色、兼容处置，另在第 51–59 行列九个间接消费入口。表含生成器、旧测试和注释，不能把 49 处文件命中数当作在线进程数。动态导入、现场包和树外私有消费方未获实际运行凭据 [C01][C85][C88]。

|交接|审查结果与处理|依据|
|---|---|---|
|旧控制与布尔|旧读者严格按旧回执。旧 R5 检查、旧并行证书、演练与回读硬取 True，旧的两份留出入口要求 False。均不能直接接收无旧字段的新账。进度探针 get 缺项是空值，不能当 False。旧对照、旧生成器、I2 均保留在旧域|C38 第 23–74 行、C39 第 61–69 行、C88 第 2–37、45–50 行 [C38][C39][C88]|
|开发域|full 的 model_check 经 run04，读者 read04 重验明细和名单，独立核退出、资源守护与比率。旧四窗路径只用于原历史。R7 动态读取旧 base 的已完成件及摘要，不能换一份脚本就转用|C34 第 99–129 行、C37 第 156–182、223–240、268–279 行、C43 第 11–37 行、C49 第 140–165 行 [C31][C34][C37][C43][C49]|
|新头与分片|full 在建目录前重验，写 control_protocol 为 04r5-r1、控制 SHA 和内嵌完整原字节，不写旧布尔。旧演练分支仍写旧字段。新旧头不相等，复用旧片会被原比较拒绝。本次演练不复用|C31 第 205–216 行、C35 第 14–59 行、C47 第 37–57 行 [C31][C35][C47]|
|留出回读|入口核新协议、摘要、内嵌字节、模型、共同键与分片。通用 Ledger 仅做结构、动作次序、各批和逐片核验。它单独成功不证明新见证通过|C33 第 65–88 行、C45 第 76–114 行、C46 第 15–32 行 [C33][C45][C46]|
|后续使用|开发摆放对照和读取按角色、窗序、模型等字段，不为新协议背书。历史开发噪声仍绑定原头、权重和代码。留出套用只核身份和预测回调，不验置换。每一交接须关联同一颗已验的完整 done、索引、头与控制|C82 第 55–61 行、C83 第 171、194 行、C84 第 102–104、297 行、C48 第 12–49 行、C50 第 119–120、179 行 [C32][C48][C50][C82][C83][C84]|

**待补的真实缺口。** C37 第 194–208 行仅核摘要、身份、完成计数和设备，未要求新头声明协议。C33 第 70–75 行核新协议但没有显式拒绝并存旧布尔。C32 第 102–110、127–128 行的后继只核前序 done 文件身份，不能替代套用之前复核其指针。建议对新交接明确要求新协议且无旧布尔，以不可变完成摘要核验首尾一致，重验 read04 的完整性。既有旧件单走原路径。现场不得把缺字段视为默认通过 [C31][C32][C33][C35][C37][C48][N01]。

## 覆盖分界和失败规则 [C01][C08][C09]
|范围|能覆盖的行|仍不能证明|
|---|---|---|
|开发历史|C09 第 30–44 行确认 13 个共享文件的同字节基础，含模型 C44 第 9–34 行、适配器 C42 第 25–42、95–122 行、历史动作 C41 第 55–76、171–198 行、原生预测与回读 C47 第 14–35 行与 C45 第 76–114 行。旧 B10 的见证构造可对照 C40 第 187–249 行|共享只及相同函数和原环境。C09 第 32 行指出开发包多三个文件。不能拿目录摘要直接宣称一致，不能计为 r1 新实现已跑 [C09][C40][C41][C42][C44][C45][C47]|
|隔离 101 窗可演练|副本重新绑定根与合成前序后，C32 第 26–33、60–68、78–112、119–128 行核顺序、独占、模型交接。C33 第 12–88 行三颗分支、C31 第 23–216 行控制与见证、C35 第 14–59 行新写账及真实尾批和回读|只记实际走到的成功支路。未满槽单窗因 L 为 0 不上名单，不能宣称未满原生置换已测。恒等序、无信号、异常、硬崩溃的分支只作静态推演。不能靠改阈值或伪造通过覆盖 [C03][C31][C32][C33][C35][C41]|
|必须真实绑定|C32 第 5、63–77、87–110、113–128 行真实根、签发材料、名单、设备当时身份与前序链，C75 第 6–50、54–124、125–177 行真实转换、枚举、比较、投影及共同键，C33 第 16–30、51–65、75–88 行真实数据的数量、来源与实际结果|需另签，当前不能用合成演练或 241 盲拟合证明。第 13 项与真实留出许可均不在本件内 [C01][C06][C32][C33][C75]|

- **写账前。** C32 第 26–33、99–111 行先核前序再排他写阶段访问记录。写访问前拒绝和写访问后控制拒绝要区分。C31 第 198–202 行可落控制失败件，C35 第 14–26 行重验后才建账。存在访问件而未建账不能说未发生访问。写访问件自身失败也可能已留痕 [C31][C32][C35]。
- **写账后。** 从目录创建起，头、分片、侧件、索引或 COMPLETE 任何一步异常，或 C33 第 69–88 行回读与总数失败，不接续。C32 第 127–138 行尽力落 STOP，退出 2 不表明故障位置。保留残件，不复用、不删除、不原地重发 [C31][C32][C33][C35]。
- **硬中断。** STARTED 设置之前或之后均可能没有完整终态。仅有部分记录、通信失败或无法确认 done 和 STOP 一致性，按未知隔离停报。不得从没看到 STOP 反推成功。演练独立草稿根不占正式尝试 [C01][C09][C32][N01]。
- **冻结规则。** C08 第 343 行要求连接前停下记录，仅修不涉及标签的构建故障、同机整份重建，不局部修补。连接后不得用重建改变总体。入口现有独占记录会阻止原地重发。这两者不产生自动重建授权，亦不等同于 241 盲拟合 O4 [C06][C08][C09][C32]。

SUPERSEDED-OK C29 和 C30 对照原件和 r1 草稿。forward142.py、phase.py、prechecks_r2.py、production_ledger_r6.py、run_stage_b_r6.py、run_full_ledger02.py、run_full_ledger02_r7.py、controls_r5.py、cl807_gpu.py、r6_scope.py 分别核历史、草稿、原同步和旧调度路径，保留不同版本。cl807_gpu_admission.py 不替代同步核对。run_cl807_s08.py 用于已有开发身份，未提出替换 [C09][C29][C30][C31][C32][C33][C34][C35][C36][C37][C38][C39][C40][C43][C49][C69][C70][C84]。

SUPERSEDED-OK cl807_gpu.py 第 187–249 行为原同步置换和见证代码，cl807_gpu_admission.py 仅处理准入，不取代该函数 [C09][C40]。

SUPERSEDED-OK run_full_ledger02.py 在 C49 第 22 行按模块名实际导入，r7 仍依赖旧版，C37 是同名独立草稿，用于与 C69 原版比较 [C02][C37][C49][C69]。

## 现在需要负责人决定的事项 [C01][N01]
建议先审留出域扩展与新旧头分流原则，单独等待演练副本及真实依赖接齐再考虑执行签字。补交接只需本机静态工程工作。若维持旧头判定，历史 True 与旧入口不兼容，不能取得新域同步见证。若同意新方向，另需隔离两项共 150 卡分钟的预留，不授予真实留出权限 [C01][C03][C04][C09][C31][C33][C37][N01]。

```claims
C01 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
C02 | sha | T5\cl1287_wf142_amend04_draft\DRAFT_CL1287_AMEND04_r1_cited.md | ec5a84655b2d78144e3f6dac6005611d98d4a04c5ee55793a8fd159847e61d55
C03 | sha | T5\cl1288_wf142_pause_draft\DRAFT_CL1288_142_PAUSE.md | c2f1e29561efc25da1c0c27d658baa4252202d5145fa2d3be930118183ad325d
C04 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C05 | sha | T5\cl805_wayformer_amendment_04\SIGNATURE_2026-11-30_1842_WAYFORMER_AMENDMENT04_r5_b.md | 80a36269cfa92b217252cf3f2c7d2358e7b15846cd32c65d10bd2b8dc97d920b
C06 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C07 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C08 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C09 | sha | T5\cl1285_wf142_code_and_slot\REVIEW_CL1285_WF_7B_r3.md | 4f4311e32503c00fb88be4370660fb0b35be8452ca89bbedd234bd7398d87728
C29 | sha | T5\cl1287_wf142_amend04_draft\CL1287_r1.diff | e193ea8ab2cc0d284a0b22565c155f930b1b6bf1317e95bef883550df21404b5
C30 | sha | T5\cl1287_wf142_amend04_draft\FILES_CL1287_r1.tsv | fcfd98366b246e6a7e50672baa395e95116c8b85e19afe1fac017fefa86a6345
C31 | sha | T5\cl1287_wf142_amend04_draft\r1\code\control04.py | 942cc266831b0133114737f5cc8238e93b5a9c3ba64efe5c9b7640c115475afd
C32 | sha | T5\cl1287_wf142_amend04_draft\r1\host142\phase.py | 7ad5c20324205cf808c87a05f187548c2e4a6e882174a5aab0fdc4a1dabcfb50
C33 | sha | T5\cl1287_wf142_amend04_draft\r1\host142\forward142.py | 22b6e01929fa5ac7cc95f256b0ef88c6a7abba10485c33f654baa6f6d2358bab
C34 | sha | T5\cl1287_wf142_amend04_draft\r1\code\run_stage_b_r6.py | acd34156702a331fff5c9f93250aee52b874047567bf369eb50fe60a01ab427b
C35 | sha | T5\cl1287_wf142_amend04_draft\r1\code\production_ledger_r6.py | d0461ea281c449143f15e7ba6497220ed9e35922386732744c82375934aaa5ee
C36 | sha | T5\cl1287_wf142_amend04_draft\r1\code\prechecks_r2.py | 0bc38cc31031cedbf022877aef6c75b86c547c30e037488f3d2e353391b4262e
C37 | sha | T5\cl1287_wf142_amend04_draft\r1\dev\run_full_ledger02.py | b7d83b2f0bab58d38d4767acdb006ff84cef1bb212007dfb6b314df4d80bdb64
C38 | sha | T5\cl788_wayformer_ledger_stage_b\code\controls_r5.py | 28b88390b3124c6d7364645d694321f2768764fadba247da333160481e120f82
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\forward142.py | 88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b
C40 | sha | T5\cl807_wayformer_noise_production\code\cl807_gpu.py | 95040b976ce95334e4af002abbb6440702356816bb4bcb5a4a8dfd5a8e0923e1
C41 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C42 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C43 | sha | T5\cl788_wayformer_ledger_stage_b\code\r6_scope.py | f72a9229877913fbf15e6ec65cd66740110c74029c1c4df5d38ffce49071a5f7
C44 | sha | T5\cl788_wayformer_ledger_stage_b\code\model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C45 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C46 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\preflight.py | bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2
C47 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r3.py | cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6
C48 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\bridge.py | 3d1fcfbf2b2d7fcd03abd6c0938c141d24358a4b0491117dd8dfa21ef87be125
C49 | sha | T5\cl788_wayformer_ledger_stage_b\records\run_full_ledger02_r7.py | 6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d
C50 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\actions.py | 6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68
C68 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C69 | sha | T5\cl788_wayformer_ledger_stage_b\records\run_full_ledger02.py | af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a
C70 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r6.py | dcfb0157d67b7987fcac7b2269bc6ea279c29220bff9163b76a737eb34e627d9
C75 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\build142.py | 88a3635d54fb426105d36ed4e039c74411d6ec3e73f0d013c32f1fc9f2217c13
C82 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\packing.py | 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457
C83 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | a6bc9aa3adb6c30304396de6aa97e1eab4e48bd4ab55a08a3e77aecdd4ab8e12
C84 | sha | T5\cl807_wayformer_noise_production\code\run_cl807_s08.py | 0545e0fb192c632cdf972b77ce2440029825d2848f3c754d86564ade27240741
C85 | sha | T5\cl1295_wf142_control_resume\scan_consumers.py | 652bc9a997fa5ef6403d55d3a5117394826a13aed129084641b64a1da90054d8
C88 | sha | T5\cl1295_wf142_control_resume\CONSUMERS_CL1295.tsv | e2a6fe6a1cbf911f4641b5a2470620fa97b4fb96bcb5350e551e66ca22a3fb8b
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Unsigned scope, estimated time allocation, scientific recommendation and pending decisions
```
