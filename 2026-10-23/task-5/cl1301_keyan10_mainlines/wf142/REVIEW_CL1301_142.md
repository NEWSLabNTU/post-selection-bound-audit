# CL1301 · Wayformer 142 · 新账交接独立修订 r2 与尝试关系 [C300]
Tier 3 - A mistaken interpretation could affect an irreversible read. Hold execution and preserve the evidence.
Action: none

科研（10） · 2026-12-15 21:31 台北 · 研究协调审查稿 · T5 / cl635_skills_release_active · v6 · research-core、research-analysis [C491][C492]

## 结论

论文需要区别首选改变来自对象选择、位置编码还是交接错账。CL1295 第 29 行的三处缺口已在本机独立草稿补入明确分支。原代码、检查点和旧开发事实保留。FILES.tsv 列八个文件的前后摘要，七份有修改，prechecks_r2.py 保持原字节。CHANGES.diff 按文件列逐行差异，STATIC.tsv 给函数行段，COVERAGE.tsv 给分支矩阵。只核对绑定源码、生成副本并做语法树解析，未导入目标模块、未做演练或测试，不能据此声称运行已通过。[C500][C1511][C1501][C1502][C1503][C1505][C1506][C1515][C300]

## 三处交接及反例

1. 开发 full 的 ledger_ref 及前序 model_check.step 在新读者第 194–214、234–247 行要求 04r5-r1，复查同一颗、步骤、退出、控制实际摘要及嵌入字节。正式与证书账经开发下游入口再核。新 full 的证书、比较和访问检查不能从缺 controls 的早期请求借道。开发旧四窗留原树，本副本不替换旧读者或 R7 的动态依赖。[C537][C534][C549][C1507][C1513][C1510]
2. 新头在建账处显式校验。require04 接受精确协议且不存在 fixed_permutation_hold。缺版本、错版本、新旧并存一律拒绝，即便旧值是 False 或 null。控制正文另验 protocol、状态、模型、检查点、原始名单、同步和 T5。不能把缺字段推定为 False。保留历史开发 06、07 旧头与 08 模型控制阶段的 True，不推断 08 旧头。旧输入置换位移和首选只描述，检出性见证仍按修订执行。[C1514][C1510][C531][C535][C500][C509][C538][C539][C504][C505]
3. phase 第 60–84、141–165 行在许可前缀及锁内重验每一前序 done、原许可、同次 access、清单、第 13 项、批准比较和冲突终态。记录当前 access 后、前向前才解引用投影与账元数据。前序许可摘要由当前许可固定的 done 追溯，不能用新算摘要替代外签起点。06 先核投影，07 重开 06，08 重开 06 与 07。forward142 第 92–154 行复核共同键与窗数、投影及来源、名单、预检、顺序、设备记录和模型锁，按固定根重取索引、头、控制件和完成件，核索引指头、完成指索引、内嵌控制原字节、工具与读者源码、每窗动作身份和批次、总数，再运行 read04 的全部证据判定。写账者自身也在返回前调用同一核验。[C532][C533][C541][C543][C545][C547][C575][C1508][C1509][C1510]

**最后一颗。** 套用没有后继前向替它核 08。独立 bridge 第 12–20 行新增必传 handoff_ctx，在使用盲拟合件前经 phase 第 87–99 行按全部六阶段前序重验，只使用重新取得的账对象。上游调用者须另行提供已核签、不可变的当前申请上下文并持锁和记账。此处未实现签发、部署或真实调用方，不接受自报上下文代替外签。元数据重验不打开预测分片，分片内容由真正的写后回读与使用时 read_predictions 分别负责。新增依赖包括 apply 端的可信模块路径、相同源码身份、控制与投影元数据可用性，若两端不同机或只转运部分材料则不能套用本草稿。[C548][C550][C545][C1512][C1508][C1509][C1510]

## 覆盖与停线

原开发复用限相同函数及其原环境。T5 仍独立检查名单原生的全部帧六路、概率、首选。同步置换核前 30 帧、六路同序、最大平面距离不超过 1 mm 和首选相同。旧布尔不能替代见证。开发全账原生排序是另一项，留出扩展、真实名单和正式操作均未获本稿授权。[C500][C504][C505][C506][C509][C531][C536]

按 F41 第 55–76 行与 F46 第 80–90 行，正 L 必满，单窗动作数为 1 加占用非目标槽数再加 31L。101 窗设计每颗 25×(63+94+125+156)+2＝10,952，156 行切为 128 与 28。正 L 一百窗可走名单、独立 T5、原生和删后置换，删除后尚有 30 个非目标。L＝0 的一窗只有一个非目标，能测 S0、单删、空槽、尾批、写后回读和名单排除，不能测未满原生同步、该窗的 T5 或两非目标门内分支。即使另有 L＝0 且占位较多的窗，仍不进原定正 L 名单。不得为补覆盖改算法。[C541][C546][C536][C531][C545][C314][C1503]

写 access 前拒绝、写入中状态不清、控制失败未建账、建账后失败各自留痕。硬中断、缺终态或 STOP 冲突一律停报，不能从退出 2 或缺记录反解未接触，不自动清理或复用。合成不证真实签名、枚举和投影、真实设备状态、套用或从未实际到达的异常分支。[C1508][C500][C314][C1503]

## 编号及下一步

ATTEMPTS.tsv 与 CL1295 暂停和恢复单合读。保持 MTR nuPlan 07 原跑。P 只适用于核实仍在 a0001 的原条件，核同锁单次受理、退出 12、实际轮末、发布与 NAS、副本及全量父链，训练进程和子进程皆退才交卡。E 用模拟独立根。R 另签，核实未占用才从 a0001 到 a0002，保留父请求且原看守不复挂。首批前核模型、优化器、随机状态、进度和次序，异常停报。若此号已用，正式让卡据真实活动父根和全部祖先另签，例如 a0002 至 a0003。已经完训不办暂停。训练尝试、演练和 Wayformer 阶段 attempt 为三个独立编号域。[C1504][C600][C700][C314][C402][C300]

唯一下一步为原执行端对独立差异及可信调用边界做静态复核，预估 1–2 人时、无卡。现有副本未带新签名或完整部署树。后续若另准演练，A 整卡 120 分钟，B 固定 31 开发窗三颗，MIG 与整卡各 15 分钟，共 150 卡分钟，轮末等待和交接另计。E、P、R、真实域修订、第 13 项及正式操作分别审签，未定具体时点。[C1501][C1504][C600][C700][C402][C300]

## 原件定位

行号从 1 起。短码与文末 SHA-256 声明的对应关系如下，T5 为本机项目根。

Q00 [C300] · H91 [C491] · H92 [C492] · F00 [C500] · Z11 [C1511] · Z01 [C1501] · Z02 [C1502] · Z03 [C1503] · Z05 [C1505] · Z06 [C1506] · Z15 [C1515] · F37 [C537] · F34 [C534] · F49 [C549] · Z07 [C1507] · Z13 [C1513] · Z10 [C1510] · Z14 [C1514] · F31 [C531] · F35 [C535] · F09 [C509] · F38 [C538] · F39 [C539] · F04 [C504] · F05 [C505] · F32 [C532] · F33 [C533] · F41 [C541] · F43 [C543] · F45 [C545] · F47 [C547] · F75 [C575] · Z08 [C1508] · Z09 [C1509] · F48 [C548] · F50 [C550] · Z12 [C1512] · F06 [C506] · F36 [C536] · F46 [C546] · Q14 [C314] · Z04 [C1504] · P00 [C600] · R00 [C700] · H02 [C402]

```claims
C300 | sha | T5\cl1301_keyan10_mainlines\REQUEST_CL1301.txt | ddcee5e6fa31ce272cf1f11dbf7e664cf734bdef491db4987d5f93eaf6b1b840
C491 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C492 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C500 | sha | T5\cl1295_wf142_control_resume\REVIEW_CL1295_ENTRY_r2.md | d3ea03c3318835e552afbe3d07fc13020da63c81e833cd6ce041cac973f786a6
C1511 | sha | T5\cl1301_keyan10_mainlines\wf142\FILES.tsv | fc3436356f205ec4e72d12a4c9846c53d7550162dd1299150b677f7ee3c70946
C1501 | sha | T5\cl1301_keyan10_mainlines\wf142\CHANGES.diff | d464b65e77c3c8173f9cd46f7a21b68128c9f5e67105aefcdc901a16fe7600e0
C1502 | sha | T5\cl1301_keyan10_mainlines\wf142\STATIC.tsv | f713584b3ea0e5e1c7bcda2752e5853a45ef6432211831b5dd3358cf4ea78905
C1503 | sha | T5\cl1301_keyan10_mainlines\wf142\COVERAGE.tsv | 4aeaca3297fafee1e9150a1662f6a0ef51bd9b87bd9adfbd38298e4a00acf93a
C1505 | sha | T5\cl1301_keyan10_mainlines\wf142\derive.py | ac3da7fb893aeb8f178ab3eb6a66e3da8cc4332b48347eacf3ff483cad4a8231
C1506 | sha | T5\cl1301_keyan10_mainlines\records\static.txt | d911ba89780936aa0afb8db656346cfb72000ba9af297057198f38a538e82d02
C1515 | sha | T5\cl1301_keyan10_mainlines\wf142\r2\code\prechecks_r2.py | 0bc38cc31031cedbf022877aef6c75b86c547c30e037488f3d2e353391b4262e
C537 | sha | T5\cl1287_wf142_amend04_draft\r1\dev\run_full_ledger02.py | b7d83b2f0bab58d38d4767acdb006ff84cef1bb212007dfb6b314df4d80bdb64
C534 | sha | T5\cl1287_wf142_amend04_draft\r1\code\run_stage_b_r6.py | acd34156702a331fff5c9f93250aee52b874047567bf369eb50fe60a01ab427b
C549 | sha | T5\cl788_wayformer_ledger_stage_b\records\run_full_ledger02_r7.py | 6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d
C1507 | sha | T5\cl1301_keyan10_mainlines\wf142\r2\dev\run_full_ledger02.py | 122bc0b75112c71ade904facafa72eeeeec1300ab42750a62cadf3e1341d30ad
C1513 | sha | T5\cl1301_keyan10_mainlines\wf142\r2\code\run_stage_b_r6.py | e28d62395e0fa0dde770c3ed5d44fa35e03138eb6b4d11ff9eada5dcac00de02
C1510 | sha | T5\cl1301_keyan10_mainlines\wf142\r2\code\control04.py | a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00
C1514 | sha | T5\cl1301_keyan10_mainlines\wf142\r2\code\production_ledger_r6.py | ce199539c6a878fa39735cd7f9a83eb405c010e10d061b72fa3b9d05d30bd11b
C531 | sha | T5\cl1287_wf142_amend04_draft\r1\code\control04.py | 942cc266831b0133114737f5cc8238e93b5a9c3ba64efe5c9b7640c115475afd
C535 | sha | T5\cl1287_wf142_amend04_draft\r1\code\production_ledger_r6.py | d0461ea281c449143f15e7ba6497220ed9e35922386732744c82375934aaa5ee
C509 | sha | T5\cl1285_wf142_code_and_slot\REVIEW_CL1285_WF_7B_r3.md | 4f4311e32503c00fb88be4370660fb0b35be8452ca89bbedd234bd7398d87728
C538 | sha | T5\cl788_wayformer_ledger_stage_b\code\controls_r5.py | 28b88390b3124c6d7364645d694321f2768764fadba247da333160481e120f82
C539 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\forward142.py | 88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b
C504 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C505 | sha | T5\cl805_wayformer_amendment_04\SIGNATURE_2026-11-30_1842_WAYFORMER_AMENDMENT04_r5_b.md | 80a36269cfa92b217252cf3f2c7d2358e7b15846cd32c65d10bd2b8dc97d920b
C532 | sha | T5\cl1287_wf142_amend04_draft\r1\host142\phase.py | 7ad5c20324205cf808c87a05f187548c2e4a6e882174a5aab0fdc4a1dabcfb50
C533 | sha | T5\cl1287_wf142_amend04_draft\r1\host142\forward142.py | 22b6e01929fa5ac7cc95f256b0ef88c6a7abba10485c33f654baa6f6d2358bab
C541 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C543 | sha | T5\cl788_wayformer_ledger_stage_b\code\r6_scope.py | f72a9229877913fbf15e6ec65cd66740110c74029c1c4df5d38ffce49071a5f7
C545 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C547 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r3.py | cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6
C575 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\build142.py | 88a3635d54fb426105d36ed4e039c74411d6ec3e73f0d013c32f1fc9f2217c13
C1508 | sha | T5\cl1301_keyan10_mainlines\wf142\r2\host142\phase.py | 06f4fe48824ee9e6dd4b1d6d56eead503637bda279ba985007d4698b53695ef1
C1509 | sha | T5\cl1301_keyan10_mainlines\wf142\r2\host142\forward142.py | d7cef10ff90a03ba3bd946443bac80d4abbf0e7a471ef73d4287e2718e7ed588
C548 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\bridge.py | 3d1fcfbf2b2d7fcd03abd6c0938c141d24358a4b0491117dd8dfa21ef87be125
C550 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\actions.py | 6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68
C1512 | sha | T5\cl1301_keyan10_mainlines\wf142\r2\apply\bridge.py | b264c1f937095723765b7a79393e046eab7e643da63ad83199769b95d31df174
C506 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C536 | sha | T5\cl1287_wf142_amend04_draft\r1\code\prechecks_r2.py | 0bc38cc31031cedbf022877aef6c75b86c547c30e037488f3d2e353391b4262e
C546 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\preflight.py | bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2
C314 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_REHEARSAL.md | e3321b287d53c3947f5c5f30f30908b14d2ae0f146c67c598897dc7beccef69e
C1504 | sha | T5\cl1301_keyan10_mainlines\wf142\ATTEMPTS.tsv | 4203c96e9c35bf73e2527276dc0d196d56707d20d453252033d2079412391b48
C600 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_PAUSE.md | b734bb71e7025b3d5b179ec40f2e9cbbf717a7adb5993177fcc3bcbc1463139c
C700 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_RESUME.md | 9d7b5a15c17c17dc517f95d71dde35e67e5413c8025c946b02565e6650c20970
C402 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
```
