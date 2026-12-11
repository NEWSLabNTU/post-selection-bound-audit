# D v0.46：今晚最后一轮隔离验收 — 已停止，不放行生产

## 结论与停止点

C v1.10.3 新版本实际完成了地图夹具、两项 Linux 对照，以及 D 真入口的两笔 recording（151＋1）转换、runtime 收尾和小批索引提交。但 **151 个完整 recording 场景的旧/新文件 SHA 全部不同（0/151 相同）**，外层验收在 `SCENE_SHA_DIFFERENCE_REQUIRES_FIELD_DIAGNOSIS_NO_AUTO_EQUIVALENCE` 停止。没有补试、修改冻结代码、放宽判据或启动后续 index-only。

这次不是工具审批拒绝，也不是转换进程崩溃：实际 D CLI exit 0，外层完整验收拒绝放行。它的终态文件为 `server_evidence/reports/LIFECYCLE_RESULT.json`。没有生产关闭、生产第 6 批恢复、7–20 续跑、H5、Wayformer 或训练。

首对失败场景做了限定只读字段比对：`tracks`、`metadata/object_summary`、`metadata/number_summary/num_objects_each_type` 三处字典键顺序不同；比较器没有发现该对的字段值、类型、数组 shape/dtype/value 差异。数组比较使用 `array_equal(..., equal_nan=True)`，不是原始浮点位模式比较；未比较 pickle 别名/编码细节。**这只覆盖 1/151 对，不能证明全部场景等价，也没有接受语义等价替代 SHA。** 具体键顺序为何不同未在本轮继续追查。

## 六项独立验收状态

| 项目 | 本轮实际结果 | 证据与限制 |
|---|---|---|
| 1. 真 regular 两 recording 生命周期 | 实际完成 152 场景、两 runtime CLOSED_RESIDUAL、两 publish COMMITTED、小批 index COMMITTED；本次全部 22 个 token 终结 | 20 COMMITTED＋2 CLOSED_RESIDUAL，未结 0；事件顺序证明 rec0 终结后才预占/启动 rec1。C 返回前逐树核验 PASS。D 在 dispatcher 退出后再次逐树比较的断言已经通过，随后才触发 SHA 失败；单独 `PUBLISHED_POSTEXIT.json` 未落出，不能冒称有该独立快照文件。 |
| 2. 已提交完整 recording 新旧 SHA | **FAIL：151/151 不同** | `FULL_RECORDING_SHA_COMPARISON.json` 保留每个身份及完整旧/新 SHA；仅首对完成只读字段定位。不能按“首对只有顺序差”默认放行其余 150 对。 |
| 3. 三段耗时 | 有实际纳秒时间与派生秒数 | 见下表；清理从 conversion-complete 到 publish-commit，含 hold、wait、close、commit，不沿用旧 1.495 scenes/s 作保证。 |
| 4. 真 batch6 index-only 及边界反例 | **NOT_RUN_STOP_RULE** | 24 recording / 3532 场景规模、exact / minus-unit / overmax-no-HELD / extra-HELD / 旧路径拒绝 / 语义键序均未在本轮运行。152 场景的小批 index 成功不替代此项。 |
| 5. 历史 2–6 第一 recording 精确 rebind | **NOT_RUN_THIS_ROUND** | 没有生成新的批准 registry；历史原 SHA/PASS/金额和辅助文件基线缺口保留，不以当前新场景代替历史证据。 |
| 6. 四预算闸＋四列余量表 | 隔离运行的实际闸与账目可核；生产放行不成立 | 下表给本次真实授权高水位；旧生产预算草案未当作 fresh PASS，未发布生产批准包。 |

## 地图与进程边界实证

C 交付 38 个登记文件和当前部署 18 个代码文件已逐 SHA 绑定。地图夹具 15 项在独立 fixture 路径运行，缺目录/地图/错 store 等不改真实共享地图。两项 Linux 对照在新版本真实重跑：同域持文件后代被拒绝，无关旧同 UID 身份被排除且未读取其 cwd/fd；两项 exit 0、signals_sent=0。证据：`server_evidence/reports/MAP_FIXTURE_RESULT.json`、`CONTROL_RESULT.json`。

四城地图完整 SHA 及实际 SDK 源码绑定在 `maps.current.json`，SHA 为 `0aa1d52a988c71ef44cd6cda6f8ae137a1bcde6744e1961396acc4350687a1f9`。这是 NEW CURRENT BASELINE，不是旧 worker 使用来源的历史证明。

两笔真实 SDK worker 都返回 `READONLY_MAP_BINDING_VERIFIED`；实际类为 `nuplan.database.common.blob_store.local_store.LocalStore`，store=local、cache_from_s3=false。精确 `.maplocks` ensure 为 `ASSERT_EXISTING_DIRECTORY_NO_SYSCALL`，未新增源写权限。两笔均实际执行两个同步字体查询，身份 SID/PGID 与 writer 相同，且 wait 完成在 writer 退出前。进程证明仅为受控 writer 域，不是全机/任意 native 自行脱离的绝对证明。

## 时序、终结与耗时

| recording | 场景 | spawn→ready 秒 | conversion 秒 | conversion 完成→publish commit 秒 | spawn→publish commit 秒 |
|---|---:|---:|---:|---:|---:|
| 2021.08.25.17.55.51_veh-41 | 151 | 15.029845490 | 111.482262590 | 5.136169246 | 131.648277326 |
| 2021.09.07.15.28.24_veh-40 | 1 | 6.142683879 | 2.923500211 | 3.334644340 | 12.400828430 |

整次 D CLI 含初始预检、两笔及批索引：153.222657259 秒。C 原 `cleanup_close_commit_seconds` 分别为 5.065427918 / 3.282393503 秒（从 hold 返回后计算）；本表另含 hold 本身，定义没有混用。

两 runtime 都在 writer 退出前真实 HELD actual=765,952 B；父 wait exit=0、受控域 fence 后，退出后的残留各 757,760 B，关闭各释放 66,416,640 B。`files_modified_or_deleted=false` 指 close 接口不改文件；writer 自身退出清理造成各 8,192 B 差额，已由账本事件记录。

rec0 的 runtime close 事件 sequence 673，publish commit 675；rec1 第一笔 reserve 为 676、spawn 在此后；rec1 runtime close 714、publish commit 716。具体纳秒与原始 749 条事件见 `EVENT_ORDER_EVIDENCE.json`、`FAILURE_DETAILS_READONLY_V2.json`。这不是仅凭最终都成功推断顺序。

## 四列余量（字节）

| 对象 | 实际提交/残留 | 原预占 | 最大预占 | 记录到的写前授权需求峰值 |
|---|---:|---:|---:|---:|
| rec0 publish | 521,465,856 | 1,382,875,136 | 1,382,875,136 | 521,531,392 |
| rec0 runtime | 757,760 | 67,174,400 | 67,174,400 | 67,174,400 |
| rec1 publish | 2,752,512 | 209,780,736 | 209,780,736 | 2,818,048 |
| rec1 runtime | 757,760 | 67,174,400 | 67,174,400 | 67,174,400 |
| 小批五文件 index | 1,265,664 | 1,593,344 | 134,217,728 | 1,331,200 |

峰值取已有 `write_authorized` 事件的 `actual_written_bytes + next_write_bytes` 最大值，不是物理瞬时峰值。runtime 预授权剩余额度使该数等于 cap，不能当作运行实际消耗。五文件 index 逻辑 payload 总量 1,250,195 B；按每文件分配取整＋64 KiB、目录 allowance 后的预占需求为 1,593,344 B；128 MiB 是最大 RESERVED，不是可用逻辑 payload。

本次隔离 stages.scenes 已计费总额 527,761,408 B（含控制证据）；inflight_unwritten=0。旧 d41/d43 残留未关闭、未删除，未写预占合计 2,899,304,448 B 在本次初始空间预检中保守扣留，旧物理占用已在 df，不重复扣。

四闸仍为：available−在途未写−next reserve ≥4 TB；available−在途未写−全部 remaining future ≥4 TB；stage committed＋reserved＋fixed＋future ≤cap；stage committed＋reserved＋fixed＋next ≤cap。实际隔离初始 forecast 中 next free=8,310,970,097,664 B、completion free=8,309,026,955,264 B、scenes completion=6,156,189,696 B <900 GB。它是152场景隔离配置，不是生产剩余计划验收。生产草案的 436×67,174,400=29,288,038,400 B runtime、15×128 MiB=2,013,265,920 B index 与最大双在途 5,082,222,592 B 仍只是待审候选，未据本轮重算成生产 PASS。

## 失败后状态、生产保护和证据限制

最新只读取证服务器时间 `2026-10-25T01:01:31.073311699+08:00`：controller595508、隔离 scheduler595516、dispatcher595545、writer595601/596514 均 ABSENT；隔离 DB/WAL/SHM/socket 无 fuser opener。隔离 scheduler 是 harness 在已知子任务结束后正常停止的本任务服务（exit -15），未停止生产服务。没有仍在运行的本轮测试，也没有重复启动。

生产前后规范业务 SHA 均为 `53ea93eac51f2bce94bf5f18703c3793e30809489f00034707a09cbc29ecb771`，计数均为 355 reservations / 357 artifacts / 46,718 events / 3 budgets / 2 metadata；四对象唯一 opener 仍为893054。旧 `973eb53b534e4845af2ae608751484f2` HELD actual0 / reserved1GiB 与 index `0c32815340eb493787ceeb2b2bb9c852` HELD actual36,777,984 / reserved38,092,800均未改。

D 外层收集脚本还存在一个**未执行到的**错误：`package/run_lifecycle.py` 在 SHA 比对之后使用 `ORDER BY seq`，实际 schema 列为 `sequence`。本轮在它之前已因 SHA 差异停止；没有修改冻结脚本。停止后的本机只读收集器第一次也遇到此列名错误，错误记录保留；按已核 schema 取回事件后，又因受限 pickle 解码器尚未列入标准库 defaultdict 而停止解码；保留第一份证据，扩充仅标准库白名单后只读复算同一首对。不涉及测试、转换、收尾接口重试或服务器新诊断文件。

## 精确绑定及下一决定

实际隔离计划 SHA：`e6182c10ebb4016834b8524bf0a8bf1807df88ad915a34cbda32f2b759083257`。
隔离批准文件 SHA：`f545705ca2ee5557f1b3258b040dd40e7e172658f93c53a374bb14ad6f05af6f`，只批准 ISOLATION_E2E，不能用来执行生产。
部署 RUN_FILES manifest SHA：`fea2b458b5e6f4d883ccdc1e80a5e588fbdab2c1da68970f45fe4bfdc195c738`。
上游 C HANDOFF SHA：`8c9b41f01ee01815f65b8785149f121060f0e10998df8acfc636f7f0f52db6e5`。

服务器保留路径：`/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d46_final_a1`。

**没有可放行的生产批准包。** 未解决的是全部151场景字节差异的范围/原因与后续未完成验收；今天不继续修补。父会话明天决定下一步，不能把单场景键序差自动外推成全样本等价，更不能据 regular exit0 恢复生产。
