# CL807（r4，取代未发出的 r1、r2、r3）：Wayformer 噪声对照与 B10 同步置换门的生产代码、无标签门与演练（按已登记的修订 04；止于长跑启动前）

Tier 2 - 写错的代价是三颗 Wayformer 的噪声对照前向（两版合计约 1.5 亿次）建在错的输入、错的版本身份或不能失败的门上，或在读标签前封存了错的预测；恢复途径是本派发只到门、演练与启动前材料为止，长跑另行放行。不读任何标签。
Action: run [cl286_noise_controls_execution/stageB/code/cl286_forward.py]
写于 2026-11-30 20:37，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交付 `REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md` 的 CL788 执行会话 [C02]。依据的审查与核对：Codex 审查 [C40]、审查方核对记录 [C41]、Codex 确认审查 [C58]、确认轮核对记录 [C59]、负责人裁定 [C60]。

## 审查方的错（r2、r3 未发出，r4 替代它们）

- r2 第 1 节第 6 项说“只换常数不够的只有四处”。不全：还漏了 K 门对 N2 的位置期望、R 与 S 两版在输出、续跑、K 标记和封存中的版本身份、Wayformer 动作引擎与输入摘要的契约、门本身对分析与打分代码的依赖。r3 第 1、2 节已补。
- r2 第 23 行要求全部门在任何正幅前向前通过，第 38 行又在四窗上跑正幅 [C04][C05]；r3 把演练回执与生产回执分开（第 2.3 节）。
- r2 没写定窗序号用哪种 window_id；r3 第 1.1 节第 3 项写定，并加一项与已登记份额逐窗对账的门（第 2.1 节第 10 项）。
- r2 把第七闸构造部分整块推到真值阶段；r3 改为现在做其中依赖已存在的两个子项，其余子项的位置见第 2.2 节。
- r3 第 2.1 节第 10 项把逐窗对账写成“窗序号错一位、抽取次序改变……必须失败”。说过头了：计数是逐抽指示量之和，同一槽内的向量互换、两个计数都为 0 的窗互换、遇到逆序就返回任意另一种顺序的错误排序器，都能让计数不变。r4 把它降为对账，正确性由 U、T 和直接的窗号映射核对承担。
- r3 第 2.1 节第 2 项对 R 只核了四字段的构造，丢了规格要求的“模型消费的字段在适配器传参处检查”（含地图、地图掩码、目标索引）；r4 补回，两版都核。
- r3 第 2.1 节第 7 项要用打分函数本身核“并列取最低模态”和“掩码为假不可评分”，但该函数收到的是已选好的 Top-1 和已投影的真值，两样都不做 [C70][C65][C63]；r4 把这两项绑到生产代码里真正做这两件事的位置。第 7 项的选择函数夹具写成 L ≥ 32，L = 32 时“外侧”的抽次不存在；r4 改为 L > 32。
- r3 第 2.1 节第 8 项只凭“零幅两版相同”就让一次 R 覆盖两版；规格要求共用一遍时要有后段路径相同的证据；r4 补回。

## 0 服务的论文句子与范围

Wayformer 的噪声对照（N1、N1b、N2；修订 04 第 3 节：主读数 S，次要读数 R）与 AutoBot 并列写“收益空间对输入扰动是否稳定”。本派发保证进入前向的输入、它们的身份与各门在性质为假时必然失败。

做：(1) 建 Wayformer 绑定版 CL286 生产代码（前向、门、GPU 阶段、R 调查）并加 S 版；(2) 建 B10 同步置换门与全账本名次检查；(3) 在 20261006 的正式账本与末轮 checkpoint 上跑完第 2 节的无标签门；(4) 按第 3 节演练；(5) 交第 4 节材料。

不做：三颗全量正幅前向；正式封存；任何标签或真值读取；Wayformer 分析读数、CL152、CL168 的绑定版（真值阶段另行派发）。20261007、20261008 的门在各自正式账本经审查方接受后用同一份代码跑（第 2.3 节），不在本次交付内。

可用子代理与工作流：子代理的结论不直接进交付，每一点由保存的脚本重算并列出观测值与期望值；交付附子代理工具调用的范围记录（次数、工具、点名路径外的调用）；子代理同样受核对纪律第 13 条与服务器安全约束。

## 1 必须保持的科学约束

### 1.1 底本与允许的替换

1. 底本是冻结的 CL286 第二阶段代码 [C07]–[C12]，规格 [C13][C14]。允许改动的是计划第 136 行列的模型专用项 [C03]，作为披露的模型替换，不改其余计算。交付附与底本的逐文件差异表，每一处标明对应计划第 136 行哪一项或本节哪一条 [N02]。
2. 明确的替换：
   - 槽：32 槽（含目标），31 个非目标槽 [C15]。N1 每窗 31L 行、31L 个角；N1b 每窗 31L 行、每行 31 个方向、按抽次为主序消费角 [C16]；N2 每窗 k+L 个角、1+k+kL 个动作，L=0 时 k 取实际占用数 [C17][N02]。
   - 动作引擎、装批与模型入口换成 Wayformer 正式账本实际使用的那套：动作构造 [C18][C19]、窗内装批与输入摘要 [C20][C21]、模型解析 [C22]、适配器 [C23]；20261006 正式头记录的代码摘要就是这套 wfledger 包 [C24]。适配器收一个字段字典、返回轨迹、概率、Top-1 三个数组并在内部做一次 softmax [C25]，与底本的五参数、两数组调用不同；这是调用约定的替换，不是计算的改动 [N02]。
   - 装批：该颗正式头的 formal 批（窗内 128 一组、实际尾批、不跨窗、无陪同行）[C26]。存储：N1/N1b 按规格存 xy30 与六模态概率、int16 Top-1；N2 按该颗正式头的 store [C15][N02]。
   - 计数与身份：AutoBot 的路径、头与模型摘要、写死的总数（例如底本门里的 2455、1445、647360 [C27]）全部换成 Wayformer 的值，由脚本从 Wayformer 正式账本与缓存数出并写进门记录，不手抄 [N02]。模态数、预测时长、打分帧截止与槽数无关，不改。
3. **窗序号**：w 是该窗在 Wayformer 正式账本全部 2,915 个评估窗的 `window_id`（键的摘要）按 UTF-8 字节序排列中的位置，从零开始，三颗相同 [C28][C29]。修订 04 第 4 节登记的份额就是按这个编号算的 [C30][C31]。
4. 不变：随机流 PCG64/SeedSequence[20261117, 实验号, 幅度序号, w]、实验号 1/3/2、幅度、抽取次序、平移规则（只改有效历史 xy、`obj_trajs_pos` xy、`obj_trajs_last_pos` xy，float64 计算后转回源 dtype）、零幅不加任何值、动作身份、并列与弃权、各门容差与失败分支 [C32][C33][N02]。

### 1.2 两版输入（修订 04 第 3 节）

R 是第 1.1 节生成的登记输入。S 是 R 按修订 04 第 3 节第 1 项重排：非目标槽按原生距离升序（原生写入器的距离函数、存储精度、锚帧坐标）；锚帧无效的对象排在有效对象之后；等距与无效对象保持在 R 中的次序；空槽最后；每槽字段一起移动；目标、地图、地图掩码、目标索引不变；不增删对象 [C34]。N2 的每个动作先由 Wayformer 动作引擎在平移后的源数组上构造 R（删除压紧、替换写入末槽），再对该动作输入做 S；动作键保持原槽号 o 的对象与候选 i [C35]。两版共用每个随机向量、抽取次序与向量分配。

### 1.3 版本身份

R 与 S 是两份逻辑产物：每颗 × N1 四幅、N1b 四幅、N2 两幅 × 两版 = 每颗 20 份、三颗 60 份 [C36]。版本写进每份的头、分片侧信息、索引行、续跑判定、K 标记与封存清单；同一目录不得混写两版，头不同则停（底本的头比对就是这样停的 [C37]）[N02]。两版共用物理输出只限修订 04 第 3 节第 7 项：该批每一行两版输入的摘要逐行相同，逐批记录 [C38]；动作数、排序后距离摘要或预测相同都不算 [N02]。

### 1.4 不读标签

不打开任何 truth、label、sealed、held-out、confirmation、access-log 路径，不读未来字段。为取输入打开开发集 H5 时按“构建，不是读取”记日志。不改任何冻结文件、已交付文件与正式账本。

### 1.5 不扰动在跑的作业

142 上的训练与证书账本继续，中位步时升幅不超过 10%；演练只用不与证书同卡同时的 GPU 时段，由你按当时状态安排并记录。先 `nvidia-smi`。

## 2 门与验收性质（每条：性质；保护什么；一个必须失败的情形）

### 2.1 本派发内必须在 20261006 上全部通过的门

1. **P 零幅输入。** 两种搜索方法、两版，每个零幅抽取的四个字段按 dtype、shape、C 顺序字节等于缓存 S0（含有符号零）。保护规格第 4 节 P。必须失败：任一字段某一位被改 [N02]。
2. **T 正幅输入。** (a) R：每个正幅 N1/N1b 抽取与每个 N2 动作的四个字段等于独立参照（从对象 ID→原始四字段表取行、自算 float64 加法、独立做删除压紧与末槽替换），其余位置逐字节不变；(b) 适配器边界：两版的每个正幅行，实际送入适配器的智能体张量、有效位、地图、地图掩码与目标索引，分别等于独立参照的四字段与本窗缓存的地图、地图掩码、目标索引 0 [C61][C62]；(c) S：在适配器边界实际成批送入的 S，等于独立实现对同一 R 做第 1.2 节稳定排序的结果，S 每个位置上的对象按身份与 R 中同一对象逐字节相同；(d) 每窗首尾，生产所持 S0 的 ID、四字段与地图按 Wayformer 输入摘要函数重算，等于该颗正式账本 S0 动作记录的输入摘要 [C21]。参照与生产代码不互调。保护：适配器只把 `obj_trajs`、`obj_trajs_mask` 与地图送入模型 [C39]，pos 与 last_pos 的错误在预测里看不到，所以四个字段都要比。必须失败：last_pos 一位改动；R 版送入上一窗的地图或旧的有效位；S 按逆序或不稳定排序；独立排序与生产排序共用同一函数 [N02]。
3. **U 随机向量。** 独立实例化 RNG，按实验号、幅度序号、w、抽取次序重算每个实际向量与对象身份，float64 位串逐一相同；N2 每对象一次、跨动作复用。必须失败：w 用另一种 window_id 排序 [N02]。
4. **K 往返（两版）。** 从元数据独立枚举全部计划键与互不相同的标记，标记随真实输入行经生产装批、预测赋行、写盘、读回，比对“存储键→标记”。要求：标记含种子、方法、幅度与版本；N2 的 S 期望标记顺序由独立实现从 R 的动作后 ID 表与锚帧距离自行排序得到，不取生产给出的顺序；标记不改锚帧坐标与有效位；32 槽全宽；N1/N1b 的标记在目标行、按原抽次 q 键控，不按排序后的槽号重新键控；含后续批与不满尾批。必须失败：两个对象距离名次互换时 S 标记不随之换位；R 份额放进 S 目录 [N02]。
5. **32/992 前缀。** K 的前缀检查调用的选择函数，就是日后 Wayformer 读数器导入的那一份字节：用底本的 `aligned_mask`（对 k 是通用式，k=31 时 N1b 前缀为 992 [C42][C43]），按摘要绑定，真值阶段的读数器原样导入。必须失败：读数器仍用 448 [N02]。
6. **第七闸的伪真值部分。** 对 20261006 正式账本逐窗，以 S0 的 Top-1 模态前 30 帧 xy 为伪真值、30 帧全真掩码，送入 Wayformer 打分函数 [C44]；每窗可评分、S0 的 Top-1 ADE 为 0、全部动作的 Top-1 收益 ≤ 0。真值阶段的打分若换实现，此门重跑 [N02]。
7. **第七闸构造部分中依赖已存在的两个子项。** (a) 打分路径：在 32 槽的合成窗与合成真值上，经生产代码里各自负责的位置核：最大概率并列时 Top-1 取最低模态，由适配器的 Top-1 选取与校验处核 [C63][C64]；30 帧掩码有一位为假则该窗不可评分，由读真值处与逐窗打分循环核 [C65][C66]；打分函数对动作给出 Top-1 原生误差 4 m 时 +3000 与 −1000 mm 的收益、第 30 帧以后改坐标评分不变（底本同名子项 [C45]）；(b) 选择函数：31 槽、L > 32 的合成窗上，N1 抽次 31 在内、32 在外，N1b 抽次 991 在内、992 在外，峰值分别放在内外两侧（底本同名子项是 14 槽版 [C46]）。必须失败：全零打分器；并列时取了第二个最大模态；掩码有假帧的窗被评分；选择函数仍取 448 [N02]。
8. **R 零幅（全批）。** 按规格第 4 节 R：每行六模态 60 帧 xy 与同种子同窗正式 S0 比，>1e−4 m 须查明，>1e−3 m 或 Top-1 不同即失败；概率差照报。R 门在一版上跑一遍即覆盖两版，前提是两条：零幅输入两版逐位相同（第 9 项），以及调用链证据表明版本只进入上游输入构造与命名、元数据，装批、适配器调用、输出行映射与裁剪、写盘与读回都走同一份代码（规格对 N1/N1b 共用一遍的同一要求 [C67]）；拿不出证据的，在另一版的路径上也跑 R [N02]。
9. **零幅 S=R。** 全部零幅输入两版逐位相同；不同即完整性失败 [C57]。
10. **与已登记份额逐窗对账，并直接核窗号。** (a) 生产代码的窗号映射（window_id → w）逐窗等于已登记逐窗表的 `window_index` 列 [C30][C31][C47]；(b) 生产代码在 T 门遍历中逐窗、逐方法、逐幅度数出“S 与 R 不同”的正幅输入数，等于该表的 `rank_violations` 列；该列的判定是相邻严格大于、锚帧无效记 1e10、只看占用槽 [C48]，与第 1.2 节的 S 定义等价。(b) 是对账，不证明向量与排序逐行正确：同一槽内向量互换、两个计数都为 0 的窗互换、遇到逆序就返回另一种顺序的错误排序器都能让计数不变；逐行正确由第 3 项 U、第 2 项 T 承担。必须失败：(a) 任意两窗的 w 互换；(b) S 构造器原样返回 R（在有违反的窗上计数变为 0）[N02]。
11. **V 零幅 N2 完整账本。** 每窗每动作与正式账本语义相等：动作键、输入摘要、批切分、轨迹、概率与 Top-1 逐位相同；噪声产物可另带声明过的版本与来源元数据。必须失败：某动作的批偏移错一位；pos 或 last_pos 一位改动 [N02]。
12. **B10 同步置换门与执行见证。** 照修订 04 第 2 节第 1–3 项 [C49]：对象、四个登记顺序 [C50]、隔离副本上的位置参数按同一顺序重排且 0、1 号与空槽索引不动 [C51]、判据、见证 (a)(b)(c)、恒等顺序记为无信息、无信息检查点即 hold。必须失败：同步臂送入原生张量；副本参数未按顺序取 [N02]。
13. **全账本名次检查。** 照修订 04 第 2 节第 5 项：正式账本每个输入，由缓存重建后其输入摘要等于账本记录值，再核名次；核的是完整的计划动作集合，不只是返回的记录。必须失败：严格逆序的一对有效对象、无效在有效之前、空槽在占用槽之前 [N02]。

### 2.2 第七闸构造部分的其余子项

CL168 迁移规则、S/R 两版与 T′、S′ 的比值与 NA 规则、判读规则这些子项，依赖尚不存在的 Wayformer 分析、CL152、CL168 绑定版（底本 CL168 写死 K=14 [C52]），本派发不建。第七闸在这些子项通过前记“未通过”，不写“全部门通过”。它们必须在噪声代码冻结与任何噪声真值读取前通过 [C53]。长跑能否在它们通过前开始，由长跑放行另定。 底本构造部分里的抽次打分与逐窗化简案例（交替收益、P、有符号均值、最坏损失、L=0 零延拓）消费的是分析函数，也列入这批待过的子项 [C68]。

### 2.3 回执范围与顺序

- 每份门回执写明范围：演练或生产、种子、窗集与其摘要。生产放行只认该颗的全量回执；演练回执不能用于放行 [N02]。
- 20261007、20261008 的门在各自正式账本经审查方接受后，用摘要相同的代码跑；跨种子身份核对（三颗窗集、动作身份、S0 输入摘要相同）在三份账本齐后、封存前做 [N02]。
- B10 与全账本名次检查在每颗开发标签读取前完成 [C54]；它们不挡噪声前向。
- 负责人 20:26 裁定第 2.2 节的子项“在噪声代码冻结前、任何噪声真值读取前通过”[C60]，没有给 GPU 工作设条件；本派发的真实 GPU 演练（第 3 节）与日后的长跑都在此裁定下进行。这是相对规格第 62–64 行阶段次序的偏离，本派发与长跑放行都写明 [C69]。
- 规格把跨种子核对放在 GPU 前；若某颗在三份正式账本齐之前开始正幅生产，该颗的放行记录写明这一次序变化，跨种子核对仍在封存前完成 [N02]。

## 3 演练（真实顺序、限定范围）

1. 在 20261006 末轮 checkpoint 上，用将来全量的同一父进程、同一子进程结构、同一回执核验与清单工作者，在独立的演练目的地运行。演练清单事先绑定摘要：补充 05 的四个演练窗 [C55]，加覆盖下列分支的无标签窗或夹具：L=0（搜索跳过、N2 只有原生与删除）、未满槽与空槽、B10 无信息顺序、已提交某一版后的续跑。
2. 正幅前，父进程核门回执；演练两种拒绝：缺一份必需回执、缺一版。
3. 正幅：N1、N1b 各取一个登记幅度，N2 取 0.1 m，两版都前向写盘；走登记的幅度序号路径。
4. 演练封存：按演练清单核确切的文件集合，对实际头、索引与分片逐文件取摘要；正式封存由生产自己推出完整清单，演练回执不能满足它。
5. B10 同步置换门与名次检查按第 2.3 节在工作流中的位置演练一次。
6. 报两版各自实测吞吐（动作/秒）与磁盘用量，据此估计三颗全量的 GPU 小时与磁盘需求（标为估计）。

## 4 交付（验收计划由你写）

- `REPORT_CL807_<日期>.md`：第 2 节每条性质的结果与覆盖数；与底本的差异表；演练结果；全量代价估计；与证书账本、第三颗训练的排期建议。
- 验收计划：第 2 节每条性质一行（检查脚本路径与 SHA-256、期望值及其来源、一个必须通过的例子、一个只改一个字段就必须失败的反例），首次运行前记下摘要；可另加至多三行“未列出的性质”，各写明防止的损失。
- 启动前材料：步骤走查（每一步的输入、来源、代码、是否冻结，按真实父子进程顺序）、证据清单、正式启动入口的命令与绑定。
- 全部过提交检查。交付后停下。

## 5 自修与停下

- 环境、路径、传输、提交检查拒收自己的文件等工程问题，按常设授权自修并事后记录 [C56]。
- 停下来问：任何门在真实输入上不通过；需要第 1.1 节以外的计算改动；修订 04 某条在代码里无法照字面实现；冻结底本与规格互相矛盾；第 2.1 节第 10 项对不上；吞吐或磁盘估计显示全量无法在 10% 护栏内排进。不得修改检查让它通过；不理解某条时停下问，不猜。

## 6 核对纪律

核对纪律 v4 原文适用 [C01]。

```claims
N02 | nocode | 对执行方要建的代码的性质要求或替换清单，不是对现有代码行为的断言
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md | 3c9453a2b0c11964a3350eee18799b6a470f93789151ba4209dd1b10805fa05f
C03 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 136 | contains "record this binding as a disclosed model substitution that changes no computation other than the listed constants"
C04 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r2.md | 23 | contains "门（全部在任何正幅 GPU 前向之前通过）"
C05 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r2.md | 38 | contains "N1、N1b 每种各取一个正幅、N2 取 0.1 m，两版都前向并写盘"
C07 | exec | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C08 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 8c8892bdd0a1dea06bff8d487fb1783376f41fcc552763f14abeccbd77bcd535
C09 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_gpu.py | 728a5ff4ff484a9db9321e710b6c978e68ad78f1f5065b0d95504469ed781e2e
C10 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_constructed.py | 4bce4301396bd8fa97f7f4957c21142c98af8796b872c3476fbdd8ffdd9af0f6
C11 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_rinv.py | bf75c99affa9febe2b9f10022b2f86daa3295523cd20532fecc9bc48b26b78a7
C12 | sha | T5\cl286_noise_controls_execution\stageB\code\tests\cl286_reference.py | cde91487e0b1e48f22e5c06c1a569a9fe005e84bc4432d570576636559da7c69
C13 | sha | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7
C14 | sha | T5\cl286_noise_controls_execution\SUPPLEMENT_01_SPEC_CL286_v0_3.md | 6092513594e001515dc0bb03710d27e150a491e5bee7b6973c0eaf7db34c197b
C15 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_header.json | 147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b
C16 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 70 | contains "return k * Lw * k"
C17 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 76 | contains "*(Action('R', o, i) for o in range(1, occupied + 1) for i in range(len(candidates))),"
C18 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C19 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 171 | contains "def build_action(window, action):"
C20 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r3.py | cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6
C21 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 200 | contains "return digest(canonical((ids, array_sha(arrays), map_sha or array_sha(window.maps))))"
C22 | sha | T5\cl788_wayformer_ledger_stage_b\code\model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C23 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C24 | output | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_header.json | regex "code_sha256":"2225b8a1572fc896b643461e9fb0079af2be46f25873dc6de5f194972e2fcac2" | exactly 1
C25 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 119 | contains "probability = torch.softmax(logits, dim=-1).to(torch.float32).cpu().numpy()"
C26 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 11 | contains "PACKINGS = {'formal': 128, 'certificate': 1}"
C27 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 556 | contains "'replaceable': 2455, 'L_ge_32': 1445, 'aligned_rows_per_method': 647360"
C28 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 272 | contains "窗序号按全部评估 window_id 的 UTF-8 字节序从零编号"
C29 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 38 | contains "return digest(canonical(self.key))"
C30 | line | T5\cl788_wayformer_ledger_stage_b\code\rank_rates_s06.py | 118 | contains "return sorted(index_rows, key=lambda row: row['window_id'].encode('utf-8'))"
C31 | line | T5\cl788_wayformer_ledger_stage_b\code\rank_rates_s06.py | 338 | contains "for w_idx, row in enumerate(rows):"
C32 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "只平移指定对象有效历史 xy"
C33 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 79 | contains "rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([ROOT_SEED, int(exp), int(a_idx), int(w_idx)])))"
C34 | line | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 27 | contains "agents at equal distance in the stored precision, and agents invalid at the anchor frame, keep their order in R(x); empty slots last"
C35 | line | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 31 | contains "An N2 action keeps its registered key: the agent at original slot o and candidate i; its S input is S applied to its R input."
C36 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 33 | contains "AMPS = {'N1': (0.1, 0.3, 1.0, 3.0), 'N1b': (0.1, 0.3, 1.0, 3.0), 'N2': (0.01, 0.1)}"
C37 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 198 | contains "raise Stop('%s holds another header; a changed binding needs a new directory' % out_dir)"
C38 | line | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 33 | contains "for a batch whose inputs are identical bit for bit, and for no other batch"
C39 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 77 | contains "dtypes = {'obj_trajs': torch.float32, 'obj_trajs_mask': torch.bool,"
C40 | sha | T5\cl807_wayformer_noise_production\REVIEW_CL807_CODEX.md | 982296c73ce095921813b4bd51bb1cdff177d4972aa3801dcdac3d4aaebad30a
C41 | sha | T5\cl807_wayformer_noise_production\GATE_CL807_CODEX_REVIEW.md | b6c2d12fc6b41cd291cf1d36ab685783041ace8493978a11b94d31963f2fbe69
C42 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_analysis.py | 8a00ab88a597e56070fd8f02c295dab4fa679c8e4ad84421893f072b7856eb8b
C43 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_analysis.py | 54 | contains "return q < k * n"
C44 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | a6bc9aa3adb6c30304396de6aa97e1eab4e48bd4ab55a08a3e77aecdd4ab8e12
C45 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_constructed.py | 80 | contains "C.eq('D of R(1,0): 4000 - 1000', rows[3]['D_mm'], 3000.0)"
C46 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_constructed.py | 113 | contains "k, Lw = 14, 40"
C47 | sha | T5\cl788_wayformer_ledger_stage_b\records\s06_rank_rates_01\RANK_RATES_BY_WINDOW.csv | b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c
C48 | line | T5\cl788_wayformer_ledger_stage_b\code\rank_rates_s06.py | 171 | contains "return (distance[..., :-1] > distance[..., 1:]).any(axis=-1)"
C49 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C50 | line | T5\cl788_wayformer_ledger_stage_b\code\prechecks_r2.py | 94 | contains "return [occ[::-1], *[list(map(int, rng.permutation(occ))) for _ in range(3)]]"
C51 | line | T5\cl788_wayformer_ledger_stage_b\code\diagnostic_i2_r5.py | 20 | contains "Keep both representations of ego fixed"
C52 | line | T5\cl168_cross_seed_s2_s3\cl168_cross.py | 46 | contains "K = 14"
C53 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "冻结代码前 P/T/U/K/R/V、构造轨迹及伪真值须通过"
C54 | line | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 20 | contains "before its development label access"
C55 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPPLEMENT_05_20261130.md | ea4136c58a459ed9105b26bcd645ffdb9f8e4c57e2420cfb102106f3ef4482f5
C56 | sha | T5\cl788_wayformer_ledger_stage_b\GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C57 | line | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 32 | contains "At zero amplitude S equals R bit for bit for every input"
C58 | sha | T5\cl807_wayformer_noise_production\CONFIRM_CL807_CODEX.md | c538499527f4a8bd7262e4ff058506b49dfdf57efea4e0f81f8be7d58c890ce8
C59 | sha | T5\cl807_wayformer_noise_production\GATE_CL807_CODEX_CONFIRM.md | 9bac4a928bf13386e4ccf09ae9c43ebf3d1f204a08f6905771b329b0f3732441
C60 | sha | T5\cl807_wayformer_noise_production\RULING_CL807_STAGE_ORDER_20261130.md | 625037861e51da730d2958a33ba313732f164ce5eff098b39aa4f12d610fc499
C61 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 68 | contains "模型消费的字段在 adapter 传参处检查"
C62 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 54 | contains "即将交给 adapter 的地图、mask、索引"
C63 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 120 | contains "top1 = np.argmax(probability, axis=1).astype(np.int16)"
C64 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 56 | contains "if not np.array_equal(np.argmax(probability, axis=1), top1):"
C65 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 40 | contains "if not mask[:FRAMES].astype(bool).all():"
C66 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 106 | contains "if gt is None:"
C67 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 76 | contains "须能从调用链排除后段按方法改变行位、批形、格式的分支"
C68 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_constructed.py | 97 | contains "J0, g = AN.score_draws(ES, arr, noise, gt, mask)"
C69 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 63 | contains "上述 CPU 闸通过再开始"
C70 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 71 | contains "trajectory, probability, top1 = prediction"
```
