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

## 2026-11-07 — Raw 数值稳定性候选，待决定

状态 **PROPOSED**。本条不授权修改预注册、训练或重跑。依据为 `POST_20261107_RAW_REPLAY_DIAG_V1/RAW_REPLAY_SOURCE_CONSISTENCY_AUDIT_V1.md`，以及同目录 Claude 诊断 SHA-256 `8d8b93937c34c8474d093445adb721350449f8d1b8e6906c539dabdf69f61dfa`。

原版与 native 的第一层 roadgraph attention 都直接接收未标准化的 ego 局部米制坐标和无量纲序号，LayerNorm 在注意力之后。可训练 Fourier 频率和 dropout 的位置及比例也与捕获源码一致。已回传的 train/eval 日志中，逐批 roadgraph 最大绝对 logit 的中位数分别为 43,978.15 和 43,953.09。发散未复现，CUDA 精度对照未通过健康门禁，现有证据无法确认失稳机制。

- 如考虑按特征缩放、输入/频率裁剪、roadgraph 前置归一化或修改 Fourier 初始化和 dropout，逐项作为模型或输入协议变更审查。
- 如考虑调整 OneCycle 峰值或形状、batch、内部矩阵精度，或改变非有限步的终止处理，逐项作为训练协议变更审查。原版配置只作对照，现登记值继续适用。

任何候选实施前均须单独确定方案、评估和停止规则并获用户批准。保留原失败证据。诊断结果不参与 U，也不解锁 output_only。
