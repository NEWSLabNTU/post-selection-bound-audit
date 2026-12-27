# 把关记录 CL1142：Codex 对多对象 WOMD 走查的独立复审（结论 REVISE），逐条定采纳与否

Tier 3 - 判错的代价：照单全收会让执行方返工并把开标签拖后；一概驳回会放过访问用掉之后才发作的失败；恢复途径：本件自己不放行任何运行，开标签仍要预检 b、我按摘要批准和负责人签字三样齐 [N01]。
Action: none

写于 2026-12-14 00:12，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

本件取代同目录未交出的 GATE_CL1142_CODEX_REVIEW_MULTIOBJ_WOMD_WALK.md：那一份被提交检查拒绝，原因是把封存件路径写成了声明；除这一处外内容不变 [N01]。

## 0 结论

- 复审的回执通过，交付摘要与文件相符 [C01]。它声明没有读我的事先判断 [C01]。送审请求见 [C02]；我的事先判断在送审前封存，封存件受保护、不在本件里绑定，摘要在回复里给，现在按四栏对照 [N01]。
- 第 2 节共 17 条：**采纳 12 条，改写后采纳 2 条，部分采纳 2 条，不采纳 1 条**；表外另有两条不采纳 [N01]。
- **我的三处错** [N01]：
  1. 派发 CL1135 的 P-2 反例照字面做不到它要验的事：改场景文件会先停在摘要核对，把源有效位由真改假会合法跳过原生分支 [C03][C04][C05]。
  2. P-4 要“同一份脚本、除三个参数外全是字面量”，说明里又要它用合成配置和新目录演练；正式入口对模式不符会拒绝，两句不能同时成立 [C06][C07][C08]。
  3. 我写的次序是“生成放行文件，写总日志开始行，起跑”；而放行文件要填开始行的摘要，开始行必须先写 [C09][C10]。
- **走查表里一句判断过宽** [N01]：我写 12-06 的登记读取是先扫描、后加载打分模块。登记入口在扫描之前就调用了特征核对，那一步导入适配与特征模块 [C11][C12][C13]。分析核心模块是扫描之后才加载的，这一点复审同意 [C01]。所以“打分模块全部已在、再加载取标签程序”的完整次序仍没有走过，预检 b 照做；但“若有重名必在访问后失败”的把握要下调 [N01]。
- **签字单要换版** [N01]：旧版第 26、47 行写“不丢访问……换 CPU 算完” [C14]。代码里两条命令都重试耗尽就停 [C15]；演练的故障例正是这样：访问记了一次，主结果没有 [C16][C17]。这句话对负责人说重了，旧版不能签。

## 1 与事先判断对照

| 项 | 事先判断 [N01] | 复审说了什么 [C01] | 现在的判断 | 变没变，为什么 |
|---|---|---|---|---|
| 复审指出我漏掉、且在访问之后会丢结果的步骤 | 0.25 | 指出多处：重试耗尽、逐窗表写入、供体核对硬停、收尾写入、管道读写互等 | 发生了 | 我估低了。漏的原因是我把“失败后子进程重试”读成了“不会丢” [N01] |
| 我最弱的地方 | 原生预处理；名单比对；结束行；没读的两个文件 | 前三处都有补充；没读的两个文件它读了，没有报缺陷 | 前三处成立 | 不变 [N01] |
| 预检 b 失败的概率 | 0.07 | 没有证据说已发生冲突，也不能说历史上从未走过 | 0.04 | 下调：12-06 已有一部分打分模块先于加载函数存在而未出错 [C11][C13] |
| 复审认为 P-1 写得不够 | 0.20 | 通过条件不够具体；我的反例可能根本没被导入 | 发生了 | 我估低了 [N01] |
| 不做 P-2、只靠 12-06 的读取 | 更差 | 同意补演，并要求证明原生分支真的被走到 | 更差 | 不变 [N01] |

## 2 逐条

| 编号 | 复审意见 [C01] | 事实核对 | 对研究问题的作用 | 定夺与理由 |
|---|---|---|---|---|
| 1 | P-2 反例可能合法跳过原生分支；正例要证明原生分支被走到 | 属实 [C03][C04][C05] | 保护那一次访问 | **采纳**：正例至少一个场景走进原生分支并逐项核对；反例改为只翻原生返回掩码的一位。备选“保留原反例”更差：它通过也说明不了任何事 [N01] |
| 2 | P-1 的反例要命中实际被导入的模块；正例不混入故意失败；同一解释器里不先试载 | 我没读原生模块，无法反驳 [N01] | 同上 | **采纳** [N01] |
| 3 | P-3 的钩子只盖打开文件，盖不住列目录 | 钩子代码我上一轮读过，复审所指属实 [C01] | 不耗访问 | **采纳**：钩子加上列目录，负例与干净正例分开记 [N01] |
| 4 | P-4 的“同一份脚本”与合成演练矛盾 | 属实 [C06][C07][C08] | 起跑脚本可信 | **采纳**：公共逻辑一份，正式与演练各一份调用脚本，差异清单交付；正式那份批准前不运行 [N01] |
| 5 | P-5 的门要紧挨着启动判；读数缺失不能当作通过；只查目录挡不住换目录再读 | 程序对访问日志只追加、不查旧行 [C18] | 只访问一次 | **采纳**：门加一项“服务器侧访问日志不存在或为空” [N01] |
| 6 | P-6 的采证不能写进运行目录；缺退出后的采样 | 运行目录已存在时程序拒绝 [C08] | 证据不丢；不因采证让正式入口拒绝 | **采纳** [N01] |
| 7 | P-7 读回的可能是外壳的进程号；管道末级的返回码会盖住标签进程的 | 推断成立 [N01] | 不误记总日志；不重复拉起 | **采纳** [N01] |
| 8 | P-8 的字段数反例挡不住错的签字记录 | 程序对签字记录只按给定路径和摘要绑定 [C19] | 签字对得上 | **改写后采纳**：签字记录摘要由我批准时给出，生成脚本里是字面量，不符即拒。不采它“从审核记录独立认定授权范围”的写法：那是我的事，不是脚本的事 [N01] |
| 9 | P-9 的次序颠倒；配对、残行、异常退出的写法 | 属实 [C09][C10] | 总日志不错记 | **采纳** [N01] |
| 10 | P-6、P-7、P-9 的反例写成“无”，与第 2 节要求每条有故意失败例矛盾 | 属实 [C06] | 检查能失败 | **采纳**：三条各给一个反例 [N01] |
| 11 | 访问块没盖住已绑定程序要读的几处路径 | 属实：种子 08 的特征表、环境、UniTraj、训练检查点都在块外 [C20][C21][C22] | 执行方不必停下来问 | **采纳**：补进访问块；区分已绑定程序按设计读取与新脚本直接探查 [N01] |
| 12 | 签字单“换 CPU 就能算完”超出证据 | 属实 [C14][C15][C16][C17] | 负责人签的风险要写对 | **采纳**：签字单换版 [N01] |
| 13 | v4 把两项已登记对比从已存列重新汇总，写在新文件里 | 属实；全包中只此一处使用，程序不拿它与登记值自动比 [C23] | 它是算术对照：同一函数、同一抽样矩阵算出的登记对比若与登记值相同，新对比的算法可信 | **改写后采纳**：我的判断是它不属于“重算、替换” [C24]，因为不产生新的登记结果、不改登记文件、论文照用登记值。但这是对约束的解释，写进签字单新版请负责人一并签；两者不同只报为管线故障。备选“删掉这一段”更差：要改冻结包，还丢掉一个对照 [N01] |
| 14 | 走查表按调用次序补行（访问界线三段分开、主结果三道写入、供体核对硬停、收尾写入在捕获范围外） | 抽核属实 [C25][C26][C27][C28][C29] | 异常退出后怎么认定访问、哪些结果还在 | **采纳**，分两处落：认定规则进签字单新版与补充件；走查表在执行方交回后与“已演练”一栏一起出新版，批准之前完成 [N01] |
| 15 | 管道读写可能互等，半帧可能无限等 | 等待只在读帧之前 [C30]；复审自己说没有证据称实际卡死过 [C01] | 卡住会丢结果 | **部分采纳**：监视记下事件日志最后一条的时间；卡住不自动杀，报负责人定。**不采纳**实测管道容量：冻结包不改，测了也不改变做法 [N01] |
| 16 | 每窗逐 k、逐臂的前向数明细留不下来 | 属实，程序只留汇总 [C01] | 设计要的是成本量级 | **不采纳**加明细：汇总够答设计页的成本问题，分母在读结果时写明 [N01] |
| 17 | 部署身份：四份摘要之外还缺预检模块、env.sh、搜索路径、模块来源 | 属实 [C12] | 我读的与部署的是同一份 | **采纳**一部分：摘要加预检模块与 env.sh；模块来源由 P-1 记录。**不采纳**另做整树身份：程序自己有包树检查 [C01] |

不采纳的另两条 [N01]：为估时重做全量 CPU 回退演练（复审自己也说不要求）；把合成标签下的批效应当正式上界（我本来没有这样用）。

## 3 我读了什么，没读什么

- 读了：复审正文全文 [C01]；它点名的代码行里我在本件引用的那些，逐行打印核对 [N01]。
- 没读：复审的 84 条声明我没有逐条重核，回执显示它们在它的提交检查里全部相符 [C01]；它的 records 目录；原生模块与 UniTraj 源码 [N01]。
- 中转说执行方正在按 CL1135 做预检 b，我没有核 [N01]。

```claims
C01 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\codex_review\REVIEW_CL1135_MULTIOBJ_WOMD_WALK.md | f7f7473512ac08e74a65d40aa2593bdec4110a7d8a01ff8fccc4c98302e9abd2
C02 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\REVIEW_REQUEST_CL1135_MULTIOBJ_WOMD_WALK_r2.md | d7bfe7bb485709539c46a08f5fc4dbb12aef0ba2c215663c594bf115c707b3cf
C03 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 291 | contains "if sha256_bytes(raw) != loc['sha256']:"
C04 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 308 | contains "if row.get('cached') and valid.all():"
C05 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 320 | contains "if not np.array_equal(m[:30].astype(bool), valid):"
C06 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.md | a75232e077f145882df992e18ed9723b20666cf1511016b85d9197dd3ad23ff8
C07 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 346 | contains "if cfg['mode'] != a.mode:"
C08 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 348 | contains "if os.path.lexists(a.root):"
C09 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.md | 51 | contains "生成放行文件，写总日志开始行，起跑"
C10 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 242 | contains "本行去掉行末换行的 SHA256 填进放行文件"
C11 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 149 | contains "PF.check_features(cfg, seed, cache, metas"
C12 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\preflight.py | 139 | contains "import adapters as AD"
C13 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 191 | contains "for sid, valid, gt in prov.scan(seed, prenative):"
C14 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\SIGN_SHEET_CL1135_MULTIOBJ_WOMD_LABEL_ACCESS.md | 26 | contains "不丢访问"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 99 | contains "raise PoolStop('every forward command failed"
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\rehearsal_v4\REHEARSAL_child_dead_fallback_k1_label_fails_log_release.json | 7 | contains "every forward command failed; 8 failures"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\rehearsal_v4\REHEARSAL_child_dead_fallback_k1_label_fails_log_release.json | 399 | contains "main_forwards"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | 64 | contains "U.append_line(cfg['access_log'], start_record)"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | 43 | contains "U.bound(rel['owner_ruling'])"
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 206 | contains "/home/thsxw/cl436_womd_reader/f0/FEATURES_WOMD_S0_s20261008.csv"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_sandbox.sh | 12 | contains "ENVD=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128"
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_sandbox.sh | 16 | contains "TRAIN=/home/thsxw/womd_training/cl213/restart_v2"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 265 | contains "reproduced={'S_minus_N6': contrast("
C24 | line | T5\cl1020_mtr_resume_release\DISPATCH_CL1020_29_AUTOBOT_WOMD_MULTI_OBJECT.md | 25 | contains "已登记的结果不重算、不替换"
C25 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 284 | contains "self._dataset, self._labels_cls = self._prepare()"
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 275 | contains "SCENE_TOTALS_MAIN.csv"
C27 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 286 | contains "raise W.CheckStop('donor placebo does not reproduce item 12a')"
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 363 | contains "'DONE.json' if rc == 0 else 'STOP.json'"
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 365 | contains "U.append_line(R.cfg['access_log']"
C30 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 49 | contains "select.select([self.p.stdout.fileno()]"
N01 | nocode | 统筹的判断、定夺、理由、范围说明与未核事项
```