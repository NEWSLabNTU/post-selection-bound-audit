"""Local-only reporting of the user's read-only status/remaining-work request."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import hashlib
import json

C=Path(__file__).resolve().parent
BASE=C.parent
ZONE=timezone(timedelta(hours=8))

def load(name):
    return json.loads((C/name).read_text(encoding='utf-8-sig'))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

status=load('status_cd_20261121T213107.json')
trace=load('status_cd_trace_prefix_20261121T2136.json')
estimate=load('STATUS_CD_ESTIMATE_20261121.json')
timeline=load('STATUS_CD_LOCAL_PHASE_TIMELINE_20261121.json')
controller=load('STATUS_CD_CONTROLLER_20261121T2132.json')
assert status['files']['c.json']['value']['status']=='通过'
assert 'd.json' not in status['files'] and controller['identity_matches']
assert trace['c_publication_found'] and not trace['unmatched_groups'] and not trace['trailing_opens']
assert trace['read_quartets_by_target']=={'20261006':2455,'20261007':520,'20261008':0}
assert status['prediction_or_label_payload_bytes_read']==trace['prediction_or_label_payload_bytes_read']==0
now=datetime.now(ZONE)
report=BASE/('STATUS_CL286_REV06_CD_AND_REMAINING_'+now.strftime('%Y%m%d_%H%M%S')+'.md')
assert not report.exists()

body='''# CL286 revision06：c/d 只读状态与剩余工作估算

c 已完成并通过；d 正在运行，尚未有通过记录。d 约在 **2026-11-21 20:57:55（Asia/Taipei）**开始，本次采集窗口为 **21:31:07–21:33:41**。截至这个快照，d 已进入第 **2,975 / 7,365** 个比较窗口，至少前 **2,974** 个已完成，约 **40.4%**。按窗口速度线性估计，还需约 **42–53 分钟**；考虑不同窗口工作量及共享 I/O 波动，安排上预留 **45–90 分钟**较合适。

后续最主要的耗时是当前预演的 h，以及尚未启动的最终候选三组完整 a–j。按下面明确列出的、不人为中断远端工作且等待真实 24 小时回执超时的第三组方案，粗略预算从本次快照至最终报告为 **约 63–117 小时（约 2.6–4.9 天）**。这是工作预算，不是承诺或统计置信区间；h 尚无本机房完整实测，完成当前 h 后应重新估算。这个范围不包括等用户下次通知的空档、网络/GPU等待、异常修复和额外重试。

## 本轮范围

只读读取原 run 的步骤 JSON、心跳、/proc 元数据、本机控制端证据和自身 strace 文件操作日志；后一项只分析第一次快照已经记录的固定字节前缀，没有继续轮询新的进度。未读取预测/标签/H5 内容，未改变任何现存进程的 nice 或 I/O 类，未发信号、未 attach、未 continue、未重跑、未启动新的预演。仅在本地保存查询证据与这份报告。

原 run ID `20261120T181959-1795169999241916000`，PID 347998，start_ticks `553451564`，session 347998，boot ID `f109deb2-a488-4e80-afaa-480cf6c65d59`，generation 1 均匹配。主线程 347998 与心跳线程 348073 保持 nice 19 / BE7，未见子进程。原控制端 run1_attach05 / PID 21372 的命令和创建时间也匹配。一次 /proc 读取命中已有 strace 的 `ptrace_stop` 瞬时状态；这不是本轮停止了进程，不能单据该瞬时状态断言卡死。

## c 的结果和 d 的起点

c.json 明确记录 `status=通过`，耗时 **87,372.154 秒 = 24 小时 16 分 12 秒**；这包含此前长时间 idle I/O 的时期，不能原样外推为以后全程 BE7 的 c 耗时。计数为：共享缓存 2,915；正式账本 8,745；N1/N1b 噪声 58,920；N2 17,490。c.json 的 SHA-256 为 `c98eabad207f5aee2293c0ae9f1f9952ab67956eca0f726be124bd2281bec41b`。

c.json 的 mtime 是 20:57:54.749081，发布后的 ctime 是 20:57:55.020090。源码在成功保存 c 后立即切换到 d；已有文件操作日志也显示成功 rename 发布 c.json 后，进入 d 的第一颗种子正式账本。因此把 **20:57:55** 记为 d 的近似开始时间，而不是伪造一个程序没有写出的精确 d_started 字段。控制端第一条已保留的 d 心跳为 **21:02:30**，因此确定最迟此时已进入 d；其前最后一条成功 c 心跳为 20:49:37。查询时 d.json 与 e–j.json 都不存在，不能提前声称 d 通过。

## d 的当前进度和耗时算法

d 的 `scoring_parity` 按三颗种子逐一处理每颗 2,455 个 L_w>0 窗口，合计 7,365 次比较。每个窗口先加载本种子正式分片，再加载下一种子的分片作为合成 teacher，随后执行评分一致性比较；没有真实标签读取。

本次先记录自身 trace 文件的固定末尾位置 259,977,065，再只分析该位置之前最多 8 MiB 的文件操作日志。找到了 c.json 成功发布边界，边界后共 11,900 次正式 NPZ 打开；每组四次依次为本种子 SHA/解码、teacher SHA/解码。配对无异常，没有尾部残组。

| d 目标种子 | 已进入的比较窗口 | 已能确认完成的比较窗口 |
| --- | ---: | ---: |
| 20261006 | 2,455 / 2,455 | 2,455 |
| 20261007 | 520 / 2,455 | 至少 519 |
| 20261008 | 0 / 2,455 | 0 |
| 合计 | 2,975 / 7,365 | 至少 2,974 |

最后一组“打开完成”不等于其评分比较已经通过，故保守少计一个完成窗口；前面已进入下一窗口的比较则必须已成功返回，否则循环会抛异常停止。这是按已执行窗口数的进度，不是按字节数或 CPU 工作量的百分比。d 的正式最终判定仍以 d.json 为准。

估算采用 `预计总耗时 = 已经过时间 × 7365 / 已比较窗口数`，`预计剩余 = 预计总耗时 − 已经过时间`。将开始时间界限、采集窗口和最后一个窗口的不确定性计入，模型得到 d 总耗时约 **1.18–1.48 小时**，快照后剩余 **42.2–52.8 分钟**，对应 **22:13–22:27**；以 c 发布时刻和采集窗口中点计算，参考时刻约 **22:23**。这不是实测完成时间。

考虑窗口的候选数不同、后续种子分片大小差异、缓存和磁盘负载变化，实际安排采用快照后 **45–90 分钟**，即约 **22:16–23:04**。原始计数器此时为 rchar 545,297,233,444 字节、read_bytes 334,458,957,824 字节；它们含 a–c 的历史读取，不拿来直接当作 d 已完成字节数。

## d 以后还剩什么，以及是否需要放行

下面“无需新增放行”表示已有 revision05/06 派发授权，后续恢复执行时不应逐步重复询问。**本轮只做只读查询，表中的任何启动、切断、attach/continue 或测试都没有执行。** 当前远端运行会依照它已经启动的程序自然进入后续步骤。最终候选 3/3 是独立验收，不等于这个额外恢复预演跑完。

| 顺序 | 工作 | 本次安排预算 | 是否需要用户新增放行 |
| --- | --- | --- | --- |
| 1 | 当前 d 完成并检查 d.json | 快照后 45–90 分钟 | 否，当前进程自行运行 |
| 2 | 当前 e：只用自建小型 HDF5 验证打开/关闭/摘要 | 1–5 分钟 | 否；真实 H5 不允许读取 |
| 3 | 当前 f：模块身份与 truth sentinel；g：容量检查 | 合计 2–10 分钟 | 否；容量或约束不满足则停下报告，不能改门槛 |
| 4 | 当前 h：合成 baseline、A1、B1、C1、CL168 顺序执行与资源记录 | **3–10 小时，低置信度预算** | 否，现有派发已授权合成预演；不能修改分析/计数/15 次预算/一次打开/容量/训练规则 |
| 5 | 当前 i/j：控制端收取、登记、确认唯一回执，确认桌面证据 | 正常 5–20 分钟；断线另计 | 否，原控制端已保留；24 小时超时不是正常运行的必等时长 |
| 6 | 收集额外预演证据，核对一次回执/应答，做该 run 的写入范围审计 | 15–60 分钟 | 否，只读核对 |
| 7 | 最终候选准备：核对 r242/root03 包、派生隔离路径、保护摘要/真 pending 空、生产路径≤240，确认长任务使用 BE7/nice19 | 15–45 分钟 | 否，revision06 与 CL470 已授权；不编辑正式生产配置，不读取正式日志内容 |
| 8 | **最终组 1**：最终候选不中断完整 a–j，唯一回执登记/应答，组内证据 | **11–25 小时** | 否，revision05 Part 2.1、revision06 已明确要求；本轮未启动 |
| 9 | **最终组 2**：新完整 a–j；a 已运行≥5分钟时切本组桌面控制端及其已记录 SSH 子进程，核实远端存活，原 ID attach 完成 | **11.25–25.5 小时** | 否，桌面切断和同 ID attach 已明确授权；不得杀其他进程，不能重启远端 a |
| 10 | **最终组 3**：新完整 a–j；h 中切本组桌面侧；取得代码真实允许的状态后 attach、continue，完成唯一回执要求 | **35.25–49.75 小时**，其中 24 小时为下节说明的可用等待路径 | 桌面切断、符合条件的 attach/continue 无需新增放行；人为中断远端是另一个可选方案，不能默认为已获准 |
| 11 | 三组全部结束后，综合本地/远端回执对账、真实 /proc 与完整写入审计、保护摘要/范围证明、最长路径复核、变更日志/清单，写 revision06 最终报告与 SHA | **1–3 小时**，出现失败另计 | 否；报告应先完成，再送最终 diff 审查。**3/3 计算结束不等于报告已经完成** |

## 上述时间预算的依据

未来一组完整 a–j 的拆分预算如下，都是同一组内的时间，不应再和上表 11–25 小时重复相加。

| 步骤 | 每个新组的预算 | 依据和主要不确定性 |
| --- | --- | --- |
| a | 2–5 小时 | 当前实测 8,465.549 秒≈2.35小时；含全量输入 SHA 校验，缓存与共享 I/O 可能使新组更快或更慢 |
| b | 1–5 分钟 | 当前实测 30.869 秒，另留启动/文件元数据余量 |
| c | 4–7 小时 | CL470 统计唯一输入约172.51 GB，SHA+解码约344.98 GB逻辑读取；先前 BE7 短窗口约17.33 MB/s，对应约5.53小时。未再沿用全程含 idle 的24.27小时 |
| d | 1–2 小时 | 本次按2974–2975/7365窗口实测外推约1.18–1.48小时，加入种子/窗口差异余量 |
| e/f/g | 3–15 分钟 | 小型合成文件、模块身份、容量元数据检查；不是全量新计算 |
| h | 3–10 小时 | 尚无完整 h 资源实测，按下述角色工作量安排，不能承诺上限 |
| i/j 与短连接/证据开销 | 约5–30分钟 | 网络稳定、原控制端可用；组3故意等待24小时另列 |

h 不是再跑“三颗种子×全部正式15次访问”。其源码只顺序测量一组代表性合成任务：baseline、A1、B1、C1、CL168，并据此估算未来正式访问开销。baseline 与 B1 各要读一颗目标种子和下一颗 teacher 的账本，暂按各0.3–1小时；A1 要处理N1/N1b的8份噪声配置，逐 draw 调用评分，暂按1.5–5小时；C1/CL168 的写前检查及获准时的描述/交叉统计暂留合计0.5–3小时。合并后把 h 安排为3–10小时，而不是把这些未知量伪称成实测。

已获准的合成写前停止按现有代码记录，并不意味着可以删掉这些门槛。若进入完整 CL152/CL168 统计、遇到训练30分钟规则、GPU/容量等待或其他约束问题，h 可能超过该预算；需要新裁定的时间无法估计。应在当前 h 的真实 resources.json 出现后收窄后续三组的时间范围。

## 第三组 continue 的条件、24 小时与可选放行

只切桌面再立刻 attach，远端通常会继续正常运行，**不能因此直接 continue**。`continuation_eligible` 要求没有仍存活的原 run/group，终态只能是 interrupted / paused_training / ack_timeout（或符合代码条件的未写终态），且所有已有回执必须先对账并应答。completed / failed 不能被改名或伪造后继续。

不额外终止远端的一条源码允许的计划是：在 h 中切桌面，保留远端独立运行，让它完成 h 并到 i；因为没有控制端应答，等配置原有 `ack_wait_hours=24` 自然到期并产生真实 ack_timeout；随后按原 ID attach 对账/应答，再在无活进程且实际 eligibility 通过后 continue。`FileJournal.preflight` 复用原 payload/nonce；a–h 的通过记录可复用，最终须实测确认恰好一次回执/应答并满足完整验收。**24 小时从 i 的回执创建时算起，不是从桌面切断时算起**，不会降低等待门槛。若期间提前恢复控制端，不能再把该次当作已验证的超时继续场景。

这一顺序是基于只读源码核对的可行方案，尚未在最终候选真实运行上验证，不能提前声称已通过。当前训练已结束的历史记录也不保证第三组会自然出现 paused_training，因此没有把自然训练暂停当作必然可用捷径。

可选的节省等待方案是专门对**第三组自己的合成 h 进程**做真实远端故障注入、形成 interrupted 后继续。已有 `stop_h_for_continue.py` 只是准备过的辅助代码，未执行，也不等于授权。revision05 明写的是“terminate your own local controller process and its SSH child”，未明确要求人工终止远端工作；因此本报告把额外远端中断列为**需明确放行/派发确认的可选动作**，不会擅自执行。若采用且在 h 初期注入，可去掉上述24小时等待，但要加回已经做过的那部分 h 和接续核验时间。粗略整体可降到约40–95小时；若在 h 后期中断，浪费的那部分计算还须额外加回。这不是本轮请求用户批准该方案。

## 总工期、当前 0/3 的含义和报告之后

按顺序执行、无需额外远端故障注入的24小时路径，把当前余下阶段、三组完整验证及最终核对相加，安排预算约 **63–117小时**，约为 **2026-11-24中午至11-26傍晚**。这些日历时间只表示从本次快照起紧接着执行的预算；现在采用用户通知才查询的方式，等待下次通知和阶段衔接的空档会整体顺延，绝非已排好的自动计划。

当前 run 仍是保留的额外恢复预演：它用的是 root02 的较早包，最终候选 root03 的三组还没有启动；当前 run 的多次恢复经历也不能充作“不中断 baseline”。所有已通过的 a/b/c 及恢复证据都继续保留，当前 run 不重跑。后续三组各自从 a 跑完整流程，是派发明确要求的新验收 run；同一 run 内的 attach/continue 必须按已有通过记录接续，不能混用跨 run 的 c 结果。三组标记为3/3必须同时满足各组完成和回执恰好一次要求。

到最终报告为止，没有“每个步骤都等用户再次放行”的要求。revision06 明确允许在限定工程范围内修复、重试、继续，并要求只在冻结前做一次最终 diff 复审；分析/访问/关闭/一次打开计数、正式路径行为、真实标签与其他约束不得自行放宽。如果确实需要越过这些边界，必须停下回报、等待新的授权，时间不可预估。

**最终报告之后**的独立复审、正式批准/冻结、发行构建、安装以及正式预检/真实访问，都不包含在这个3/3及报告工期里；这些需要后续明确派发/审批，现有预演派发并未批准它们。写出最终报告本身不需要先等这轮最终审查。

## 依据与证据

调度范围依据：`cl417_dispatches_1720/PROMPT_CL286_AMENDMENT_04_REVISION_05_SERVER_REHEARSAL.md` Part 2（3组、切桌面、真实/proc、回执和保护检查）；`cl422_cl417_evo_and_cl286_rev06/PROMPT_CL286_AMENDMENT_04_REVISION_06.md`（工程修复权限、最终3组、最终报告、冻结前一次复审）；`cl470_cl286_ionice/PROMPT_CL286_REV06_IONICE.md`（长任务BE7、保留nice、按需查询）。正式发行另受 `RELEASE_PROCEDURE_AMENDMENT_04.md` 的批准流程约束。

源码依据：活动包 `cl286_preflight.py` 的 decode_all/scoring_parity/run_preflight/rehearsal/rehearsal_worker，`cl286_truth.py` 的 continuation_eligible/FileJournal.exchange/FileJournal.preflight，以及配置 transport 的 ack_wait_hours=24、heartbeat_seconds=60、poll_seconds=30、reconnect_seconds=60。此次仅阅读，未改这些源码或配置。

查询证据均位于 `amendment04_revision06_checks/`：

- `status_cd_20261121T213107.json`：步骤JSON、c的时间/摘要、原进程元数据及固定trace末尾位置。
- `status_cd_trace_prefix_20261121T2136.json`：c发布边界后11900次NPZ打开的配对计数；固定8MiB范围SHA-256 `9729aa40b96c152ca58ceca5d2cfe600f9f231e921ebc07df1a30edc7023b8c3`。
- `STATUS_CD_LOCAL_PHASE_TIMELINE_20261121.json`：控制端最后c、首次d、最近成功心跳。
- `STATUS_CD_CONTROLLER_20261121T2132.json`：原本机控制端身份。
- `STATUS_CD_ESTIMATE_20261121.json`：d的时间界限、窗口数及估算算式数值。
- CL470既有 `ionice_size_inventory_20261121T195319.json`、`IONICE_ESTIMATE_20261121.json`：后续总量估算复用的文件大小和I/O实测；此次没有重新扫描数据文件或读取数据内容。
'''
report.write_text(body,encoding='utf-8')
digest=sha(report)
manifest={name:sha(C/name) for name in ('status_cd_20261121T213107.json','status_cd_trace_prefix_20261121T2136.json','STATUS_CD_LOCAL_PHASE_TIMELINE_20261121.json','STATUS_CD_CONTROLLER_20261121T2132.json','STATUS_CD_ESTIMATE_20261121.json','status_cd_readonly_remote.py','write_cd_status_report.py')}
(C/'STATUS_CD_EVIDENCE_SHA256_20261121.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
for name in ('WORKING_STATE.json','NEXT_ACTIONS.json'):
    p=C/name
    value=load(name)
    value.update(updated_local=now.isoformat(),status='READ-ONLY CHECK: c passed, d in progress; required runs 0/3; manual mode',
                 last_phase='preflight d',last_observation=str(C/'status_cd_20261121T213107.json'),
                 last_observed_window=estimate['capture_window'],last_read_GB=round(status['io']['rchar']/1e9,2),last_read_bytes=status['io']['read_bytes'],
                 completed_preliminary_steps=['a','b','c'],last_step_c_sha256=status['files']['c.json']['sha256'],
                 d_start_approx_local=estimate['c_publish_local'],d_start_confirmed_no_later_than=estimate['d_start_no_later_than'],
                 d_progress_estimate=estimate,monitoring_mode='manual_user_triggered',monitor_running=False,
                 local_background_monitor_active=False,automatic_check_scheduled=False,
                 latest_user_request='One read-only c/d status and remaining-work/authorization estimate; no existing process changes, no reruns.',
                 first_action='Wait for a user request. Read-only status mode: preserve original run/controller and BE7/nice19. Do not launch/cut/attach/continue or run prepared fault-injection helpers under this request.',
                 status_checkpoint=str(report),status_checkpoint_sha256=digest,status_checkpoint_is_historical=False,
                 local_controller_identity_verified_at=controller['checked_at'],controller_running=True,
                 last_successful_poll_of_current_controller=timeline['latest']['at'],
                 planned_continue_note='Read-only plan: real 24h ack_timeout permits an existing-authority continue path after reconcile/ack and no live group. Extra deliberate remote h interruption is not executed or implicitly approved by the prepared helper.')
    if 'completed_steps' in value:value['completed_steps']=['a','b','c']
    if 'current_phase' in value:value['current_phase']='d'
    if 'instructions' in value:
        value['instructions']=[line for line in value['instructions'] if 'create a genuinely eligible owned interruption' not in line]
        value['instructions'].insert(0,'Latest request is read-only; no process modifications or reruns. Future final runs remain required. Do not use stop_h_for_continue.py as evidence of authorization; report distinguishes the existing 24h ack_timeout path from optional additional remote fault injection.')
    p.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (C/'CHANGELOG_REV06.md').open('a',encoding='utf-8') as stream:
    stream.write('\n\nRead-only status request on 2026-11-21: c.json passed (87372.1542407861 s), published about 20:57:55 +08:00; original worker remains generation 1. Snapshot 21:31:07–21:33:41 shows d, without d.json. Analysis of a fixed 8 MiB trace prefix after c publication counted 2975 four-open window groups (2455 target seed06; 520 target seed07); at least 2974 comparisons completed before the last group. No existing process modification, signal, attach, continue, priority change, workload rerun or payload read was performed. Report '+report.name+', SHA '+digest+'. Planning distinguishes the existing 24h acknowledgement-timeout eligibility path from a prepared but unexecuted additional remote fault-injection helper; the latter is not treated as implicit approval. Manual read-only checks remain in force.\n')
print(json.dumps(dict(report=str(report),sha256=digest,c_passed=True,d_fraction=2975/7365,required_runs_completed=0),ensure_ascii=True))
