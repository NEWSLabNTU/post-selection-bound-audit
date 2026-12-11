# AMENDMENT_REQUEST：run02 后的待决定事项

科学合同：`SF-OBS-BOUNDARY-20261026-v1`。本次本地处理完成，执行权限上锁。审计事实依据：`history_audit/run02/AUDIT_REPORT_20261028_212000.md`；本次仅更新A6处理建议。本文件是提议与披露，不是执行授权；角色 run03 未冻结，正式 S1–S9 仍锁定。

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

## A8：G1公共总体与B目标读取的时序澄清（新增文档提案，待复审及用户决定）

**发现：** [预注册common_population条款](D:/Codex/Skillformer/aris-handoff/config/preregistration.json:368)的P_C1包含B目标有效性，要求实际记录清单在任何比较前冻结；[B开放条款](D:/Codex/Skillformer/aris-handoff/config/preregistration.json:677)又要求用户签署freeze_record后才能提取Y_B。[计划G1](D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_PLAN.md:78)写common population已冻结，但没有完整说明规则/候选身份与最终实际有效集分两步冻结。它们需要明确执行时序，不能靠提前读取B目标补齐清单。

**仅提议，不生效：** G1前冻结共同有效集的生成规则和候选身份；在获准开放后，严格按该固定规则生成实际有效集，并在任何结果比较前锁定记录清单。不能用误差大小改规则或选择记录，也不能为了清单完整在G1前读Y_B。需要在冻结评审中澄清并由用户决定；本轮不改合同、预注册、校验器或权限。

S7另有独立时序：[合同第8节](D:/Codex/Skillformer/aris-handoff/idea-stage/docs/research_contract.md:102)要求预测与投影产物冻结后才读Y评分，而正式S7在G1之后。应把G1签署、后续模型预测/投影产物冻结、目标读取/评分分开；签署G1不等于已经冻结全部正式S7产物。后续实现及确切授权顺序也须纳入评审。完整S7研究结果不是G1前的既成前提。

本项只是一项流程澄清提案，尚未正式复审或获批，不构成新增源读取或任何实验授权。见本轮 [G1未满足条件清单](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_READINESS_GAP_REPORT_20261028_215002.md) R15/R16。

## 当前状态与后续门槛

A6已按用户本轮决定接受局限、现在不追查，可凭新决定重启最小读取草案。A7暂不修复。角色和正式实验保持锁定；本轮仅形成G1条件文档，不执行读取、代码、测试、校验器、训练、评分或冻结步骤。

原A6建议及历史版本保留；本次决定不修改冻结科学合同、预注册科学规则、历史分级或已保存的审计结果。
