# -*- coding: utf-8 -*-
"""Write the CL391 response only after every final verification part passes."""
from datetime import datetime
import hashlib
import json
from pathlib import Path
from function_scope04 import functions
TASK=Path(__file__).resolve().parents[2];PKG=TASK/'amendment04';OUT=TASK/'amendment04_revision01_checks';WS=TASK.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_bytes())
a=load(OUT/'ACCEPTANCE.json');assert a['passed'] and a['inherited_assertions']==1540
for name,want in a['production_sources'].items():assert sha(PKG/name)==want
for rel,want in a['parts'].items():assert sha(TASK/rel)==want
assert sha(PKG/'config.json')==a['config_sha256']
scope=load(OUT/'FOUR_FILE_FUNCTION_SCOPE.json');assert scope['passed']
before=load(TASK/'amendment04_checks/JOURNAL_revision01_before.json');after=load(TASK/'amendment04_checks/JOURNAL_revision01_after.json')
assert (before['sha256'],before['last'])==(after['sha256'],after['last'])
assert sha(PKG/'manifest.json')==sha(TASK/'amendment04_revision01_baseline/amendment04/manifest.json')
for n in ('amendment04_deploy.tar','CODE_FREEZE_CL286_AMENDMENT_04.md','BINDINGS_CL286_TRUTH_v3.json'):assert not (TASK/n).exists(),n
def loc(file,name):return f'`amendment04/{file}:{functions(PKG/file)[name]["first"]}` `{name}`'
rows=[
 ('1 先对账后接续',loc('cl286_controller.py','main')+'；'+loc('cl286_truth.py','reconcile_accesses')+'；'+loc('cl286_truth.py','continuation_eligible'),
  'attach/continue 先处理已发布回执、孤立 actual、draft/open 无 actual 三种证据，停止或不确定访问也记账。对账只读访问元数据，不读结果载荷；完成记账与 ACK 后才单独判断是否能重启。',
  ['revision01 mid_open','revision01 parent_after_marker','revision01 parent_after_actual','revision01 worker_after_actual','revision01 parent_before_journal','revision01 timeout']),
 ('2 构造函数空档',loc('cl286_truth.py','interrupted_receipt'),
  '草稿存在而完整打开标记缺失时 opens=None，明确“可能已打开，次数不明”，保留草稿/标记的长度与摘要，不自动再开。cl286_runtime.py 的 Access 打开、get、关闭与计数代码全字节未改。', ['revision01 constructor_exit']),
 ('3 日志残写恢复',loc('cl286_controller.py','append_receipt')+'；'+loc('cl286_controller.py','durable_local_record')+'；'+loc('cl286_controller.py','recover_pending_append'),
  '写入前持有原生日志锁并发布待写记录（原长度/SHA、编号、时间、完整条目字节与 SHA）。恢复仅补与该记录完全一致的缺失后缀；前缀或尾部冲突即停，不截断旧文本。Windows 用 MoveFileExW WRITE_THROUGH，Linux 发布后同步目录。', ['revision01 torn','revision01 Windows recovery']),
 ('4 DATA 接续文件',loc('cl286_truth.py','persist_role_result')+'；'+loc('cl286_truth.py','recover_role_result')+'；'+loc('cl286_controller.py','receipt_text'),
  '约简标量放到绑定 DATA/continuation/确定性身份目录，先验容量和目录归属；WORK 只存路径、SHA 与角色/冻结/绑定身份。恢复校验精确目标路径。A 的两处“无文件”说明已更正，控制端固定取回名单不含 result 载荷。', ['revision01 data','Windows full M5']),
 ('5 原训练进程身份',loc('cl286_preflight.py','training_process_present')+'；'+loc('cl286_preflight.py','training_epoch_check'),
  'PID 588710 必须非僵尸、命令行含绑定 run ID，且有结束记录时启动时间早于该记录 mtime。没有结束记录时仍不宣告训练结束；若原进程也不在则明确报无法证明已结束，状态不是训练暂停。活跃训练 >1800 秒停止、恰好 1800 秒通过的规则保持。', ['revision01 process','transport04 training completed guard','transport and environment']),
 ('6 进程组身份',loc('cl286_truth.py','process_identity')+'；'+loc('cl286_truth.py','same_process')+'；'+loc('cl286_truth.py','group_present'),
  '只读 /proc 的 boot ID、出生 ticks 与 session；真实子进程仍在时阻止接续，重启或号码复用不当作原进程组。分离启动还传递本次 request 的 owner token，核对同会话后代继承的该字段，覆盖旧 leader 已消失后的组号复用。权限不足保守拒绝，不向训练或进程组发信号。', ['revision01 process']),
 ('7 启动和准备事务',loc('cl286_truth.py','startup_lock')+'；'+loc('cl286_truth.py','reconcile_launch')+'；'+loc('cl286_truth.py','RunSession.__enter__')+'；'+loc('cl286_truth.py','no_role_attempt'),
  '先留同身份启动意向；启动锁串行化请求、历史和当前记录，恢复当前记录的写操作另持运行锁。已提交请求只返回原代次，历史不改。无任何角色尝试且 launch 身份一致时可补完不读真值的准备；证明不了则拒绝，不删目录。', ['revision01 committed','revision01 startup_directory','revision01 startup_intent','revision01 startup_request_intent','revision01 startup_request','revision01 startup_history','revision01 startup_current','revision01 startup_heartbeat','revision01 startup_before_prepared','revision01 startup_prepared','revision01 preflight_identity']),
 ('8 预检 e 独立尝试',loc('cl286_preflight.py','run_preflight.perform_probe'),
  '每次未完成 e 用 e_attempts 下的新目录，保留旧探针；已通过的 a–d 不重做。', ['revision01 probe','lifecycle04 preflight_continue']),
 ('9 CL168 输出事务',loc('cl286_truth.py','cross_transaction')+'；'+loc('cl286_truth.py','cross_output_verified'),
  '先落带输入 SHA 的尝试身份；完整 out 通过包装器文件集合、staging 字节、原程序/种子/输入身份、m 一致性和 RECON/RUN_CHECKS 验证后采纳。未完成的任务自产目录归档保留，再创建新目录重跑包装器；B/C 不重开、不改输出，角色/vendor 数值代码未改。', ['revision01 cross_staging','revision01 cross_authorized','revision01 cross_promoted','revision01 cross_checkpoint'])]
text=['# CL286 修订 04 Revision 01 回报','',
 '结果：九项 MUST 已修正；本机最终验收通过。原有 1,540 条断言全部重跑并逐一映射，合并后共 '+str(len(a['checks']))+' 条通过。只完成源码、本机合成测试与回报，等待原复审会话做消解核对；本回报不构成发行或 truth 授权。','',
 '完成时间：'+datetime.now().astimezone().isoformat()+'。本次未连接 241，未读取开发集 H5、未向正式访问日志追加；未冻结、部署或生成正式 v3。修订 03 运行未查询、未触碰，其当前状态不作推断。','',
 '## 派发与保留基线','', '| 输入 | SHA-256 |','|---|---|']
for rel in ('cl391_cl286_amendment04_revision01/PROMPT_CL286_AMENDMENT_04_REVISION_01.md','cl388_review_cl286_amendment04/REVIEW_CODEX_CL286_AMENDMENT_04.md','cl377_cl286_amendment04/PROMPT_CL286_AMENDMENT_04_DISPATCH.md','cl377_cl286_amendment04/SUPPLEMENT_01_AMENDMENT_04_TEST_CONFLICTS.md'):
    text.append('| `'+rel+'` | `'+sha(WS/rel)+'` |')
text += ['', '修订前源码、原验收及旧回报完整保留于 `amendment04_revision01_baseline/`；清单 `amendment04_revision01_checks/BASELINE.json` SHA-256 `'+sha(OUT/'BASELINE.json')+'`。原 1540 项 ACCEPTANCE SHA-256 `'+sha(TASK/'amendment04_revision01_baseline/amendment04_checks/ACCEPTANCE.json')+'`。', '', '## 九项消解','']
for title,locations,description,cases in rows:
    text += ['### '+title,'',locations+'。','',description,'','| 测试情形 | 通过断言数 |','|---|---:|']
    for case in cases:
        assert case in a['counts'],case
        text.append('| '+case+' | '+str(a['counts'][case])+' |')
    text.append('')
text += ['## 应答超时','',
 loc('cl286_truth.py','RunSession.__exit__')+' 写独立 `ack_timeout`；预检 i 的超时也与真正失败区分。直接 `--continue` 先补记账和应答，再核查所有已尝试角色都完成；不得用这种状态绕过未完成访问。测试确认原 envelope/期限、STOP 报告、旧代次 timeout 终止记录保留，最终总预算仍为 15 且每角色只开一次。生产默认等待 24 小时未改；为了实际覆盖到期路径，合成夹具缩短等待时间。', '',
 '## 范围、断言与证据','',
 '四文件逐函数证明同时列出旧/新摘要、行号、改动依据、新增与删除清单；删除函数为零。runtime、analysis、roles、constructed、config、vendor 与既有依据均逐文件不变。未许可函数逐字节不变；run_role 仅有 DATA 持久化区块与 A 说明两处传输层替换。原分析、计数、容量、每角色一次、15 次总预算和活跃训练 30 分钟断言未放宽。','',
 '所有最终 Linux 组均固定并核对源码 SHA，完整输入/日志/检查点/逐步状态/轨迹归档于 `amendment04_work/revision01_verified/`。Windows 原有 47+349 项采用原生 Python，新增原生日志测试另含 693 项恢复/并发断言。完整规模 2915/2455 合成预检保留原判据；C/CL168 的合成停止状态按原验收如实保留，不把它冒充完整 15 次研究结果或研究规模耗时结论。','',
 '开发调试期间的混合源码试跑、过短合成 ACK 时限试跑和旧 A 描述断言失败均保留，但不计入最终 ACCEPTANCE。最终只纳入列明的通过记录；正式组无源码漂移。完整断言期望差异（含摘要/临时路径的重取值）及表达式差异均单列，未用整类放宽掩盖数值变化。`tests/revision03.py` 的 `len(added[:3])` 历史改动及 T8 两条与总增量恰为 5 的补强证明已写入差异表。','',
 '| 交付证据 | SHA-256 |','|---|---|']
for file in ('SOURCE.diff','CHANGED_FILES.json','SOURCE_REVIEW_CANDIDATE.json','FOUR_FILE_FUNCTION_SCOPE.json','ACCEPTANCE.json','INHERITED_1540.json','ASSERTION_SOURCE_DIFF.json','ASSERTION_CHANGES.md','LINE_AND_BRANCH_EVIDENCE.json','COVERAGE.md'):
    text.append('| `amendment04_revision01_checks/'+file+'` | `'+sha(OUT/file)+'` |')
text += ['', '正式访问日志之前/之后均为第 '+str(after['last'])+' 条，SHA-256 `'+after['sha256']+'`；没有新增条目。当前 `amendment04/manifest.json` 保留原字节，不能拿它启动本次新源码；它必须在审查后按发行程序重新生成。','',
 '## 发行程序与边界','',
 '`RELEASE_PROCEDURE_AMENDMENT_04.md` SHA-256 `'+sha(TASK/'RELEASE_PROCEDURE_AMENDMENT_04.md')+'`。程序给出构建者/核对者、两个脚本及精确 SHA、成员表、独立审批输入、命令和“源码→manifest→tar→签署冻结→v3”的顺序，并在未经复审的源码/脚本变化时拒绝。构建/核对脚本本次仅静态解析，未运行发行；实际成员提取、两端安装核对及非真值绑定重核留给后续获准发行。','',
 '与本派发不符之处：无已知越界。证据限制：本机桩 SSH/合成数据不能证明 241 的实际挂载权限、训练状态、真实文件系统原子性、网络时序或正式预检结果；覆盖文件明确列出未获最终轨迹命中的行。后续真实环境核查、冻结部署与 truth 均等待各自授权，本次到此停止。','']
(TASK/'REPORT_CL286_AMENDMENT_04_REVISION_01.md').write_bytes(('\n'.join(text)).encode())
print(sha(TASK/'REPORT_CL286_AMENDMENT_04_REVISION_01.md'))
