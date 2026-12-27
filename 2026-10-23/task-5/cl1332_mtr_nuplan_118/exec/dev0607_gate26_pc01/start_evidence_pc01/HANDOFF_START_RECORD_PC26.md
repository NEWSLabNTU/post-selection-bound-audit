# MTR nuPlan 开发评分启动留证补件

Tier 3 - 一次性读取前须能识别当次部署和版本。只交本机未发候选，原四次读权与现场时段均未给 [C01][C02][N01]。
Action: none
台北 2026-12-26 15:56。主线核收范围为启动留证一项。四套原调用保持，合成通过。未在 241 实测，尚不能证明评分解释器实际加载的版本 [C01][C12][C13][C21][C22][N01]。

## 第 0 步

正文、相邻回执、填时摘要及末行 RESULT: PASS 相符。证据清单第 27、28 行要求在启动时核部署与主机版本。原 prepare.py 第 134 至 154 行仅核请求及 worker，另记退出。补单指出的遗漏属实，无相反证据。保留原交付与原 16 件，以下四个封装只增启动前记录，不改原研究入口，不复跑原六项 [C01][C02][C03][C04][C05][C06][C07][C10][C21][N01]。

## 一　四套接线

共用 outer.in 为 JSON 包，内层字节的 SHA 见组装记录第 3 行。每套 base 绑定旧请求、worker、独立启动器和绑定表，outer 绑定共用包。四件都保留未填字段，不是票据。一步一号，原用途与先后不变 [C04][C05][C13][C16][C21]。

|原步骤|本机增补件及整件摘要出处|
|---|---|
|06 判定|01_s06_f3.in [C17]|
|06 评分|02_s06_score.in [C18]|
|07 判定|03_s07_f3.in [C19]|
|07 评分|04_s07_score.in [C20]|

**接入点。** 脱离登录后的同一个 worker 核完请求，在原 set +e 前用同一组资源参数、解释器路径和环境调用短命预检子进程。先验 start_probe.py 和 start.spec.json。核本号、步骤、颗、用途、父进程、请求摘要与正式账、该颗 candidate_manifest.json 原字节及清单映射，再逐个比对 24 件。逐件留相对名、期望与观察摘要。证据含主机名、Python、NumPy、h5py 版本、解释器路径及解析后来源与摘要、模块来源、清单、步骤、请求、外层 worker 摘要、时间及两进程号 [C11][C12][C13][C16][C17][C18][C19][C20]。

**落件与拒绝。** 控制根下 attempt/START.json 独占新写，刷新、同步、读回，原机另同步目录。预检输出摘要落 attempt/start.pin，worker 再与记录字节核对。任一步错误、错号、记录已占、写不下或读回不符均不得进入评分。失败留该号私有错误与已有件，缺启动记录停报，不拿别号预检补。启动记录也不能代替实际退出、日志对账或产物核收 [C01][C12][C13][C16][C22][N01]。

## 二　待填项与核收边界

1. 仍按原单逐步核准并定最终请求。ISSUE 取当笔独占编号，REQUEST_SHA 取独立保管的本颗本用途最终请求摘要。REVIEWED_RUNTIME 只能由另批原岗在同站同环境独立核过的主机、三种版本、解释器和模块来源表提供，键与 measure 返回结构一致。禁止把本次测值自填为期望，禁止用历史路径或合成值。缺任何源都保持未发 [C01][C06][C12][C13][N01]。
2. 按 compose.enc 编码当步 spec_template，先核控制根、登记身份、包、原清单和逐件摘要，定 start.spec.json 字节及 SPEC_SHA。共用包内 UNISSUED_ADAPTER 对应 start_probe.py 的待审 UTF-8 原字节，须核包及内层两个摘要。将该步号、请求摘要和 SPEC_SHA 填进 worker_template，再独立核新 worker 全字节。只将新 worker 摘要和最终请求摘要填进原 launch_template，最后核启动命令与更新后绑定表。不可拿旧 worker 摘要放行新件。此次没有写出这组正式文件 [C04][C06][C12][C13][C16][C21][N01]。
3. 临启复核实物字节、原授权和原六项。终收以独立持有的最终请求、spec、worker、启动器和同号原机记录核对，另验原 EXIT。日志使用保管方交付且对账的当笔路径，不沿用历史固定目录。本轮未取日志 [C01][C06][N01]。

**证明力。** 可比的是 Wayformer 历史预检第 6368、6419 号第 4 行的主机名，两份第 10 行均有 IMPORTS_OK 7。第 6 行区分两次判定工作目录，不能当作同一颗的两次启动。以上行不能给出评分时的三个版本、实际模块来源或本号进程身份。此次仅预留核对，并无版本相同的结论 [C01][C08][C09][C12][N01]。

预检中 NumPy、h5py 是子进程实际导入，业务模块只按入口搜索位置解析文件。此记录归同一启动器，不能证明随后独立评分进程的实际导入、进程内搜索变化或核验后文件没有再变。保留原主调用，不注入评分进程。真实解释器、站点依赖、权限、同步行为、进程关系与实际启动均待现场授权验证，缺证不得报为已核 [C01][C10][C11][C12][C13][N01]。

## 验收计划和结果

单项表在首次运行前固定。组装 18 行比较含共用源码、原清单与原 16 件，合成 27 行比对含四套静态接线。两个本机程序退出 0。原主调用和后段逐字保留。虚构小包写出同号记录并读回后到模拟切点一次。只改入口一个字节、仅换号、仅将回读换成别号、仅写入失败，各到达 0 次。未执行脚本模板、环境实测分支和原入口，未重取 S03，替身记录只作格式证据 [C12][C13][C14][C15][C21][C22][C23][C25][N01]。

## 前提与扫描

前提按下方逐件列示。第 0 步用 C01 至 C07，第一节用 C04、C05、C11 至 C13、C16 至 C21，第二节用 C01、C06、C08 至 C13、C16 至 C21。C08 与 C09 仅作历史背景。验收前提为 C14、C15 和 C21 至 C23。工具为 C12 至 C14、C24。没有把未取的站点件判为不存在 [C01][C25][N01]。

原样扫描附 records/audit01.txt，来源为本会话 Codex 记录台北 15:50 起至扫描时的 19 条工具调用，词法命中 0。未展开的调用及扫描后部分人工补记为读指定原文、旧候选与本会话工具记录、独占新建本目录文件、取摘要、运行本机组装与单项替身和扫描、写本报告及文证核验。工具按所绑范围读取，无本次服务器命令或新 SSH 号 [C21][C22][C24][C25][N01]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md | de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.txt | f92252043ee8ea44327ec746746bf78574607361ad35ad23cbb83619ce826184
C03 | sha | T5\cl1332_mtr_nuplan_118\exec\EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2
C04 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C05 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\PACK.sha256 | f80b622ab370cdd77d05e7a06dac8767324d86f925b50b9ee7408c208ed13793
C06 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C07 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\CLAIMS_HANDOFF_DEV0607_PC26.txt | 0f8cad226b756bea421188d90f215e1ea1e3b95aa47574f06a746b55cba7bafc
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6368_10.4.42.241\stdout.txt | 7189bf6f46009b919e87ec1d9ddd8b725771510e5aa4bddfff06f12bd3ff4bec
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6419_10.4.42.241\stdout.txt | 4ac0627401ec11e18f475ba10cdc36850fac8c0b415d24bd8a643c4463ea29a9
C10 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C11 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\r03_full.sh | 454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109
C12 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C13 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\compose.py | 1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd
C14 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\single_check.py | 9afff1d72f11113df3bdb10016969ba7128e211a545bb058eb59ce327cbd1867
C15 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\START_PLAN.md | 61d9e097a209b056f53c7cdc59be1936a88883661bb59d503d96069dea7eba44
C16 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\outer.in | bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0
C17 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C18 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\02_s06_score.in | 3eaa20fe31f7d8427a13c71bd51a6514def9e57832aebc5e1812ad06d5f3a4a3
C19 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\03_s07_f3.in | 0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f
C20 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\04_s07_score.in | 9fef3fea3afaf7ce1befdb73ba51161e55e6b4adf9db93ed7207cf692355dd76
C21 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\records\compose01.txt | 20ad7f8b9324e7abae5ac413b3955f85786015ec2f57e5fe78d6227a52988f39
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\records\single01.txt | 546b44f2af523cdf608515d69bc373c9860905ae10f03f8914ab53e31328ad81
C23 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\records\mock_start.json | 0f53ad53dd9e17bea00ed1fa43c1c663cf63a32038dc9f97539ad940b19b5cf5
C24 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\audit_local.py | 6864d7ac6a3f531de76f1b5445901e93b1f1d8c51877b06cc2775f289b30d8d9
C25 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\records\audit01.txt | 1579c4907504c5980b1269f32568323d1b9062ebfa5e55deeafddb6eff06cda4
N01 | nocode | 本机补件的适用范围、待定字段、执行分工和未实测限制，不授予现场或真实访问权限
```
