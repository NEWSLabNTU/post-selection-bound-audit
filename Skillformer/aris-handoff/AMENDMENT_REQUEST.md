# AMENDMENT_REQUEST：run02 后的决定与保留披露


## 后续读取合同的执行前事项（2026-10-29，仅记录）

- mini的历史父日志在本线正式角色之外。不得篡改run03清单、把mini冒充D0/V0、给正式入口加工程回退。mini冒烟只能作为另行批准的兼容性测试；若需专用只读mini适配驱动，须先给出具体小范围实现和复审，之后才按明确文件清单执行。现未实现该驱动或读取mini。
- 已审R03 v3具有父进程时限和记录数硬门槛，但未实现rchar/实际磁盘字节、RSS或输出字节硬限额；完整父日志时间线及向量地图加载可能产生较大的内存/读盘量。不能把max_records或max_seconds称作读盘字节上限。后续服务器合同须列明这一局限，并在实际文件/环境/批次确认后由用户决定资源约束及需要的最小监督措施；当前只记录，不修改冻结代码，不提前实现R14或启动新读取。


## K解释决定已实现（v2最后复审054 PASS，实际K未冻结）

原草案见 runs/SF-OBS-BOUNDARY-20261026-v1/g1/K_INTERPRETATION_DECISION_DRAFT_20261029.md，SHA 5dc5bd2a176b7378f8377dfe2bc764247ee1ec383b65226c1560fd8fa60b2d72。用户已选方案二并把上限改为1000轮，要求记录数和不同特征行数均严格大于K；完整原话及最终决定见本文件末尾和 K_INTERPRETATION_USER_DECISION_20261029.json（SHA 2c73e9b6e9b0bf570d2081adf1585ed0f78b6c6349d99fa8458ff8cc4ec011ef）。这是预注册441–469行的实现解释，预注册文件不改；未读取真实输入、未冻结实际K。

## R06工程复审与训练继承范围披露（2026-10-29）

050第1轮BLOCK仅涉及完成凭证链；v1保留，v2新增父监督完成凭证；051最后第2轮PASS，10个v2哈希已冻结。详情见 `runs/SF-OBS-BOUNDARY-20261026-v1/g1/R06_ROUND2_COMPLETION_AND_INITIALIZATION_DISCLOSURE_20261029.md`。这不是科学合同改题，也不是训练授权。

另记录非阻断事项：新SceneModel继承原生层结构，但未调用旧WayformerPL的额外Xavier初始化；新OneCycleLR只明确max_lr/total_steps，其余使用当前PyTorch默认（pct_start=.3、final_div_factor=10000等），与旧入口显式.1/100不同。现有预注册尚未明确冻结这些剩余项，因此现在只披露，不擅自改算法；后续具体训练审批必须展示并冻结有效配置，不称“完全复现旧训练行为”。U/20只接受整数，不自动取整；正式训练若给出不能被20整除的U，须停止并交用户决定。当前没有选择实际U或改动预注册。

### R03 v3时间基准补充决定（用户原文）

> 选 1：以选中 anchor 帧的 lidar 时间为基准，沿用现有口径。补充两点：
> 1. 理想网格时刻只用来挑选 anchor 帧，不作任何比较的基准。历史和未来各点的网格时刻，都以 anchor 帧的 lidar 时间为零点，沿用现有做法。
> "位姿严格递增（含 anchor 位姿）"照旧执行。所以实际要求是：
>   - 历史位姿不晚于 anchor 的 lidar 时间，且早于 anchor 位姿；
>   - 首个未来位姿同时晚于这两者。
> 2. 测试要覆盖 anchor 位姿早于、晚于 lidar 时间两种情况。

## 用户决定：R03最后第3轮、nearest_grid_v3和车道地图（2026-10-29）

以下原文已记录到policy和tracker。原第2轮停止记录保留；这次只重新开放明确本地范围，不授权真实数据/mini/服务器。时间比较基准已由用户补充决定明确为选中anchor的lidar时间，且同时满足包含anchor位姿的严格时序。地图决定已采纳，上限60，旧10/5登记值保留并注记历史未生效。旧代码按位置匹配交通灯，旧模型输入可能错配，属于历史结果局限；新流程按车道ID修正，不回看旧结果。

> 批准 R03 再开第 3 轮修复与复审，这是 R03 的最后一轮。保留 v1/v2，改动的文件另存 v3。
> 
> 一、修复复审 048 的两项
> 
> 1. P1：加载入口直接复用提取入口现有的工具 SHA 核验函数，不另写一份。授权里缺工具 SHA，或与实际代码不符，都要在打开产物前拒绝。补这两种拒绝测试，并用报错替身证明拒绝时没有打开文件。
> 2. P2：历史和未来的全部实际时间检查，合成一个共用函数。提取器在读取数值前调用它，加载器调用同一个函数，不要两边各写一份。
> 
> 二、时间网格映射（AMENDMENT 中的待决项），我决定如下：
> 
> - 取样规则改为 nearest_grid_v3，取代 first_at_or_after_grid_v2。anchor、20 个历史点、30 个未来点，都取离网格时刻最近的那一帧；距离相等时取较早的一帧。
> - 每个选中帧的 lidar 时间和位姿时间，都必须与网格时刻相差小于 0.15 秒。
> - 位姿严格递增，相邻间隔不超过 0.15 秒，包括与 anchor 位姿之间的间隔。
> - 历史位姿不晚于 anchor，第一个未来位姿晚于 anchor。
> - 现有的 3.15 秒终点、2 秒起点等界限都由这套逐点规则推出，不再单独设，也不新增阈值。
> - 理由：只要 lidar 时间戳有微小抖动，"网格时刻或之后的第一帧"就会让许多点跳到下一帧，晚 50 毫秒。anchor 错位后，相邻窗口还会被误判为重叠而排除。取最近帧在时间戳规整时结果相同，有抖动时不会错位。常见情况下，它与旧代码经 nuPlan 场景接口按帧序号取样，选中的是同一批帧。
> - 补测试：
>   - 带随机抖动的 20 Hz 时间线：点位偏差小，不出现误判的重叠排除；
>   - 掉帧；
>   - 复审给出的 110 毫秒反例；
>   - 30 个位姿挤在前 0.3 秒内的反例（现在的加载器会放行）；
>   - anchor 位姿时间不等于 lidar 时间；
>   - 提取→加载往返测试：提取器判有效的，加载器都接受，且排除原因一致。
> 
> 三、地图表示，我决定：只用车道和车道连接段（上限 60），不实现路线和人行横道。登记值 10 和 5 不改，但注明它们在继承的处理器里从未生效。
> 
> - 理由：旧模型从没输入过这两类。路线来自日志中实际行驶过的路段，带有自车的未来去向；请用已存的 nuPlan 源码摘录核实，不成立就报告我。所有比较组用同一地图输入，比较仍然公平。
> - 另在 AMENDMENT 补一句：旧代码按位置匹配交通灯，旧模型的输入可能错配，这是历史结果的局限。新流程已按车道 ID 修正，不回头分析旧结果。
> 
> 四、复审与止损
> 
> - 由同一复审者做第 3 轮，范围是 v3 的全部改动和上述两项决定，并确认前五项修复没有回退。
> - 判 BLOCK 就停止并报告，不开第 4 轮。修复中发现别的问题，只记录，不顺手改。
> - PASS 后按原第一批范围继续 R06 → R05 → K，每项仍最多两轮。
> - 动手做 K 之前，先把 K 的解释决定稿交给我。除了你现有的方案，再列一个"在每个父 cell 内部算 ARI"的方案作对比，因为按全层分区算，上层分区相同会把 ARI 抬高。
> 
> 五、补记录：本批读过的项目外文件（含 nuPlan 库源码摘录），列出路径、目的和批准依据。
> 
> 以上决定原文记入 policy、tracker 和 `AMENDMENT_REQUEST`。


## 历史停止记录：R03第二轮BLOCK（2026-10-29 00:26，已由上方新决定重新开放最后第3轮）

第一批仅本地工程在R03用尽两轮复审，按用户要求及交接文件7.5停止并上锁。第一轮五项已修复；第二轮剩余：公开/独立loader未核验获批工具SHA，以及提取器可接受实际3.3秒未来窗口而loader拒绝超过3.15秒。合成Windows35通过/4依赖skip、WSL39通过不替代代码验收。没有继续修复或第三轮；R06/R05/K未实现，两份后续运行合同须待全部通过后再准备。详情见 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch1/STOP_REPORT_20261029_002603.md` 和048复审。

**后续决定：** 用户已明确批准最后第3轮，只修复指定范围并保留v1/v2；判BLOCK不再开第4轮。时间及地图解释已决定；K解释及队列时序仍待决。此处00:26停止状态只描述历史，不是当前本地授权状态。

## 新增待决：第一批本地工程及队列时序（2026-10-28 23:06）

用户本轮仅授权R03/R06/R05/K本地实现、合成测试、每项最多两轮fresh复审；真实数据、mini、服务器和R11/R13/R14/R18均不在范围。第7节旧C1–C3专属要求的本批适用边界已明确获用户批准，见 `runs/SF-OBS-BOUNDARY-20261026-v1/g1/LOCAL_BATCH1_SECTION7_SCOPE_APPROVAL_20261028_230942.json`；旧草案保留。新增input-only全流程future-reader bomb测试和精确环境版本登记；不安装依赖、不放开真实读取或训练。

**队列待决：** AGENTS.md要求生产队列等正式测试解锁之后才启用，但S6全量D0/V0训练在解锁之前。全量训练前由用户决定：保持队列关闭并逐批手动审批，或明确允许只涉及D0/V0的任务提前使用队列。现在仅登记，不启动队列、不改AGENTS、不自动选择；每批批准及任务限制仍保留。

## 第一批本地入口：正式执行前仍需确认的实现解释

时间和地图两项已由2026-10-29用户决定落入预注册的对应说明字段，原数值及科学合同不变；K和队列事项仍待决。全部仅本地合成验证，不在真实数据上应用。

- **R03 时间网格映射（已决定）**：nearest_grid_v3取最近lidar帧、相等取较早；anchor理想网格仅用于选帧，历史/未来网格以选中anchor lidar为零点。每点lidar及pose偏差严格小于0.15秒，位姿含anchor严格递增且间隔不超过0.15秒；history pose不晚于anchor lidar且早于anchor pose，future首点晚于两者。删除独立起止界限；提取/加载共用实际时间函数。A仍只检查过去/当前，未来有效性未检查。正式读取入口仍关闭，须另批具体读取合同。
- **K 代表模型与子层ARI（仍待决）**：已登记候选集、seeds0–4、ARI≥0.8、90% cell占用≥30、最大通过/最小退路不变。动手实现前交用户解释决定稿：并列比较全层D0分区的10对ARI均值与每个父cell内部ARI；说明全层指标可能被相同上层分区抬高，明确聚合/门槛/空cell口径。固定seed0中心及A占用、上层固定、本层共享K仍只是建议，不能自动采纳；最小候选无法形成有效聚类时停止，不自动减K/合并。
- **真实DB与控制文件的哈希口径**：第7节的一次完整读取/SHA核对用于本批代码、控制文档及新生成的输入产物；不能为满足此句而擅自全量读取A DB的未来字节。未来DB与地图只按另批具体合同中已登记的确切路径、文件元数据和普通身份信息核验；完整读盘/哈希若另有必要，必须单独批准，不由代码偷偷补做。
- **R03 地图表示（已决定及证据局限）**：只用lane/lane-connector、总上限60，route10/crosswalk5保留历史登记且注明从未在继承处理器中生效。已存nuPlan摘录证明route读取scene.roadblock_ids，却不足以证明该字段生成过程必然采用未来实际轨迹；不把此风险推断写成已核实事实，也不新增源码读取。旧代码按位置匹配交通灯，旧模型输入可能错配，这是历史结果的局限；新流程按车道ID修正，不回头分析旧结果。

- **本批项目外文件读取披露**：路径、目的、批准依据见 `runs/SF-OBS-BOUNDARY-20261026-v1/g1/LOCAL_BATCH1_EXTERNAL_READ_INVENTORY_20261029.md`。5个项目源码文件有逐项用户批准；此前11个nuPlan源码文件只有执行者对既有依赖开发许可的解释，没有逐文件用户批准记录。运行时隐式加载文件未逐项追踪，不能补称清单完整或补造批准。本轮仅复核已存摘录，不再新读项目外源码。

科学合同：`SF-OBS-BOUNDARY-20261026-v1`。当前执行权限上锁。审计事实依据：`history_audit/run02/AUDIT_REPORT_20261028_212000.md`及后续具名披露版本。2026-10-28 22:45:54，用户已采纳A8解释并批准run03父日志/vehicle-day角色冻结；当前以文末最新决定及独立冻结记录为准，正文中此前“角色未冻结”等表述保留为对应阶段的历史状态。正式S1–S9及B仍锁定。

## 已完成与当前结论

H2c/H2c-b、H3′/H3b′、合并、C1–C5 的既定计算门槛均通过。新 checker 在 Windows 和 WSL 各 17 项合成测试全部通过，fresh 复审 045 第 1/2 轮 PASS（same-family/provisional），随后才分级和合并。

三个 cache 按已批准的条件认定：主 val 265 行，R2 train 1195 行，R2 val 265 行。范围内 37 个 mini 父日志全为 EXCLUDED，范围外 15 个 E2 名称与合同一致。

**B 的 91 个父日志仍全部为 E1+U；审计仍不完整。** 不完整依据包括主扫描 8 个、R2 1 个解析失败/未检查文件（每根内两清单相同，不重复加总）。工具的 audit_complete=true 不能替代合同的完整性要求；没有改写工具输出。

A1–A5 的旧决定保留，原 18:30 提案见 `AMENDMENT_REQUEST_20261028_1830.md`；18:33 的用户采纳及执行状态见决定记录、tracker。本文件不重新开放已完成的旧审批。

## A2 更正：U 不是单一“未映射编号”问题

U 可来自序号列表未证实、越界、行未映射、cache 候选集、未映射 ID、联合序号检验。不能承诺“补齐映射即可消除 U”。

本次复算表明：全体 606 个父日志都带 unmapped_id_token，37 个 EXCLUDED 另带 index_cache_candidates；原因重叠不能相加。联合序号检验未增加 U。B 不再带序号候选集 U，只在方案 12.6 行顺序假设下成立，不能写成“B 没有经序号通道的暴露”。

现在唯一触发 unmapped_id_token 的容器为主项目树：
`mini_training_assets_v1/tests/fixtures/confirmation_panel.json`。
C3 找出 99 个唯一未映射 ID，候选集仍为全部 606。文件名包含 tests/fixtures 不是合成来源证明，不能按名称豁免。映射表全部未映射记录（main 110 tok16、13 tok12；R2 4 tok12）已单列，只有满足非 self、ID 字段、resolve 失败的组合条件才进入 C3。

## A6：已决定“披露，现在不追查”（可凭新决定重启；不授权冻结或执行）

### 门槛核对结论

**本次唯一的未映射编号原因，不是必须清零后才能冻结角色或进行正式实验的硬门槛。** 方案已提供接受局限并披露的路径；用户现已采纳A6披露，但是否足以支撑角色冻结仍须后续独立决定。该解释不表示现在已满足全部冻结/正式实验条件，也不证明B的历史结果从未被观察。

本次只读项目文档，未读取fixture、exclusions、任何审计数据文件、DB、服务器或源项目。事实前提沿用用户给定和上一轮已经记录的结论：B的91个父日志均为E1+U，此处U只因confirmation_panel.json的99个未映射编号；该原因按未证明来源容器的候选集规则同样作用于606个父日志。没有重新计算或更改分级。

### 原文依据与位置

本次以run02绑定的 `HISTORY_AUDIT_PLAN_20261028_193000_v9.md` 为准；固定名 `HISTORY_AUDIT_PLAN.md` 仍是早期v6文本，不以其代替v9。

1. [方案v9第5节，第164–168行](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/HISTORY_AUDIT_PLAN_20261028_193000_v9.md:164)：
   > U（标记）｜某个容器里有映射不到的、携带 token 的条目，而该父日志属于这个容器的候选集合
   > 来源无法证明的容器，候选集合是全部 606 个，并在报告中写明。

   U因此是候选集上的不确定性标记；它不等于已经发现91个B父日志各自的历史结果。606个一视同仁也不构成“B安全”的证明。

2. [方案v9第6.2节，第194–199行](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/HISTORY_AUDIT_PLAN_20261028_193000_v9.md:194)：
   > B 中带 U 标记：报告“无法排除”的父日志数和对应的容器。在你决定之前，B 不得描述为“结果未被观察”。可选做法有三种：
   > ……接受这一局限，并在论文中披露。

   第199行对完整数据集历史覆盖另明确：
   > 这样的结论够不够支撑冻结，由你决定。

   前一条直接允许接受U局限；后一条说明局限下的冻结取舍由用户判断，不能由执行者自动放行。第9节第247–250行进一步写明“然后才是角色冻结，这一步需要你另行批准”。第0节“完成完整历史审计”的总述及报告“不完整”，不能被机械改写成不存在于第6.2节的“所有U必须清零”；其他具体失败门槛和缺口仍须分别处理。

3. [research_contract第5节，第63–65行](D:/Codex/Skillformer/aris-handoff/idea-stage/docs/research_contract.md:63)：
   > 绝不把来源未知解释成已证明发生泄漏。
   > 不得将这些日志重新包装为未观察的 B。

   第一条的直接上下文是旧资产来源：旧权重不得用于确认性流程，须在D0/V0重建或取得合格资产；第二条针对已观察的100个面板父日志。这里没有把旧资产条款扩大成对B“已证实未观察”的保证，原排除约束继续有效。

4. [preregistration，第108–125行、第536–541行及第677–679行](D:/Codex/Skillformer/aris-handoff/config/preregistration.json:536)：历史排除当前状态为 `REGISTERED`，旧的 `PARTIAL_REQUIRES_FULL_DATASET_HISTORY_AUDIT` 在 `prior` 中。冻结要求仍为：
   > must become FROZEN through an explicit user-approved freeze step before its first formal use and no later than G1

   正式B开放仍要求：
   > both stay false until the user signs freeze_record.json

   [EXPERIMENT_PLAN的G1条款，第78–80行](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_PLAN.md:78)仍要求四角色、历史接触范围、来源、参数、预算等已冻结且模块验证通过。**接受本项U局限不豁免这些独立条件，也不豁免其他审计缺口。**

### 用户已采纳（2026-10-28T21:44:12.4597311+08:00）

用户明确选择方案第6.2节第三种做法：**接受A6局限并披露，当前不再追查**。决定原话及范围见 [决定记录](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/AMENDMENT_DECISION_20261028_214412_A6_disclosure.json)。这不等于角色冻结或正式实验授权。

披露已核实的事实：**该fixture中没有出现任何B父日志的日志名；结构性指标上下文中出现的日志，正好是100个已排除的panel父日志。** 此处依据是已保存run02命中与上一轮核对，属于该捕获范围的事实；不称“99个编号归属已证明”，也不称“B历史结果未被观察已证明”。本轮未重读源文件或重新计算。

- 保留B91个E1+U及该原因对606个父日志的作用，不删U、不缩小候选集；保留99个编号与唯一来源容器。
- 保留结构性命中100=panel100、另52=mini52的已记录事实；panel_signature仍未验证，逐记录编号归属仍未知。
- **现在不追查。若将来冻结评审或论文审稿需要更强证据，可凭用户的新决定重新启用最小读取草案。** 不将当前决定写成永久禁止或“停止申请”。旧草案和A6-R1历史提案保留，但不生效；未来具体范围、工具复审、确切命令、期限和读取批准须按新决定落实，不自动沿用旧读取授权。
- 其他解析缺口、未知来源、继承设计与A7偏离继续披露；A7仍按此前决定现在不修复。
- 本决定只处理A6局限，不豁免其他冻结/实验门槛。本轮只整理G1未满足条件，角色保持未冻结，B及正式实验不开放。

## A7：用户已接受披露；本次不修复，日后重跑再做v3

run02原发现及证据保留：冻结工具仅排除扫描根目录的.git，内嵌 nuplan-devkit/.git/index 和 .idx/.pack 被内容读取并计算SHA，构成未经事先批准的范围偏离。census门槛修订与045 checker复审均不覆盖这一偏离。

**本次补查run01既有输出：** H1主根有25个 `nuplan-devkit/.git/` 内容读取条目（均有SHA，22 text、3 binary_raw），合计4,408,032 B；其中包含index、pack索引、pack对象。H1b/R2已有清单中未发现内嵌.git条目（0项），不将此扩大为新现场验证。两个run01摘要记录工具v1 SHA `a2be37ba1f692322742658833539112a40c0e9f1f8b19ef9d6a70155f055396d`。故缺陷在run01 H1也存在，并非v2新增。

用户决定：**接受披露，现在不修复，以后重跑再做工具v3。** 已记录；不改冻结v1/v2，不重写run01/run02原始结果，不启动v3或新复审/重跑。未来v3及重跑的具体范围和读取许可另行确定；不能用接受披露追溯消除原偏离。角色仍不冻结，正式实验仍锁定。

## 方法偏离披露：H2c-0 门槛修订

- **原 FAIL：** 64 个 DB 合计 14,351,183,872 B，超过原 8,192 MiB（8,589,934,592 B）门槛；已停止并上锁，原记录保留。
- **偏离预定方案：** 用户明确把 H2c-0 改为 db_files 必须为 64、db_bytes 仅记录，保留退出 0、stderr 空；H2c-0 不重跑。这是对方案 **16.3 / 16.6(7)**“超过 8,192 MiB 就停下来、不放宽”的偏离，获批不等于没有偏离。
- **理由：** 文件总大小比较属于最坏情况，不能代替实际映射进程 rchar 读量。工具 v2、配置 v7/v7_r2 不改；两次映射各保留 1,800 s / 8,192 MiB。Budget 每个 DB 结束后检查，可能读完当前 DB 才发现超限；budget 或 timeout 失败仍停、不重试、不放宽。
- **实际 rchar 读量：** H2c **1,392,216,986 B**；H2c-b **1,211,094,326 B**，两次均在原映射预算内完成。
- **指令来源：** 门槛修订与续跑批准两条文本由**另一 Claude 会话起草，用户审阅后作为自己的决定发出**。原决定及旁注原样保留；授权来自用户。
- 这些内容已同步写入 AUDIT_REPORT 第 7 节。内嵌 .git 偏离另列 A7，**不属于这次用户批准的 census 修订**。

## A8：决定草案已获文档复审PASS，用户现已采纳

用户要求把A8作为合同第75行及预注册“before any comparison”的澄清解释，不改合同，并规定四条保障和顺序：
**角色冻结 → 提取B输入（另批）→ 冻结预测和投影 → 用户签G1 → 读Y_B仅有效性检查 → 锁定公共清单和排除原因 → 核对哈希后评分。**

[受审决定草案](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/A8_DECISION_DRAFT_20261028_221102.md) SHA-256：`a5ec97df6ee2524f2761ccc6fd9c94d07651f627cc35b452bbfe3fbbd6b801e7`。草案包含：
- Y_B读取前生成并冻结预测/投影哈希；
- 有效性阶段只输出标记及排除原因，不在内部计算误差；
- 清单/原因落盘并计算哈希之后才能评分，入口核对哈希，不临时重算以接受被替换文件；
- 固定顺序不借现行门禁提前解锁；角色冻结、G1签署、每次服务器操作和每批任务批准互不替代。

[正式文档复审046](D:/Codex/Skillformer/aris-handoff/A8_REVIEW_20261028_221102.md)：**PASS，无阻断项；同家族provisional。** 结论仅为草案可提交最终决定，不是实现/G1/执行通过。受审草案保持原哈希，未把非阻断建议静默并入新版本。

非阻断建议留给用户最终采纳后的同步阶段：候选范围的预测/投影及既定native稳定性升级均在产物锁定前完成，Y有效性不触发补算；分别维护P_C1/P_S5/S7子集；有效性检查与评分绑定同一已登记哈希的Y_B快照。原定义、假设、指标及排除依据不变。

**用户于本轮最终采纳。** 最终决定见 `runs/SF-OBS-BOUNDARY-20261026-v1/g1/A8_FINAL_DECISION_20261028_224554.json`（SHA-256 `2ea1bda6e09e57011fec13665f889ed73c0d3742a9027c0a946bf30d4ce0f797`），作为合同第75、102行的澄清解释，不改合同。后续只在获批范围内同步计划/预注册解释及必要入口/校验器，并完成相应实现复审；不能以旧PASS执行新序列。本轮除指定第2、3项冻结外，不改其他预注册条目，也不执行研究步骤。

## 22:30时点状态与后续门槛（历史记录）

A6已按用户本轮决定接受局限、现在不追查，可凭新决定重启最小读取草案。A7暂不修复。角色和正式实验保持锁定；本轮仅形成G1条件文档，不执行读取、代码、测试、校验器、训练、评分或冻结步骤。

原A6建议及历史版本保留；本次决定不修改冻结科学合同、预注册科学规则、历史分级或已保存的审计结果。

资源登记第24项已按用户新规则更新：取消总GPU小时上限，保留单任务时限与逐批批准，仍非执行授权。另整理 [run03角色冻结审阅包](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/role_freeze_package_run03_20261028_222158/README.md)：只引用已有清单与登记哈希，包含排除账本和A6/A7/解析局限；原清单和角色状态保持不动，不称本轮重验或已冻结。

## 22:45:54最新用户决定与当前状态

- A8已正式采纳，合同第75、102行的澄清解释不改变合同原文。空闲启动门槛已确认：无其他计算进程，且显存占用<1,024 MiB；每次服务器操作仍另行批准。
- run03父日志和vehicle-day角色已冻结：D0 174/41、V0 133/36、A 45/14、B 91/26。独立记录 `runs/SF-OBS-BOUNDARY-20261026-v1/roles/ROLE_FREEZE_RECORD_RUN03_20261028_224554.json`，SHA-256 `e3450a0ca1ba49d74c8bd1ec5c4b30751d2807de89d38270d7e07cfee7944392`。三个指定文件已在写入前重算哈希且全部匹配；原allocation旧字段不作为依据。
- 用户提供的Claude跨模型家族核对结论与其原话完整写入记录；本轮只重算获批三文件的哈希，未重新执行该成员核对。A6、A7、解析及覆盖缺口仍完整披露，历史审计不改称完整，U不清除。
- 仅预注册第2、3项FROZEN，证据含冻结记录及其哈希；其余文本经核对完全不变。正式位姿记录清单等后续条件仍待完成；未开放B、未创建最终`freeze_record.json`、未连接服务器。



## K实现解释用户最终决定（2026-10-29）

记录 aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/K_INTERPRETATION_USER_DECISION_20261029.json，SHA 2c73e9b6e9b0bf570d2081adf1585ed0f78b6c6349d99fa8458ff8cc4ec011ef。是预注册441–469行的实现解释，预注册文件不改。尚未读取D0/A输入；不冻结实际K，不授权真实数据/mini/服务器。用户原文：

> 选方案二：在每个父 cell 内算 5 个 seed 的 10 对 ARI，再对所有父 cell 等权平均，≥0.8 为通过。共同口径批准，但改一处、补一处：
> 1. k-means 上限事先定为 1000 轮。收敛判据沿用旧 S2（相邻两轮的分组完全相同）。到 1000 轮仍未收敛，照稿判该候选无效，仍不重试。每次运行记录实际轮数。100 只是旧工程函数的默认参数，预注册没有规定；现在还没读任何 D0/A 数据，此时定下不算事后调参。
> 2. 父 cell 的记录数或不同特征行数 ≤ K 时，也算"样本不足"。旧代码允许等于 K，但那时每个簇只有一个点，ARI 无定义。
> 其余照稿：
> - 逐个父 cell 报告 ARI，不说"全部父 cell 都稳定"。
> - 写明这是对预注册第 441–469 行的实现解释，预注册文件不改。
> - 我的决定原文记入 policy、tracker 和 AMENDMENT_REQUEST。
> - 仍不授权读取真实 D0/A 输入、mini 或服务器。


## 第一批本地工程完成（2026-10-29）

R03/R06/R05/K全部本地实现与合成复审PASS，索引见 g1/LOCAL_BATCH1_COMPLETION_20261029.json。K053的运行边界问题已在v2解决并经054通过；没有科学规则调整。两份后续合同草案已提交，实际操作仍关闭。队列提前用于D0/V0与逐批手动审批的原待决项保留；R11/R13/R14/R18未启动。预注册不改，B不开放，实际K不冻结。

## 待用户决定：A 输入候选的未来有效性与全角色时间规则（2026-11-01）

状态：**PENDING USER DECISION / 在决定前不得启动 A 批次。** 本节只登记代码事实与合同冲突，不自行选择解释，不修改合同或预注册。

### 已核实的实现事实

- `formal_data_extract_v5.py` 要求 A 的 `targets is None`；`_parent_worker` 只为 D0/V0 建立 `NuPlanTargets`。
- `extract_parent` 对所有角色先检查 anchor 与 20 个历史点；只有 `targets is not None` 时才采样 30 个未来点、再次调用 `validate_times` 并传入 `previous_future_end`。
- 因此 A 不检查未来是否完整、未来是否跨断档，也不执行实际未来窗口不重叠检查。`previous_future_end` 在 A 通路始终为 `None`。
- `formal_time_grid_v3.validate_times` 明确只检查调用者传入的 side；其注释说明 input-only 通路不需要 future metadata。v5 的 A provenance 也写明 `future_validity=UNCHECKED_A_INPUT_ONLY`、`A_future_read=false` 和 `actual_pose_nonoverlap=UNCHECKED_FUTURE`。
- `anchors` 从第一个具有完整 2 秒历史的 anchor 开始，每 5 秒枚举到最后一帧。因此 A 输入候选可能包含缺少完整未来 3 秒的尾点，也可能包含未来时间断档；历史侧仍须有效。

### 与当前登记文字的实质张力

- `preregistration.json` 的 `anchor_identity_and_nonoverlap_rule` 登记“same rule for D0, V0, A and B”，并把任何缺少历史或未来位姿、或位姿间隔超过 0.15 秒的窗口列为无效且排除。
- `research_contract.md` 第 5 节要求登记非重叠窗口和重复记录规则；第 6 节以 A 的校准占用参与 K 的测试前确定。
- 另一方面，预注册的 K 选择条目又明确写了占用依据为 “A inputs only”，而当前 v5 刻意不读 A 未来。现有文本没有明确说明：这里的 A input-only 候选是否可以暂时包含最终无有效未来的记录，以及这种候选能否计入 K 的 cell 占用。

### 合规判断

若这些点只作为**尚未声明为正式 A 记录、也不进入 K 占用或 A 动作拟合**的 X-only 候选库存，随后在任何正式用途前按同一时间规则取得并锁定未来有效子集，则可以把当前产物理解为分阶段的工程中间物。但若当前未过滤的 A 输入候选直接进入 K 占用、实际 K 冻结或 A 校准，则它与“同一规则用于所有角色、缺未来即排除”的登记不一致，并可能使 K 的占用总体与最终 A 校准总体不同。后一种做法属于实质实现解释，不能由执行者自行放行。

### 待用户选择的处理方向（均未获采纳）

1. 把现有 A 提取严格限定为候选库存；在 K 占用及任何 A 正式用途前，另行批准未来有效性与不重叠核查，并只使用通过核查的 A 记录。
2. 在 A 输入提取阶段加入仅用于时间有效性的未来元数据检查，但不读取未来 xy；须先明确这是否符合“A 的未来不可读”的授权口径，再做版本化实现、测试和复审。
3. 明确允许 K 使用未检查未来的 A input-only 候选占用，随后才为 A 动作筛选未来有效记录；这会形成全角色时间规则的显式例外，须由用户决定并相应更新预注册/合同解释及总体差异披露。

在用户作出决定并完成所需的文档或实现复审前，A 批次保持锁定。D0/V0 已有工程验收不因本待决项自动失效。

### 用户决定（2026-11-01）：采用方案一的收窄版

Claude 的问题：“A 批次采用方案一的收窄版吗？” 用户回复：“采纳”。

这是预注册 B5/B6 和 K 条目的实现解释，不改合同和预注册。上面“PENDING USER DECISION”是决定前的状态，保留为历史。内容如下：

1. A 提取只作为候选库存，提取器不改，`A_future_read=false` 不变，不提前读 A 的未来或未来位姿时间戳。
2. K 占用只计入已存 lidar 时间线判定未来完整的 A 候选，不新读数据、不连服务器。匹配规则要事先写明，并经过复审。
3. K 冻结后，读 Y_A 时按完整时间规则（含位姿和实际不重叠）再筛一次。K 不重选，报告两个总体的差异和低于 `n_min` 的 cell。
4. 用 D0/V0 的提取结果比较 lidar 过滤和完整规则的差异，K 冻结前报告；差异明显就停下来问用户。
5. A 批次的验收不用“记录数 = `valid_anchors_provisional`”，改为记录数 + 排除数 = 提取器网格，并事先写下按时间线估算的记录数（`2021.05.24.16.02.47_veh-35` 约 884，`2021.05.24.17.57.11_veh-35` 约 999）作为核对。估算不符只报告，不自动判定失败。

估算依据：45 个 A 父日志里，未来完整的点 17,245 个，与 `records_A.csv` 一致；历史完整但未来不完整的约 256 个（1.48%），都在驾驶片段末尾，单个父日志最多 22 个。这是按已存段边界算的，只看 lidar 时间线，没有覆盖位姿层面的规则，没有读新数据。脚本和输出在 `SCALEOUT_BATCHES_20261031/executor_scripts_claude/a_extra2.py`、`a_extra2_output.txt`。

建议者是 Claude，这个决定文本尚无 cross-family 复审。过滤和匹配代码还没有实现。

这个决定只解除上面的合同疑问，不授权任何服务器动作。A 批次仍要逐批批准。

#### 用户对执行计划的补充澄清（2026-11-01，不改上述决定内容）

1. 现有工程回执只有数量，没有逐条 anchor，不能当作 lidar 过滤与完整规则的正式差异报告；当前只能记为“数量初步相符”。正式比较放在 K 冻结前。若届时需要读取服务器上的 anchor 或排除记录，须单独向用户申请，不能沿用任何既有服务器授权。
2. 过滤代码由 Codex 编写。fresh Codex 对该代码的复审只记为同模型；代码的跨模型复审交给 Claude。上述决定文本由 Claude 提出，因此本轮用 fresh Codex 审该决定文本时，按 Codex 审 Claude 记录为跨模型；两类审查分别保存审查者身份，不能混写。
3. “先完成过滤”是获准计划的执行顺序，不是用户决定内容中新加的自动硬门槛。若过滤实现卡住，执行者须回来询问用户，不得据此自动阻断 A 批次。

这些澄清不重新开放方案选择，不授权服务器动作、A 批次、K 冻结或 Y_A 读取。

#### 本地实现与审查状态补记（2026-11-01，不改决定内容）

- Claude 提出的上述决定文本已由 fresh Codex 完成跨模型决定文本审查
  139：PASS，0 blocking、4 non-blocking。
- Codex 编写的过滤 v1 经 fresh Codex 同模型复审 140 判 BLOCK；
  三项 fail-closed 缺口已在保留 v1 的前提下版本化修到 v2。
- v2 在 Windows Python 3.9.13 与 WSL Python 3.9.25 上各完成
  13/13 合成测试，随后 fresh Codex 同模型 provisional 复审 141
  PASS。代码的 Claude 跨模型复审仍待完成。
- 正式 K 入口尚未接入过滤器；真实候选未运行；逐条 lidar-vs-full
  比较未执行。现有数量证据仍只称“数量初步相符”。
- 以上只是实施状态，不重开方案选择，也不把实现先后顺序改写成 A
  批次的自动硬门槛。服务器、A 批次、K 冻结和 Y_A 仍未授权。

## 待用户决定：rchar 上限没有记录数项，可能阻断全量提取（2026-11-01）

状态：`FIVE_POINT_UPDATE_AVAILABLE_PENDING_USER_DECISION`。本节只登记事实、风险和备选方向；当前不改公式、不放宽上限、不授权服务器动作。

### 已核实事实

1. driver v11 的固定公式是 `4 × (shard_bytes + map_bytes) + 512 MiB`，没有记录数项。监督器按累计 rchar 失败关闭；超限不是警告，而是本父日志失败并停批。
2. 现有实际数据只有 4 个父日志、记录数 29–149、分片总量约 22–108 MB。三个一次性 OLS 模型可复现，但没有独立验证集；留一相对误差约可达 `−86%～+86%`。
3. calib04 `2021.09.13.13.20.43_veh-45` 的三模型点估计为上限的 `0.944 / 1.059 / 1.177`，因此已由用户决定暂不执行并保留全锁文件。
4. 拟议 calib05 `2021.09.10.15.00.33_veh-45` 的四点外推约为 `0.609 / 0.634 / 0.670`，仍超出已观测记录数和分片字节范围，只能作为选择下一个校准点的风险提示。
5. `rchar_all.py` 对 A 也使用 `valid_anchors_provisional`；A input-only 候选数口径不同，因此脚本对 A 的点估计与超限计数尤其不能作为正式结论。
6. 本地自查只确认脚本的读取和算术可复现，不构成 fresh/cross-model 代码复审。详细记录：`SCALEOUT_BATCHES_20261031/executor_scripts_claude/RCHAR_PROJECTION_LOCAL_SELF_CHECK_20261101.md`。

### 待比较的处理方向（均未采纳）

1. **公式保持不变，继续失败关闭。** 先运行用户逐项批准的较低风险校准父日志，取得更多真实点后再判断；全量阶段任何高风险父日志仍可能失败并停批。
2. **版本化修改 rchar 预算公式。** 在获得更多样本后加入记录数项或经用户选择的经验安全余量；须新版本、合成测试、跨模型复审和新的逐批授权，不能追溯改变既有运行。
3. **改变执行粒度。** 把单父日志拆成可独立计量、可验证合并的子任务，使累计 rchar 在子任务边界重置；这会改变当前 per-parent 提取、身份、账本和 finalizer 设计，须作为实质方案另行审查。
4. **按用户决定跳过预计高风险父日志并披露覆盖缺口。** 这会改变全量覆盖范围及后续可支持的科学结论，不能由执行者自行采用。

下一步先完成 calib05（若获逐项批准）的工程验收，再用 5 个真实父日志重估每条记录 rchar 和全部父日志风险。用户看到新数据后再决定以上方向；在此之前不改公式、不放宽、不启动 calib04。

### calib05 后的五点更新（2026-11-01，不构成公式变更）

calib05 已工程验收 PASS：205 条记录，`rchar=976,240,287 B`，为现行上限 `1,776,107,520 B` 的 54.97%。排除文件内容和 `.npy` 均未打开；这不是科学结论。

五个实测父日志的未加权 `rchar/record` 范围为 4,762,147.74～12,387,396.86 B，中位数 5,774,485.56 B；`sum(rchar)/sum(records)=5,993,694.06 B`。这些数包含每父日志固定启动、导入和读取成本，不能当作纯边际记录成本。

按既有三个描述性模型重拟合后，留一最大绝对相对误差仍为 63.80%～80.34%。在冻结 352 个 D0/V0/A 父日志上：

- 若所有角色都暂用 `valid_anchors_provisional`，三个模型预测的 `>0.8` 数为 9～98，`>1.0` 数为 0～8，最大比例为 0.884～1.131；
- 若 A 改用 `grid_points`、D0/V0 仍用 `valid_anchors_provisional`，`>0.8` 数为 14～109，`>1.0` 数为 2～12，最大比例为 1.094～1.229；
- A 的两种口径都只是规划代理，不是实际 A 输入记录数；没有真实 A 提取点。

第五点使本次机械点估计低于四点投影，但模型间仍明显分歧，且样本只有 5 个。因此本更新不选择模型，不证明现行公式安全，也不自动解除 calib04 暂缓。四个待决方向保持不变，交用户另行决定。

完整报告：`runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/SCALEOUT_BATCHES_20261031/calib05/RCHAR_FIVE_POINT_REESTIMATE_REPORT_V1.md`，SHA-256 `150597a4ace196fc270992c3dc0899c75f870115f6b31d2dd8674a1eff0c2def`；完整 JSON SHA-256 `b87c2da96a44fa9bb6eb4520cd148cb3ba33ca493bc7dc11f5a1ce5360d41015`。本轮没有连接服务器、改公式、放宽门槛或授权后续动作。

### 用户决定（2026-11-01）：rchar 上限采用方向 2，系数等更多数据

Claude 的问题：“rchar 上限采用这个方向吗？” 用户回复：“采纳”。问题所指的建议全文记录在 Claude 的回复里，要点如下。这个决定只定方向，不改公式，不放宽任何门槛，不授权任何服务器动作。上面“交用户另行决定”是决定前的状态，保留为历史。

1. **方向：** 版本化地给 rchar 上限加入记录数项（方向 2）。不选方向 3（拆分执行粒度），不选方向 4（跳过高风险父日志）。方向 1（公式不变）只用于校准期。
2. **只改 rchar：** 物理读盘上限 `shard + map + 2 GiB` 和 I/O 门槛都不变。理由是保护共享磁盘主要靠这两项，rchar 是逻辑读取量；这是 Claude 的判断，没有单独验证。
3. **系数现在不定。** 现有 5 个点最多 205 条记录，不足以定系数。
4. **下一步先取两个大父日志的数据，顺序如下，每个批次仍逐项批准：**
   - D0 `2021.09.28.08.05.03_veh-53`：431 条记录。粗估约占上限 0.72，这个估算用的是 Pittsburgh 两点的斜率，没有覆盖新加坡地图。
   - V0 `2021.06.12.11.48.53_veh-35`：1,013 条记录，DB 约 3.2 GB，上限也大得多。它还能量出全量规模下的耗时和读盘量，但对共享磁盘的负担明显更重。
5. **之后再定公式：** 用这些数据写版本化公式，走合成测试和跨模型复审，再逐批授权。不能追溯改变既有运行。
6. **calib04 继续锁定，** 直到新公式通过复审。同地图两点线性外推约占现行上限 0.93（`executor_scripts_claude/pitt_two_point.py` 和 `pitt_two_point_output.txt`），但这外推了 3 倍多，线性也只是假设。

建议者是 Claude，这个决定文本尚无 cross-family 复审。如果这两个父日志的数据不支持加入记录数项，要回来问用户，不能自行改方向。

## A 输入候选决定第 4 条：首个计数差异补记（2026-11-01）

本节只登记已采纳决定第 4 条下的第一项计数证据，不重新开放或修改该决定，也不构成 K 规则变更。

- D0 `2021.09.28.08.05.03_veh-53` 的正式工程提取记录数为 `436`，lidar 代理数为 `431`，多 `5` 条。
- 已存段边界计算的带内点数恰好也是 `5`（未来差小于 150 ms 的 `3` 个、历史差小于 75 ms 的 `2` 个），但这不是原因证明：veh-16 的 `1` 个和 veh-45（短）的 `3` 个带内点均没有多出记录。因此这 `+5` 的原因仍未知，不得写成已解释。
- 本证据只有数量，没有逐条 anchor 身份；不算决定第 4 条要求的正式逐条比较。它不修改 K 规则。
- 用户当前不把该差异认定为“差异明显”，所以不触发停下重议。K 冻结前的逐条比较仍必须完成；若需读取服务器上的 anchor 或排除记录，须另行批准。

## 严重待决：A input-only 生产 timeline 会预读未来 pose timestamp（2026-11-01）

状态：**BLOCKED BEFORE FIRST REAL A BATCH / WAITING FOR USER DECISION**。这不是重新开放已采纳的 A 候选方案，而是运行前发现当前实现不满足该决定第 1 条的事实；不得由执行者自行解释为允许。

### 已核实的代码事实

1. 已采纳决定第 1 条明确写：A 提取保持 `A_future_read=false`，不提前读 A 的未来或未来位姿时间戳。
2. `formal_data_extract_v5.extract_parent()` 对 A 也先调用 `inputs.timeline(parent)`；它只在 `targets is None` 时跳过后续 future grid、future validity 和 `read_targets()`。
3. 生产 `formal_nuplan_source_v3.NuPlanInputs.timeline()` 对父日志全部帧执行 `lidar_pc JOIN ego_pose`，SELECT 同时包含 `lp.timestamp` 和 `ep.timestamp`。因此对任一非末尾 anchor，anchor 之后帧的 `ego_pose.timestamp` 已随整条 timeline 被提前读取。
4. 范围限定：A 不构造 `NuPlanTargets`，没有读取未来 ego pose 的坐标/朝向，也没有生成 xy targets；但这不能消除对未来 pose timestamp 元数据的读取。
5. 现有 A 合成测试的 `target_factory=bomb` 只证明 target capability 没有被调用，没有拦截或检测上述 timeline SQL join，所以既有 PASS 没有覆盖这一点。
6. 尚未创建或执行真实 A 批次，因此目前是实现违约风险，而不是已经发生的真实 A 读取事件。

### 需要用户决定

- **建议方向：代码修复，决定文字不变。** 新建 source/extractor 版本，使 A 的初始 timeline 不读取未来帧的 pose timestamp；只为选中的 anchor 和 20 个历史点取得必要 pose timestamp/输入状态。D0/V0 保持现有完整时间规则。实现须补数据库查询探针、真实组件合成链测试和 fresh/cross-model 复审；在通过前 A 批次保持锁定。
- **备选方向：修改决定解释。** 明确允许 A 预读整条父日志的 pose timestamp 元数据、但继续禁止未来坐标/朝向和 targets。由于这改变第 1 条的明确文字，须用户作出新的实质决定，不能由执行者默认。

无论选择哪一项，当前都不授权服务器动作、真实 A 数据读取、批次包/账本创建、过滤器运行或 K 占用。

版本化详细记录：`runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/SCALEOUT_BATCHES_20261031/calib06/DECISION_ITEM4_FIRST_COUNT_DIFFERENCE_20261101.md`。Claude 限定范围证据核对 147 回复 SHA-256 为 `83ca55de2c7bc073c2d9bc187995524ee1fccee85fa4b00eb76f2241100b48f0`；会话不是 fresh，不是科学结论。

### 用户决定（2026-11-01）：收窄 A 决定第 1 条的文字，不改代码

Claude 的问题：“A 通路的时间戳问题怎么处理？” 选项是“收窄决定文字”和“改代码”。用户回复：“收窄决定文字”。上面“BLOCKED / WAITING FOR USER DECISION”是决定前的状态，保留为历史。

这确实放宽了一句写明的规则，由用户明确作出。第 1 条原文“不提前读 A 的未来或未来位姿时间戳”是 Claude 写的，当时没有看 `timeline()` 的代码，写得比本意宽；本意是拒绝用未来信息做判定。复审 139 也没有发现这个冲突。Claude 的建议可能受 2026-11-15 目标影响，这一点已告诉用户。

**新的文字：** A 提取允许经 `timeline()` 读取未来帧的时间戳元数据（`lidar_pc.timestamp`、`ego_pose.timestamp`），这些值不得影响 A 记录的判定和输出。继续禁止读取 A 未来帧的坐标、朝向、物体数据和目标。

**生效条件，缺一项就不能运行真实 A，也不能把决定改回去，要回来问用户：**

1. **不影响输出的测试：** 用真实提取器 A 路径和合成数据，只改某个 anchor 之后 3 秒未来帧的位姿时间戳，输出逐字节不变。下一个 anchor 的历史窗口是正常使用，测试要把这部分帧排除并写明边界。如果 `timeline()` 的跨分片冲突检查或其他路径让这些值影响了结果，如实报告。
2. **读取探针：** 用真实提取器 A 路径和合成 DB 记录实际 SQL 和读取的行。证明未来帧的 `ego_pose` 坐标和朝向、`lidar_box` 等物体数据、目标一行都没读。`read_inputs` 也在范围内，Claude 决定时没有读完这段代码。
3. **字段含义：** 写明 `A_future_read=false` 只指未来坐标、朝向、物体数据和目标，不指时间戳元数据。工具里的字段名不改。方法披露要写：A 提取读过未来帧的时间戳元数据，并经测试证明不影响输出。
4. **审查：** 这段决定文本由 fresh Codex 做跨模型审查。第 1、2 条的测试由 Claude 做跨模型复审。

如果第 1 或第 2 条不成立，回到“改代码”方向，由用户决定。完整链路测试仍要补；这个决定不授权服务器动作、真实 A 读取、过滤器运行或 K 占用。A 批次仍要逐批批准。

### 用户决定补充（2026-11-01）：A input-only 未来时间戳许可的精确定义

用户采纳 fresh Codex 复审 149 后提出的澄清，并作出以下实质决定。本节补充并取代上一节中范围不够明确的部分；不重新开放是否允许该元数据读取这一方向。

1. **阶段边界：** 本许可只适用于 A input-only 提取阶段，不免除预注册要求的后续完整时间有效性与非重叠义务。
2. **结构性 lidar 时间：** 未来 `lidar_pc.timestamp` 是 timeline 和 anchor 的结构性输入，可以影响其他 anchor 是否存在；不要求对其数值扰动后全局输出保持不变。
3. **正常一致数据下的 pose 时间不变性：** 未来 `ego_pose.timestamp` 在数据正常且跨分片一致、并且相关帧不进入被比较 anchor 或下一 anchor 的历史窗口时，不得改变运行成功状态、接受或排除的记录、排除原因或任何输出产物。测试必须明确被比较 anchor、当前/下一历史窗口边界，并比较成功/失败状态、接受/排除记录身份、排除原因及全部产物；不能只凭单一文件相同解除锁定。
4. **明确例外一——跨分片冲突：** 同一帧在不同分片中的时间戳冲突可以按完整性门禁中止整个父日志。这是未来时间戳影响运行结果的已知路径，必须在方法与测试报告中披露，不得写成“未来时间戳完全没有影响”。
5. **明确例外二——非整数时间戳：** `formal_nuplan_source_v3.py` 第 104 行的非整数时间戳检查同样可以中止整个父日志，按第二个明确披露的完整性例外处理。
6. **缺位姿行不是自动通过：** timeline 查询使用内连接；未来帧缺少位姿行时，该帧会从时间线消失。必须用合成数据测试这一路径并如实报告，之后由用户决定如何处理；该结果不得被执行者自动认定为通过。
7. **读取禁区不变：** 继续禁止读取 A 未来帧的坐标、朝向、`lidar_box` 等物体数据和目标。`A_future_read=false` 只指上述数据，不指允许读取的时间戳元数据；工具字段名不改，方法披露必须明确 A 提取读取过未来帧时间戳元数据。
8. **K 义务不变：** 本限定不影响已采纳方案一第 2 条。K 占用可以使用已存 lidar 时间线过滤；K 冻结后，A 仍须按完整时间规则再筛一次。
9. **复审必须无阻塞：** 修改后的决定文本必须由 fresh Codex 再审；只有结论 PASS 且不存在任何未关闭 blocking，决定才生效。若本轮仍 BLOCK，停止并询问用户，不开下一轮。决定文本 PASS 后才可新增并运行合成测试；测试还须由 Claude 做跨模型复审并 PASS、无未关闭 blocking。
10. **止损：** 输出不变测试或读取探针任一不成立，立即停止并询问用户，不运行真实 A，也不自行修改实现或放宽容差。

本节只授权本地新增测试文件、合成数据测试及上述复审；不授权修改生产实现、连接服务器、读取真实/mini 数据、打开数组、运行过滤器/K、准备或执行真实 A。

### 用户决定调整（2026-11-01）：D0/V0 全量不再等待 A，七点确定 rchar 建议值

1. D0/V0 全量准备不再等待第一个真实 A 批次。
2. rchar 记录数项的系数不再等待 A 数据；使用现有 7 个 D0/V0 父日志提出版本化建议值。只修改 rchar 上限公式，物理读盘上限与 I/O 门槛保持不变。
3. “A 不读取未来坐标、朝向、物体和目标”使该 D0/V0 系数预期对 A 偏保守，但这只是待 A 跑完后核对的工程预期，不能先写成已验证结论。
4. rchar 新公式、全量账本、合并流程、首个 D0 导入和验收脚本合并为一个 Claude 跨模型复审包；K 与 A4 本地包另作一个 Claude 复审包。两包在复审 PASS 且所有 blocking 关闭前均保持“未复审、未解锁、不可用”。
5. 每次服务器动作仍须用户逐项批准；本决定不授权服务器、真实数据读取、批次执行、GPU 或训练。

### 本地合成证据（2026-11-01）：A input-only 未来时间戳测试结果与待决缺行路径

fresh Codex 决定文本重审 150 已判 `PASS`（0 blocking），只解锁了本地合成测试。
随后测试事实如下：

1. 真实 `formal_data_extract_v5._parent_worker` 的 A 路径上，对选定 anchor 后、
   下一 anchor 历史窗口前，且不属于任何已接受 anchor/历史 token 的
   59 个 future pose timestamp 加 `17,000 us`，成功状态、接受/排除记录、
   原因、record identity、计数和该父日志产物字节均不变。
2. 真实 SQL/行探针显示 timeline 会读 future lidar/pose timestamp 元数据；
   future-only token 没有用于查询 ego 坐标/朝向、`lidar_box` 或目标。
   `A_future_read=false` 只指后者，不指时间戳元数据。
3. 跨分片 pose timestamp 冲突与非整数 timestamp 均在合成数据上按预期
   fail-closed，可中止整个父日志，不写成“未来时间戳没有影响”。
4. 合成 SQLite 证明：未来 lidar 帧缺少匹配 `ego_pose` 行时，inner join
   会使该帧从 timeline 消失。这是已观察事实，**不是自动 PASS**，也没有
   自行解释为可接受；需用户明确决定如何处理。
5. 补充的 role-level 输出树比较对 28 个文件（包括数组、exclusions、
   manifest 和 summary）逐字节一致，但该补测在真实 `extract_v5.run`
   中使用合成 `v4_worker`，不冒充完整生产链。

详细报告位于
`SCALEOUT_BATCHES_20261031/POST_A_FIRST_REAL_BATCH_COVERAGE_V2_CLAUDE_REVIEW_20261101/A_FIRST_REAL_BATCH_COVERAGE_V2_TEST_REPORT_20261101.md`。
Claude 跨模型复审尚未完成；真实 A 仍受“复审 PASS”与“missing-pose 用户决定”
两道门禁限制。

### 用户决定（2026-11-01）：A input-only 缺 `ego_pose` 行的处理

用户已明确决定允许并披露这一数据完整性路径，不修改现有提取实现；该问题不再作为“等待用户决定”开放。规则与 D0/V0 使用同一段代码、同一套时间线规则：

1. `timeline()` 的内连接会使缺少 `ego_pose` 行的 lidar 帧从时间线消失。
2. 缺行发生在某条记录的未来窗口时，A input-only 提取阶段不因此读取未来坐标、朝向、物体或目标，提取阶段不受该未来有效性检查影响；K 冻结后仍须按完整时间规则筛掉相关记录。
3. 缺行发生在历史窗口或 anchor 时，nearest-grid 可能选到相邻帧，或该候选被时间规则排除；不得把具体结果预先写成必然。
4. K 冻结前须对真实数据执行一次缺行计数。该计数是新的服务器动作，必须由用户单独批准；若结果不是 0，须逐项列出并回来询问用户，不能自动继续。
5. 本决定不改变 K 规则、不解除逐条 anchor 比较义务，也不授权服务器、真实数据读取、真实 A、全量批次或 K。

### 用户决定（2026-11-01）：`12 MiB` rchar 系数暂不采用

七点拟合得到的 `12 MiB * pre_run_pinned_max_records` 仍只保留为候选证据。用户将在通用批次验收器按请求 v4 第 4 节修复并通过复审后再决定；当前不得把该系数接入生产、不得用它解锁 calib04，也不得以复审对候选算术“无阻塞”替代用户采纳。

### 用户后续决定（2026-11-01）：采用 rchar 候选公式系数，生产接入仍锁定

Claude 对修复后的 D0/V0 联合包重审为 `PASS`、0 blocking（canonical response SHA-256 `20f8f4c322ef9406dfa407269a520cc4cb4e7c344ee7b3280376dc8880d58a73`）后，用户明确决定：

1. 采用 rchar 候选公式：`旧基线 + 12 MiB × 运行前固定的 max_records`。
2. 物理读上限和 I/O 门槛保持不变；不得借本决定放宽或替换它们。
3. 本决定只确定公式与系数。生产 driver、worker、supervisor 尚未接入；须另存新版本、完成 `python -I -B` 启动测试和完整包装链测试，并经 Claude 一轮跨模型复审 PASS 后，才能申请上传。
4. 上传新工具仍是需用户单独批准的服务器动作。在新工具复审通过且上传完成前，calib04 继续锁定，也不得据此启动全量提取。
5. 本决定不授权首个 D0 导入、真实 A、全量批次、K、A4、服务器、GPU 或训练。

## 用户授权采用 K 路径决定 V2（2026-11-02；不改合同和预注册）

用户最初授权 Claude 代为决定的原文：

> K规则这里我建议根据ARIS来，如果ARIS没觉得，那就请你替我决定。

Claude Opus 5.5（Anthropic；会话非 fresh）据此形成 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261102_K_DECISIONS_V1/K_PATH_DECISIONS_DELEGATED_V1.md`，SHA-256 `85bc4a0727d3925b4306f1e6f552e11528bb7e9ea5f2f99dd0894ab164b9fed2`。fresh Codex 决定文本审查判 `BLOCK`，3 项 blocking；回复 `FRESH_CODEX_DECISION_TEXT_REVIEW_RESPONSE_V1.md` SHA-256 `ccb22871ee9cecd924bac8f3d05a09e252c1e315ed07f7e5ef40f46631a48d78`。V1 未生效，原文和审查结果均作为历史保留。

V1 被 BLOCK 后，用户原文：

> 除了v2还有更好的选择吗？如果没有，那就v2

用户据此采用 `K_PATH_DECISIONS_DELEGATED_V2.md`，SHA-256 `2cccb19073e21ab14e06d0f62971d0837de037f7957a1ccd4dbed863eacefdce`。V2 以现有原文决定为准，不缩减已有义务：恢复 D0/V0 成功记录的 manifest 与 `record_id.npy`/`anchor_timestamp_us.npy` 身份证据及排除文件逐网格覆盖核对；实际 anchor 采用 production `timeline()` 与 `nearest_grid_v3` 的服务器只读元数据重建；比较器 v2 原样保留缺行、anchor 时间、合格性和原因四类差异；A cell 层披露、missing-pose 非零回询、排除比例诊断、记录加权和父日志重采样继续有效。

修复后唯一一次 fresh native Codex 决定文本复审任务 `/root/k_decision_v2_review` 判 `PASS`、0 blocking，确认 V1 的 B1–B3 全部关闭，未发现 V2 修改合同、预注册、K 规则、A lidar 过滤、角色或统计方法。请求参数为 `gpt-6-astra`、`ultra`、`fork_turns=none`；实际 served model 和实际 effort 未由宿主独立返回，记为 unknown。依 review139 惯例，本轮记为 Codex 审 Claude 的 cross-model decision-text review / accepted_for_decision_text_only。回复 `FRESH_CODEX_DECISION_TEXT_REVIEW_RESPONSE_V2.md` SHA-256 `f7112336fdda88d762499f8ddfb38757ae7c018f14bf729d54335941f4ccc14b`。

本登记不修改合同或预注册，不构成服务器、真实 DB、数组、排除文件、K 冻结、Y_A、B、训练或 policy 写入授权。V2 的读取一和读取二仍须各自取得第三级用户批准，并固定命令、SHA、父日志/路径范围、资源上限、时间窗口和 hold。

## 用户决定（2026-11-03）：A4合格codec-1复用为正式codec-1

决定原件：`runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261103_CODEC1_REUSE_DECISION_V1/CODEC1_A4_REUSE_DECISION_V1.md`，SHA-256 `b7915ce244a7872754465c768404baee73cf8f22eefe0cbbf1fce7bf6249f546`，原文保留，以固定SHA原件为准。提出者Claude Opus5.5（Anthropic、会话非fresh），决定由用户作出。

用户两段原文：

> 这件事情我也不确定，ARIS是怎么讲的？如果ARIS没讲的话，我建议你去看一下这个A4里面训练codec-1的逻辑和数据结果，然后你客观分析一下是否能当作正式实验的codec-1.

> 可以，如果满足能复用的条件，那就复用。

以下五条件全部满足，A4里训练的codec-1直接作为正式实验codec-1，不再另训；任何一条不满足，按原路线在正式实验前另行训练codec-1。另行训练同样需要独立执行批准，不能自动启动。

1. A4 的 codec 训练完全按照登记的 codec-1 规格执行，包括 epoch 上限 400、最佳 epoch 按 V0 重建 ADE 选择、seed=1、所有归一化统计量只用 D0。不得为了节省时间少跑 epoch，也不得改用其他选模指标。
2. A4 使用的训练代码 SHA，以及 D0/V0 inputs/targets manifest 的 SHA，与正式实验使用的完全一致；D0/V0 都是全部提取完成后的最终版本。
3. 完整登记来源账本：checkpoint 哈希、所选 epoch、V0 重建 ADE 曲线、代码和数据的 SHA、资源和起止时间。
4. A4 的 raw 和 output_only 两个 run 只用于校准，**不进入**正式网格。这一点不变。
5. A4 启动之前，本决定已通过 fresh Codex 的跨模型决定文本审查，并登记到 tracker 和 `AMENDMENT_REQUEST.md`。

### 审查结果、身份和边界

fresh native Codex任务 `/root/codec1_reuse_decision_review`（`fork_turns=none`）判PASS，0 blocking、3 non-blocking。请求参数gpt-6-astra / ultra，实际served model及实际effort未由宿主独立返回，均记unknown。回复 `FRESH_CODEX_REVIEW_RESPONSE_V1.md` SHA `221ca80626f25d952ab504c19c5c4298a68ff628ede4981a9e4eb04ca1e3e6b0`；身份及追踪见同目录REVIEW_RECORD_V1.json及`.aris/traces/research-review/2026-11-03_codec1_reuse_v1/`。按139先例，Claude提出的决定文本由fresh Codex审查，记cross-model decision-text review / accepted_for_decision_text_only；相对Codex执行者仍same-family/provisional，不借此替代未来工具的跨模型审查。

审查确认五条件连同原有合同/预注册义务足以支持条件式资产复用，没有发现必须修改三条预注册或codec-2设计的阻塞缺口。预注册A4原句有解释空间，本决定不声称原句已经明确允许复用；两条native校准run仍排除，A4仍不能满足S6正式门禁。合同SHA `7889bf9af8e8760266f991658c8479226a122c2e30ef2feb7cc7ad66bf674354`、预注册SHA `d54aee7dc86a8efb081fa8f60c57b7f171e7d54461545adc7b3c6070a967af04` 未改。

三条non-blocking登记并保留：(1) 决定中的“不会泄漏”“U本来就在这个codec上校准”等是拟定流程的条件式论证，不是已有资产/U或无泄漏的实证验收；同规格同seed也不保证重训逐字节相同。(2) 首次正式使用前的用户批准冻结、选模、预算回退时点、U/规模估计/codec-2去留顺序、失败试验计入预算、逐任务时限、全网格规模确认及逐批批准不变。(3) 139只提供身份与范围记录先例，不提供本决定科学正确性的替代证明。

### 以后A4请求的强制落实

以后准备任何A4执行请求，codec-1训练部分必须逐条写明这五条件，列出对应配置、SHA/账本位置和检查方法，引用原决定与本次审查回复。启动前能确定的先核验；依赖训练结果的先规定验收方法，训练完成后逐项核验，不得提前写成五条件全部PASS。使用同目录 `A4_CODEC1_REUSE_FIVE_CONDITION_CHECKLIST_V1.md`（SHA `2926def6e8ea62dff7e2f0a68148e78d086968f9e8abe9f7877fb44982d764b3`）落实，不以checkpoint存在代替实际正常完成和最终产物验收。

本次只登记用户决定和审查结果；不改合同、预注册、codec-2、正式网格或统计方法，不修改真实policy，不授权A4、训练、服务器或真实数据读取。当前只证明决定文本通过并完成登记，不能把其余训练/数据/产物条件记为已经满足。

## 用户决定（2026-11-03）：剩余 V0 的 rchar 资源保护上限统一乘 1.1

用户原文：

> v0b04 第 19 个父日志的失败原因是 rchar 超出上限 0.11%（资源阈值），不是数据或代码问题。我决定：
>
> 1. 剩余 V0 批次（包括重跑这个父日志）的 rchar 上限统一按现有公式结果 ×1.1。这只是放宽资源保护阈值，不改变提取规则、数据角色或协议。请把我的原文和理由登记到 tracker 和 AMENDMENT。
> 2. `2021.07.22.17.54.22_veh-17` 作为新的 attempt 放进下一批重跑，原来的 FAILED_PRESERVED 记录保留。
> 3. 计量中出现的 `PermissionError` 和记录目录改名，如实写进披露。目录名不一致的问题记为工具 bug，暂不修。
> 4. 下一批先在本地准备：v0b04 剩下的 6 个 + 这 1 个重跑 + 后续 V0，时间窗口等我明天给。今晚不连接服务器。

### 决定口径与理由

1. 本次失败的直接停止触发器是累计 rchar `27,468,113,416 B` 超过旧上限 `27,438,284,800 B`，差 `29,828,616 B`（约 28.447 MiB、0.1087%）。用户据此把它认定为资源保护阈值问题，而不是数据或代码问题。
2. 所有剩余 V0（含该父日志的新 attempt）使用：`新 rchar 上限 = 现有公式结果 × 1.1`。这是 V0 范围的资源保护阈值修订；不修改现有公式的组成项，不改变物理读上限、I/O PSI 门槛、提取逻辑、数据角色、协议、统计方法或科学假设。
3. 生产实现必须另存新版本、固定整数换算语义、补测试并经 Claude 复审后才能申请上传；本决定本身不授权修改服务器工具或执行批次。
4. 原 attempt、receipt、`FAILED_PRESERVED` 状态和全部错误证据永久保留。下一次按显式 retry approval 创建新 attempt，不覆盖历史。
5. receipt 中的 final-measurement `PermissionError` 继续披露。只读回传链的 runner/gate 记录目录名不一致、证据读取前原子改名并随后 close 的事实继续披露；该目录名问题登记为暂不修复的工具 bug。
6. 下一批的强制前缀为：该失败父日志新 attempt + v0b04 后6个 `NOT_STARTED`。后续 V0 的数量等用户提供时间窗口后，按最新权威账本和上传上限确定。今晚不连接服务器，不生成可执行 bundle，不初始化真实 policy 条目。

决定原件：`runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261103_V0B04_RCHAR_DECISION_AND_NEXT_PREP_V1/USER_V0_RCHAR_1P1_DECISION_VERBATIM_V1.md`。

## 用户决定（2026-11-05）：K 冻结前执行方案 B 的有界夹逼敏感性检查

用户原文：

> 批准按方案 B 做有界夹逼敏感性检查；不改变注册 K 规则，检查通过后仍须由我明确冻结 K。

本决定采纳 read2 后 fresh Claude Opus 5.5 方法学咨询 review216 的方案 B，但不修改合同、预注册或已登记 K 规则：

1. 注册分支仍只使用固定 lidar 时间线得到的 future-complete proxy A 占用；候选 `K_E=[4,6,8,12,16]`、`K_M=[2,3,4]`、`K_N=[2,3]`、`n_min=30`、seeds 0–4、固定 seed0 中心、1000 轮、父 cell 等权 ARI、含空 cell 的 90% 占用与最小候选退路均不变。
2. 诊断上界使用同一批已验收 A input-only arrays 中的全部记录。每个候选、每层、每个父 cell 的两个人口都分配到同一次 D0 拟合产生的完全相同中心；上界不成为新规则，也不能替代注册分支。
3. 诊断必须报告两个人口的逐候选 cell 计数、`>=30` cell 数、占用比例，以及距 30 条阈值 `-3..+3` 的 cell 数。若某层所选 K 不同或最小候选无效，立即以 `STOP_REQUIRES_USER` 结束，不由执行者改人口、改候选或重选。
4. 只有以下条件全部满足，才可报告 `GO_REQUIRES_USER`：E/M/N 三层所选 K 完全一致；missing-ego-pose 固定报告为 0；不存在由诊断人口引入的新无效候选原因。`GO` 仍不冻结 K；`actual_K_frozen` 必须保持 false，须用户另作明确冻结决定。
5. 当前 A input-only 精确工程计数为 17,620，来自 read2 固定 `reason_counts.json`；先前约 17,501 是未复审规划脚本按已存分段边界作出的近似量，不是本次任一人口的权威计数。本检查从同一实际 A input stream 同时导出完整人口和 proxy 子集，以实际逐行判定为准；旧近似仅作历史披露，不参与 GO/STOP。
6. read2 的 28,209 条 reason-only 差异继续作为分类/报告局限披露，不因本检查而消失；本检查只回答注册 proxy 与完整 A input-only 上界是否改变 K 选择。
7. 本决定授权本地版本化实现、合成测试和复审准备；不自动授权连接服务器、读取真实数组、写 policy、上传、运行检查、冻结 K、启动 A4、GPU 或训练。任何真实 upload/read 仍须逐动作批准。

review216 原件为 `POST_20261105_READ2_MATERIALITY_REVIEW_V1/CALL1/REVIEW_RESPONSE.md`，SHA-256 `807c937b78db9d2817cffd6a485b170da94d928c31322aedc14174d2180ed345`。该咨询为 fresh single-turn、Claude Opus 5.5 / Anthropic / cross-family，结论 PASS、0 blocking，但只支持方法学建议，不构成 K 冻结或执行授权。

### 方案 B 本地实现 V1 复审 BLOCK 后的证据补充（2026-11-05）

fresh native Codex `/root/k_bracket_sensitivity_review`（OpenAI GPT-6 家族；same-family provisional；实际 served model/effort 无独立回执）对本地 V1 判 `BLOCK`、scope complete，提出两项 blocking：无效 D0 候选会使近阈值占用断言抛错；旧 17,501 的来源未固定。原回复保存为 `POST_20261105_K_BRACKET_SENSITIVITY_V1/FRESH_CODEX_REVIEW_RESPONSE_V1.md`，SHA-256 `4aebf8d94857e753a6de97b6792980b0410aa40e89a5774114250ba7e535cd7e`。

本地修复不改变本节用户决定：无效候选的未拟合 cell 现在明确标为 unavailable，不伪造零占用；GO/STOP 均仍 `actual_K_frozen=false`。旧人口来源固定在 `A_POPULATION_COUNT_PROVENANCE_RECONCILIATION_V1.md`（SHA-256 `b74a413399d452920aa54d8786111cdb11d8255e23b867cd0cc2f9b24be3f864`）：旧脚本输出的 17,501 明确等于理想 5 秒网格和分段边界口径下的 17,245 future-complete 加 256 history-complete/future-incomplete；当前 17,620 来自 read2 已验收 A input-only records。两者差 119，但旧证据没有保存逐条候选 ID，故不能逐条重建或声称差异已解释。

上述补充只记录实现与证据边界；当前仍处于本地重审待定，未授权真实 upload/read、policy、K 冻结、A4、GPU 或训练。

### 方案 B 本地 V2 跨家族复审 PASS（2026-11-06）

用户另行批准一次 Claude API 只读复审。35 个固定 UTF-8 文本组成的封套经 Anthropic Messages API 交给 fresh single-turn `claude-opus-5-5`；实际返回模型为 `claude-opus-5-5`，HTTP 200、`end_turn`、无重试。结论为 `PASS / SCOPE_COMPLETE=yes / BLOCKING_COUNT=0`，回复 SHA-256 `da8407ee72db46d981b183503632439f29908c561d3104ffec692faab4127f85`，request id `req_011Cgk5N4mXczxNxGoxGu88P`。

审查者确认注册规则不变、共享 D0 centers、两类 invalid candidate 的结构化 STOP、GO/STOP 退出配对、冻结 fail-closed、17,501/17,620 来源边界、角色/读取范围和三层合成证据均满足当前决定。九项 non-blocking 仅登记在 `CLAUDE_CROSS_FAMILY_REVIEW_ARCHIVE_V1.md`，本轮不改变实现或决定。

该 PASS 只关闭本地实现的跨家族代码复审门禁，不代表敏感性检查已在真实数据上执行，也不冻结 K。真实 upload/read、policy、服务器、K 冻结、A4、GPU 和训练仍未获本决定授权；真实结果即使 GO，仍须用户明确冻结 K。

## 2026-11-06 按用户委托登记 K 冻结（V3）

用户委托原文：

> 冻结K的话我决定交给你来决定冻结，请你站在科研合作者的角度，独立思考，实事求是，细致负责。

根据 Claude Opus 5.5（Anthropic，非 fresh）的 V3 代理决定，登记 `actual_K_frozen=true`，`K_E=4, K_M=2, K_N=2`。选择理由为 `NO_PASSING_CANDIDATE_MINIMUM_FALLBACK`，`n_min=30`。本登记适用于原方案 B 已取得的共同 GO 结果。

决定文件为 `POST_20261106_K_FREEZE_DECISION_V1/CLAUDE_K_FREEZE_DELEGATED_DECISION_V3.md`，SHA-256 `5b48b98617edf8380ac299648728443c82f05bf266cb5df8cdae109b11f5f407`。独立 fresh Codex 文本复审 `FRESH_CODEX_K_FREEZE_DECISION_REVIEW_V3.md` 为 PASS、0 阻断项，SHA-256 `43927fe4c9da234b985588cebc9fd3e05d4bf5837ae327a3dfda88221b5f639d`。审查者 `/root/k_freeze_v3_decision_review`，`fork_turns=none`，请求 `gpt-6-astra/high`，实际模型未确认。冻结记录 `K_FREEZE_RECORD_V1.json` 的 SHA-256 为 `575a79d4bb2f1851308b231561967dae40c3de61276e40046d5b5db2e93b603e`，记录复审待用户转交 Claude。

证据为原方案 B 报告 SHA-256 `2a4b376213d005d11bbf47cbce0dae32c8d1aa5e893b56a8617a5e291c7695ba`。原报告保持冻结前状态。V1 重算方案已撤回，V1/V2 与对应 BLOCK 审查原件留档。V3 结构证明适用于实际绑定的来源链和已校验存储，D0 的 M[58] 标准化与中心坐标精确为 1，该坐标对 D0 拟合距离贡献为零。

披露以冻结记录和 tracker 的两口径完整候选表及固定原报告为依据。所有候选 ARI 低于 0.8，所选 N K=2 的占用 14/16=87.5% 也低于 90%。保留 E K=4 seed 0/1 ARI 0.03603729008670513 和 `all_parents_stable_claimed=false`，在下游 cell 结论及论文披露不稳定分区。17,501 为旧近似值，实际代理和完整 input-only 分别为 17,245 和 17,620。完整口径与旧估计差 119 条，无法逐条重建。两口径差 375 条。28,209 条 reason-only 差异继续作为分类与报告局限。

非 D0 空地图的 M[58] 分配精度风险登记为未决工程项。正式 S2 cell 拟合前，A 空地图统计与处理方案须另行交付、复审并由用户决定。本次授权范围为 K 值本地登记。hold `read2-final-20261105-hold` 的释放与 A4、服务器动作继续分别适用原授权门禁。

## 2026-11-06 预注册 K 条目写入

用户于 2026-11-06 在 Claude 会话点选批准，原文“Approve K write”。记录 `POST_20261106_A4_GAPS_V1/PREREG_APPROVAL_V1/USER_PREREG_K_WRITE_APPROVAL_RECORD_V1.json` SHA `8a8ecdde2276855145f23ba62b4d67f3ffdbfa346ab5f7bf88c22fdcf3673971`。用户仅提供日期，记录按台北当日零点规范化，非实际点击时刻。批准包经 Claude Opus 5.5（Anthropic，cross-family，非 fresh）复审 PASS，回复 SHA `6f71d04796776a481bc6e6a6b4472b9da27f7feee1ec57fc7cda6b3c0fa2b0d9`。

经原子替换，`config/preregistration.json` 的 `unresolved.K_E_K_M_K_N_n_min_and_input_only_selection` 现为 FROZEN，值 E=4、M=2、N=2、n_min=30。时间戳快照 `preregistration_before_k_20261106T035925283982Z.json` SHA `d54aee7dc86a8efb081fa8f60c57b7f171e7d54461545adc7b3c6070a967af04`，新预注册 SHA `d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809`。候选及写回 verify 均 exit 0，项外字节逐一相同。写入记录 SHA `9ca3efcd54d44c67a8b0ec04f9c78f29766d73630e25f20e1a0edfd1a525b5b3`。本批准仅限本地 K 条目写入。

## 2026-11-06 A4 参数代理决定 V2

用户委托原文“这些我建议由你来决定，你作为科研合作者，独立思考并做出细致负责的决定”。Claude Opus 5.5（Anthropic，非 fresh）决定 `POST_20261106_A4_PARAM_DECISION_V1/CLAUDE_A4_PARAMETER_DELEGATED_DECISION_V2.md` SHA `eff6ce54a4298ada6d52cc0c7babab780ad6cbb00e548022d2dd5c48225efe3e`。fresh Codex `/root/a4_parameter_decision_v2_review`（请求 GPT-6-Astra/high、fork_turns=none，实际 served 配置 unknown）决定文本 PASS，B1–B3 关闭，审查 SHA `84598ccfc22ab103f3d442b15277ece1e2b25982e72567a508b516ba89c34a02`。Claude→Codex 决定文本审查，相对执行会话 same-family/provisional。V1 与 BLOCK 历史保留。

采纳 G1 v2。H=19,200，两个 native pilot 各以 19,200 为更新上限，合计 38,400。固定 20 次评估，间隔 960 updates。在看曲线前固定候选 k={4,8,12,16,20}，即 U={3,840,7,680,11,520,15,360,19,200}。两臂分别以原始 V0 记录加权 ADE 计算 (ADE_{0.75k}−ADE_k)/ADE_{0.75k}，使用实际评估端点，无平滑、累计最小值、插值或取整。两臂同时严格小于 1% 时取五点内最小合格值。任一臂未完整完成或五点全未满足，保留证据并报告无合格 U，交用户决定。报告端点原值、改善率及恶化标记。负改善可通过字面判据，不能据此证明收敛。正式 U 待校准证据及用户冻结，正式全网格预算与规模确认独立进行。正式任务按各自 U 重跑 OneCycle，pilot 前段不能代替较短 U 的独立结果。

codec-1 时限 28,800 s，产物 16,777,216 B，回传 25,165,824 B。8 h 是基于 1.51 / 3.10 / 6.13 h 情景的上限，慢或失败任务可占用更久，实际吞吐及 I/O 未实测。后续获批 upload 记录双侧时间与字节，校核回传估算。native 限额在第二阶段按自身工作量和实际共同加载成本确定。超时保留现场，不自动重试或复用部分产物。

2026-11-03 原文摘录 SHA `c2b6b6f65582f6c9afc6883c4624dc0d610b32a2591f3c5343b9b8c4483ad352`。核对会话两条用户原文，行 SHA 不含终止符。当前路线不缩减，预注册预算回退条款及 codec-2 设计继续适用。预注册 SHA `d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809`。登记范围为本地决定与准备，实际服务器、GPU、A4 和正式网格仍须逐项批准。



### 2026-11-06 共卡 GPU 启动规则 V2

Claude Opus 5.5（Anthropic，非 fresh）设计 af139cac97ec8b42391ed8aa74e22b5895e718d527e3cf14b11c3cec81d058e5。fresh Codex /root/shared_gpu_design_v2_fresh_review（请求 GPT-6 Astra high，OpenAI，相对设计作者跨家族）设计审查 PASS，审查 SHA 6c28e25e6aed1c0072803ce3a8101c8c25cb9e0cee15464dee7c9dfdde4d09cc，B1、B2 在设计层关闭。历史“ Yes, design it ”为设计意向，本地登记由用户续派发批准。

A8 第 2 项由共卡容量门槛取代。单卡空闲显存至少为 cap 加 2048 MiB，codec-1 cap 4096 MiB，数据载入后复查。每次须确认另一主线无 GPU 任务和等待器。native cap 待单独决定。仅修改 policy 的 lab_resources.startup_idle_gate，项外字节相同。快照 SHA 6e76924061d728232ff036e06ebd4cccee6a15d6ffab9b6e10bbe67a6899d9e1，新 policy SHA 4443ae0b8c10beb38431c47f5521219a6a8e4fcfa9e4f8f7f4cfcaa2a5cebbce。原文、机械核验和快照见 aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_SHARED_GPU_V1/SHARED_GPU_POLICY_REGISTRATION_V1.json，记录 SHA cb405a13868ac2ddd28ccad1ab972949e3e86c62eb63f48fb915e0564354cc14。工具交付复审和每次服务器动作仍需单独处理。预注册、合同、hold 未变。


### 2026-11-06 共卡 V3.2 增量

用户原文：“Lower cap, cheap retry”。Claude Opus 5.5（Anthropic，非 fresh）V3.2 设计 SHA-256 ea545030307327aa51149183a08099df5f6d803ad6e17d46cbf617abb650aaf6。fresh Codex /root/shared_gpu_v3_2_delta_fresh_review（请求 GPT-6 Astra high，OpenAI，相对设计作者跨家族）设计复审 PASS，B1 关闭，审查 SHA-256 56f4fa9aa1569d60b88f3c837a26690290417bcacc5e1b35c0d0615e49daeddb。V3 和 V3.1 的 BLOCK 原件保留。

codec-1 草案 cap 从 4096 改为 2048 MiB，余量仍为 2048 MiB，故启动门槛为 4096 MiB 空闲显存。静态包 v6 含 31 项，training_request.json 移到任务目录。后续每次须独立批准和使用新任务条目，复用同一已验收上传。已通过本地副本和合成回归。四份清单、K、H、U 规则、训练参数和原时限、产物及回传限额一致。真实 policy 仍为 a0a66a948e4144391882cc722b42b078e2ebc1f6065bda140c97f7bca89cb26a，仍记载旧 cap 4096 MiB，本轮未写入 policy。read2-final-20261105-hold 继续有效。本条仅登记本地实现与草案，待 Claude 交付复审。登记原件 aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_SHARED_GPU_V1/SHARED_GPU_V3_2_DELTA_REGISTRATION_V1.json，SHA-256 e1cf640f07afd7a6444a464fae4bc6864bbf980c711b28d589a56f040bbda546。


### 2026-11-07 A4 诊断 raw v1 未启动占用处置

用户批准依据 Claude Opus 5.5（Anthropic，cross-family，非 fresh）复审第 3 节作本地代码路径处置。复审 SHA-256 `54004391f30601603c2b153ad339a99c7f8ca421dbe4fe8ed19ec080eaf5b640`。条目 `a4_raw_diag_task_20261106_v1` 的 `remote_occupancy` 由 `LAUNCH_UNKNOWN` 改为 `RELEASED_NEVER_STARTED_BY_CODE_PATH`，附 `remote_occupancy_release_basis`。原 LAUNCH_REFUSED 与全部证据保持原样。本地快照 `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_DETACHED_LAUNCH_V1/DETACHED_PIDFD_EXECUTION_V1/execution_policy_before_code_path_20261106T164149724359Z.json` SHA-256 `56b9030845cf323ea6ec775bf2d87d535c355c3fa0275bad3226409b24e0c112`，写后 policy SHA-256 `06a70a7e90e105d2aa110a9ab65bd0dc4d96ee60fad93086fd7b0cdfd770ad81`。机械 diff `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_DETACHED_LAUNCH_V1/DETACHED_PIDFD_EXECUTION_V1/POLICY_FIELD_DIFF_V1.json` SHA-256 `019a23e74719c6336a92db61e0369c423c5c1e28079361ec3f940f4d94b1eeac`。本处置无服务器动作，`read2-final-20261105-hold` 继续有效。

用户原文归档 `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_DETACHED_LAUNCH_V1/DETACHED_PIDFD_EXECUTION_V1/USER_APPROVAL_VERBATIM_V1.md`，SHA-256 `9452d38263687d8e40b15bf3c8223a3e40bf06eaec3ac0ca9c61d0c59a009306`。

> 我批准以下三项，按顺序执行，前一项不满足就停止。批准在 2026-11-07 12:00:00+08:00 前有效。
>
> 发送前我已只读执行 ps -u thsxw：只有不用 GPU 的读盘进程，没有 GPU 任务或等卡器；other_mainline_gpu_job_or_waiter_running_user_confirmed=false，running=false，五项共存字段为 null。本机保持唤醒直到第三项握手结束（之后可以断网）。read2-final-20261105-hold 继续有效；K 线没有其他真实条目在运行。
>
> 依据：Claude 复审 POST_20261106_DETACHED_LAUNCH_V1/CLAUDE_PIDFD_COMPAT_REVIEW_V1.md（54004391f30601603c2b153ad339a99c7f8ca421dbe4fe8ed19ec080eaf5b640），以及此前扫描、C、R1 的 PASS。
>
> 一、本地 policy 处置（不连服务器）：依据上述复审第 3 节的代码路径证明，我决定将 a4_raw_diag_task_20261106_v1 的 remote_occupancy 改为 RELEASED_NEVER_STARTED_BY_CODE_PATH。修改前先存快照，修改后做机械 diff，只允许这一个字段（以及对应的依据引用字段）变化；登记到 tracker 和 AMENDMENT，并附上本条原文。该条目原有的 LAUNCH_REFUSED 记录和全部证据保留不动。
>
> 二、上传诊断静态包 a4_raw_diag_bundle_20261106_v2：plan 草案 PIDFD_DRAFTS_V1/DIAGNOSTIC_BUNDLE_UPLOAD_PLAN_DRAFT_V3.json（29f42bc577215c9f6ba3b19133d6f1da986c2db03a2e82473fa14bdd5c5e53d1），120 s / 2 MiB，38 项 SHA 必须全部匹配。
>
> 三、脱离式启动诊断 raw a4_raw_diag_task_20261106_v2：plan 草案 PIDFD_DRAFTS_V1/DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V3.json（7f915958aa211e0e6d0dd6daeb61117c87f0b939c476576aad11ca444258c9b6），diagnostic_observation=true，cap 7168 MiB（启动要求空闲 ≥ 9216 MiB），36000 s，output 44 MiB，return 60 MiB。握手最长 300 s：RUNNING 记为 LAUNCHED；显存不足按 exit 3 记为 GPU_INSUFFICIENT 并停止；超时或回包丢失记为 LAUNCH_UNKNOWN 并保留占用。诊断结果不参与 U，也不解锁 output_only；之后的诊断回读另行批准。
>
> 二、三两项的通用规则：先做网络预检（不连 22 端口）——无参数 rasdial 须看到 NEWSLAB442，再 ping -n 4 10.4.42.243；全部超时时只允许刷新一次 VPN（rasdial NEWSLAB442 /disconnect 后 rasdial NEWSLAB442，不带账号密码），再 ping 一次，仍不通就停。时钟沿用有效记录，失效则按原方法测一次。最终 plan 只做草案允许的改动（status 改为 READY；launch 另含 spec READY、per_task 授权、任务投影，以及由此机械推导的 pin、路径和 SHA）。全锁 init 后 open，只对 runner v11 命令申请 require_escalated，运行一次；先 close 再验收，然后 record-result。不重试、不清理、不自动重连。
>
> 回报：第一项的 diff 和快照 SHA；第二项的 38 项结果；第三项的 marker、startup 观测和占用状态；各项的双侧时间。

## 2026-11-07 — Raw 非有限步处理，已选方向 A

状态 **已批准并写入**。用户于 2026-11-07T06:26:01.585Z 的方向选择原文为「向原版对齐」。原文摘录 `POST_20261107_RAW_REPLAY_DIAG_V1/USER_NONFINITE_DECISION_VERBATIM_20261107_V1.md`，SHA-256 `72f02e6fe85d76828691eda53151b215915786040a1327a532fa1f084f699675`。依据为同目录源码审计和 Claude 诊断，后者 SHA-256 `8d8b93937c34c8474d093445adb721350449f8d1b8e6906c539dabdf69f61dfa`。下文保留修订提议的来历，末尾记录正式写入。

原版与 native 的第一层 roadgraph attention 都直接接收未标准化的 ego 局部米制坐标和无量纲序号，LayerNorm 在注意力之后。可训练 Fourier 频率和 dropout 的位置及比例也与捕获源码一致。已回传的 train/eval 日志中，逐批 roadgraph 最大绝对 logit 的中位数分别为 43,978.15 和 43,953.09。发散未复现，CUDA 精度对照未通过健康门禁，现有证据无法确认失稳机制。

**A1 证据。** `CLAUDE_SOURCE_AUDIT_REVIEW_V1.md`（SHA-256 `48fcbd1ce3b52cfa5af989c69e0e2d164d28ea2a4e180c019e5f06681e69c43b`）核对了 WSL 原始 `miniconda3/envs/wayformer` 和服务器同款 `/home/thsxw/skillformer_envs/sf_server_cu128` 两个环境。各环境的 `lib/python*/site-packages/pytorch_lightning/plugins/precision/precision.py:163–166` 在 166 行调用 `torch.nn.utils.clip_grad_norm_(parameters, clip_val)`，缺省 `error_if_nonfinite=False`。原版捕获的 `history_audit/run02/scan/exports/train_wf.py:35–47` 使用范数裁剪、阈值 5.0。诊断 `nonfinite.json` 第 14,676 步报告总范数为 `+inf`，逐参数非有限元素列表为空。这解释了同一梯度输入下原版会清零后继续的反事实，原失败运行仍是失败记录。

**拟登记规则。**

1. 每步在 backward 前检查 loss，非有限即 FAILED。backward 后、裁剪前检查全部现有梯度元素，遇 NaN 或 ±inf 即 FAILED。后者比原版更严格。
2. 元素全有限时调用 `torch.nn.utils.clip_grad_norm_(params, 5.0, error_if_nonfinite=False)`。当总范数因溢出为 `+inf`，裁剪系数为 0。梯度清零后仍执行 AdamW 的 `optimizer.step()` 和 OneCycle 的 `scheduler.step()`，包括动量、权重衰减和调度状态的推进。
3. 逐个记录清零步的更新编号、裁剪前总范数（JSON 字符串 `"+inf"`）、按裁剪前 L2 范数排序的前 10 个参数张量。只在记录时以 float64 计算各参数范数，运行结束报告总次数。沿用已登记资源限制，不增设按次数或幅度停训的规则。
4. 统一应用于 S6 网格的全部臂以及以后登记的训练，包括 A4 raw 重跑和 output_only。全体适用非有限 loss／元素的失败规则。清零和调度推进分支适用于已登记范数裁剪为 5.0 的训练。既有 codec-1 是独立登记的 Adam、batch 128、无该裁剪步骤，400 epoch 验收未见非有限步，仍保留原验收和复用条件（`POST_20261106_CODEC1_ACCEPTANCE_V1/CLAUDE_CODEC1_ACCEPTANCE_AND_REUSE_CHECK_V1.md:8,23–27,35–39`，SHA-256 `ce3ba71ce52f5f27ea542a2da470d3844434c3390470d7fee9585d2b5de924ae`）。未来若为独立的 codec 训练新增裁剪或调度，须另行登记。
5. OneCycle 峰值和形状、batch、TF32、输入尺度、Fourier 和 dropout 均按原登记。保留既有失败及已看证据（D0/V0 校准和 raw 诊断），诊断结果不参与 U，也不解锁 output_only。以新规则重跑、确定 U 或开启任一任务各需相应批准。

**合同与写入决定。** `AGENTS.md` 的合同治理条款要求实质提案走 AMENDMENT，只有用户能创建新合同版本。冻结合同 §1（`idea-stage/docs/research_contract.md:13–19`）明确区分冻结核心改动和协议修订，§9（104–115 行）固定主比较臂、共享预算、选择规则和失败记账。本改动确实改变已登记更新规则，故须显式修订，不能按实现 bug 或填空处理。它不改变 §1 列举的冻结核心或 §9 的约束，建议在 **v1 内**新增预注册规则并保留原版本证据。Claude 选项原文说「形成新版本合同」，这是与建议不同之处，最终由用户选择。若用户决定另立合同版本，须另拟版本和重绑范围，本草案不适用。

**精确草案。** `POST_20261107_RAW_REPLAY_DIAG_V1/NONFINITE_ALIGN_PREREG_DIFF_DRAFT_V1.patch` 仅在 `/unresolved/training_updates_optimizer_scheduler_precision/decision/nonfinite_step_handling` 插入对象。基线 SHA-256 `d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809`，候选 SHA-256 `b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6`。条目外字节逐一相同。若用户明确批准具体 diff 且决定 v1 内写入，沿用本文件「2026-11-06」K 写入的控制步骤：绑定用户批准和复审 SHA，核对基线 SHA，独占保存原文件快照，生成候选并核验范围，原子替换后复验，只在全部成立时登记。K 先例只说明写入控制，其填空权限不适用于本次已登记规则变更。

预注册非有限步规则方案 A **已批准并写入**，合同 `SF-OBS-BOUNDARY-20261026-v1`。Claude Opus 5.5（Anthropic，跨家族，非 fresh）写入包复审 PASS，SHA-256 `f772e417e0161a00f43b42d318d0c23242a8c3f00a58899ad8b3a88a28eb16a6`。用户原文见 `POST_20261107_RAW_REPLAY_DIAG_V1/NONFINITE_PREREG_WRITE_PACKAGE_V1/USER_NONFINITE_PREREG_WRITE_APPROVAL_V1.json`，SHA-256 `c1071456b43c632251ac7cb553befd3d00f7e4b1757bd308c05e691c226c3b12`，时间为本机记录审批时的 UTC。

- 写入前快照 `WRITE_RECORD_V1/preregistration_before_nonfinite_20261107T065633528940Z.json`，SHA-256 `d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809`。
- `WRITE_RECORD_V1/AUDIT_PREPARED.json` SHA-256 `2d48dfb60e03a48c6c9e798db39e49c40664ae5b040fea6298495c2cf62ef2b6`，`WRITE_RECORD_V1/AUDIT_COMMITTED.json` SHA-256 `4eef9b049ee1310e93b14dad05af01391a4bf8588ad12d59d7109f0a95f8d623`。
- 写回 SHA-256 `b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6`。单次 `apply` 和独立 `verify` 均 exit 0。只插入 `nonfinite_step_handling`，保留 CRLF，插入外字节与其他字段相同。`read2-final-20261105-hold` 有效。

## 2026-11-07 — S6 网格工具改进提案，待复审与用户决定

依据 [Claude 的 A4 raw 失败事实记录](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_RAW_REPLAY_DIAG_V1/CLAUDE_RAW_RERUN_FAILURE_NOTE_V1.md)（SHA-256 `6ede56b8f74ee5ee5019406ed66553ef04fd01dfbf6867c342667ac7412a3210`）和 [回读 ATTEMPT1 验收](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_RAW_REPLAY_DIAG_V1/RAW_RERUN_READBACK_EXECUTION_V1/ACCEPTANCE_V1.json)（SHA-256 `8e9eab38a13db1c14feafc91eb63c2b5f4aca408a20032fcdbbbdc1bb35a294c`）。第 9,560 步出现非有限梯度元素，stderr 报告此前清零 1,087 次。回读记录仍为 `UNRESOLVED`。以下三项是网格阶段的工程与诊断提案，当前仅登记。

1. **持久化已经完成的 V0 验证点。** [trainer v4](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_RAW_REPLAY_DIAG_V1/formal_s6_train_v4.py#L80) 把评估结果存入内存列表，失败退出时该列表不会进入返回产物。拟在每个现有 V0 评估完整返回后，按 run ID、update 和 ADE（米）写一条有界 JSONL 记录，绑定训练请求与配置 SHA。追加后及时持久化，回读记录完整前缀、文件 SHA、字节数及是否截断。仅保存已经完成的评估，不补跑。验收用合成故障覆盖评估前失败、已写多点后失败、尾行中断和输出限额。失败证据只用于诊断，失败计入预算，不参与 checkpoint 晋升、U、output_only 解锁或正式评分。任何影响这些用途的后续提议须另走协议决定。
2. **终态已落盘后允许 watchdog 提前结束。** [supervisor v7](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_RAW_REPLAY_DIAG_V1/a4_detached_supervisor_v7.py#L130) 先写绑定的 `result.json` 和终态，再通知 watchdog。现有 [watchdog 路径](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_RAW_REPLAY_DIAG_V1/a4_detached_supervisor_v7.py#L220) 在第一次取消扫描不清楚时转到正常 term 时间。拟在 supervisor 已退出且终态和结果 SHA 复核通过后，在原 term 截止前做有界重扫。扫描只排除用 PID 和 starttime 核验的 watchdog 自身，匹配、不可读和未知均为 0 才原子写 `NOT_NEEDED` 并退出。证据缺失或到截止仍非零时沿用 term/kill 硬截止和信号保护。占用仍由另行批准的 readback 经独立全零扫描和终态认证后释放。验收覆盖成功及失败终态、瞬时 unknown、持续活进程、缺失或篡改终态、PID 复用及原截止不变。

补充事实（用户确认）：raw 的 watchdog（PID 4176593）在 cancel 阶段只扫描一次，遇到 2 个瞬时 `unknown` 后转为等待 term，因而没有提前退出。这个 cancel 结果与后续 readback 的独立 census 分开记录。拟议修复明确为：supervisor 已退出且 `result.json`/state 和 SHA 认证通过后，cancel 阶段遇到 unknown 按 [supervisor scan v1](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_RAW_REPLAY_DIAG_V1/a4_detached_supervisor_scan_v1.py) 的有界重扫方式持续扫描至原 term 截止。每轮限时并记录有界证据，unknown 不发信号。只有排除经 PID、starttime 和 session 核验的 watchdog 自身后，match、unreadable、unknown 均为 0，才持久化包含任务身份、时间和清场 census 的 `NOT_NEEDED` 回执并退出；否则进入原 term/kill 路径。此提案未实施，也未操作现有 watchdog。
3. **分解 v4 吞吐差异。** 事实记录给出 v4 约 1.14 s/步、诊断 v3 约 0.50 s/步，都是不同共享负载下按整段耗时折算的平均，不能直接归因。先从已回传的时间戳核对分母、数据加载、验证、磁盘与执行阶段。若现有证据不足，另提有界诊断，固定硬件、环境、形状、batch 顺序、初始状态和验证频率，分别计量输入、前向、反向、有限性归约、范数/裁剪、更新、验证与 I/O，并按普通步、清零步分层。结合 CUDA event 与 CPU 墙钟量化 `bool()`/`.item()` 的同步等待、重复总范数及清零步的逐参数 fp64 统计，同时记录共卡负载与冷/暖缓存。先以合成数据验证诊断开销，实际测量须单独获批。诊断结果只用于定位耗时。任何改变梯度判定、数值精度、调度、裁剪、更新、预算或失败记账的方案须另提、独立复审并由用户决定。

本条状态为 **提案，未实施**。A4 已登记失败、U 门槛、`MAX_PARALLEL_RUNS=1`、output_only 串行门禁及 `read2-final-20261105-hold` 继续适用。


## 2026-11-07 — A4 raw 两次失败后的协议备选，待 Claude 复审与用户决定

当前已登记的 U 操作化要求两臂都完整完成。两次 raw 失败，因此没有合格的 U。下面三项是独立备选，均未实施，均不把 A4 结果性失败改记为基础设施重试。

- [A · 截断 V0 曲线与失败前 checkpoint](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_RAW_REPLAY_DIAG_V1/RAW_RERUN_FOLLOWUP_PREP_V1/AMENDMENT_OPTION_A_TRUNCATED_V0_V1.md)
- [B · 原版 epoch OneCycle](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_RAW_REPLAY_DIAG_V1/RAW_RERUN_FOLLOWUP_PREP_V1/AMENDMENT_OPTION_B_EPOCH_ONECYCLE_V1.md)
- [C · 稳定总范数裁剪](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_RAW_REPLAY_DIAG_V1/RAW_RERUN_FOLLOWUP_PREP_V1/AMENDMENT_OPTION_C_STABLE_NORM_V1.md)

每项记录确切拟改字段、原文出处、对 lr 1e-3 与对称网格的影响，以及实施和验证工作量。合同、预注册、训练代码和现行门禁均保持原样。


## 2026-11-07 — 稳定化方案：A + 恢复原版初始化 + 稳定范数裁剪，待复审与用户批准写入

状态：**用户已选方向，具体文本待批准**。本条不授权写入预注册，也不授权训练或任何服务器动作。

依据：
- 用户决定原文：[USER_STABILIZATION_DECISION_VERBATIM_20261107_V1.md](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_EXTERNAL_CONSULT_V1/USER_STABILIZATION_DECISION_VERBATIM_20261107_V1.md)
- 外部跨家族审查：gpt-6-astra，effort max，[RESPONSE_TEXT.md](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_EXTERNAL_CONSULT_V1/API_CONSULT_ATTEMPT2/RESPONSE_TEXT.md)
- Claude 对照：[CLAUDE_EXTERNAL_CONSULT_COMPARISON_V1.md](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_EXTERNAL_CONSULT_V1/CLAUDE_EXTERNAL_CONSULT_COMPARISON_V1.md)
- 实现与测试：[POST_20261107_STABILIZATION_V1](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_STABILIZATION_V1/)

### 拟改动（预注册 `/unresolved/training_updates_optimizer_scheduler_precision/decision`）

预注册 diff 草案为 [PREREG_STABILIZATION_DIFF_DRAFT_V1.patch](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_STABILIZATION_V1/PREREG_STABILIZATION_DIFF_DRAFT_V1.patch)。改动前 SHA-256 为 `b321a1e4…`，按字节插入、保留 CRLF 后，候选为 `0fa06289…`。只有下列 4 个键变化，其余字段全部不变。

1. **`initialization`（新增）。** native 场景模型改用捕获原版 `WayformerPL.__init__` 中的 `init_weights`（`current-wayformer-wayformer.py` 第 102–123 行），对 backbone、decoder、regressor 做重新初始化；decoder 的 query 按 N(0, 0.01) 重新抽取；冻结 codec 不做任何重新初始化。重新初始化使用一条独立的随机流，由 paired seed 抽取一次的值作种子，所以不同 head 之间的 backbone、decoder、query 完全相同。
   - **这属于实现偏离的修正。** 原版这一步被 native 遗漏，此前的源码审计和 Claude 复审都没有发现，是外部审查指出的。
   - **按合同第 1 节，仍须作为协议修订。** 它改变了 native 的学习定义。
   - **CPU 实测：** Fourier 频率的标准差从 1.04 降到 0.25（理论值 0.244）；Linear 从 0.036 升到 0.088；MHA in_proj 从 0.044 升到 0.063。
2. **`nonfinite_step_handling`。** 由 `LIGHTNING_TOTAL_NORM_OVERFLOW_V1` 改为 `STABLE_FP64_TOTAL_NORM_FALLBACK_V1`。正常步与之前逐位一致；只有在梯度元素全部有限、而 FP32 总范数溢出时，才改用 FP64 计算范数，并缩放到范数 5，不再清零。
   - **这偏离了原版 Lightning。** 原版在这种情况下会把梯度清零；新规则保留梯度方向。
   - **裁剪的参数集合改为**优化器中持有梯度的参数，并断言冻结 codec 的梯度为 None。
3. **`validation`（A）。** 每次 V0 评估之后，以原子方式持久化截至当时的曲线和最佳 checkpoint。失败的运行只保留 `CALIBRATION_PREFIX_ONLY`：不晋升为训练产物，不进入正式选择或 B 评分，仍计入预算。
4. **`updates_U`（A）。** 候选 t_k = 960k，k ∈ {4, 8, 12, 16, 20}。只有当两臂都有经认证、直到 t_k 的完整前缀时，才检查改善是否小于 1%。不插值、不外推，也不用失败步作 U。

### 必须写明的科学限制

- **负改善。** 负改善同样满足"小于 1%"，但不代表已经收敛，必须披露。
- **前缀与正式轨迹不同。** 校准时取 H 的前缀，与正式运行用 `total_steps=U` 的 LR/β1 轨迹不同。"校准在 U 之前没有失败"不能证明正式运行稳定。
- **恢复初始化不保证稳定。** 原版 Linear 的初值比 PyTorch 默认值大约 2.4 倍，对稳定性的影响方向未知。
- **结论口径。** 结论只适用于"修订后的训练配方"，不能称为原登记配方或原训练入口的严格复现。

### 披露清单（依据外部审查 §3.4）

初始化规则；完整的 LR/β1 轨迹；范数归约的精度；每个 head、每个 q 的裁剪、重缩放和失败统计；实际更新步数与算力；全部旧失败及其计入的成本；修订时已经看到的结果；joint head 未使用 `use_z_norm`。另须披露：在 v2 中，各 head 的 batch 顺序就已经因 regressor 消耗的随机数不同而各不相同（v3 未改变这一点）。

### 尚未完成

- 部署链尚未改造：boundary、run、stage、gate 要识别新规则和前缀产物，readback 要回传前缀。
- 本实现由 Claude 编写，须先经跨家族复审（Codex 或 OpenAI API）。
- 实际写入预注册须经用户另行批准。

旧失败全部保留，并计入成本。


## 2026-11-07 — 状态更新：稳定化方案已批准并写入预注册（A + 恢复原版初始化 + 稳定范数裁剪）

预注册**已批准并写入**，合同 `SF-OBS-BOUNDARY-20261026-v1`。实施者 Claude Opus 5.5：Codex 额度不足，由用户指示改由 Claude 执行。

- **复审：** 写入包第四次跨家族复审 gpt-6-astra（xhigh），结论 VERDICT: PASS。复审文件为 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_STABILIZATION_V1/PREREG_WRITE_PACKAGE_V1/WRITE_PACKAGE_REVIEW_V1.md`，SHA-256 `00d716c282431147593fb0ae3b3181ef801aff710e99b3b2f5c2c2ebaa5fb22a`。前三次复审均为 BLOCK，记录见同目录 `WRITE_REVIEW1/2/3_FIXES_V1.md`。
- **用户批准：** 原文摘录为 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_STABILIZATION_V1/PREREG_WRITE_PACKAGE_V1/USER_STABILIZATION_PREREG_WRITE_VERBATIM_20261107_V1.md`（`8302b7c1d3243b4638f39e5c901a44d35aec5ab82a889d12f56259d914f48691`）；批准记录为 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_STABILIZATION_V1/PREREG_WRITE_PACKAGE_V1/USER_STABILIZATION_PREREG_WRITE_APPROVAL_V1.json`（`93aba40d3ac2e8092e366567f38d1df5eba4b673424b1fac3596dcce97a0a07d`）。
- **写入过程：** 写入前快照 SHA-256 `b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6`（即 b321a1e4…）。`AUDIT_PREPARED.json` 为 `9001e1a5f66b1f83f83ae5475417544cd184f27dc93b0788c675c4d924536ed6`，`AUDIT_COMMITTED.json` 为 `9a46bf34109af33510b641bef86b6cc24f44c52ecfcbce06d799970502ce771a`。
- **写入结果：** 写回后 SHA-256 为 `0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524`。apply 只执行了一次，状态 APPLIED；之后独立 verify，exit 0。
- **改动范围：** 只改了 decision 中的 initialization、nonfinite_step_handling、updates_U、validation 四个键；保留 CRLF；其余字段不变。没有残留 `.pending` 或 `.lock` 文件。
- **仍须注意：** 这次写入**不**授权训练。部署链（boundary、run、stage、supervisor、readback）尚未适配新规则和前缀产物，需要另行实现，并经过完整的跨家族复审。实现代码 `formal_native_model_v3.py`、`formal_s6_train_v5.py`、`formal_prefix_artifacts_v1.py` 的两轮代码复审结论记录在 `REVIEW1/2_FIXES_V1.md`；按用户选择 A，这些修复将并入部署复审。`read2-final-20261105-hold` 继续有效。


## 2026-11-08 — A4 raw 第三次失败后的稳定化诊断方案（草案，待用户决定）

**状态：草案，未经用户批准，也未经跨家族复审。** 本条目不修改合同或预注册，不授权任何服务器动作、训练或代码部署。

- **提出者：** Claude Opus 5.5（Anthropic）。
- **用户指示（原话，2026-11-08）：**
  - "先本地分析"
  - "这个问题比较复杂，我建议你可以调用一下openAI的API去问一下它这个问题，拿到一个cross-family agent的视角，然后再来讨论下怎么决定"
  - "先补问第5节"
  - "起草修订申请"

### 一、依据（修订时已经看到的结果）

所有证据都只来自 D0/V0；B 没有被读取。

1. **三次 raw 失败。** 三次的登记超参数逐字相同：full、seed 1001、lr 3e-4、19,200 步、batch 32。
   - **R1：** 诊断运行，PyTorch 默认初始化，在第 14,676 步总范数溢出。最佳 V0 ADE 为第 8,640 步的 0.301。
   - **R2：** 默认初始化，从第 8,455 步起 98% 的步溢出被清零，第 9,560 步出现非有限梯度元素。V0 曲线没有保留。
   - **R3：** 原版初始化加 FP64 缩放，loss 从约第 5,712 步起持续上升，第 5,934 步出现非有限梯度元素。最佳 V0 ADE 为第 4,800 步的 0.455。

   本地分析见 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_RAW_FAILURE_ANALYSIS_V1/RAW_FAILURE_ANALYSIS_V1.md`，结果文件 `ANALYSIS_RESULT_V1.json` 的 SHA-256 为 `1f4c9aa4…`。部分表述已被外部审查纠正，以下面第 3 条的对照为准。
2. **失稳位置。** R2 和 R3 的溢出步里，梯度最大的参数都是 encoder 第 1 块（spatial）自注意力的 `in_proj_weight`（R2 为 865/1,087，R3 为 34/43），其次是交互 Fourier 编码。但"梯度最大的参数"不等于"首先出故障的算子"。
3. **跨家族外部咨询。** gpt-6-astra，effort max，回复由第 1–4 节和补问的第 5 节组成：
   - 第 1–4 节：`POST_20261108_EXTERNAL_CONSULT_V2/API_CONSULT_ATTEMPT1/RESPONSE_TEXT.md`（`854142d7…`），因输出上限被截断；
   - 第 5 节：`API_CONSULT_FOLLOWUP_ATTEMPT1/RESPONSE_TEXT.md`（`a60febfa…`）；
   - Claude 的逐条核实：`CLAUDE_EXTERNAL_CONSULT_COMPARISON_V2.md`。

   外部审查的主要纠正：
   - 现有证据**不能**排除"一开始就降低峰值学习率"有效；
   - 4.4e4 的 logit 属于 roadgraph，不属于 encoder 第 1 块；
   - R1/R2、R1/R3 之间的对比都混入了训练器版本和随机流的差异；
   - 上一轮建议的原版初始化，作为源码一致性修正是对的，作为稳定化手段已证明不足。
4. **U 仍然无法确定。** R3 只覆盖候选 3,840，而第 2,880 到 3,840 步的改善为 18.1%，不满足小于 1%；下一个候选 7,680 没有前缀。

### 二、本修订分两步，本条目只申请第 1 步

- **第 1 步（本条目）：** 实现修正，加上一批诊断运行。目的是在候选稳定化方案之间作出有依据的选择。
- **第 2 步（另立条目）：** 根据诊断结果，提出正式训练定义的修订（预注册写入），然后在修订后的配置下重跑 A4（两臂），再确定 U。

### 三、第 1 步内容

#### 3.1 训练器 v6：只修正实现、补记录，不改训练定义

1. **故障现场记录。**
   - 每步：裁剪前范数、裁剪系数、实际 LR 与 β1、batch 的 record ID。
   - 非有限梯度：参数名和非有限元素的个数。
   - 失败步：batch ID 和当步 loss，不能因为 `losses.append()` 放在 optimizer 之后而丢失。
   - 更新之后：检查参数和 Adam 状态是否全部有限。
2. **滚动完整状态。** 每 960 步一次，故障时再存一次。内容包括模型、optimizer、scheduler、CPU/CUDA RNG、sampler 状态，以及软件版本与 TF32/SDPA 后端设置。只用于复现，不晋升为训练产物。
3. **诊断统计。** 每 100 步一次，异常时也触发：
   - `in_proj` 拆成 Q/K/V 后的权重、梯度和实际相对更新；
   - Fourier 频率与 `to_out` 的权重和更新；
   - 主 encoder 与 roadgraph 注意力的 logit 分位数、top-2 差和 entropy，统计范围是有效行、mask 之后、dropout 之前；
   - Adam 的 m、v，以及 √v̂/eps 的分布；
   - 参数更新与权重的比值。

   观测**不能消耗训练用的随机流**；需要用测试证明加不加观测，同一 seed 的训练轨迹一致。
4. **增加第 0 步的 V0 诊断评估。** 只用于下面的学习门，不进入 U 或任何选择；同样不能消耗训练用的随机流。
5. **修复 `EncoderBlock.forward(mask=None)` 的接口缺陷。** `src_mask` 未赋值就被使用。当前调用总是传入 mask，所以不影响 R1–R3。
6. **补齐 `StateAttnEncoder` 的源码核对。** 弄清 dropout 0.5 实际作用在哪些位置。只登记事实，不修改。

除了第 5 项，以上都不改变训练定义。第 5 项不影响任何已有调用路径。

#### 3.2 诊断配置（事先固定；两个候选不叠加）

| 配置 | 定义 |
|---|---|
| **B（对照）** | 当前登记的 v5 定义，峰值 3e-4 |
| **L（最小候选）** | 只把 OneCycle 的 `max_lr` 改为 1e-4。H、pct_start、β1 循环、初始化、dropout、eps、weight decay 和裁剪全部不变 |
| **Q（结构候选）** | 峰值仍为 3e-4。只对 6 个主场景 encoder 自注意力加固定的 QK 归一化：对每个头的 Q 和 K 做非 affine 的 RMS 归一化，eps 在实施计划中写定，保留标准的 1/√d_h 缩放，不加可学习温度，先归一化再施加 mask。不改 roadgraph、decoder、Fourier 或 dropout。必须用端到端测试证明训练和验证走的是同一新定义，不被融合路径绕过 |

#### 3.3 范围

- **数据与配置：** D0 训练，V0 评估；q=full；codec-1（已冻结，复用）。
- **Head：** raw 与 output_only 两臂都参加（合同第 17 行："不能只重跑有利 arm"）。
- **种子：** 1001、1002、1003，事先固定，不更换。
- **长度：** 每条都跑完整的 H = 19,200 步，`total_steps=19200`。第 9,000 步只能作为中途淘汰点。出现硬失败（非有限即停）就结束该条，不重跑。
- **标记：** 全部为 `diagnostic_observation=true`。不进入 U，不进入正式 LR 选择，不进入 B 评分，不晋升为训练产物。这些运行是新的诊断协议，**不是**预注册中"基础设施失败重试一次"的重试。

#### 3.4 事先冻结的门槛

1. **数值门：**
   - 跑完 19,200 步；
   - loss、预测、梯度、参数和 Adam 状态全部有限；
   - 零清零、零 FP32 溢出回退；
   - 所有种子和两臂都必须满足。不按存活率挑选。
2. **学习门：**
   - 末尾 5 个 V0 点的中位数优于第 0 步；
   - 退化警报：第 3,840 步之后，如果连续两个 V0 点都超过此前最佳的 3 倍，记为不通过；
   - 裁剪比例只报告，不作为门槛。
3. **选择规则：**
   - 不按"raw 比 output_only 好"或任何 head 差值来选；
   - L 和 Q 都通过时，选改动更少的 L；
   - 都不通过：**停止**，向用户报告，不自动增加候选。
4. **措辞：** 3 个种子全部通过，只能称为"通过预定的工程筛选"，不能称为"证明稳定"。零失败/3 次对应的单侧 95% 失败概率上界约为 63%。

#### 3.5 规模与执行方式（请用户二选一）

- **S1，一次做完：** B、L、Q 各 3 个种子 × 2 臂，共 18 条。
- **S2，分阶段：**
  - **第一阶段：** L 和 Q × 3 个种子，只跑 raw，共 6 条。
  - **第二阶段：** 对第一阶段通过的候选补 output_only 的 3 个种子；对照 B 两臂各 3 个种子（其中 B raw seed 1001 的同定义失败记录就是 R3，是否还要在 v6 下重跑，由用户决定）。

  第 3.4 节的门槛和"两臂都必须通过"在第一阶段开始之前就写定。

**算力估计：** raw 约 0.17 s/步，每条约 55 分钟。output_only 和 Q 的速度没有测过，观测还会增加开销。S1 约 16.5 小时以上；S2 第一阶段约 5.5 小时以上。

**执行约束：**

- 串行（`MAX_PARALLEL_RUNS=1`），与 CL107 共卡，沿用用户的共存决定；
- 显存上限 7,168 MiB；
- 每次服务器动作都要单独准备绑定、经过复审，并由用户批准。

### 四、对第 2 步的已知约束（现在写明，不在本条目决定）

- **选 L：** 正式网格需要两臂共同下移，例如 `[1e-5, 3e-5, 1e-4]`，此值仅为示例，未经验证。同时要同步：
  - A4 的单点；
  - joint 的单点；
  - 预算回退顺序；
  - 代码白名单。

  还必须按 D2 检查：如果 output_only 在被删掉的高学习率上稳定，而且 V0 明显更好，就不能为了救 raw 删掉这些设置。那种情况下 L 不足以支撑本研究，需要用户另行决定。
- **选 Q：** 这是对原版架构的偏离，必须披露。正式网格的 1e-3 上端还要另行检查，不能直接认可原网格。
- **两种情况下：**
  - A4 都要在新配置下重跑两臂，用新的前缀确定 U；
  - 还要另列数量与预算，检查 ego_only 两臂和 joint 的登记单点。这些不会自动启动。

### 五、必须披露（适用于第 1、2 步）

- 全部旧失败（R1–R3）及其成本；
- 修订时已经看到的结果，即本节第一部分；
- 两轮外部咨询，以及其中被采纳和未采纳的建议；
- 完整的新配方：LR/β1 轨迹、初始化与随机流、QK 归一化的定义（如果采用）；
- 每个 head、每个 q 的裁剪、回退和失败统计；
- 被删除的调参范围；
- 冻结 codec 未发生变化的证据；
- 继承自原版的数据语义：
  - 地图向量的 `[-2:]` 是前一点的 (y, x)；
  - step（1–20）和 lane_index 是未归一化的序号字段；
  - ego 历史特征第 5 列给转向角加了 `rot`，第 7 列的时间做了 `int()` 截断；
  - state encoder 的 dropout 为 0.5；
  - RoadGraph 为 post-norm；
- full 的 interaction 分支里有一条额外的 ego 通路，ego_map 和 ego_only 没有这条通路（外部审查 5.4）。

### 六、不改变的内容

合同、研究问题、确证性假设、数据角色、测试划分、B 的访问规则、重试规则、"失败的前缀只用于校准"的规则、初始化规则、非有限处理规则、前缀持久化规则、U 规则，以及冻结的 codec-1。

### 七、请用户决定

1. 是否采纳本诊断方案：配置 B/L/Q、门槛、种子与长度。
2. 规模选 S1 还是 S2；如果选 S2，第二阶段是否在 v6 下重跑 B raw seed 1001。
3. 是否授权实现训练器 v6、诊断计划和部署链改造。完成后先经跨家族复审，之后每次服务器动作再单独批准。

只有用户明确决定之后，才会进入实现阶段。正式训练定义的修订另立条目，届时作为新的预注册写入，由用户批准。

### 用户决定（2026-11-08 约 20:10 本地，原话）

> S2 分阶段

- **规模：** 选定 S2。第一阶段只跑 raw，L 和 Q 各 3 个种子，共 6 条；第二阶段对通过的候选补 output_only，并跑对照 B 的两臂。
- **门槛：** 第 3.4 节的门槛，以及"两臂都必须通过"，在第一阶段开始前写定，之后不再改动。
- **仍待用户决定：**
  - 是否授权实现训练器 v6 与诊断计划；
  - 第二阶段是否在 v6 下重跑 B raw seed 1001。
- 本决定不授权任何服务器动作，也不修改合同或预注册。

### 用户决定（2026-11-08 约 20:15 本地，原话）

> 开始实现 v6

- **授权范围：** 在本地实现训练器 v6 与第一阶段诊断计划，并做本地测试。
- **之后的步骤：** 实现完成后先经跨家族复审；部署链改造与每次服务器动作仍须单独批准。
- **不改变的内容：** 合同、预注册不变；正式训练定义不变。

### 用户决定（2026-11-08 约 22:45 本地）

**背景原话：**
- "我现在给你开绿灯推进了，服务器资源也给你放开了，我现在给你下军令状，最晚11-10晚上要推进到正式训练！"
- CL107 担保："另一主线的CL107训练是可以并行和共卡的，我现在给你担保，只要你不kill掉或者打断他的进程就可以了"。原话记录见 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_CL107_COEXISTENCE/USER_CL107_GPU_SHARING_GUARANTEE_VERBATIM_20261108_V1.md`。

**选项回答（Claude 提问，用户选择）：**

1. **复审方式：** "继续经你转 Codex"。之后的跨家族复审仍由用户转发给 Codex。
2. **诊断批次：** "合成一批（推荐）"。这取代此前的 S2：B/L/Q × raw 与 output_only × 3 个种子，共 18 条，一次 launch、一次 readback。第 3.4 节的门槛和"两臂都必须通过"在开跑前写定，不变。
3. **并行数：** "最多 3 条（推荐）"。这只用于本诊断批次：
   - 每条设显存上限，按实测峰值加余量；
   - 每启动一条之前检查空闲显存，不足时少开；
   - 与 CL107 共卡，绝不打断它；
   - 另一主线的其他任务出现时停下。
4. **A4 复用：** "事先登记复用（推荐）"。最终选中候选的 seed 1001 raw 与 seed 1001 output_only 两条运行，直接作为 A4 校准运行，按已登记的 U 规则从它们的前缀确定 U。
   - 候选只按第 3.4 节事先写定的门槛与选择规则选出，不看 head 差值；
   - 这一复用在开跑前登记，并在论文中披露。

**仍然不变：** 合同、确证性假设、数据角色、B 的访问规则；正式训练定义的修订（第 2 步）另立条目，作为预注册写入，由用户批准；每次服务器动作照常做只读 ps 检查并留记录。


### 用户澄清（2026-11-09 约 00:25 本地，原话）

> 你能告诉我为什么调度器要实现“另一主线任务出现时停止”的逻辑吗？我不是说可以共卡跑吗，底线是不kill掉另一主线的进程就行

- **含义：** 上面第 3 项里"另一主线的其他任务出现时停下"一句，是 Claude 写的选项说明，不是用户的要求。以本澄清为准：诊断批次与另一主线共卡运行，另一主线出现新任务时**不**停止批次；底线是绝不 kill、绝不打断另一主线的进程。
- **调度器照旧：**
  - 只向我们自己的子进程组发信号；
  - 每启动一条之前仍检查空闲显存，不足就等，不挤占已在运行的任务。
- **已撤回：** Claude 曾在 stage v17 里加了"另一主线新任务出现即停"的检查，尚未测试、未上服务器，已删除。
- **不变：** 每次服务器动作之前的只读 ps 检查照常；遇到不认识的同账号进程，执行驱动仍会停在动作之前，交给用户判断。这只发生在动作启动前，不会中途停下批次。


### 用户重申（2026-11-09 约 00:40 本地，原话）

> 我再重新重申一遍，后续所有的任务只要不kill另一主线的进程就行，这几天另一主线上只有一个进程。我们这边可以挤占资源，不kill就行。

- **适用范围：** 此后所有任务（诊断批次、服务器测试、正式训练）。唯一底线是不 kill、不打断另一主线的进程；我们可以挤占资源。
- **Claude 的落实：**
  - 另一主线的进程（命令行指向 `/mnt/disk1/thsxw/unitraj_av2_v1`）不再使服务器动作停下，也允许它们占着 GPU；
  - 不认识、又不属于另一主线的同账号进程，仍在动作开始前交给用户判断，因为那可能是我们自己遗留的进程；
  - 我们只向自己的进程发信号。
- **保留的一条余量及理由：** 新的一条只在空闲显存不少于"上限 + 2,048 MiB"时启动。另一主线的进程如果因为显存耗尽（OOM）而崩溃，等于被我们打断。这条余量就是为了不让这种情况发生，它不会让任何已在运行的任务让出资源。

- **用户确认（2026-11-09 约 01:00 本地，原话）：** "显存余量不用调小"。启动新的一条之前的空闲显存余量保持"上限 + 2,048 MiB"。


### 用户授权（2026-11-09 约 00:40 本地，原话）

> 行，我现在要睡觉了，我授权你继续推进下去，vpn保持连接着，如果你要复审调用API即可（复审次数不限，一直修补到pass为止，不过现在openAI API额度只剩10美元了，你要尽量省着点用，但是不要复审不通过就停下来，不要停，因为我们现在赶时间和进度，所以我授权你复审次数不限）
> 如果API额度耗尽，你也可以调用Claude API，选用其他模型来复审，Claude API我已经设置好在本机。
> 继续推进吧，授权你决策权，除非是非常重大的事情，不然不要停下

- **范围：** 见 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/USER_OVERNIGHT_DELEGATION_VERBATIM_20261109_V1.md`。
- **复审：** 次数不限，修到 PASS 为止；改用 Claude 时记为同家族临时复审。
- **诊断批次：** upload、launch、readback 在复审 PASS 后按本授权执行。
- **停下等用户：** 修改合同或预注册（含第 2 步）、解锁测试集、确定计算预算、动用 B、碰到另一主线。

- **用户预先回答（2026-11-09 约 00:50 本地）：**
  1. 复审 PASS 后直接 upload 与 launch："直接upload+launch（推荐）"；
  2. 每条时限："最多放宽到6小时（推荐）"；
  3. 批次上限："上限放宽到 72 小时（推荐）"；
  4. 复审 BLOCK 与用户决定冲突时："保留你的决定，记录后继续（推荐）"。
  复审先用 OpenAI API，额度耗尽后用 Claude API 的 fable 模型。原话见同一授权文件。
- **用户补充（2026-11-09 约 00:55 本地，原话）：** "补充：深夜里vpn可能会自动断开，到时候你自己连上即可"。只在服务器动作之间重连，动作中途不重连，不输入密码。

## 2026-11-09 — 第 2 步修订草案（L / Q 两个分支），待 readback 后由用户决定

**状态：草案，未批准，未复审。** 本条不修改预注册，不授权任何动作。

- 草案：`runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/STEP2_AMENDMENT_DRAFT_V1.md`（SHA-256 `1dbc7692696c2183056b98180ee8acb69255fc9263bb578c9a8928aeb1e9eb42`）。
- 用户指示（2026-11-09，原话）："按顺序开始吧！有需要复审的由我发给codex"。
- 待用户决定的事项：分支 L 的网格（L-a [1e-5, 3e-5, 1e-4]、L-b 保持原网格、L-c 另检）以及未覆盖的检查；分支 Q 的网格（Q-a 先检查 1e-3、Q-b [3e-5, 1e-4, 3e-4]）；规模确认与 U；是否生成预注册写入包和 S6 冻结包。

### 用户授权（2026-11-09 约 20:20 本地，原话）

> 这七项要决定的事情，我授权由你来你结合fable和astra的建议来决定。继续推进。

- 决定记录：`runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V1.md`（SHA-256 `e9a5ccad6da4e3e445f62b068946ea5237985e40644f959a2b048877ffbc5cde`）。
- 摘要：
  - 网格：L 为 [1e-5, 3e-5, 1e-4]，joint 1e-4；Q 保留原网格，1e-3 先试，失败则用 [3e-5, 1e-4, 3e-4]；
  - 批次 E：约 21 条，单独批准，不复用进正式网格；
  - 严格读法：必需作业为 72 条加 codec-2；均值并列取较低的学习率；失败后暂停并报告；
  - 记录器开启，不删除；
  - 顺序：E → codec-2 → full → ego_only → ego_map → codec-2 output_only，最多 2 条并行；
  - 只读的根因分析。
- **本条不是预注册写入。** 写入包经复审后，仍需用户确认一次。以下事项不在本授权内，仍由用户决定：Q 被选中时 joint 的身份变更、规模确认、删除、测试集与 B。
- **2026-11-09 晚，决定记录 v2：** `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V2.md`（SHA-256 `bdd98c98680516387b8766afeac664317b139011b5f36960a23b52472fa97c5b`），按 Codex 第 2 轮复审修订：
  - D3：批次 E 改走专用工程入口；Q 路线的条件路径预先批准；E 有专用口径；L 路线为 23 条；
  - D4：判定的优先关系——必需作业缺失只阻止 limited_support，不能抹掉已依法取得的 not_supported 证据；
  - D7：范围收窄。
  - 仍然**不是**预注册写入。
- **2026-11-09 晚，决定记录 v3：** `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V3.md`（SHA-256 `7c450e2f0378b94bfaacd6645442b72f53094c7fc1846e07999b9b95d4ebec90`），依据 Codex 第 3 轮复审修订。
  - D4：三个判定分支写全，limited_support 保留原文的全部条件。
  - D3：
    - U 的批准来源：compute_u 的输出加上用户对 U 与规模的确认，必要时还需用户的裁定；
    - 各类结果的处理口径；
    - Q 第一段出现混合结果时的收尾方式；
    - 学习门的适用范围；
    - E-det 的吞吐放行标准；
    - C10 的分类。
  - 本条仍然**不是**预注册写入。
- **2026-11-09 晚，决定记录 v4：** `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V4.md`（SHA-256 `41a25487e8560d2de602bb47969aa722427d5b46073da00f1ca52539a808b1b6`），依据 Codex 第 4 轮复审修订：
  - D3 写明 U 的三条批准路径：
    - 正常路径：U 须为预算内最小的合格值；
    - 待裁定：需要逐项裁定；
    - 无法确定：E 不能开跑，只能通过预注册修订解决。
  - D3 写明 Q 第一段的判定：Q-a 要求 6 条全部通过两段验收并通过门槛；有一条经验收的稳定性失败就走 Q-b；收不了尾就停下报告。
  - 没有 OOM 或断连证据的 OTHER 失败：停下报告。
  - 本条仍然**不是**预注册写入。
- **2026-11-09 晚，决定记录 v5：** `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V5.md`（SHA-256 `ea07d1aa150bae410d638f960ada0e5730b71daa112f6fc97032d743f6525158`）。依据 Codex 第 5 轮复审，E-det 的放行条件与设计 v5 统一为同一条规则：同一墙钟窗口、重叠不少于 90%、证据缺失时只放行单条。仍然**不是**预注册写入。

## 2026-11-10 — 诊断批次：被单条时限截断的 run 的一次性诊断例外（方案 2，v5），待复审与用户批准

**状态：v5，复审已 PASS，用户已批准并生效（2026-11-10 约 10:15，见下方"用户批准"）。**
- 第 1 轮复审（Codex gpt-6.1-sol xhigh）为 BLOCK，共 4 项阻断，另有披露要求。原文存档于 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/CODEX_REVIEW_TIMELIMIT_ATTEMPT1/RESPONSE_TEXT.md`。
- 第 2 轮也为 BLOCK：确认第 1 轮的第 3、4 项和披露要求已经关闭，另提出 3 项阻断（训练前截断要有正面证据；C 与 D 的一致性以及"未完成 H"；"用尽"要贯穿到最终选择），并要求把未观测尾段的后果写明。原文存档于同目录的 `CODEX_REVIEW_TIMELIMIT_ATTEMPT2/RESPONSE_TEXT.md`。
- 第 3 轮仍为 BLOCK，确认训练前截断和用尽两项已经关闭，还剩 2 项阻断：一是区分"H 已达到 / 可证明未完成 / 无法确定"，并把跑满 H 列为明确的判定分支；二是记录一致性对所有截止路径都适用。另有两处措辞：尾段与 D3 的表述要一致；"没有 `training/` 目录"需要正面记载。原文存档于同目录的 `CODEX_REVIEW_TIMELIMIT_ATTEMPT3/RESPONSE_TEXT.md`。
- 历次草案原文存档于同目录：v1 为 `TIMELIMIT_AMENDMENT_DRAFT_V1.md`（SHA-256 `efdcf5cd…e7b2`），v2 为 `TIMELIMIT_AMENDMENT_DRAFT_V2.md`（`aa08b061…6b6b`），v3 为 `TIMELIMIT_AMENDMENT_DRAFT_V3.md`（`70c8600b…364f`），v4 为 `TIMELIMIT_AMENDMENT_DRAFT_V4.md`（`a9c77981…d6b0`）。
- 第 5 轮为 **PASS**（gpt-6.1-sol xhigh）。原文存档于同目录的 `CODEX_REVIEW_TIMELIMIT_ATTEMPT5/RESPONSE_TEXT.md`。PASS 之后，按复审的一条非阻断建议修改了 §2 (ii) 中的一句话：写明不等式是判定标准，19,100 只是满 50 行整块的例子。这次修改不改变任何判定。同时按监控日志和文件时间，更正了两处用户原话的时间，以及"提出本条时"的时间（原先写的约 08:40、08:55 是估计值）。PASS 时的文件 SHA 为 `2608d408…f4d1`。
- 第 4 轮为 BLOCK，只剩 1 项：进度规则 (ii) 差了一步。训练器先把一步记为完成，再把它的行放入缓冲，所以已完成而未写出的步最多有 50 步，不是 49 步。原文存档于同目录的 `CODEX_REVIEW_TIMELIMIT_ATTEMPT4/RESPONSE_TEXT.md`。其余各项已在第 4 轮确认关闭。

**本条的性质：** 仅针对诊断批次 `a4_diagb_task_1109`（2026-11-08 第 1 步）的**一次性诊断例外**。
- 它**不**修改预注册的重试规则："1, infrastructure failures only (OOM, disconnect), never because of results"。
- 它**不**修改原诊断方案中"这些运行……不是预注册中'基础设施失败重试一次'的重试"的表述。
- §3.4 的门槛、选择规则和措辞，一律不变。
- 本条不修改合同或预注册，不授权任何服务器动作。

### 用户原话

- 2026-11-10 约 09:00（本地），用户被问到"lraw1001 被时限截断，L 已不可能六条全过，如何推进"，回答："a"（批次照常运行，由 Claude 起草方案）。
- 同日约 09:25，用户看过 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/OPTIONS_AFTER_LRAW1001_V1.md` 和 Claude 的建议（方案 2，单条 16 h）后说："同意2，复审派发文本要给我可以直接复制的"。

### 用户批准（2026-11-10 约 10:15，本地，原话）

> 什么叫我批准，这种事情难道你都没有判断能力吗，眼看着时间上限到达前会被截断，这种事情还要来问我要不要修改上限吗？
> 一句忠告：不要因为规则限制了你的独立思考和判断能力。

- **含义：** 用户批准本条修订（单条上限改为 16 h 的一次性诊断例外），并授权 Claude 自行判断这类问题，不必再询问。
- **批准时已经看到的结果（按第八节第 3 条如实记录，服务器时间 02:09Z）：**
  - lraw1001 在第 9,600 步被截断，前缀全部有限；
  - lraw1002 的两次放行都在训练前因显存不足被退回（第 2 次在 01:59:20Z），正在等待再次放行；
  - 其余 10 条在排队；
  - 没有 run 在训练，其他用户共占用 GPU 约 24.5 GB。
- **Claude 据此作出的决定：**
  - 原批次不提前停止，让它运行到窗口结束（2026-11-11T20:10Z）。理由：
    - 执行器只有 upload、launch、readback 三种动作，提前停止需要先做一个停止工具并经复审，耗时与准备重跑链相当，省不下多少时间；
    - 原批次继续运行不会浪费：在 6 h 内跑完的 run 直接计入，被截断的按本条用 16 h 重跑。
  - 立即着手准备第三节的重跑动作：截断认定工具、只接受子集且单条 16 h 的 stage 变体、修订后的选择交接、新版 U 计算、预算估算和启动绑定。目标是在原批次结束、readback 完成后立即启动。

### 一、适用范围与批准边界

1. **适用对象：**
   - 只适用于 `a4_diagb_task_1109` 的 18 条 run，L 与 Q、两个 head、三个种子一律相同，条件和处理都一样。
   - B 的 6 条都已在训练中出现数值失败，不在本条范围内。
2. **生效条件：** 本条要经过复审，由用户明确批准后才生效。
3. **每一次额外尝试都要单独批准：** 每一次额外尝试，也就是第三节中的新动作，都是新的服务器动作，需要单独的计划、复审和用户批准。
4. **不属于现有委托：**
   - `POST_20261109_STEP2_PREP_V1/USER_DELEGATION_READBACK_V1.md` 只覆盖原批次的 readback 及其机械后续，并明确排除任何重试；
   - 2026-11-10 的夜间委托同样不覆盖。

### 二、认定（逐条 run、逐次尝试）

**证据范围**
- 每一次尝试都只用**它自己的** readback 作证据：
  - 原尝试：原批次经验收的 readback（`a4_diagb_readback_1109`）；
  - 额外尝试：它所属新动作经验收的 readback。
- 引用的每个文件，都必须与该 readback 中 supervisor 终态信封所钉住的内容一致：run、放行编号、大小和 SHA。
- 时限 T 取该次尝试经批准的 `limits.seconds`：原尝试 21,600 s，额外尝试 57,600 s。

**进度证据**（用于判断是否跑满 H = 19,200）
- 训练器 v6 先完成一步更新，再把这一步的 step 行放进缓冲。缓冲每满 50 行就整块写出（`flush_rows=50`）。
- 每 100 步的定期诊断行、异常行和验证行，都在该步之后**立即**写出。
- 曲线点每 960 步提交一次，而且在该步的 V0 评估之后才提交。
- 失败记录（如果有）写明 `last_completed_update`。

据此，每次尝试分为以下三种之一：
- **H 已达到：** 任何一项经验收的证据表明第 19,200 步已经完成。具体包括：
  - update 为 19,200 的 step 行、诊断行、异常行或验证行；
  - 第 19,200 步的曲线点；
  - 失败记录的 `last_completed_update` 为 19,200，或者其 phase 为 finalization、worker_finalization 或 parent_acceptance；
  - 存在 completion 收据。
- **H 可证明未完成：** 没有任何"H 已达到"的证据，并且满足下列之一：
  - (i) 有一份经印证的预算失败记录（见 C、G），phase 为 training，`last_completed_update` < 19,200。
  - (ii) `steps.jsonl` 存在、行连续且以完整的行结尾，没有 `TRUNCATED.json`，最后一个 step 行的 update 为 N_s，并且满足 **N_s + 50 < 19,200**。这个不等式就是判定标准，对整数 N_s 等价于 N_s ≤ 19,149；19,100 只是一个例子，即按满 50 行的整块写出时最大的合格结尾。理由：训练器先把一步记为完成，再把它的 step 行放入缓冲。所以到被结束时，已完成而未写出的步最多有 50 步：缓冲中最多 49 行，另有最多 1 步已完成、但还没放入缓冲。已完成的步数因此不超过 N_s + 50。
- **无法确定：** 其余情形。例如：`steps.jsonl` 末尾有半行；有 `TRUNCATED.json`；或者 N_s + 50 ≥ 19,200 而又没有"H 已达到"的证据。最后一种的例子是文件干净地停在第 19,150 步，这时第 19,200 步可能已经完成，只是还没放入缓冲。除非有独立的、经验收的证据能够分辨，否则这类情形都归入 (四)。

**判定顺序（固定，四个分支）**
1. **确定失败：** D 中任何一项成立。
2. **H 已达到：** 这次尝试**不再**获得额外尝试，按现有的完成和门槛检查判定：有 completion 收据并通过 §3.4 两道门的为**通过**；否则为**确定失败**（不通过）。
3. **符合例外：** 属于 (一) 时限截断、(二) 训练开始之前就截断或 (三) 未启动。
4. **其余：** 归入 (四)。

**D. 已核实的 §3.4 失败**（用这次尝试可得的全部证据检查）
- **D1：** 失败记录的 error，或 `diagnostics.jsonl` 中任何 failure 行的 error，不是恰好 "training time budget exceeded"。例如 nonfinite S6 loss、gradient element、FP64 norm、post-update、invalid S6 total gradient norm、invalid V0 ADE，以及其他任何报错。
- **D2：** 已提交的前缀曲线中有非有限的 V0 点；或者在已提交的点内触发了 §3.4 的退化警报：第 3,840 步之后，连续两个点都超过此前最佳的 3 倍。
- **D3：** 重缩放日志 `gradient_norm_rescaled.jsonl` 中有任何字节，包括只写了一半的行。这就是 §3.4 所说的"FP32 溢出回退"。
- **D4：** 已写出的 step 行中有非有限的 loss。
- 清零：训练器 v6 没有清零这条路径，不适用。

**G. 记录一致性（对所有截止路径都适用）**
- 只要失败记录和记录器的 failure 行同时存在，不论截止原因是由哪一项证据证明的，两者的 error、phase、`last_completed_update` 都必须完全一致。
- 各项进度证据也不得互相矛盾。例如，不能出现 update 大于失败记录中 `last_completed_update` 的 step 行或诊断行。
- 有任何不一致，归入 (四)。

**(一) 时限截断：** D 中各项都不成立，没有"H 已达到"的证据，并且 A、B、C、F、G 全部成立。
- **A. 证据绑定：** 证据属于这一条 run 的这一次尝试（即它最后一次放行）：
  - `batch_state.json` 中这次放行的那一行（编号、pid、开始和结束时间、退出码）；
  - 这次放行的 `child_a<k>_stderr.bin`；
  - 这次放行的 `training/` 文件。
- **B. 确有参数更新：** 至少有一项证据。可以是一个已提交的验证点，也可以是一行 update ≥ 1 的 step 行或诊断行。只有第 0 步行不算。
- **C. 截止原因是这次尝试的单条上限：**
  - 记 T_cap = 这次放行的开始时间 + T。
  - T_cap 要比授权到期时间（policy 的 `expires_at`）早至少 600 s，也要比 supervised deadline 早至少 600 s。
  - 这次放行的结束时间落在 [T_cap, T_cap + 600 s] 之内。
  - 终止证据满足下列之一：
    - stderr 最后一个非空行恰好是 "extraction time budget exceeded; child terminated"；
    - 调度器在这次放行上记了 `overdue_terminated`；
    - 失败记录的 error 恰好是 "training time budget exceeded"，phase 为 training。
  - 如果记录器中只有一行预算报错的 failure 行，却没有对应的失败记录，无法核实，归入 (四)。
- **F. H 可证明未完成：** 见上文"进度证据"。

**E. 已核实的进度与未观测的尾段（只对 (一)）**
- **N_c** 记为最后一个已核实的进度点：取已提交的最后一个验证点、已写出的最后一个 step 行、最后一个诊断行或异常行中，update 最大的那个。
- 从 N_c 到被结束为止，是**未观测的尾段**，原因有二：
  - 已完成而未写出的步最多有 50 步：缓冲中最多 49 行，另有最多 1 步已完成、但还没放入缓冲；
  - 正在出错的那一步，被结束时可能什么都没留下。
- **重缩放事件：**
  - 返回的日志中只要有半行，已按 D3 判为确定失败；
  - 只有完全没有留下持久字节、中途被打断的事件，才属于未知。
- **批准本条，就是接受下面这个后果：** 原尝试可能已经在未观测的尾段里出了数值失败（包括没留下任何字节的溢出回退），而额外尝试仍然可能通过。同一种子和同一数据顺序会约束重跑，但**不能**证明隐藏的失败一定会再次出现。
- 每条被认定的 run，都要单独报告 N_c（最后已核实的进度点）和尾段长度的估计（按结束时间和当时的速度推算）。两者分开写。

**(二) 训练开始之前就截断：** D 中各项都不成立，A、C、G 成立。C 的第三种终止证据中，失败记录的 phase 要改为 setup、flops_measurement 或 step0_evaluation。此外必须有**正面证据**表明从未进入训练循环，满足下列之一：
- **经验收的 readback 明确记载这次放行没有 `training/` 目录。** run v15 先加载数据，之后才建立这个目录、创建记录器、调用训练器。现有 supervisor v14 不提供这一记载（目录存在但没有钉住任何文件时，它也可能报 UNKNOWN），所以这条依据对原批次不可用，只在之后能提供这一记载的动作中才可用。
- **`diagnostics.jsonl` 存在、没有 `TRUNCATED.json`、其中没有第 0 步行；同时没有 step 行、诊断行和前缀曲线。** 训练器 v6 写出第 0 步行之后才进入训练循环；这一行写出后立即刷新；如果写入因上限被跳过，会留下 `TRUNCATED.json`。

如果有第 0 步行，却没有任何参数更新的证据，就无法确定训练是否开始过，归入 (四)。(二) 按"未启动"处理。

**(三) 未启动：** NOT_STARTED_GPU、NOT_STARTED_DEADLINE。

**(四) 其余情形：** 包括证据缺失或互相矛盾、"H 是否完成"无法确定、由授权到期或批次截止结束，以及无法确认的 UNKNOWN。按现行规则记为"不通过"，**不**适用本例外。

### 三、额外尝试

1. **次数：**
   - 第二节 (一)–(三) 中的每条 run，在今后所有动作中**最多再尝试一次**。
   - 这次额外尝试按第二节、用它自己的 readback 和 T = 57,600 s 判定。如果它又归入 (一)、(二) 或 (三)，这条 run 记为**用尽**，不再尝试。
2. **允许改变的只有：**
   - 单条时限：21,600 s 改为 **57,600 s（16 h）**；
   - 新动作的批次窗口、授权有效期和用户确认的安静期：必须覆盖全部额外尝试的 16 h 上限和收尾时间；
   - 放行编号、证据目录、输出路径：都是新的。

   其余一律与原尝试相同，包括：
   - 代码闭包（训练器 v6、run v15、boundary v15、诊断入口）；
   - variant、head、seed、H = 19,200、`total_steps=19200`；
   - 记录器参数块和诊断节奏；
   - 显存上限与余量；
   - codec-1 和数据。

   seed 1001 保留 `a4_designated`。
3. **调度器：** 需要一个 stage 变体，只接受本网格的子集，单条时限 16 h。它与 stage v17 的差别仅限于这两点，并且要单独复审。
4. **顺序（现在固定，早于任何新结果）：**
   - 按原批次的顺序：lraw1001–1003 → lout1001–1003 → qraw1001–1003 → qout1001–1003；
   - 只包括第四节中判为"待定"的候选里需要额外尝试的 run；
   - 候选一旦出局、停下或被选中，它尚未开始的额外尝试就不再进行，并如实记录原因。

### 四、判定与选择（已核实的确定失败优先，"用尽"一直贯穿到最终选择）

1. **每条 run 的状态**，按"被接受的那次尝试"判定。原尝试如果属于 (一)–(三)，被接受的就是额外尝试；否则就是原尝试。状态有四种：
   - **通过：** 按第二节判定顺序第 2 支"H 已达到"，有 completion 收据，并通过 §3.4 的两道门；
   - **确定失败：** 第二节 D 中任何一项，"H 已达到"但未通过，或第二节 (四)；
   - **待定：** 属于 (一)–(三)，而额外尝试尚未完成，或尚未被接受；
   - **用尽：** 额外尝试再次属于 (一)、(二) 或 (三)。
2. **候选的状态**，按以下优先顺序判定：
   - **出局：** 只要有一条 run 确定失败。出局优先于一切待定的工作：这个候选尚未进行的额外尝试不再进行，各条 run 保留实际状态，例如"截断，候选已出局，未重跑"。
   - **停下：** 不出局，但有任何一条 run 用尽。
   - **通过：** 六条 run 全部经核实为"通过"。
   - **待定：** 其余情形。
3. **选择表（§3.4 不变；"停下"是明确的结果）：**

   | L | Q | 结果 |
   |---|---|---|
   | 通过 | 任意 | 选 L；Q 尚未进行的额外尝试不再进行 |
   | 出局 | 通过 | 选 Q |
   | 出局 | 出局 | 按 §3.4 第 3 条停止，报告用户 |
   | 出局 | 停下 | 停下报告，由用户决定 |
   | 出局 | 待定 | 等待 Q 的额外尝试 |
   | 停下 | 任意 | 停下报告，由用户决定；**不**因为 Q 通过就选 Q |
   | 待定 | 任意 | 等待 L 的额外尝试；**不**选 Q |

   每条 run 至多额外尝试一次，每次尝试都会落到通过、确定失败或用尽之一，所以"等待"一定会结束。

### 五、与 U、预算的衔接

1. **原批次的 readback 是基线记录。** 其中由 accept v14 得出的 `verified.selection`，作为"原 6 h 筛选的结果"保留，用于对照和披露。
2. **修订后的选择，由一个单独复审的交接工具产生。** 它对每条 run 绑定被接受的那次尝试，内容包括 readback 条目、计划 SHA 和文件 pin；然后执行第四节：每次尝试都按第二节、用它自己的 readback 和获批的时限分类，再按第四节的表输出"选中 L / 选中 Q / 等待 / 停止（§3.4 第 3 条）/ 停下（用尽）"。选中时，还要给出该候选两条 seed-1001 run（raw 和 output_only）被接受的那次尝试，以及它们的前缀曲线 pin。
3. **U 只由这一交接产生。**
   - 新版本的 U 计算工具要单独复审，U 规则逐字不变（`U_RULE_VERBATIM`）。它只接受交接的结果，而且只在"选中"时才计算。
   - 本条批准之后，委托 readback 第 5 步中对原 readback 运行的 `compute_u_v2` 结果，只作为原 6 h 筛选的参考记录，**不**作为 U 的批准来源。
4. **预算估算工具改用修订后的选择，以及被接受的那次尝试的计时，要单独复审。**

### 六、时限与窗口

- **16 h 只是上限，不保证跑完：**
  - 按每步 3.0 s 计算（含评估等开销），16 h 刚好容纳 19,200 步；
  - lraw1001 的平均速度是 2.25 s/步，折合约 12 h；
  - 如果持续 12 s/步，光训练就要约 64 h。
- **窗口：** 每个新动作的授权和用户确认的安静期，都要覆盖它全部 16 h 上限和收尾时间。超出当前确认（2026-11-12T10:15Z）的部分，需要用户重新确认。

### 七、不变的部分

- §3.4 的全部门槛：
  - 跑完 19,200 步；
  - loss、预测、梯度、参数和 Adam 状态全部有限；
  - 零清零、零 FP32 溢出回退；
  - 学习门（中位数和退化警报）；
  - 所有种子和两臂都必须满足。
- §3.4 的选择规则（L 优先）、"都不通过就停止"、措辞约束，以及 B 的结果。
- §3.3"出现硬失败就结束该条，不重跑"：数值失败照旧不重跑。
- 预注册的重试规则、合同、数据角色和 B 的访问规则。

### 八、必须披露

1. **两套结果并列：**
   - 原 6 h 筛选的结果，即 accept v14 的 `verified.selection`；
   - 修订后的结果；
   - 本条是否改变了选中的候选。
2. **提出本条时（2026-11-10 约 09:25）已经看到的结果：**
   - lraw1001 截断前的前缀：1,920 步 1.609；2,880 步 1.331；3,840 步 0.763；6,720 步 0.461；7,680 步 0.593；8,640 步 0.481；9,600 步 0.459，全部有限；
   - sanity 第 3 轮（`SERVER_SANITY/s1109t0049`）：lraw1001 的 200 步 sanity 为 COMPLETE，两道门都通过；qout1001 为 UNKNOWN，在 3,600 s 时限下被结束，当时约在第 100 步；
   - B 对照 6 条全部出现数值失败，位置是：braw1001 第 10,570 步，braw1002 第 7,517 步，braw1003 第 7,739 步，bout1001 第 7,973 步，bout1002 第 9,574 步，bout1003 第 7,297 步；
   - 当时其余 run 的状态（lraw1002 第 1 次放行在训练前被退回，其余排队中）。
3. **用户批准本条时已经看到的结果：** 批准时如实补记。
4. **逐条记录：** 每条 run、每次尝试的认定结果（时限截断 / 训练前截断 / 未启动 / 确定失败 / 通过 / 用尽）、最后已核实的进度点 N_c 与尾段估计（分开写）、是否额外尝试或跳过及原因、各自的 GPU 时长。
5. **措辞：** 最终如有候选通过，表述为"在修订后的完成处理下满足原定门槛"，不说成"按原方案通过"。

### 九、补充 v5.1（2026-11-10，重跑链设计复审第 1–3 轮之后）

**性质：** 执行层的窄补充，由 Claude 按用户 10:15 的授权（"不要因为规则限制了你的独立思考和判断能力"）作出，随重跑链设计 v4（`runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_CHAIN_DESIGN_V4.md`）一起送复审。上方 v5 正文一字不改。第二节的认定规则、第四节的判定与选择、预注册的重试规则和合同都不变。本节第 1 版随设计 v2 送审，此后按第 2、3 轮复审改写；历次送审文本存于同目录 `ADDENDUM_V51_AS_REVIEWED_ROUND2.md`、`ADDENDUM_V51_AS_REVIEWED_ROUND3.md`。

**起因：** stage v17 只要求剩余时间不少于 T + 120 s 就放行，而第二节 C 要求 T_cap 比授权到期和 supervised deadline 都早至少 600 s。如果照搬 v17，额外尝试可能被自己的上限结束，却因为 C 不成立而归入 (四)。

**对第三节第 3 条的细化：** stage 变体（v17r）与 v17 的差别是下面 6 项，其余逻辑不变，包括放行规则（上限 + 2,048 MiB）、进程组、超时处理和日志。
1. 只接受本网格 L/Q 中的单条 run，并行数为 1。
2. 单条时限恰好 57,600 s。
3. 每次放行（包括重新放行）时，先记下放行时刻，用这个时刻检查门槛，再启动子进程。
   - 放行时刻包括 UTC 和单调时钟各一份，作为这次放行的开始时间。
   - 门槛：距 supervised deadline 和距这条 run 的授权到期，都至少还有 T + 660 s。其中 600 s 是第二节 C 的余量，另加 60 s，用来吸收两种时钟之间的差。
   - 不满足就不再放行，这条 run 记为 NOT_STARTED_DEADLINE。
   - 子进程收到的放行时刻和两个截止时间，都以服务器的单调时钟表示。子进程在读取数据、使用 GPU、建立 `training/` 之前检查两件事：距放行时刻不超过 60 s；两个截止时间都还剩至少 T + 600 s。任一项不满足，就拒绝启动，以退出码 5 结束，不写任何训练文件。
   - 退出码 5 与"训练前因显存不足退回"一样，可以在新的门槛检查下重新放行，并计入放行次数（上限仍为 5 次）。
   - 如果最后一次允许的放行以退出码 5 结束，状态为 NOT_STARTED_SPAWN_LATE。它既不是经核实的显存退回，也不是截止时间所致，按第二节归入 (四)。
   - 放行前还要核对两种时钟一致：用 UTC 和单调时钟分别算出的距 supervised deadline 的余量，相差不超过 1 s。门槛检查与时钟核对用同一次取样；只要时钟不一致，不论门槛是否满足，都不启动子进程，也不再放行，状态为 CLOCK_INCONSISTENT_NOT_SPAWNED，不记为 NOT_STARTED_DEADLINE。这时没有训练开始，它不是第二节的认定结果，不进入第二节的判定顺序，报告用户；这条 run 的额外尝试按已用计，是否再试由用户决定。
   - 额外尝试的结束时间是否落在 [T_cap, T_cap + 600 s]，按服务器单调时钟计算，即从放行到结束的时长在 [T, T + 600 s] 之内。两种时钟一致时，这与按 UTC 计算相同；训练途中墙钟跳变时，以单调时钟为准。
4. 调度状态文件中记下判定所需的时间：supervised deadline 的 UTC 时刻、授权到期时间、每次放行的时刻和两个剩余时间。超时标记记在各次放行上。
5. 配套的 supervisor（v15）在终态信封中逐条正面记载 `training/` 目录是否存在，使第二节 (二) 的目录依据对额外尝试可用。
6. v17r 和 supervisor v15 放在一个新上传的 bundle 中，其余文件与原 bundle 逐字节相同。launch 时逐个按 SHA 核对。训练闭包不变。

**对第三节第 4 条的执行方式：** 每个新动作只做一条 run 的额外尝试。每个动作开始之前，都用已经验收的全部结果，按第四节重新判定下一步。

**"最多再尝试一次"的执行方式：**
- 一次额外尝试的身份是"原批次 `a4_diagb_task_1109` + run_id"。入口名只由 run_id 和预留序号决定（`a4_dr_<run_id>`，之后是 `_k2`、`_k3`）。
- 只有下面两种经过证明的预留，才允许换下一个序号，并且不算尝试：
  - **证明一：经核实没有任何 SSH 接触。** 预留从未开放；或者开放后经审计的关闭证明执行器从未建立运行记录，而执行器在任何 SSH 之前都会先建立这个记录。
  - **证明二：服务器在启动前就拒绝，并经核实。** 服务器给出"从未启动"的证明：没有任务目录，也没有带标记的子进程。
- 一旦有一个预留可能启动过任务，这条 run 就不能再预留。较早的序号在有了更晚的序号之后作废，不能再开放。

**动作的结果如何处理：**
- **已认证的终态，但没有逐条 run 的证据：** 包括 WATCHDOG_KILLED、批次失败、CHILD_HARD_KILLED，并且普查已经为零。按第二节，这属于"经验收、但缺少合格证据"的尝试，归入 (四)。
- **仍未决的动作：** 包括 RUNNING_BY_READBACK、UNRESOLVED、经证明的 readback 传输失败、launch 结果未知，以及 launch 握手时就已终止（LAUNCH_TERMINAL）。这条 run 保持"待定"，占用保留，可以依次再做 readback（同一批准下最多 3 次）。3 次之后仍未决，就报告用户。

**原批次的两个已知边界（不改规则，只规定处理方式）：**
- **放行门槛差：** 原批次 v17 的放行门槛是 T + 120 s。如果某条 run 是在剩余 T + 120 s 到 T + 600 s 之间放行的，按第二节 C 归入 (四)。
- **supervised deadline 只能确定在区间内：** 原批次的 supervised deadline 只能由 launch 收据确定在 [S + I − 300 s, S + I] 这个区间内。拿 T_cap + 600 s 与该区间比较：
  - 不晚于区间下端，余量得到证明；
  - 晚于区间上端，余量不足，归入 (四)；
  - 落在区间之内，余量"无法证明"，按第二节归入 (四)，并标明原因。
- **两种情况出现时，** Claude 都在使用该认定结果之前停下，逐条报告用户。

### 十、修订 v5.2（2026-11-11）：首次额外尝试改为一次批准（已经用户同意，设计与代码复审均已通过）

**状态与依据：**
- 用户决定：2026-11-11 本地凌晨，原话见下文。
- 设计：`runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V4.md`（SHA-256 `237cd367af27352b4c2699786832934f542829e1ec1a4cc8683da87b13134121`）。第 4 轮复审 PASS（Codex / GPT-6，high，跨家族），原文存于同目录 `CODEX_REVIEW_BATCH_APPROVAL_DESIGN_ATTEMPT4/`。
- 代码：第 3 轮复审 PASS，原文存于同目录 `CODEX_REVIEW_BATCH_APPROVAL_CODE_ATTEMPT3/`。
- 下面正文逐字取自设计 v4 第 1 节。它替换 v5 第一节第 3 条；v5 其余部分、v5.1、预注册和合同都不变。
- 两次复审都写明：通过不授权任何服务器动作。每一份具体批次规格仍须单独复审，并由用户回复批准口令；首次准备之前仍须完成真实的混合站点核对。


**修订 v5.2（2026-11-11）：首次额外尝试改为一次批准**

用户原话（2026-11-11 凌晨，本地）："行，那就同意做这个一次批准覆盖多条重跑，现在开始吧"。

1. **替换** v5 第一节第 3 条为：
   - 原批次 readback 完成后，amended_state 在实时账本上第一次给出 NEXT_ATTEMPT 时，按设计增补 §3.1 的名单规则，组成**批次规格**。规格只含今后按选择规则可能需要的首次额外尝试，按 §3.4 的顺序排列，最多 12 项。第一项等于当时的 NEXT_ATTEMPT。被排除的 run 与原因一并写入规格。
   - 用户对这一份规格批准一次，覆盖规格内每一项的上传（仅首次）、启动和三次 readback，以及这些动作所需的只读探针、时钟测量和监控调用。
   - 每一项只在 amended_state 于当时的实时账本上恰好给出 NEXT_ATTEMPT(该 run, 该 k) 时才启动。§3.4 的顺序、"Q 只在 L 出局后决定"、"用尽即停"、选择表和门槛一律不变；规格里的条件项按规则不该跑的，就不跑。
   - k 是预留号。规格以外的任何动作仍须单独的计划、复审和用户批准，包括：同一 run 的更高预留号（单独批准更高的预留号，并不意味着允许另一次可能已经开始的训练）、批次有效期之外的动作和远程调用、规格或已钉代码的任何改变。
2. **不变：**
   - v5 的认定规则（第二节）、证据范围、16 h 上限；
   - 预注册的重试规则；
   - 每次动作的探针、VPN、时钟、监控、gate 与 readback 要求；
   - 第一节第 4 条；
   - 原始 readback 的混合站点核对，它仍是首次准备之前的必做步骤。
3. **批准时须说明的事项：** 批准请求逐项列出：规格 SHA、各项与条件、被排除的 run 及原因、W、运行授权到期时间、批次有效期规则 [R2-1]（"窗口结束、回复后 7 天、以及固定截止时间（如有）三者中最早者"，固定截止时间写明具体值或"无"）、窗口、已钉代码清单的 SHA、第 1 项计划的 SHA。另外须说明一点：后续各项的计划在批准时还不存在，届时由已钉住的生成代码按规格生成，并由各边界独立重建核对。


### 十一、修订 v5.5（2026-11-12）：qraw1002 第 1 次额外尝试因基础设施问题作废，另给一次替代尝试（用户已决定，待复审）

- **全文：** `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/AMENDMENT_V55_VOID_QRAW1002_K1_V1.md`（复审 API_REVIEW_ATTEMPT11 PASS 后按其建议改了措辞并加了"已达到 H 则不作废"的前提，当前 SHA 见代码中的 VOID_AMENDMENT_SHA）。
- **用户原话：**
  - 约 15:55（台北时间）："改"，即剩下的 run 改读 evo 上已核对的副本；
  - 约 16:50（台北时间），在被告知"按现行第三、四节，qraw1002 被截断后会记为用尽、整个 Q 序列停止"之后，回复："同意，提前停掉"。
- **原因：** 241 上机械盘 I/O 争用，训练进程处在 D 状态，速度约 810–900 步/小时，必然被 T 截断。认定依据只有吞吐量和进程状态，不看训练结果；当时可以看到前段验证值，这一点已经披露。
- **规定：**
  - 用经过复审的工具提前停止这次尝试（只对训练子进程组长发一次 SIGKILL）；
  - 照常做 readback，记为"作废（基础设施）"，原样保留为负面结果；
  - qraw1002 另给一次替代尝试（k = 2），条件与原尝试完全相同，只是改读逐字节一致的 evo 副本，并走新的批次与批准；
  - 替代尝试再归入 (一)–(三) 就记为用尽；
  - 其余规则一律不变。
- **不变：** 合同、假设、预注册门槛与选择规则不变；第三节"最多再尝试一次"对其他任何尝试的效力不变。

### 十二、修订 v5.6（2026-11-13）：用户委托代理批准批次（用户已授权，待复审）

- **全文：** `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/AMENDMENT_V56_DELEGATED_APPROVAL_V1.md`。
- **用户原文：** 保存在 `POST_20261110_SITE241_V1/USER_DELEGATION_20261113_V1.md`。授权句原话："你一直按你原来的计划一直推进下去，不用等我，复审直接调用API发给fable-5.2复审，然后你自己帮我批准，反正就是一直不要停止地推进下去，一直推进到不能推进为止"。
- **内容：**
  - 在用户给定的 32 小时窗口内（2026-11-12T20:00Z 至 2026-11-14T04:00Z），批次批准可以由 Claude 代为作出；
  - 记录如实标明"用户委托代理批准"；
  - 其余门禁、复审、窗口与研究规则一律不变。

## 2026-11-13 — 用户决定：第 2 步起放宽与其他进程的共存要求（已决定）

- **用户原话**（2026-11-13T12:36:53Z，台北时间 20:36，应用记录时间）："另外，我们后面的训练对GPU上的进程要求可以放宽，因为我们都是在NVMe上面读盘，速度很快，所以另一主线出现的进程对我们都没有什么影响，我们只要显存够，不kill另一主线和实验室其他同学的进程就行。放宽之后我们就没必要因为GPU上出现另一主线的新进程而stop甚至多次复审了。"
- **范围：** 第 2 步起的新执行链（批次 E、E-det、E-nf、codec-2、正式网格，均在 241）。已结束的诊断重跑链及其记录不追溯修改。
- **放宽的内容：**
  - 不再因为 GPU 或同账号下出现另一主线或实验室其他同学的新进程而停止、作废探测或重新复审；
  - 准入只看显存是否足够（空闲显存 ≥ 本次上限 + 安全余量，沿用现有 2,048 MiB 余量），以及我方自己的进程状态；
  - 另一主线的 GPU 作业不再需要逐个登记回复记录；为共存而问的"安静期"窗口确认不再需要（批次的授权时间窗口照常保留）；
  - 未能归属的同账号进程不再作为拒绝理由，只记录、披露。
- **不变：**
  - 绝不向我方以外的任何进程发送信号（不 kill、不中断另一主线和实验室其他同学的进程）；我方清理只针对带我方标记的进程；
  - 每次服务器动作和每个批次仍须单独批准；探测、VPN、时钟、复审、代码审查等门禁照常；
  - 只用 GPU0（按 UUID）；evo 只读；
  - 研究合同、预注册与已登记规则不变。
- **落实方式：** 写进第 2 包的共存检查新版本（C5 及其 gate、runner、executor 级联），作为第 2 包复审内容的一部分；不修改已复审的旧文件。

## 2026-11-13 — 修订 v6.1：U 的确定方法改为"完整调度加倍检验"（用户已决定；方法复审 PASS）

- **状态：** v6.1。第 1 轮复审（Codex，CODEX_REVIEW_ATTEMPT6，用户转交）为 BLOCK，2 项阻断：①校准 run 放进 E 名单，与"先批准 U 才能开始 E"以及"E 产物不进入 U"冲突；②第 8 条说 g、G"只报告、不进判定"，与第 5 条矛盾。本版修正这两项，并吸收非阻断意见（门槛语义按诊断实现精确写出、配对的前提、失败分类、暴露声明的措辞）。第 1 轮送审的原文保存在 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/AMENDMENT_V6_ENTRY_EXCERPT_V1.md` 与复审输入中。
- **第 2 轮复审：** Codex（CODEX_REVIEW_ATTEMPT7，用户转交，跨家族）PASS，无阻断。复审时本文件 SHA-256 为 `2a2b8140ea66f110714e8635aa55ded77edee2748605e1af836eec73fdbb2de2`（摘录 `POST_20261113_STEP2_V1/AMENDMENT_V6_ENTRY_EXCERPT_V2.md`）。批准范围只是方法文本，不含实现、计算出的 U 或执行。实现阶段的非阻断提醒记在 `POST_20261110_SITE241_V1/WORK_LOG_241_V1.md`。
- **背景：** 按登记规则（preregistration.json `updates_U`），复审通过的 compute_u_v3 正式输出 U_UNDETERMINED（`runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/U_RULE_APPLICATION_V3_20261113.json`，SHA-256 `b580466d52b8d01cacd2899a89a62f6bd75821982db4e13a123fd926ad1834ae`）：五个候选 t_k 中每个都至少有一条 run 在 0.75 t_k 到 t_k 的改进 ≥1%（19,200 处 qout1001 8.15%、qraw1001 6.33%）。按 DD5 D3，只能由用户决定预注册修订。该输出原样保留，不重新解释。
- **为什么换方法：** 登记规则在同一条 total_steps=19,200 的 OneCycle run 内比较前缀段（各 t_k 窗口分别处在预热、峰值和退火段），不能衡量"一条完整调度到 t 的 run 是否已训练充分"；正式 run 用 total_steps=U。依据与讨论：fable 5.2 咨询 `POST_20261113_STEP2_V1/CONSULT_FABLE52_U_UNDETERMINED_V1.md`，Codex 咨询（用户转交）`CONSULT_CODEX_U_UNDETERMINED_V1.md`，Claude 综合建议 `U_METHOD_RECOMMENDATION_V1.md`（SHA-256 `70a3996b50f38a296c8b44abb08654450e7ada4849eabf36e5eb6b86616e16a4`）。
- **用户原话**（2026-11-13T13:51:50Z，台北时间 21:51，应用记录时间，回应"Adopt the doubling test with U_max = 38,400?"）："Adopt, U_max 38,400"。
- **性质：** 看过 V0 诊断曲线之后、读取确证集 B 之前的修订。按本项目的执行记录，B 与测试集都未被读取，执行策略中 formal_test_unlock 仍为 false；这个开关本身不是"从未读取"的独立审计。

### 规则（在任何 38,400 步 run 开跑前写定）
1. **U_max = 38,400**（用户的预算上限）。可选的 U 只有 19,200 和 38,400。
2. **H 端（复用）：** 候选 Q 六条被接受的诊断尝试——qraw1001（原批次，243，v5.4 认证完成）、qraw1002（a4_dr_qraw1002_k2）、qraw1003、qout1001、qout1002、qout1003（241 重跑）。它们都是 total_steps=19,200 的完整调度。A4 复用由 seed 1001 扩展到种子 1002、1003，仅用于本规则。
3. **2H 端（6 条校准 run，属于下文"U 前校准批次"）：** 候选 Q（6 个主场景 encoder 自注意力的 QK RMS 归一化）、q=full、codec-1、D0 训练 / V0 评估、OneCycleLR max_lr=3e-4（其余为 PyTorch 默认值）、total_steps=38,400、从初始化开始（不续跑）、V0 每 1,920 步一次（共 20 次）加第 0 步评估、raw_waypoint 和 output_only_frozen_D、种子 1001/1002/1003，种子流与 H 端相同。
   - 配对：同一种子下，初始化与 D0 批次顺序与总步数无关；配对 run 只差 OneCycle 的学习率与 β1（动量）轨迹，以及 GPU 非确定性。批次复审核对每对 run 的 D0 角色字节、codec-1、模型配置、训练数值实现与相关软件版本一致；如有差异如实披露。配对只用来降低噪声，不是规则成立的前提。
4. **指标：** m = 一条完整 run 的 20 次计划评估（不含第 0 步）中最低的 V0 ADE（正式选 checkpoint 所用的量；并列时取最早的一次，只影响报告的步数）。
5. **判定（g 与 G 只通过本条的固定公式进入判定）：** 对每个臂 h、每个种子 s：g_hs = (m_hs(19,200) − m_hs(38,400)) / m_hs(19,200)；G_h = 三个种子 g_hs 的中位数。
   - G_raw < 0.01 且 G_out < 0.01（严格小于）→ U = 19,200；
   - 否则 → U = 38,400，标注"取预算上限 U_max；未证明已到平台"。
   - g 为负（加长变差）照常计入中位数。
   - 任一 m(19,200) = 0 → 停下报告。
   - 措辞：U = 19,200 只表示满足本条声明的准则，不证明整个网格都已训练充分；中位数小于 1% 也不约束每个种子的增益。
6. **2H run 的门槛（诊断门槛函数按长度换算）：** 数值门——跑完 38,400 步；loss、预测、梯度、参数与 Adam 状态全部有限；零清零、零 FP32 溢出回退。学习门——20 个计划点构成完整、有序、有限的网格；最后 5 个计划点的中位数低于第 0 步 V0；退化警报：存在两个相邻的计划点，二者都严格晚于第 7,680 步（= 38,400/5，即这一对的第一个点最早在第 9,600 步），且二者都严格高于"这一对之前各计划点（不含第 0 步）中最低 V0"的 3 倍，即为不通过。这与诊断批次的实现（formal_s6_diag_record_v1 的门槛函数，alarm_after=3,840）语义相同，只换算长度；不沿用 E 门槛"含 U/5 那一点"的写法。
7. **失败处理（保留 DD5 对各类结果的区分）：**
   - 被接受的数值失败，或不过第 6 条门槛 → 停下报告，不给出 U；这是 Q 在 38,400 步上的稳定性发现，由用户决定后续。
   - 有证据的基础设施失败（OOM 或断连，其证据定义须在本批次开跑前由用户定下）→ 按登记规则重试一次；再失败则停下报告。
   - 未开始训练（NOT_STARTED）→ 不算失败也不算重试，经批准后重新排队。
   - 时限、配置错误、证据缺失或不完整（按规定重读一次之后）、UNKNOWN、传输失败及其他 OTHER → 停下报告；这些不记为 Q 的数值不稳定。
8. **只作报告、不进入判定：** 各 run 最低点所在步数；两个长度下两臂的 V0 差值；其余诊断统计。（g 与 G 同时报告，但只经第 5 条公式进入判定。）
9. **规则不得依赖：** 两臂差值及其符号；哪一臂起约束作用；任何减少观测条件或 B 的结果；挑选种子或另换 checkpoint；因结果而重试；读到 2H 结果后调整阈值或 U_max。
10. **披露：** 原规则、其正式输出及失败原因；本修订的结构理由；决定时已看过的全部内容（B/L/Q 诊断候选的 18 条 V0 曲线，包括 19,200 时 output_only 在三个种子上都低于 raw；这里的"诊断候选 B"与确证集 B 是两回事）；A4 复用扩展到种子 1002/1003；H 端跨站点（qraw1001 在 243）；只在 full、3e-4 上校准是局限；若取 U_max，如实标注。

### U 前校准批次（与批次 E 的关系）
- 这 6 条 2H run 是一个**单独批准的 U 前校准批次**，不是批次 E 的一部分，也不是 E 证据。它可以使用第 2 步新执行链的基础设施（训练器、运行入口、调度器、读回与证据验收），但按本修订的规则判定，不受 E 名单、E 计划、E 门槛与 Q 网格锁定规则约束。
- **明确例外：** FORMAL_GRID_CHAIN_DESIGN_V5 §2.1 排除 E 产物进入 U；本批次不是 E，它被接受的证据**被明确允许**作为本修订 U 规则的输入，而且只用于此。
- **与修订 v5 §5.3 的关系：** v5 §5.3 规定"U 只由这一交接产生"。本修订下改为：H 端仍只经交接（及 compute_u_v3 的已复审核验路径）取得；2H 端取自本校准批次被接受的证据；U 由新版 U 工具按第 4–6 条计算。compute_u_v2 的结果仍只作参考记录。
- 本批次的产物只作校准：不成为训练产物，不进入正式学习率选择，不参与 B 评分，不替代任何 E 行或正式网格 run。
- **E 不变：** U 按本修订确定并经用户批准之后，批次 E 才开始（DD5 D3 不变）；E 的全部 run（包括 Q 第一段 1e-3 与 Q-a/Q-b 锁定）在选定的 U 下进行。若 U = 19,200，这 6 条 38,400 步的 run 不满足 E 的统一长度要求，也不被当作 E 证据。
- 执行：串行；本批次的规格、每个服务器动作单独批准；估计约 22 GPU 小时。开跑前须定下 OOM 证据定义（见第 7 条）。

### 工具
- 新版 U 工具（单独复审）：H 端沿用 compute_u_v3 的已复审核验路径读取六条被接受尝试；2H 端读取本校准批次的已接受证据；按第 4–6 条计算 m、g、G、门槛与 U；输出确定、可复现。U 批准检查增加对应路径；E 计划引用其输出。
- 预注册的 `updates_U` 文本与最终 U 在第 2 步预注册写入包中写入，由用户确认一次。

### 不变
研究合同、确证性假设、数据角色、测试划分与 B 的访问规则、所有臂共用同一个 U、E 与正式网格的其他规则、重试规则；四件待定事项（Q 下 joint 的身份、OOM 证据定义、并行数、Q-b 切换的保护）仍待用户决定。本修订的方法批准不授权任何训练，也不替代规模确认与执行批准。

## 2026-11-13 — 用户决定：基础设施失败中 OOM 的证据定义（两层）

- **用户原话**（2026-11-13T14:07:08Z，台北时间 22:07，应用记录时间，回应"Adopt the two-tier OOM definition (tier A auto-retry, tier B your ruling)?"）："Adopt two tiers"。
- **依据：** fable 5.2 咨询（`runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/CONSULT_FABLE52_4MATTERS_V1.md` 第 2 项），Codex 咨询的提醒（`CONSULT_CODEX_U_UNDETERMINED_V1.md`：仅凭错误名称不能证明外部挤占）；实现在 `POST_20261110_FORMAL_CHAIN_V1/failure_kind_v1.py`。
- **A 层（登记重试规则中的 OOM，自动重试一次）：** 异常类型链含 `torch.OutOfMemoryError` 且信息以 "CUDA out of memory" 开头；或异常类型链含 `MemoryError`。
- **B 层（类内存错误，停下报告，由用户裁定）：** 预先列出——首个类型为 RuntimeError 且信息以 "CUDA error: out of memory" 开头；信息含 CUBLAS_STATUS_ALLOC_FAILED、CUDNN_STATUS_ALLOC_FAILED 或 CUDNN_STATUS_NOT_ENOUGH_WORKSPACE；`torch.OutOfMemoryError` 但信息不以标准前缀开头；有证据的内核 OOM 终止；输出目录建立前的 OOM。用户只依据预先列出的证据（异常类型与信息、退出状态、显存快照）裁定是否算登记的 OOM，不看 V0 曲线、所属臂或学习率；裁定为是，则消耗同一次重试。
- **两层共同：** 都不算数值不稳定，都不触发 Q-b；每次使用（哪条 run、什么证据、谁裁定）都披露；失败时记录完整错误信息与显存快照。
- **适用范围：** 第 2 步起的 U 前校准批次、批次 E、正式网格。登记重试文本（"1, infrastructure failures only (OOM, disconnect), never because of results"）不变，本决定是它的操作定义，在预注册写入包中写入。

## 2026-11-14 — 用户决定：批次 E 的并行数、Q-b 切换的保护、补 1e-4 覆盖（已决定；落实设计待复审）

- **用户原话**（2026-11-14T10:13:32Z，台北时间 18:13，应用记录时间；用户在选择题中所选的选项，问题和选项原文照录）：
  1. **并行数。** 问题："How much parallelism should batch E and later batches use on GPU0? The only measured pair on 241 ran at about one third of the combined single-run speed, and time-limit truncation has been the most expensive failure so far." 回答："只 E-det 并行，其余串行 (Recommended)"。选项说明："Only the E-det pair runs 2 at once; batch E (incl. Q stage 1) stays serial; E stage 2 and the formal grid use 2 lanes only if E-det releases them by its registered rule."
  2. **Q-b 保护。** 问题："If the six Q stage-1 runs fail on only one head while the other head's three runs all pass, what should happen? The current rule switches both heads to the lower Q-b grid automatically, which can favour half of the predicted pattern." 回答："加保护：停下由我决定 (Recommended)"。选项说明："Auto Q-b only when both heads have accepted stability failures; one-head failure gives STOP_REPORT, and you choose common Q-b or per-head grids from V0-only evidence; the lock waits for all six runs."
  3. **E 的补充。** 问题："Which optional additions should go into batch E? Under Q there is no evidence at 1e-4 yet (L at 1e-4 without QK failed), and any numeric failure among the 72 formal runs blocks limited_support. Each addition changes the frozen roster (new version, re-review)." 回答："补 1e-4 覆盖 (Recommended)"。选项说明："Add Q runs at 1e-4: full × both main heads × seeds 1001–1003 (6 runs) to E."
- **改变的内容（相对 DELEGATED_DECISIONS_V5）：**
  - D6 的并行：批次 E（含 Q 第一段）只用 1 条；只有 E-det 那一对同时跑 2 条；E 第二段和正式网格只有在 E-det 按登记规则放行后才用 2 条。
  - D3 第 6 条：只有两个主 head 都有经验收的稳定性失败，才自动走 Q-b；只有一个 head 失败时停下报告，由用户依据只含 V0 的证据决定共同 Q-b 或分 head 网格（后者另需修订）；锁定等六条都有结果。
  - D3 的名单：增加 6 条 1e-4 覆盖 run（q=full × raw_waypoint、output_only_frozen_D × 种子 1001–1003，U 步），属于 E 的工程证据，不进入 Q 锁定、正式学习率选择、U 或 B。
- **落实：** 第 2b 包设计 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/PACKAGE2B_DESIGN_ADDENDUM_V1.md`（名单 v2、锁定工具 v3、执行链的 E 版本），送 Codex 设计复审。"锁定等六条都有结果"的适用范围作为待确认的解读列在设计第 4.2 节。
- **不变：** 研究合同、确证性假设、数据角色、U 与其规则、B 的访问规则、重试规则、Q-a 与 Q-b 的网格本身；Q 下 joint 的身份仍待用户决定。本记录随第 2 步预注册写入包一并写入，由用户确认一次。
- **补充：用户确认"等六条"的读法**（2026-11-14T11:33:47Z，台北时间 19:33，应用记录时间，回应"'等六条都有结果'适用于每种情形，还是只适用于单 head 失败？"）："等六条都有结果。"即宽读法：Q1 的六条全部有结果之前不锁定，任何情形都一样，包括两个 head 都已失败的情形。未决行包括等待中的收尾（重新排入、确认 UNKNOWN、登记重试、重新读回）和等待用户裁定的 B 层 OOM 行。操作上的停止照常立即报告。第 2b 包设计 V3 第 4.1–4.2 节按此实现；设计复审第 3 轮 PASS（CODEX_REVIEW_ATTEMPT20）。

## 2026-11-14 — 用户决定：Q 路线下 joint 臂的定义（选 A；冻结核心修订草案待复审与用户确认）

- **背景：** 用户要求先准备一份不带引导的材料包，交给新的 GPT 会话独立判断（材料包 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/JOINT_IDENTITY_CONSULT_PACKAGE_V1.md`）。回复倾向 A，并指出这属于冻结核心修订。事实核对见同目录的 `JOINT_IDENTITY_CONSULT_CHECK_V1.md`。
- **用户原话**（2026-11-14T13:12:16Z，台北时间 21:12，应用记录时间；回应的选择题是"joint 的定义选哪个？"）："A：共同 Q 编码器，替代旧 9 条"。该选项的说明为："joint 用 QK-RMS、学习率 3e-4，目标、λ、use_z_norm 不变；定义为'共同 Q 编码器下的联合损失参照臂'，正式替代旧的 9 条必需作业；不再称原项目复现。我起草冻结核心修订（新合同版本）交你确认并送复审"。
- **性质：** 合同第 9 节把三个 head 及其地位列为冻结核心，所以这是冻结核心修订，按合同第 1 节须保存为新的合同版本，旧版本保留。决定时已看过 B/L/Q 的工程诊断和相应的 V0 信息，joint 没有参与诊断；确证集 B 与测试集都未读取。
- **下一步：** 修订草案 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/CONTRACT_CORE_REVISION_R2_DRAFT_V1.md` 先送 Codex 复审，再由用户确认文本。确认之后才写出新合同文件和新的封存条目，并生成 entry 要求的 joint 身份决定记录。在此之前，joint 行仍被拒绝。
- **用户确认修订文本（原话）：** "确认 r2 02d6049d3802"（2026-11-14T13:48:35Z，台北时间 21:48，应用记录时间），确认的是草案 V2 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/CONTRACT_CORE_REVISION_R2_DRAFT_V2.md`（SHA-256 `02d6049d380249226e7c61e9d64d0ccfc87ecbf9ef56f2706690ee051c93bc0d`）。V1 经 Codex 复审 PASS（CODEX_REVIEW_ATTEMPT23）；V2 只吸收了非阻断意见中的措辞修正。
- **已生效（本地写入）：**
  - 新合同文件 `idea-stage/docs/research_contract_r2.md`（SHA-256 `65d116e61911271da7049bc17de422230e150f3ad345e72bb0c62cb7319af50b`）；
  - 新封存 `CONTRACT_SEAL_R2_20261114.json`；
  - 旧合同 `research_contract.md`（7889bf9a…）和旧 `CONTRACT_SEAL.json` 原样保留；
  - joint 身份决定记录 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/JOINT_IDENTITY_DECISION_V1.json`（SHA-256 `3896292e91d80f67e9c9265589589d2d4ea3e975ae99fb3f9618a0c267ebbc40`）。它用于含 joint 行的批次，作为 prepare_step2_v2 的 joint_decision 输入。
- **之后所有适用的记录都引用合同 r2。** 第 2 步预注册写入包要同步登记 joint 的学习率与 attention、臂定义版本 `joint_q_reference_v1`、报告标签，以及本修订的引用。G1 冻结校验要用 `--contract idea-stage/docs/research_contract_r2.md --contract-seal CONTRACT_SEAL_R2_20261114.json --contract-seal-entry idea-stage/docs/research_contract_r2.md`。

## 2026-11-15 — 用户决定：校准批次 1 中 output_only 三条的时限处理（选方案 1；修订 v6.2 草案待复审）

- **背景：**
  - 校准批次 1（a4_s2u_ce286e9e_b1）的第一段读回 r1 与 C7 证据读回 e1 都已 PASS。
  - ucal_raw_1001–1003 为 CAL_PASS。
  - ucal_out_1001 在第 30,321 步（共 38,400 步）撞上单条 5 小时上限。失败记录为 "training time budget exceeded"（OTHER / time_or_authorization_limit，pre_step_check），分类为 STOP_REPORT，原因 TIME_LIMIT，不判数值失稳。
  - 批次随即暂停，ucal_out_1002、1003 未开始（REQUEUE_UNDER_APPROVAL）。
  - 按修订 v6.1 第 7 条，时限属于"停下报告"，compute_u_v4 给出 STOPPED_REPORT，没有 U；登记重试只覆盖 OOM 与断连。
  - 按 5 小时跑到 30,321 步的速度估算，跑满 38,400 步约需 6.3 小时，超过用户定的单条上限 6 小时。
- **向用户提出的三个方案：**
  - ① 把时限当作基础设施问题，给 output_only 三条足够跑完的时限并重跑（对这三条放宽 6 小时上限）；
  - ② 保留 6 小时上限，设法让 output_only 跑快；
  - ③ 接受 STOPPED_REPORT，改用别的方式定 U。
  Claude 倾向方案 1。
- **用户原话**（2026-11-15，台北时间约 10:30，回应上述三个方案）："方案1"。
- **决定时已看到的内容：**
  - 六条的第一段状态；
  - ucal_out_1001 的失败记录（类别、种类、步数）；
  - raw 三条的门槛结果，包括最后 5 个计划点 V0 的中位数 0.337 / 0.352 / 0.378（38,400 步一侧的 raw 值）。
  没有看 ucal_out_1001 的 V0 曲线：前缀曲线已取回本地，但未打开。确证集 B 与测试集都未读取。
- **依据与先例：** 2026-11-10 的诊断批次时限例外（方案 2，v5）。当时用户授权 Claude 自行判断这类时限问题。
- **下一步：**
  - 修订 v6.2 草案 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/AMENDMENT_V62_TIMELIMIT_DRAFT_V1.md` 先送 Codex 方法复审；
  - 通过后实现。需要改代码，单独设计、单独复审；
  - 每个服务器动作仍单独批准。
  在此之前，三条 output_only 都不重排。
- **方法复审：** Codex（CODEX_REVIEW_ATTEMPT30，用户转交，跨家族）PASS，没有阻断。复审的是草案 V1，SHA-256 `64923b5422e00836c9a35182f13c1f5ac7cfd57db2b2391a444c883d976e3956`。
- **草案 V2：** `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/AMENDMENT_V62_TIMELIMIT_DRAFT_V2.md`（SHA-256 `1a44d42beb3de0dd05ef0f408085d9b1f5eb77f99f782bad6002fd3d79c8a4e4`）。只按非阻断意见第 2–6 条改写措辞，规则没有放宽：
  - 时限情形写成逐条明确的规则：在 10 小时上限下撞时限一律 STOP_REPORT，包括 1002、1003 的第一次；
  - 例外的资格条件改为精确的报错信息加检查位置；
  - 写明 30 小时不是总预算；
  - 更正 raw 中位数的用途：它们是学习门的统计量，不是计算 g 用的最低值；
  - 逐项写明决定时实际显示过的内容；
  - 写明这是看过部分结果之后的资源修订。
- **待用户确认：** 复审要求用户明确确认文本，包括 10 小时上限。确认之后修订生效，然后才做实现的设计与复审。
- **用户确认文本（原话）：** "确认 v6.2 1a44d42beb3d"（2026-11-15T02:40:00Z，应用记录时间）。确认的是草案 V2，SHA-256 `1a44d42beb3de0dd05ef0f408085d9b1f5eb77f99f782bad6002fd3d79c8a4e4`，其中包括 output_only 三条的 10 小时上限。
- **状态：修订 v6.2 已生效（方法文本）。** 下一步是实现的设计与复审，每个服务器动作仍单独批准。三条 output_only 在实现复审通过、批准之前都不重排。

## 2026-11-16 — 用户确认 U（修订 v6.1 加倍检验，修订 v6.2 时限例外之后）
- **compute_u_v4 结果：** U_SELECTED_UMAX，U = 38,400（G：output_only 0.0660，raw 0.0147，两者都不低于 0.01）。
  - 输出 SHA 851bea4e58018e2e8a8e4f7b66c965875868ecd9088c67b9474956ce43f2c5fd；
  - 视图检查与绑定由 u_extension_view_v2 完成（交付复审 CODEX_REVIEW_ATTEMPT37 PASS），重算结果逐字节相同。
  - 文件在 runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/CAL_B2/U_RUN_20261116/，确认包为 U_CONFIRMATION_PACKAGE.md。
- **用户确认原话：** "确认 U=38400 851bea4e5801"（2026-11-15T16:19:44Z）。
  - 确认记录 U_CONFIRMATION.json（4e087d80…）由 write_u_confirmation.py 写入，写入前经真实的 u_approval_check_v2 检查。
- **按披露原文：** U = 38,400 是预算上限，不说明已到平台期。
- **尚待决定（v6.2 的前向后果）：** 批次 E 与正式网格里 output_only 行的单条时限，须在 E 之前单独决定。

## 2026-11-16 — 用户决定：批次 E 单条时限统一放宽到 10 小时（修订 v6.3 起草中）
- **选项文件：** runs/.../POST_20261113_STEP2_V1/E_RUN_CAP_OPTIONS_V1.md（A 维持 6 小时；B 只放宽 output_only 和 joint；C 统一 10 小时）。
- **用户原话：** "C: uniform 10 h"（2026-11-16）。
- **起草：** AMENDMENT_V63_E_RUNCAP_DRAFT_V1.md。
  - 内容：批次 E 中所有训练 U = 38,400 步的行，单条上限统一为 36,000 秒；E-det 和其余规则不变；正式网格沿用同一常数，在登记协议参数时写入。
- **状态：** 待 Codex 方法复审。复审通过后，须用户确认文本才生效；之后才做实现的设计与复审。
- 2026-11-16：修订 v6.3 方法复审 PASS（CODEX_REVIEW_ATTEMPT38，没有阻断项）。V2（AMENDMENT_V63_E_RUNCAP_DRAFT_V2.md，SHA 092461d79bdca9bed85d44cc26a9422186fd16365e3191d1d9ffab27abf2099f）只按非阻断意见改写措辞，规则不变。待用户确认 V2 文本。
- **用户确认文本（原话）：** "确认 v6.3 092461d79bdc"（2026-11-15T16:29:46Z，应用记录时间）。确认的是草案 V2，SHA-256 `092461d79bdca9bed85d44cc26a9422186fd16365e3191d1d9ffab27abf2099f`。
- **状态：修订 v6.3 已生效（方法文本）。** 下一步是实现的设计与复审（第 2e 包：s2e 派生链、准备工具钉 v6.3）。每个服务器动作仍单独批准。

## 2026-11-16 — 用户决定：批次 E 首次发射被拒后的修复与恢复（第 2f 包）
- **背景：**
  - Q1 发射被服务器在写入前拒绝，批次没有启动；原因是冻结的第 2b 包 remote v18 不放行 gates.json；
  - 账本 6 条一直"发射待定"，策略占用一直活跃，链无法清除；
  - 详见 runs/.../POST_20261113_STEP2_V1/E_B1/INCIDENT_E_B1_LAUNCH_V1.md 和 DECISION_MEMO_FOR_USER_V1.md。
- **用户原话：** "Yes, proceed with 2f"。同意的是备忘录里的三件事：
  1. 做第 2f 包，复审通过后冻结：修 remote 的检查；写入前的拒绝给出"从未启动"的证明；账本新增一条窄规则（有证明时，可以撤回已发出 SSH 调用的发射），并派生所有读账本的模块；门在遇到带证明的拒绝时自动撤回；
  2. 用恢复工具，凭钉住的证据把这次 Q1 发射记为"已证明未启动"：释放占用，撤回 6 条待定发射；
  3. 然后用新的批次重新发射 Q1。
- **复审方式（用户原话，随后补充）：** "复审改为由我发给codex"（2026-11-16T02:46:07+00:00 前后）。
  - 第 2f 包起，复审都通过用户转交 Codex，不再走 API；
  - 已完成的 API 复审照旧有效，仍记为同家族临时复审：第 2e 包代码 ATTEMPT14、Q1 逐动作 ATTEMPT15、2f 设计 V1 ATTEMPT16（BLOCK）。


## 2026-11-17 — 用户决定：第 2g 包，按进程链认定探测自己的 sshd（工程，已决定）
- **起因：** 批次 E b2 结束后，读回 r1 被冻结执行器 v16f 的"同一账户恰好一个 sshd"规则拦住：其他主线有两个交互 SSH 会话。这条规则与 2026-11-13 放宽共存的决定（见上）不一致，属于漏改。
- **用户原话：** "另外两个SSH估计要1-2小时才会结束，我不建议我们硬等。"；随后回应"Start package 2g to fix the SSH-session rule while r1 retries?"："Yes, start 2g"。
- **记录时间：** 2026-11-17T13:30:00+00:00（应用记录时间）。
- **范围：** 只派生执行器 v16g，修改 parse_probe 认定探测自己 sshd 的方法，其余检查不变；不改合同、假设或修订。设计和代码交 Codex 复审；冻结前再问用户。r1 的每 30 分钟重试继续。
- **冻结（用户原话）：** "Approve freeze"（2026-11-17T13:41:49+00:00，应用记录时间）。代码复审 PASS：CODEX_REVIEW_ATTEMPT47；冻结清单 P2G_FROZEN_SHAS_20261117.txt（18 个文件，已核对）。


## 2026-11-17 — 用户决定：第 2h 包，凭 pending 的 watchdog 证明认定 b2 第一阶段，并修正证明写入期限（工程，已决定）
- **起因：** b2 读回 r1 为 UNRESOLVED。只读查看（用户："Yes, option A"）发现 watchdog.json.pending 完整（NOT_NEEDED），改名步骤超过 1 秒期限。见 E_B2/INCIDENT_E_B2_R1_UNRESOLVED_V1.md。
- **用户原话：** "Yes, start 2h"（2026-11-17T13:58:08+00:00，应用记录时间）。
- **范围：** 本地恢复工具，经冻结的验收逻辑认定第一阶段；下一批发射前另行设计 supervisor 期限修正。设计、代码交 Codex 复审；冻结和真实运行前再问用户。
- **冻结（用户原话）：** "Approve freeze"（2026-11-17T14:49:43+00:00，应用记录时间）。设计复审 PASS：CODEX_REVIEW_ATTEMPT52；代码复审 PASS：CODEX_REVIEW_ATTEMPT53，之后按其非阻断意见第 5 条做了两处小清理（P2H_CR1_CLEANUP_V1.md）；冻结清单 P2H_FROZEN_SHAS_20261117.txt（12 个文件，已核对）。恢复工具 SHA-256 29c5a5c1…。真实运行仍需新的探测、Codex 逐动作复审和用户批准。
- **真实运行批准（用户原话）：** "Yes, run it"（2026-11-17T14:55:31+00:00，应用记录时间）。逐动作复审 PASS：CODEX_REVIEW_ATTEMPT54（绑定记录 14693bd8…）；请求 E_B2/RECOVERY_R1_REQUEST_V1.md。
- **重跑批准（用户原话）：** "Yes, rerun"（2026-11-17T14:57:42+00:00，应用记录时间）。第一次运行因探测连到 243 被工具拒绝，未写入（E_B2/RECOVERY_R1_PRECHECK/RUN1_REFUSED_PROBE_HOST.md）；同一命令和请求，改用 241 探测。

## 2026-11-17 — 用户确认：登记 Q 分支的 Q-a 锁（工程，按登记规则）
- **依据：** Q1 的 6 次运行在 C7 之后全部 ACCEPTED_PASS（数值门、学习门都通过）。lock_q_grid_v3 的登记规则（2026-11-14 用户决定）：F 为空且 6 行全部 PASS → Q-a。汇总见 E_B2/Q1_RESULTS_SUMMARY_V1.md。
- **用户原话：** "Yes, register Q-a"（2026-11-17T15:14:04+00:00，应用记录时间）。
- **范围：** 用冻结的 q1_results_collect_v1.write() 登记一次；不改合同、假设或修订。Q1c 仍按计划另行运行。
- **登记完成：** 2026-11-17T15:14:14Z，锁 SHA-256 c47238c8bdaf8ce50dc94819d38942793a47ed60ad55f4d277d4f3917f51d153（Q-a；网格 1e-4、3e-4、1e-3；第二阶段 Q2a、Edet_Qa），与预览一致；登记在 LEDGER_S2/b99548f5/QLOCK/；汇总 E_B2/Q1_COLLECT_V1/（收集工具 c183e3a0…、锁工具 ddc8fc5c…，均在 P2B_FROZEN_SHAS_20261115.txt）。

## 2026-11-17 — 用户决定：第 2i 包（2h Part B），修正 watchdog 证明的写入期限（工程，已决定）
- **起因：** b2 的 watchdog 证明停在 .pending（约 1 秒期限，可能的原因）。下一批发射前修好。
- **用户原话：** "Yes, start Part B"（2026-11-17T15:17:06+00:00，应用记录时间）。
- **范围：** supervisor v17i（期限 120 秒，仍以 hard − 0.5 为上限）和派生链 s2ei；远端读回的 .pending 备用路径建议推迟。设计、代码交 Codex 复审；冻结前问用户。不改合同、假设或修订。
- **冻结（用户原话）：** "Approve freeze"（2026-11-17T15:51:35+00:00，应用记录时间）。设计复审 PASS：CODEX_REVIEW_ATTEMPT57；代码复审 PASS：CODEX_REVIEW_ATTEMPT58，之后按其非阻断第 4 条补了 v16i 探测回归（P2I_SELF_CHECK_V1_ADDENDUM.md，241 t241p2i4 3/3；发现 s2ei 动作在 s2ef 批次运行时会被拒绝，已写明）；冻结清单 P2I_FROZEN_SHAS_20261117.txt（29 个文件，已核对）。supervisor v17i c0840cc8…。


## 2026-11-18 — nuPlan 公开骨干复核提案（待决定）

基于 Claude Code 11 月 14 日的决定，先验证 AutoBot-Ego，MTR 编码器在工具链可用后再工程验证。两条路线沿用同一 nuPlan 角色、R03 记录和冻结 codec，以三种观测下 output-only 与 raw 的 ADE 配对差检验 C1。最小方案拟每骨干 18 条主比较加 V0 调参。完整方案拟每骨干 72 条，含 joint 与 codec-2。Native 投影及额外 C2 证据另需登记。正式行数和 GPU 预算待用户确定。

用户可分别选择最小或完整方案、确证性或次要稳健性地位。确证性方案须在正式 B 首次结果读取前完成用户确认和冻结。Argoverse 2 或 Waymo 为独立提案，需要新的录制级角色、暴露账本、codec 和测试锁。工程已有合成验证。真实 mini 对齐及 241 动作仍待逐项审批。

[完整修订草案](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/PUBLIC_BACKBONE_20261118_V1/AMENDMENT_REQUEST_20261118_PUBLIC_BACKBONE_DRAFT_V1.md) · [本地交接](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/PUBLIC_BACKBONE_20261118_V1/HANDOFF_20261118.md)

## 2026-11-18 — nuPlan 公开骨干复核提案 V3（复审通过，待决定）

本项更新上面的 11 月 18 日工程状态与预算说明。真实 mini 三锚点逐字节对齐通过，共读取 90 条选中未来 XY。241 上 AutoBot-Ego 完成 9 格合成短跑和 225 步数值检查，计时吞吐为 48.57–152.59 记录/秒，PyTorch 保留峰值 236 MiB。241 已核验与 cu128 匹配的 CUDA 12.8 工具链，MTR 实际构建继续暂停。

最小方案为 18 条全长主比较，另加匹配的有界 V0 选参。完整方案为 54 条主臂 LR 网格、9 条 joint 和 9 条 codec-2 output-only，共 72 条。若与主线历史共卡量级同速，两档训练分别约 72–90 与 288–360 GPU 小时。正式预算待实测真实 D0/V0，另计仍需的选参、codec、评分与失败等成本。

待用户选择 AutoBot-Ego 的规模和证据地位。确证性要求在同一正式 B 首读结果前确认修订并冻结选择。次要稳健性可在 B 前预先登记，阅同一 B 后依结果新增的分析标为探索性。当前 V3 经独立 Codex 同家族暂定复审通过，文件 SHA-256 `7ffd74c9ec7e20aadab1e5d0df736818e3b92bfe1dad845d5c47811727abf3b2`。 [V3 决策稿](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/PUBLIC_BACKBONE_20261118_V1/AMENDMENT_REQUEST_20261118_PUBLIC_BACKBONE_DRAFT_V3.md) · [复审记录](PUBLIC_BACKBONE_AMENDMENT_REVIEW_20261118.md)

## 2026-11-19 — 用户决定：Q1c 超时行 q1c_r_f_1e4_1003 签 proceed 记录，继续第二阶段（科研，用户本人决定）
- **事实：** b3（Q1c）6 行中 5 行 ACCEPTED_PASS；q1c_r_f_1e4_1003 因训练时间预算停止（OTHER_STOP_REPORT，TIME_LIMIT）：完成 26,880 / 38,400 步，V0 最好 0.3224（第 24,960 步），梯度重缩放 0 次；约每步 1.28 秒，共享 GPU 拥挤最可能。汇总 E_B3/Q1C_RESULTS_SUMMARY_V1.md。
- **问题：** "How should q1c_r_f_1e4_1003 be handled?"（选项：Proceed record / Rerun at 10 h）。
- **用户原话：** "Proceed record"（2026-11-19T04:54:30+00:00，应用记录时间）。
- **范围：** 对这一行写 skillformer_user_decision_v1 记录（matter q1c_stop_proceed，decision PROCEED_TO_STAGE2），绑定它当前的历史 SHA；这一行如实保留为超时停止，不重跑，不改上限。只解除 Q2 准备的 Q1c 门；Q2a 仍需各自的复审和批准。不改合同、假设或已登记的锁。
- **记录已写：** E_B3/Q1C_PROCEED_q1c_r_f_1e4_1003.json（SHA-256 681e0aa9d03dd15020ac6031e4e9d73d54418783514e5e3c9bf69d07e9736e63；历史 761090ce…）。冻结的 prepare_step2_v2c Q1c 门用它通过；不带它时拒绝（已核对）。

## 2026-11-19 — 用户决定：nuPlan 公开骨干复核（AutoBot-Ego）选最小方案、确证性复核（科研，用户本人决定）
- **依据：** 修订请求草案 V3（runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/PUBLIC_BACKBONE_20261118_V1/AMENDMENT_REQUEST_20261118_PUBLIC_BACKBONE_DRAFT_V3.md，SHA-256 7ffd74c9ec7e20aadab1e5d0df736818e3b92bfe1dad845d5c47811727abf3b2，独立复审 PASS）。
- **用户原话：** "我选最小方案和确证性复核。"（2026-11-19T05:07:27+00:00，应用记录时间）。
- **含义（按 V3 原文）：** 单 codec，3 q × 2 主 head × 3 seed，共 18 条全长主比较，另设事前登记的有界 V0 选参；证据地位为确证性复核，是范围更窄的另立检验（单 codec、事前选定流程下的符号反转），不代替主线 r2 的 C1/C2 判定，复用同一 B 也不构成独立数据复制。结论范围是"换成 AutoBot-Ego 及其输入投影时"的复现。
- **尚未发生、各自另走门禁：** 真实 D0/V0 小样本实测（另行批准）；更新预算、选参候选、checkpoint 规则、方向与检验家族、缺项判定等在同一正式 B 首次读取前写成登记文本并冻结，经复审和用户确认；正式训练逐批批准；B 开锁按现行规则。本决定不改合同核心文本、不改已登记假设，也不授权任何服务器动作。MTR 构建继续暂停；PlanTF 与跨数据集为另案。

## 2026-11-19 — 用户决定：批次 E 及后续 U 长度运行的单条上限从 36,000 秒提到 18 小时（资源，用户本人决定；修订文本待起草）
- **起因：** b3 的 q1c_r_f_1e4_1003 在共享 GPU 拥挤下约 1.28 秒/步，按 36,000 秒上限在 26,880 / 38,400 步处超时（E_B3/Q1C_RESULTS_SUMMARY_V1.md）。正式网格缺任一必需作业都会挡住 limited_support。
- **问题：** 在 Q2a 前如何处理超时风险（选项：起草上限修订 / 保持 10 小时）。
- **用户原话：** "起草修订上限，提到18小时吧"（2026-11-19T05:53:22+00:00，应用记录时间）。
- **范围：** 起草修订 v6.4（单条上限 64,800 秒，作用于 U = 38,400 步的行），依据只有计时数据与覆盖，不看任何 V0、m、g、G 值。修订文本、派生执行链、复审与冻结各走门禁；文本须用户确认后生效。在此之前现行 36,000 秒规则不变，Q2a 不生成。
- **文本确认（用户原话）：** "确认 v6.4 e4c19638e528"（2026-11-19T06:04:01+00:00，应用记录时间）。确认的是 runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/AMENDMENT_V64_E_RUNCAP_DRAFT_V2.md（SHA-256 e4c19638e528c9c02d7b4c923705caeb5015265f41f1aec309efc60d92b37440）；文本复审 PASS：CODEX_REVIEW_ATTEMPT61，V2 只按非阻断第 1–3 条改措辞。修订 v6.4 自此生效；实现（派生链与新 prepare）另走设计、代码复审与冻结，在此之前不生成任何 64,800 秒的批次。

## 2026-11-19 — 包 2j（v6.4 上限，链 s2ej）冻结（工程，用户批准）
- **内容：** 按已确认的 v6.4（e4c19638…）从冻结的链 s2ei 和 prepare v2c 派生出链 s2ej 和 prepare v2d。功能改动只有上限规则和配置格式：38,400 步的非 E-det 批次每次运行必须正好 64,800 秒并引用 v6.4 文本；E-det 和其他批次仍最多 21,600 秒、不带引用；旧格式配置被拒。
- **复审与测试：** 设计复审 PASS：CODEX_REVIEW_ATTEMPT64（V3）；代码复审 PASS：CODEX_REVIEW_ATTEMPT65，按其非阻断第 2、4 条改了自查文档两处（改前副本 P2J_PRE_EDIT_CR1/）。241 测试 t241p2j1（5 个套件通过，截止时间套件因测试代码一处读错异常字段报错）和 t241p2j2（改正后 6/6 通过）；本地 walk j2w2 通过。
- **冻结（用户原话）：** "Approve freeze"（2026-11-19T07:24:09+00:00，应用记录时间）。冻结清单 runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/P2J_FROZEN_SHAS_20261119.txt（29 个文件，已核对；清单 SHA-256 378a8e70…）。common v26j 131c629a…，prepare v2d 1ad90ae2…。
- **仍未授权：** 任何 Q2a 批次的生成和运行都要先完成 Edet_Qa（COMPLETE_VALID），并各自走探测、Codex 逐动作复审和批准。8 行批次的到期时间须落在约 18 小时的区间内（P2J_SELF_CHECK_V1.md 第 6 节）。

## 2026-11-20 — 用户命令：b6（Q2a 第一批）在第 2 次运行完成后停下，让出服务器资源（资源，用户本人决定）
- **起因：** 用户："现在主线那边需要该服务器的很多资源，所以我觉得，run2跑完后就停下，让出资源"。
- **说明：** 已冻结的链 s2ej 没有暂停或停止动作。第 2 次运行结束后，调度器几秒内就会自动开始第 3 次。Claude 说明了选项（继续跑；新建并复审一个停止工具；直接手动停止，不推荐）。
- **用户原话（命令）：** "I need you to stop after the run2 finished. this is my order."（2026-11-20T10:42:47+00:00，应用记录时间）。
- **执行：** 在 241 上启动一个只针对 b6 自身进程的监视脚本 runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/E_B6/STOP_AFTER_RUN2/stop_b6_after_run2.sh（SHA-256 a3d54af3…，PID 710752，2026-11-20T10:42:14Z 启动）。
  - 它只停 b6 中 --index ≥ 2 的 run-one 及其子进程，并且这些进程必须带有 b6 的标记；第 2 次运行、调度器和其他任何进程都不碰。
  - 预期：第 3 次运行一开始（训练前）就被停下，调度器把它判为失败并暂停整批，第 4–8 行记为 NOT_STARTED_PAUSED，照常写出批次结果，之后的读回和 C7 不受影响。
  - 第 3 次运行会记为一次被停下的尝试，以后重跑需要用户裁定。
- **门禁说明：** 这次服务器动作没有走 Codex 逐动作复审（链里没有对应动作，时间上也来不及在第 2 次运行结束前复审），按用户的明确命令执行；只读预检确认了进程识别和标记。
