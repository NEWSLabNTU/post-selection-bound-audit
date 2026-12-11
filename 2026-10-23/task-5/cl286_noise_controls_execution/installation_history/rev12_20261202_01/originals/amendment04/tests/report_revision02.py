# -*- coding: utf-8 -*-
"""Assemble the local-only CL401 report from completed, hashed evidence."""
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
TASK=Path(__file__).resolve().parents[2];PKG=TASK/'amendment04';OUT=TASK/'amendment04_revision02_checks';OLD=TASK/'amendment04_revision02_baseline'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_bytes())
def put(p,value):p.write_bytes((json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode())
accept=load(OUT/'ACCEPTANCE.json');scope=load(OUT/'FOUR_FILE_FUNCTION_SCOPE.json');mapping=load(OUT/'INHERITED_4495.json')
assert accept['passed'] and accept['inherited_assertions']==4495 and not accept['exceptions']
baseline=load(OUT/'BASELINE.json')
# The dispatch baseline itself remains byte-identical; manifest is intentionally not regenerated.
unchanged_manifest=sha(PKG/'manifest.json')==sha(OLD/'manifest.json');assert unchanged_manifest
assert {p.relative_to(OLD).as_posix():sha(p) for p in OLD.rglob('*') if p.is_file()}==baseline['files']
formal=TASK.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
journal_sha=sha(formal);assert journal_sha=='f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3'
assert not any((TASK/n).exists() for n in ['amendment04_deploy.tar','CODE_FREEZE_CL286_AMENDMENT_04.md','BINDINGS_CL286_TRUTH_v3.json'])
release=load(TASK/'amendment04_work/revision02_release_metadata1/results.json')
changes=[r for r in mapping['mapping'] if r['old_expected']!=r['new_expected']]
parts=[(name,len(load(TASK/name)['checks']),digest) for name,digest in accept['parts'].items()]
def location(file,name):
    return str(PKG/file)+':'+str(next(row['line'] for row in scope['files'][file]['functions'] if row['function']==name))
functions='\n'.join('| `'+str(PKG/file)+':'+str(r['line'])+'` / `'+r['function']+'` | '+r['status']+' | '+r['basis']+' |'
                    for file,value in scope['files'].items() for r in value['functions'] if r['status']!='unchanged')
hashes='\n'.join('| '+name+' | `'+r['before']+'` | `'+r['after']+'` |' for name,r in scope['protected'].items())
results='\n'.join('| `'+name+'` | '+str(count)+' | `'+digest+'` |' for name,count,digest in parts)
evidence_names=['ACCEPTANCE.json','INHERITED_4495.json','ASSERTION_CHANGES.md','ASSERTION_SOURCE_DIFF.json','FOUR_FILE_FUNCTION_SCOPE.json',
                'INHERITED_SCOPE_REVISION01.json','INHERITED_SCOPE_LEGACY.json','INHERITED_FUNCTION_SCOPE04.json','SOURCE.diff','CHANGED_FILES.json','SOURCE_REVIEW_CANDIDATE.json','BASELINE.json','LINE_AND_BRANCH_EVIDENCE.json','COVERAGE.md']
evidence='\n'.join('| `'+str(OUT/n)+'` | `'+sha(OUT/n)+'` |' for n in evidence_names)
builder=PKG/'tests/release_revision01.py';verifier=PKG/'tests/verify_release_revision01.py';procedure=TASK/'RELEASE_PROCEDURE_AMENDMENT_04.md'
now=datetime.now().astimezone().isoformat()
report=f'''# CL286 修订 04 修订派发 02 回报

完成时间：{now}。第 12–17 条本机修正与验证完成；原有 4,495 条逐一重跑且全过，新增 {len(accept['checks'])-4495} 条，共 {len(accept['checks'])} 条全过。源码仍为待复审候选，未正式冻结或部署。

## 派发与约束

本次派发 `cl401_gate_v0_5_drafts_and_cl286_resolution/PROMPT_CL286_AMENDMENT_04_REVISION_02.md` SHA-256：`2902a0d5a53221b152ac141a37547820012aaf76e6d0f0a40b1e1febb5e50c68`。
三个指定输入均核对相符：解决核对 `241d6bf7fd87a9293d3cba06b8c5473cf2429620b434c2ff2e725f343ec688f2`；修订派发 01 `5e62261afb45e9017787e37c0d9709579cd7265a1fa736fd659e78569a3a8910`；把关记录 `edca0330aa87971e632663b9acf03f3abf58a37d3fbb8924e3c7a8fdf729a528`（内容只读第 2 节）。

开工时将原 `amendment04` 的 54 个文件原样留在 `{OLD}`，逐文件摘要清单在 BASELINE.json。本次 diff 直接以该目录为基准，无额外 amendment04 层。未使用 skill、子代理或多代理；未连接 241，未读取真值或开发集 H5，未追加正式访问日志。全部动态测试使用本机合成数据、测试 SSH 替身和自建目录。

## 第 12–17 条逐项结果

| 条目 | 函数与行为 | 对应实际路径测试及结果 |
|---|---|---|
| 12 待补记录归属 | `{location('cl286_controller.py','pending_directory')}`；append_receipt、recover_pending_append、durable_local_record。规范路径为 `os.path.normcase(str(Path(path).resolve()))`，UTF-8 SHA-256 前 16 位；Windows 依原生规则规范大小写/分隔符，Linux 合成测试用其原生规范路径。目录固定为本任务 access_log_pending，文件名和 JSON 字段不变，仍在日志写锁内提交与恢复。 | revision02 pending_paths；Windows simultaneous recovery：日志在合成任务外，待补记录及新建文件在合成任务内；日志旁无新文件，原前缀只追加。原有 1,841 条逐字节断裂检查及 693 条 Windows 边界/并发检查全过。 |
| 13 预检只读 | `{location('cl286_controller.py','inspect_journal')}`、`{location('cl286_controller.py','preflight_log_guard')}`、main。默认检查只读；真值入口显式 recover=True。预检桌面检查前即读原始日志摘要，失败与 finally 使用同一摘要。 | revision02 readonly 8 条：真实 controller --preflight 入口带有效待补事务及不完整 UTF-8 尾巴，退出 1，明确报“有未完成的日志追加，须先做真值阶段的对账”；起止摘要和每个字节相同，无恢复、无远端调用。继承 revision03 容量失败路径也保留 entry SHA，容量门槛不变。 |
| 14 进程归属筛选 | `{location('cl286_truth.py','process_identity')}`、same_process、group_present、starter_present、process_paths、process_metadata。UID/stat 先于可选元数据；不同会话/较早出生/不同 UID 按派发跳过；空请求不枚举；可疑进程读权限失败点名 PID；枚举失败显式拒绝。 | revision02 process 经原 transport_operation 的 launch/reconcile 与原 acknowledge_snapshot：死运行加无关受限进程只记一次孤儿访问；匹配子进程环境/同 UID 命令行不可读均点名 PID；枚举失败明确停止，signal/killpg 计数均 0。first_launch 经真实 CLI/派生进程完成 15 个合成角色，空启动请求未枚举 /proc；原 28 条进程检查全过。 |
| 15 冻结签署时间 | 两个发布脚本，生产 freeze_time 与 receipt_text 原文未改。JSON signed_at 在生成冻结记录时取当前带时区时间，source_approved_at 单独记录源码批准时间。核对器强制独立钉住 approval SHA，并逐项比对批准人、审批 SHA、源码快照 SHA、两脚本 SHA、构建/核对身份和审批引用。 | 一次性合成元数据脚本原样复制后实际构建、提取及独立核对，22 条全过。生产 freeze_time 读到 `{release['actual_freeze_time']}`，在实际构建起止区间内；生产回执包含该时间，无 synthetic fallback。9 类身份/摘要篡改与错误审批 SHA 全部被拒绝。仅在 amendment04_work/revision02_release_metadata1/disposable 产生虚构材料，无正式冻结。 |
| 16 应答到期专用类型 | `{location('cl286_truth.py','FileJournal.exchange')}` 唯一抛出 AcknowledgementTimeout；RunSession.__exit__ 和 `{location('cl286_preflight.py','run_preflight')}` 的 i 分类仅认该类型。 | revision02 expiry/preflight_expiry：原 FileJournal deadline 导致 ack_timeout / 应答超时；包装原文件写入注入无关 I/O TimeoutError 导致 failed / 失败，不能自动接续；真实预检 a–h 正常通过且开发集 opens/gets 为 0。 |
| 17 原实现中途故障 | 生产数值、角色、wrapper 和 cross_transaction 未改；只在测试夹具包住写入、sendfile、rename、/proc 读操作注入。 | payload_unlogged：控制端先断开；A1 完成、载荷损坏时仍确认日志为第 4 条且无应答。随后直接 --continue 首次补为第 5 条并确认回执，再拒绝载荷且 A1 不重开、A2 未开始。另保留完成后控制端已经补日志再损坏的 payload 用例。marker：原 opened.json stream.write 半途 fsync 后退出，保留残缺 JSON、登记“可能已打开，次数不明”，拒绝重开。Windows：原 append_receipt 的原生写锁内写出半个 UTF-8 后进程退出，八个原生写入者同时恢复/追加 A1 与 A2，各只一条。r02_staging / r02_copy / r02_promote：原 wrapper 写入、原 shutil.copyfile 的 os.sendfile、原 Roles.cross 的正向 os.rename 后分别终止；前两项归档原残片后重做 wrapper，完整升级项直接采纳；B/C 回执/产物摘要保留，15 次单开单关计数保持。 |

第 17 条没有以预摆残目录或将 out 反向改名冒充新覆盖；原有近似故障用例仍作为 4,495 条的一部分保留重跑，新增用例另列。故障后的检查与接续均走原控制/真值函数。

## 四文件函数级范围

仅下列生产函数改变或新增；每个未获准函数均单独按原始函数字节计算 SHA 并相等。整个 cl286_runtime.py 逐字节相等。AcknowledgementTimeout 是新增的专用异常声明，唯一生产抛出位置位于 FileJournal.exchange。same_process 的改动属于第 14 条所需：读取记录 PID 的基本身份时不先读取 cmdline，无法确定基本身份时明确报 PID；没有改角色、分析或训练判据。

| file:line / 函数 | 状态 | 派发依据 |
|---|---|---|
{functions}

本次 FOUR_FILE_FUNCTION_SCOPE 共 {len(scope['checks'])} 条检查。继承修订 01 的 112 条、原 90 条函数范围与 88 条保护范围检查也全部重跑。原 run_role、run_truth_stage（含内部 run）、freeze_time 均整个函数原样；生产 receipt_text 未改。

## 指定保护段与文件 SHA

| 项目 | 改动前 | 改动后 |
|---|---|---|
{hashes}

数值/访问/关闭保护段在基线第 613–640 行，认证回报保护段在基线第 913–946 行；新源码中的位置及逐字节唯一匹配结果见范围 JSON。15 次预算、每角色仅一次、容量线、数值门槛与运行中训练 30 分钟规则都未改。

## T7 / 第 18 条

T7 三条身份判据不动，training_process_present 与 training_epoch_check 的函数摘要逐字节相等。派发记录用户告知训练于 2026-11-20 10:45:36 结束，另一任务 11:48 的只读轮询记录 PID 588710 已不在且 terminal.json 为 completed_finished。按解决核对情形表，“训练已结束、原 PID 不在”在两种假设下都判已结束。这是派发提供的证据，本次未向 241 再验证；未来预检按届时派发如实记录结束记录与原进程状态。

## 全量结果与断言差异

ACCEPTANCE.json SHA-256：`{sha(OUT/'ACCEPTANCE.json')}`。4,495 条旧断言一对一映射，未删除或跳过旧断言；新增 {len(accept['checks'])-4495} 条。所有最终部分 passed=True、exceptions=[]。{len(changes)} 条运行记录的期望字段不同，包含新进程 PID、合成路径/时间/摘要重新取值，逐条旧值、新值、依据见 ASSERTION_CHANGES.md 与 INHERITED_4495.json。行为断言改动仅为第 13 条 entry SHA、14 条显式属主错误与获准函数范围；未修改科学/计数/门槛断言。

环境：Windows 原生 Python 3.9.13；本机 WSL Ubuntu-22.04 Python 3.10，BLAS 单线程，完整数值/预检套件 nice 19（短进程元数据及发行元数据检查使用默认优先级）；真实 SSH 由固定本机 fixture 替身替代。进程故障只针对本次启动的合成进程。执行记录与 stdout/stderr/合成运行目录归档在 revision02_verified 各目录；汇总不纳入失败调试批次。调试中修正了测试包装器对 Path.open/关键字参数的覆盖及 JSONDecodeError 断言，并按第 13 条更新旧预检无 access_start 期望；无生产数值修改。

| 结果文件（相对任务目录） | 断言数 | SHA-256 |
|---|---:|---|
{results}

## 审查材料

| 文件 | SHA-256 |
|---|---|
{evidence}

发行程序：`{procedure}`，SHA-256 `{sha(procedure)}`。
构建脚本：`{builder}`，SHA-256 `{sha(builder)}`。
独立核对脚本：`{verifier}`，SHA-256 `{sha(verifier)}`。
附加行覆盖证据只接受匹配最终生产 SHA 的本机 trace；强制退出可能丢失 atexit trace，未命中不等于未执行，不宣称 100% 分支覆盖。详见 COVERAGE.md。

两个脚本均排除于部署包，正式 release 仍须原复审会话核对这 6 条、审查方把关和后续冻结派发。程序给出审批字段、两端独立钉住审批的命令及不变 v2 字段核对方式。

## 未执行与不符之处

与本派发不符之处：无。正式访问日志保持第 46 条，SHA-256 `{journal_sha}`；本次没有可写句柄或追加。旧 manifest 保留原字节，任务根没有生成 amendment04_deploy.tar、CODE_FREEZE_CL286_AMENDMENT_04.md 或 BINDINGS_CL286_TRUTH_v3.json。一次性测试材料不构成审批或正式冻结。实际 241 的 SSH、UID/权限、训练/容量及正式 a–j 预检，留待后续获准派发；本机合成测试不声称已经验证这些真实环境条件。
'''
path=TASK/'REPORT_CL286_AMENDMENT_04_REVISION_02.md';path.write_bytes(report.encode())
put(OUT/'REPORT_SHA256.json',dict(path=str(path),sha256=sha(path),acceptance_sha256=sha(OUT/'ACCEPTANCE.json'),formal_journal_sha256=journal_sha,formal_journal_last=46))
print(str(path));print(sha(path))
