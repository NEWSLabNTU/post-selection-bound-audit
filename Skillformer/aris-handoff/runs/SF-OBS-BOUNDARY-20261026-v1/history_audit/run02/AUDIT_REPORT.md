# run02 历史审计报告

记录时间：2026-10-28 20:48:14（北京时间）。科学合同 `SF-OBS-BOUNDARY-20261026-v1`；执行合同修订 1 `RUN02_CONTRACT_20261028_201052_r1.md`，SHA-256 `35382b9523704c5f09a431b2549be155b00a7d53bb76f719fd0c733df7847069`。

## 1. 结论与使用边界

**审计结论仍为“不完整”；B 的 91 个候选父日志全部为 E1+U，不能据此冻结角色或解锁正式实验。** 三个 cache 通过有条件认定；C1–C4 复算与原分级逐父日志一致，C5 与合并规定的 606 个父日志、范围外 15 个 E2 名称均核对通过。

U 的剩余来源已缩到主项目树中的一个容器：`mini_training_assets_v1/tests/fixtures/confirmation_panel.json`，有 **99 个唯一无法映射 ID**，候选集仍是全部 606 个父日志。文件名包含 `tests/fixtures` 不能证明它是合成数据，未按名称豁免。U 是未排除的可能暴露，不等于已证实 B 泄漏。

除用户批准的 census 门槛偏离外，整理报告时还发现 **H1 的内嵌 .git 内容读取超出合同表述，未经事先批准**（第 7 节）。因此“各计算门槛 PASS”也不代表全过程范围合规。所有执行权限已锁定；此次没有服务器、GPU、B 原始数据或正式实验操作。

## 2. 顺序、门槛和版本

| 步骤 | 执行与验收 | 读量/时间说明 |
|---|---|---|
| H1′ | 单次退出 0，第 5 节门槛 PASS | 2,094,894,160 B；89.04 s；后发现内嵌 .git 范围偏离 |
| H1b′ | 单次退出 0，PASS | 310,127,451 B；1.748 s |
| H2c-0 | 原门槛 FAIL，立即停止上锁；用户改门槛后用同一结果重验 PASS，未重跑 | 64 DB、14,351,183,872 B |
| H2c | 单次退出 0、stderr 空、64 DB 身份一致、绑定一致；PASS | 实际 rchar 1,392,216,986 B |
| H2c-b | 单次退出 0、stderr 空、64 DB 身份一致、绑定一致；PASS | 实际 rchar 1,211,094,326 B |
| 合成测试 | Windows 17 PASS/0 skipped；WSL 17 PASS/0 skipped | 9.442 s / 1.669 s |
| fresh 复审 045 | 第 1/2 轮 PASS、无阻断；同家族 provisional | 原生路由请求 gpt-6-astra/xhigh，底层身份不可独立验证 |
| H3′、H3b′、merge | 均在复审 PASS 后各执行一次，退出 0、门槛 PASS | 两份 grade 的工具/配置/scan/map/E2 绑定一致 |
| C1–C4 | 冻结 checker 单次退出 0、stderr 空，606 个父日志一致 | 21 个输入均显式绑定哈希 |
| C5 | 分开报告 tok16/tok12，PASS | 不使用顶层混合 mapped |

工具 v2 SHA：`f6e6b32e44f341fe06aebdc035bbe04c05bb25c4f7aa3183e880855fcb68ae09`。主/R2 配置保持 `a8f60e12…` / `8d535d17…`，方案 v9 保持 `9f14f474…`；没有改动。

checker：`check_run02_u_causes_v1.py`，SHA `51b112a38c7541f062c6c3fd492180a6186f5fcb596882d85377d5c690a2bd38`。
测试：`test_check_run02_u_causes_v1.py`，SHA `7aadcc756629ff8b5ecb67df2c11ee351fb8b0dcff5cb50dc45c9de5a0b44acb`。
复审 prompt/response/meta：`.aris/traces/experiment-bridge/2026-10-27_run02/045-run02-u-causes-checker-v1-round1.*`。
复审非阻断项：合成合并表含额外 u_causes 列，但 checker 不读取该列；已静态确认兼容实际 schema，未为此修改冻结文件。该 PASS 只审 checker，不代表重审了 H1 扫描器。

## 3. C1：三个 cache 的条件认定

| 根目录 | 容器 | rows | nested_compressed_pickles:N | C1 |
|---|---|---:|---:|---|
| main | temp_config/ex_list_nuplan_val.pkl | 265 | 265 | 通过，主 cache control=true |
| r2 | config/ex_list_nuplan_train.pkl | 1195 | 1195 | 通过 |
| r2 | config/ex_list_nuplan_val.pkl | 265 | 265 | 通过 |

“完整读完”的实际检查为：该容器无解析失败、无 structural_bound、状态无 ItemBound；每行 ID 通过 lidar_pc 归属 mini；再加 C1 的 rows=N，主 cache 还要求 265 行和 cache_channel.pass。R2 的 checker 字段 main_cache_control_pass=true 表示“不适用主 cache 附加条件”，并不表示 R2 的整套 cache control 通过。

三个容器在本次规则下均认定，主 cache 与 R2 两 cache 的预先预测成立；R2 train 是“同类”，不是“同名”。范围内 mini 父日志为 **37**，全部属于 EXCLUDED；另有 15 个 mini 父日志在 606 范围外。不能把“52 个 mini”误写成范围内 52 个。

主项目树 20 个序号文件被判 cache_mapped；主 cache 顺序复现 pilot，R2 未复现。主 cache 认定后，序号通道的 U 只覆盖 cache 候选集的 37 个 EXCLUDED 父日志。**这依赖方案 12.6 的行顺序假设，不是“B 没有经序号通道的暴露”的证明。** 生成这些序号文件的脚本不在当前代码中，前三次训练又在另一机器，证据局限保留。

## 4. C2–C4：角色、U 原因和容器

| 角色 | 合并等级 | 父日志数 | 带原因 unmapped_id_token 的父日志数 | 带原因 index_cache_candidates 的父日志数 |
|---|---|---:|---:|---:|
| D0 | E1+U | 174 | 174 | 0 |
| V0 | E1+U | 133 | 133 | 0 |
| A | E1+U | 45 | 45 | 0 |
| B | E1+U | 91 | 91 | 0 |
| EXCLUDED | E3+U 137；E1+U 26 | 163 | 163 | 37 |

**各原因有重叠，不能相加。** 联合序号检验 joint_index.u_all=false，没有新增 joint_index 原因。C4 用冻结工具自己的 grade() 重算，主/R2 所有父日志的 U 与原因均一致；C2 合并原因取并集后的 U 与合并表一致。

C3 逐容器清单只有一行：

| 根目录 | 容器 | 无法映射的唯一 (kind,value) 数 | 候选集 |
|---|---|---:|---|
| main | mini_training_assets_v1/tests/fixtures/confirmation_panel.json | 99 | 全部 606 |

完整机器记录为 `checks_c1_c4_v1/unmapped_id_containers.csv` 与 `merged_u_causes.csv`。没有以观察到的结果改写认定规则。

主项目树的角色分级与合并相同。R2：D0/V0/A/B 分别为 E0 174/133/45/91；EXCLUDED 为 E0 126、E2 7、E3 30。每个父日志的证据数分别保留在合并表 evidence_files_main / evidence_files_r2，**不相加成独立证据数**。E2 的 main/r2/labels 三个来源标签都指向同一个旧 E2 文件，并非三份独立证据。

## 5. C5：按编号种类、表分别报告

| 根目录 | 类型 | mapped | unmapped | ambiguous |
|---|---|---:|---:|---:|
| 主项目树 | tok16 | 23820 | 110 | 0 |
| 主项目树 | tok12 | 9 | 13 | 0 |
| R2 | tok16 | 1308 | 0 | 0 |
| R2 | tok12 | 0 | 4 | 0 |

| 表 | main tok16 | main tok12 | R2 tok16 | R2 tok12 |
|---|---:|---:|---:|---:|
| camera | 0 | 0 | 0 | 0 |
| ego_pose | 0 | 0 | 0 | 0 |
| image | 3 | 0 | 0 | 0 |
| lidar | 9 | 0 | 0 | 0 |
| lidar_box | 0 | 0 | 0 | 0 |
| lidar_pc | 7213 | 9 | 1308 | 0 |
| log | 64 | 0 | 0 | 0 |
| scenario_tag | 0 | 0 | 0 | 0 |
| scene | 0 | 0 | 0 | 0 |
| track | 16531 | 0 | 0 | 0 |
| traffic_light_status | 0 | 0 | 0 | 0 |

以上全部来自 status_by_kind / mapped_by_table，不使用顶层 mapped。原始表数字不自动等于唯一编号总数，不能随意跨表、跨类型或跨根目录相加。

仍未映射的 **127 条根目录/编号记录**（main 110 个 tok16、13 个 tok12；R2 4 个 tok12）逐条列在 `UNMAPPED_TOKENS_20261028_204814.csv`。这与 C3 的 99 不矛盾：只有非 self、ID 字段且 resolve 失败的命中才导致 unmapped_id_token。R2 虽有 4 个未映射前缀，C3 没有产生 R2 容器。

## 6. 为什么总审计仍“不完整”

主扫描 8 个 parse_failed、8 个 unexamined_result_files；R2 各 1 个。已核对两类清单在各根内相同，不能重复加总为 18 个不同文件。它们按合同第 5 节只报告、不阻断该步门槛，但必须使报告的总审计结论“不完整”。

| 根目录 | 文件 | 状态 |
|---|---|---|
| main | `nuplan-devkit/.git/index` | binary_raw |
| main | `nuplan-devkit/.git/objects/pack/pack-853bef11d7af8bb34592ad5c6fd43f0c4149248c.idx` | binary_raw |
| main | `nuplan-devkit/.git/objects/pack/pack-853bef11d7af8bb34592ad5c6fd43f0c4149248c.pack` | binary_raw |
| main | `output/wayformer.1/version_0/events.out.tfevents.1783662569.test-B760M-DS3H.327819.0` | binary_raw |
| main | `output/wayformer.skill_only/version_0/events.out.tfevents.1784529975.test-B760M-DS3H.777554.0` | binary_raw |
| main | `output/wayformer.skill_only/version_1/events.out.tfevents.1784539038.test-B760M-DS3H.790471.0` | binary_raw |
| main | `output/wayformer.skill_only/version_2/events.out.tfevents.1784969468.LAPTOP-70AEVA30.37684.0` | binary_raw |
| main | `output/wayformer.skill_only/version_3/events.out.tfevents.1785841526.LAPTOP-70AEVA30.4314.0` | binary_raw |
| r2 | `output/wayformer_test/version_0/events.out.tfevents.1784731812.LAPTOP-70AEVA30.15882.0` | binary_raw |

两根目录均 git_status=ok、unreadable=0、over_cap_files=0；grade 的 structural_bound_files 均为空。主扫描未覆盖外部路径 51 项，R2 7 项，详见扫描输出；本轮未追读外部路径。

工具主 grade、merge 及 checker 的 audit_complete=true，只表示各自已经实现的 controls/C1 条件通过，不覆盖本合同额外规定的全部解析与覆盖条件，**不得当成总审计完整**。R2 grade.audit_complete=false；其 cache_channel、media_channel、pc2 未通过，而既定合并规则只要求 R2 的 git/walk/panel_classifier，三者通过。原输出全部保留，没有改写这些标志。

## 7. 方法与范围偏离

### 7.1 用户明确决定的 H2c-0 门槛偏离

原 census 是 64 个 DB、14,351,183,872 B，超过原 8,192 MiB 上限，因此原 FAIL、停机和上锁记录均保留。用户随后明确决定：db_files=64，db_bytes 只记录，不再与 8,192 MiB 比较，H2c-0 不重跑。这是对方案 **16.3 / 16.6(7)**“超过 8,192 MiB 就停下来、不放宽”的偏离，不能因获得批准而省略披露。

修订理由是文件总大小属于最坏情况比较，不等于映射进程实际 rchar 读量。H2c/H2c-b 仍各限 1,800 s、8,192 MiB，实际分别为 **1,392,216,986 B / 1,211,094,326 B**。Budget 在每个 DB 读完后检查，可能在读完当前 DB 后才发现超限；budget exit 2 或 timeout 都按失败处理，不重试、不放宽。本次两次均在预算内完成。

决定和续跑批准这两条指令文本由**另一个 Claude 会话起草，用户审阅后作为自己的决定发出**。执行依据是用户明确决定。原决定记录 `../AMENDMENT_DECISION_20261028_201052_census_gate.json` 与旁注 `../AMENDMENT_DECISION_20261028_201052_census_gate_USER_CONTEXT_20261028_202857.md` 均保留。

### 7.2 报告阶段发现的 H1 内嵌 .git 读取偏离（未获事先批准）

原合同第 1 节规定 .git 只读配置与路径，不读对象内容；冻结 scan 实现只在 `current == root` 时排除 .git。已有 containers.csv 记录证明内嵌 `nuplan-devkit/.git/index`（174,144 B）、对象包 .idx（162,016 B）和 .pack（4,048,093 B）被普通文件通路读取、计算 SHA 并记为 binary_raw。这至少三项与合同范围表述不一致；详见 `SCOPE_DEVIATION_H1_NESTED_GIT_20261028_204814.json`。

这不是用户的 census 修订所授权的偏离，也不被 checker 复审 PASS 覆盖。发现时所有计算已完成并上锁；只检查既有审计元数据和冻结源码，没有重新读取这些源文件，没有修改工具或重跑。不能报告本轮“全过程严格合规”，也不对相关读缓存/atime 影响作零影响保证。此为原报告发现时的状态；用户随后已决定接受披露、现在不修复、以后重跑再做工具v3（见第11节）。未来v3实现、复审与重跑的具体范围仍需另行明确授权。

### 7.3 保留的旧方法说明

合并沿用已复审 v2，证据数按根记录，不使用旧方案 v1 的相加法；该旧偏离见原 A5 决定。既有设计选择的 mini 来源和另一台训练机器缺少文件证据的局限不被本轮映射消除。科学假设、正式数据角色、训练与测试解锁均未改变。

## 8. 工具局限原文与适用说明

以下为 grade_summary.disclosed_limitations 的共同条目原文，不作改写：

- Raw 8-byte binary tokens are not recognised (13.4).
- Only the index<N> form of a sequence number is recognised in file names (13.4).
- UUID-like path segments may produce U (13.4).
- Tokens in text, raw bytes and unparsed content are not ID fields and never raise U (13.4, 11.2).
- Inside pickles, token-keyed dicts and pandas column or index names are not ID fields and never raise U.
- Numbers written with units inside JSON or CSV strings (for example '0.31m') are not counted as numbers.
- Strict-side false positives: short hex runs read as scientific decimals, a pandas integer index column counted as a metric, and key names containing 'log' treated as ID fields.
- Numbers are never tokens (12.4): digit-only hex runs are always rejected; runs of digits with one 'e' are rejected in a numeric context (after 'digit.', before an exponent, or standalone with a 1-3 digit exponent, which includes a whole JSON, CSV or pickle string or key); after 'digit.', digits plus one letter a-f are rejected. Measured loss of random identifiers (review 036): about 0.073 % of 16-hex tokens and 0.46 % of 12-hex values stored as whole strings or keys, 0.056 % and 0.35 % in paths, 0.141 % of 16-hex chunks in fixed-width or binary storage.
- Hex-looking digits of numbers written in unusual forms (float bits as hex such as '3fd5555555555555', C '%a' floats with a trimmed mantissa, integer literals with a type suffix) can still be read as tokens; Python and numpy never write these forms.
- Inside pickles, an array object stored once under a metadata key and fetched again from the memo under a metric key is not counted as a metric.
- A JSON document that needs more than 20 million walker visits (about 40-85 MB depending on shape; integer pairs under a metadata key reach it near 42 MB) is recorded as unparsed and graded strictly (E3-unparsed when the raw bytes hold IDs); such files, and archives with such a member, are listed in grade_summary.json as structural_bound_files.
- Different tokens of one log are only known to share a parent after the mini map (H2), so a list of them beside a scalar metric stays E2 (aggregate_metric) at scan time.
- Exempt start*/end* key names are recorded digit-masked; a CSV first row read as a header can add data cells to that list.
- The E2 file is produced at Step A after H1; its SHA-256 is recorded in the grade provenance, not pinned in the config.
- Version 2: compressed pickles inside pickles are read up to two levels deep and up to 256 MiB per payload and 2 GiB per file; a larger file is recorded as unparsed and graded strictly.
- Version 2: the mini map reads the token column of lidar_pc, log, track, scene, lidar_box, ego_pose, lidar, camera, image, scenario_tag and traffic_light_status; category tokens are shared by all logs and are not read.
- Version 2: a container listed in mini_proven_if_all_rows_map counts as derived from the mini root only when it was read completely and every row token maps through lidar_pc to a mini parent; otherwise its candidate set stays all parents in scope.
- Inside pickles a key-like string in a list (for example 'ego' at the head of a cache row's agent list) is taken as the nearest key, so the tokens after it are not ID fields and never raise U; mapped ones still raise levels.

补充按 H3_REPORT_NOTES 逐项核对：

- 节点上限条目的“约 40–85 MB”不是可靠下限：既有复审显示特定结构可低到约 8 MB 或 23 MB；本轮 structural_bound_files 为空，不可据此宣称所有格式都完整解析。
- “共享一个对象”的规则可能把常量十六进制串、配置哈希或单个含多个 ID 的列表元素附近的指标从严判 E3；12 位前缀和完整 16 位 token 不被视作同一 ID。边界结构 `[[{token:A},0.4]]` 按既定规则是 E3。
- 成员状态只保留前 40 个、500 字符；原始 8 字节 token、奇异数值形式等限制依上表原文。既有性能比较是旧版复审材料，不是本轮重新测得的性能。
- 模块说明可能仍引用旧方案文件名，实际绑定由冻结配置 SHA 与 provenance 决定。本轮工具经文件重定向执行，没有使用管道输入。
- panel 对照对含小数文件的 E2/id_list 上下文从严失败，是预定设计；本轮 required controls 通过不消除其它解析缺口。
- 同一父日志的不同 token 在扫描时不合并成一个对象；映射后也没有擅自重新抬高上下文。不同 token/短前缀或同根重复命中不算独立证据。

## 9. 后续决定与冻结边界（以第12节用户决定为准）

A6已获用户决定：披露局限、现在不追查，未来如冻结评审或论文审稿需要更强证据，可凭新的明确决定重新启用最小读取草案。现存U和审计不完整结论保留；不把追清99个编号列为必须完成的冻结条件。A7接受披露、暂不修复。角色冻结和B开放仍需其余条件与独立批准，本次不执行。

## 10. 核心证据索引

- `H1prime_acceptance.json`、`H1bprime_acceptance.json`、原 `H2c0_acceptance.json` 和修订后的 `H2c0_reassessment_20261028_201052.json`。
- `H2c_acceptance.json` / `H2cb_acceptance.json`；map summary SHA 分别 `eb9b20dd…` / `1c31a432…`。
- `H3prime_acceptance.json` / `H3bprime_acceptance.json` / `merge_acceptance.json`；grade/merge summary SHA 为 `6e1d9231…` / `64889ab8…` / `692ecaa9…`。
- `checker_v1_input_bindings.json`，21 项完整输入 SHA；`C1_C4_acceptance.json`、`C5_acceptance_20261028_204814.json`。
- checker summary SHA：`2b4dc7a20944589d0a912489e444b2c7b6ce6d29bfb53c3bfa3fbb925ea5e16c`。
- 所有 .sh/.ps1 文件均为命令记录，不是新增实现代码；保留在 `aris-handoff/tools/run02_commands_20261028/`。


## 11. 2026-10-28 A6/A7 补充核对（仅已有输出）

本补充依据用户接受原报告后的明确指令；本次没有重读源 fixture、exclusions.json、项目树、R2 或 mini，也没有访问服务器。旧报告及 run01/run02 的扫描、映射、分级结果保持不变。

### A6：confirmation100 假设的证据与边界

- fixture 全部命中共含 **152 个不同日志名**，所以“全文件恰好只有那100个”不成立；按已有命中上下文分开，`log / struct_metric` 的 **100 个**与已排除 panel100 **集合完全相同**，`shard / struct_metric` 提取出的100个父日志亦相同。另52个 `log / aggregate_metric` 恰好等于已登记的 mini52，与panel100不相交。
- 现有元数据给出 exclusions 与 fixture 的修改时间分别为北京时间 2026-10-03 14:06:28.408549 / 14:06:28.412434，差约3.885毫秒。这支持同批产物的判断；修改时间与集合相同均不能单独证明逐记录编号归属。
- fixture 的已有命中含 **99 个唯一 tok16**（198次命中）。现有 exclusions skeleton 中 `panel_signature` 仅为类型标记 `"str"`，没有原始签名值；已有捕获也不能提供完整的签名载荷、编号结构/顺序和可验证的计算规则。因此本轮 **无法重算并验证 panel_signature**，不能写成签名不匹配，更不能尝试多个拼接/排序方法后挑选匹配者。
- 这些结果加强“fixture 包含已观察的 confirmation100 面板”的假设，不等于已证明99个编号各自属于哪个父日志。平铺命中不包含足够的原始记录关系。
- 若采用“同一条记录日志名认定编号归属”，它是 **看过 run02 结果之后才提出的规则（post hoc）**。明确草案已写入 AMENDMENT_REQUEST；精确字段/路径、复审和用户决定均尚未完成，**未应用**。没有删 U、重分级或冻结角色。B 的91个 E1+U及审计“不完整”结论保留。

### A7：run01 的既有证据与用户决定

只检查 run01 既有扫描清单/摘要：H1 主根的 `nuplan-devkit/.git/` 下有 **25 个已计算 SHA 的内容读取条目**，合计 **4,408,032 B**（22 text、3 binary_raw）。其中 index、pack索引和pack对象共3项即已确认包含合同限制的内容读取。H1b 的 R2 清单中 **未发现内嵌 .git 条目**；这句话限于已有清单证据，不把“未列出”扩大成额外的现场验证。

两个 run01 摘要均记录 v1 工具 SHA `a2be37ba1f692322742658833539112a40c0e9f1f8b19ef9d6a70155f055396d`。这一缺陷并非 run02 新增；run01 同样须披露，原始历史输出不改写。细节见本次 evidence addendum。

用户已决定接受 A7 披露、**现在不修复，以后重跑再做工具v3**。本次未改 v1/v2、未启动 v3 或新的扫描；日后的读取与重跑仍须另行授权。范围偏离不会被这次接受披露追溯变为事先授权。

服务器仅保留受限备选：如以后获批，只能在那100个已排除父日志的DB中查本次99个编号，不读任何B的DB；需另行提交合同，当前没有服务器授权。


## 12. A6用户决定：披露、现在不追查（2026-10-28T21:44:12.4597311+08:00）

用户明确采纳方案6.2第三种做法，A6不再列为必须追清的阻断项。**已核实的事实：该fixture中没有出现任何B父日志的日志名；结构性指标上下文中出现的日志，正好是100个已排除的panel父日志。** 这里限定为已保存run02命中与前轮核对所覆盖的证据，不是本轮新读取；不能据此称99个编号的归属“已证明”，也不能称B历史结果从未观察“已证明”。

保留B91个E1+U、该原因对606个父日志的一视同仁标记、99个未映射编号、签名未验证，以及其他解析缺口和方法偏离。**现在不追查；若将来冻结评审或论文审稿需要更强证据，可凭用户的新决定重新启用最小读取草案。** 旧草案和未生效的事后规则保留；新决定不自动代替确切范围、工具复审与执行读取的批准。

A7仍暂不修复；此次没有源读取、服务器动作、分级变化或新规则应用。角色仍不冻结，正式实验仍锁定。决定记录：`../AMENDMENT_DECISION_20261028_214412_A6_disclosure.json`。
