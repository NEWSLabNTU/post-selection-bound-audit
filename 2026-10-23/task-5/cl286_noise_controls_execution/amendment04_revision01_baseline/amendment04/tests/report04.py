"""Render the self-contained pre-review report only after every selected check passes."""
from datetime import datetime
import ast
import hashlib
import json
from pathlib import Path

PKG=Path(__file__).resolve().parents[1];TASK=PKG.parent;OUT=TASK/'amendment04_checks';VER=TASK/'amendment04_work/verified'
FULL=TASK/'amendment04_work/final/fullscale_ext4_verified'
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def cell(x):
    rendered=json.dumps(x,ensure_ascii=False,sort_keys=True)
    if len(rendered)>4000:
        value=x
        if isinstance(value,str):
            try:value=ast.literal_eval(value)
            except (ValueError,SyntaxError):pass
        canonical=json.dumps(value,ensure_ascii=False,sort_keys=True)
        return f'完整结构共 {len(value)} 项；规范化 SHA-256 `{hashlib.sha256(canonical.encode()).hexdigest()}`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。'
    return rendered.replace('|','&#124;').replace('\n','<br>')
def artifact(p):return f'`{p}` — SHA-256 `{sha(p)}`'
acc=load(OUT/'ACCEPTANCE.json');assert acc['passed'] and acc['inherited_assertions']==1270
complete=load(VER/'completion.json');assert complete['passed']
for name,want in complete['production_sha256'].items():assert sha(PKG/name)==want
inventory=load(OUT/'PRE_REVIEW_SOURCE_SHA256.json')
for name,want in inventory['files'].items():assert sha(PKG/name)==want,name
scope=load(OUT/'FUNCTION_SCOPE04.json');mapping=load(OUT/'INHERITED_1270.json')['mapping'];full=load(FULL/'FULLSCALE_SUMMARY.json')
before=load(OUT/'JOURNAL_BEFORE_TESTS.json');after=load(OUT/'JOURNAL_AFTER_TESTS.json')
assert before['sha256']==after['sha256'] and before['last']==after['last']==46
gate=load(OUT/'PRE_REVIEW_GATE.json');assert not any(gate[k] for k in ('amendment04_package_exists','amendment04_freeze_exists','bindings_v3_exists'))
progress=load(TASK/'amendment03_checks/FORMAL_PREFLIGHT_RETRY_01_EXIT.json') if (TASK/'amendment03_checks/FORMAL_PREFLIGHT_RETRY_01_EXIT.json').exists() else json.loads((TASK/'amendment03_checks/PREFLIGHT_RETRY_01_PROGRESS.jsonl').read_text(encoding='utf-8').splitlines()[-1])
(OUT/'AMENDMENT03_STATUS_AT_REVIEW.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
md=['# CL286 修订 04：复审前回报','',f'写入时间：{datetime.now().astimezone().isoformat()}。',
    f'本机实现与选定最终测试完成：**{len(acc["checks"])} 条断言通过，修订 03 的 1270/1270 条断言逐条映射复跑，17/17 个继承场景通过**。',
    '**停在独立复审关口。修订 04 未冻结、未部署、未连接 241、未运行正式预检或真值阶段。** v3 绑定与正式部署包须在复审通过后生成，部署还须等待正在运行的修订 03 重试结束。此报告不授予真值执行许可。','',
    '开发集 H5 打开/get/哈希读取为 0；新模型前向为 0；正式访问日志追加为 0。所有新执行测试只使用本机合成数据和桩 SSH。Windows 电源设置仅查询。',
    f'正式日志末条仍为第 {after["last"]} 条，前后 SHA-256 相同：`{after["sha256"]}`。','',
    '## 交付与身份','',
    '路径以本机绝对路径为准；下列源码清单是未冻结的复审快照，不是部署 manifest。amendment04/manifest.json 仍为继承占位，不能认证已修改的源码。','']
for p in [OUT/'SOURCE_DIFF.patch',OUT/'SOURCE_CHANGES.json',OUT/'PRE_REVIEW_SOURCE_SHA256.json',OUT/'ACCEPTANCE.json',
          OUT/'INHERITED_1270.json',OUT/'FUNCTION_SCOPE04.json',OUT/'ASSERTION_SOURCE_DIFF.json',OUT/'USER_ASSERTION_RULING.json',
          OUT/'CORRUPTION_TARGET_COMPARISON.json',
          OUT/'PRE_REVIEW_INPUTS.json',OUT/'PRE_REVIEW_GATE.json',OUT/'COVERAGE.md',OUT/'LINE_AND_BRANCH_EVIDENCE.json',
          VER/'EXECUTIONS.json',VER/'completion.json',VER/'VERIFIED_LOCAL_EVIDENCE.tar.gz',
          FULL/'FULLSCALE_SUMMARY.json',FULL/'FULLSCALE_LOCAL_EVIDENCE.tar.gz',VER/'extras/EXTRAS_LOCAL_EVIDENCE.tar.gz']:
    md+=['- '+artifact(p)]
md+=['','六个指定输入逐一核对 SHA，全部相符。修订 03 原 manifest 与其 32 个成员逐项保持原字节；其已有运行未被本次开发停止或重启。','',
     '## 改动及派发对应','',
     '| 条目 | 实现与结果 |','|---|---|',
     '| T1 | 短 SSH 发起 setsid/nohup 后退出；标准输入为 /dev/null。运行目录保存 PID、进程组、start ticks、boot ID、冻结/绑定 SHA、运行编号和启动历史，文件锁拒绝重复启动。 |',
     '| T2 | 原子持久化 journal/*.receipt.json 与 *.ack.json；上一回执未应答不开始下一角色。心跳独立线程写入；24 小时应答期限持久化，超时保留停止报告。 |',
     '| T3 | 每次 SSH 有 60 秒进程超时；生产配置轮询 30 秒、失败重连 60 秒，无重试次数上限。控制端核对回执、幂等记日志、落盘应答并读取摘要确认。同键不同内容停止。 |',
     '| T4 | --attach 读取原启动与心跳、对齐回执/日志/应答；从不发起远端新启动。启动 SSH 返回 255 后只轮询既定运行编号，不重复派发启动。 |',
     '| T5 | --continue 要求原进程及其进程组已不在，同冻结/绑定/目录；预检复用通过的步骤。真值复用已完成角色及应答，opened 无 actual 一律拒绝。现有真失败不自动接续；训练等待可接续。真值接续仍须另行先回报审查。 |',
     '| T6 | transport 精确为 30 / 60 / 24 / 60；除 T8 明示的追加两份依据外，全部原配置值保持不变。 |',
     '| T7 | 只有绑定结束记录存在且 PID 588710 已不在才视为结束。结束后记录用时；仍运行时的 1800 秒规则原样保留，并测试等于 1800 和超过 1800 两侧。 |',
     '| T8 | 新目录、包文件名、冻结名、日志键与标题使用 04；两份新增依据在本机按原字节保存。冻结、v3 绑定及 241 复制核对留在复审通过之后。 |','',
     '接续增加 A 的标量 IPC 检查点（*.result.json），只保留原有归约后的 P/mean/worst/P32/n 与窗口/日/录制/L_w/H 元数据；不保留真值坐标、轨迹、逐帧误差或逐抽样向量。检查点摘要进入实际回执，接续先核对摘要，不再次打开该角色。它是接续状态，不是新增研究结果。',
     'run_role 的数值计算、访问与关闭部分，以及 run_truth_stage 的数值汇总块，另有整块字节摘要相等断言。未改分析、角色、构造算例、vendor、旧依据、预算、容量线或数值门槛。',
     '新副本中移除了 prepare_release.py、release.py、release03.py 三个旧发布辅助脚本；它们固化旧绑定版本及直接发布流程，不属于继承验收断言。原文件仍保留在 amendment03 中。复审后可以从已批准源码快照在包外生成 manifest/tar/冻结/v3，不必改研究执行代码。','',
     '## 测试清单','', '| 场景 | 通过断言数 |','|---|---:|']
for name,count in acc['counts'].items():md.append(f'| {name} | {count} |')
md+=['','| 派发测试 | 具体最终证据 |','|---|---|',
     '| 1 继承全部断言 | INHERITED_1270.json：每个 prior_id 仅映射一次；数值断言不允许兜底归类。 |',
     '| 2 长步骤杀控制端后接回 | lifecycle04 kill_attach：原 PID 保持、角色开关各一次、15 条日志和 15 份文件应答。 |',
     '| 3 等应答时断网 | lifecycle04 network_wait：控制端不退出、远端等候、A2 未开，恢复后完成原运行。 |',
     '| 4 远端应答落盘后控制端崩溃 | lifecycle04 proof_crash：本机日志已提交、确认文件尚未写，attach 不重复追加。 |',
     '| 5 同键内容冲突 | transport04 authoritative idempotency、Windows full M5、lifecycle04 conflicting_entry：停止报告、日志字节保留、无错误应答。 |',
     '| 6 应答超时 | transport04 acknowledgement timeout、lifecycle04 ack_timeout：实际本机模拟远端写 STOP_REPORT，下一角色没有打开。 |',
     '| 7 两角色之间中断后接续 | lifecycle04 between_roles：复用 A1 的 payload/actual/receipt/ack 原字节，最终每角色仍只开一次。 |',
     '| 8 打开后未完成 | lifecycle04 interrupted_open：拒绝 continue、打开次数不增加、不新增启动代次。 |',
     '| 9 h 前接续 | lifecycle04 preflight_continue：a–g 原字节摘要保留，并把重调这些步骤的函数替换为失败探针。 |',
     '| 10 活进程重复启动 | RunSession 锁测试及 kill_attach 中实际重复 launch 拒绝，原 PID 未变。 |',
     '| 11 训练结束 / 运行中 | transport04 training completed guard；paused_training 检查 rc=75 后接续、旧终止记录不误判新代次。 |',
     '| 12 全规模断开接回 | 下节：2915/2455、原 PID、单次启动、一次杀控制端后 attach、预检 a–j 通过。 |','',
     '所有测试计时缩短仅存在于合成夹具配置；生产配置保持 T6 指定值。24 小时超时用缩短夹具期限触发，未实际等待 24 小时。原有小夹具的 7/6、15 次访问、角色一次打开等期望未放宽。Linux CLI 用 flock 替代 Windows 句柄函数；原生 Windows 另测实际句柄、幂等日志、冲突与电源查询。','',
     '## 全规模合成彩排与限制','',
     f'窗口 {full["windows"]}；可替换窗口 {full["replaceable"]}；run_id `{full["launch"]["run_id"]}`；原 PID `{full["launch"]["pid"]}`；启动请求 {full["launch_requests"]} 次；最终代次 {full["terminal"]["generation"]}。',
     f'人为控制端中断：{cell(full["controller_kills"])}。',f'控制端会话：{cell(full["controller_sessions"])}。','',
     '| 角色 | 状态 | 秒 | 峰值 RSS 字节 | 写出字节 | get |','|---|---|---:|---:|---:|---:|']
h=full['report']['checks']['h']['evidence']
for name,row in h['roles'].items():md.append(f'| {name} | {row["status"]} | {row["seconds"]:.6f} | {row["peak_rss_bytes"]} | {row["written_bytes"]} | {row.get("receipt",{}).get("gets","—")} |')
md+=['',
     '**C1 和 CL168 按既有、未修改的合成彩排规则在写入前停止。** C1 的 boundary=2455、switching=0，打开/get 均为 0；CL168 沿用合成支持门槛停止。没有放宽门槛来强迫完成，不能把这两行写成完整计算通过。h 的通过语义与修订 03 的 rehearsal 函数完全一致。',
     f'完整 15 次访问时长估计：{cell(h["estimated_15_access_seconds"])}（不可用）；合成外推下界 {h["measured_extrapolation_lower_bound_seconds"]:.6f} 秒。该下界不含开发集 H5 延迟，不作为正式运行耗时承诺。','',
     '## 函数级范围证明','',
     '允许改动的原函数只有下表标明“允许”的项目；其余每个函数逐字节摘要相等。包含嵌套函数与装饰器所在行。函数源码位置与完整结构见 FUNCTION_SCOPE04.json。','',
     '| 文件 / 原函数 | 许可 | 修订 03 SHA-256 | 修订 04 SHA-256 | 依据 |','|---|---|---|---|---|']
for file,data in scope['functions'].items():
    for row in data['existing']:
        md.append(f'| {file} / {row["function"]} | {"允许" if row["allowed_change"] else "逐字节不变"} | `{row["old_sha256"]}` | `{row["new_sha256"]}` | {row["basis"]} |')
    md+=['',f'{file} 新增函数（传输 / 接续或 T7）：'+', '.join('`'+n+'`' for n in data['new_functions'])+'。','']
md+=['## 断言调整：逐条旧 / 新 / 依据','',
     '用户在本会话明确授权只调整传输行为与范围断言；原文留在 USER_ASSERTION_RULING.json。以下列出所有有语义调整的继承断言，包括期望值仍为 True 但读取证据方式变化的项目。','',
     '| 断言名 | 旧期望 / 方式 | 新期望 / 方式 | 派发及授权 |','|---|---|---|---|',
     '| success255 CLI exit | 启动 SSH 返回 255，控制端退出 255 | 原进程还在时重连并完成；死进程无完成报告时 rc=1 且写本机停止报告 | T3/T4；用户第 (1) 类 |',
     '| stop stderr drained | 单个 run.stderr.txt >65536 字节 | 短连接证据中的 stderr 文件总量 >65536 字节 | T1/T3；用户第 (1) 类；阈值未变 |',
     '| preflight stderr drained | 同上 | 同上 | T1/T3；用户第 (1) 类 |',
     '| success255 stderr drained | 同上 | 同上 | T1/T3；用户第 (1) 类 |',
     '| journal acknowledgement | 从标准输入读取原 ack | 从身份匹配的原子 ack 文件返回原 ack | T2；用户第 (1) 类 |',
     '| journal wire format | stdout 的 CL286_ACCESS JSON 等于回执 | journal 文件中 payload 等于同一回执 | T2；用户第 (1) 类 |',
     '| wrong acknowledgement rejected | 旧 stdin 应答错误文本 authoritative log acknowledgement failed | 文件应答身份不符文本 acknowledgement does not identify this receipt | T2；用户第 (1) 类 |',
     '| protected source unchanged cl286_truth.py | 整文件与前版相等 | 仅列明函数可改；其余 9 个原函数逐字节相等；数值访问块和汇总块另外相等 | T1/T2/T4/T5；用户第 (2) 类 |',
     '| all prior config values unchanged | 去除修订 03 已增项目后等于修订 02 | 同样比较，再剥离 T6 明示新增 transport；另与修订 03 全配置比对，除 T6/T8 外原值完全相等 | T6/T8 的范围检查；原配置数值不变 |',
     '| exactly three authorities appended | 相对修订 02，修订 03 新增依据恰为 3 | 原修订 03 子集仍恰为 3，另单独断言修订 04 只新增指定 2 份且 SHA 相等 | T8 的依据追加与回执元数据；不是访问或分析计数变更 |']
for row in load(PKG/'config.json')['access_authorities'][-5:-2]:md.append(f'| authority copied exactly {row["name"]} | 从固定 amendment03_authority 取原文件核 SHA | 从该条原路径所属目录取同一文件，期待 SHA 不变 | T8；原三份依据未改 |')
md+=['',
     '其余原断言表达式保持原样（或仅修订字样替换）。新增四条原生 Windows 幂等/冲突检查与两份依据的 24 条元数据检查是新增覆盖，没有替换原断言。原 1270 条中的运行时文件 SHA、临时路径等不是固定数学 oracle；仍使用原来的相等关系，具体旧值、新值与分类全部列在下面。','',
     '| prior_id → current_id / 断言 | 旧记录的期望 | 新记录的期望 | 依据 / 分类 |','|---|---|---|---|']
for row in mapping:
    if 'prior_expected' in row:
        md.append(f'| {row["prior_id"]} → {row["current_id"]} / {row["case"]}: {row["name"]} | {cell(row["prior_expected"])} | {cell(row["current_expected"])} | {row["expected_change"]} |')
md+=['','## 迭代记录、复审边界','',
     '早期本地失败与结果未被删除，也未计入最终通过：心跳替换时的 exists/open 竞态改为直接可选读取；接续等待新 launch.request 以避免误读上一代 paused terminal；开发中源码变动触发过旧夹具身份拒绝，最终重跑记录了整个批次前后源码 SHA 一致。WSL 临时目录的测试路径白名单遗漏已修正，完整合成输入在尚未启动任何模拟远端前被复用，保留了原失败记录。',
     'Windows 挂载盘与本机 Linux 临时盘的遍历顺序不同：14 份文件摘要字典只是 repr 顺序不同，各项实际相同；另一个损坏注入用例原代码以 next(rglob) 选一份合成 NPZ，目标随顺序变化。已核验两次共同的 246 份原始摘要、同一个追加损坏字节串、每次恰一份损坏目标，以及测试前后不写入的原断言；没有更改该断言或任何分析期望。',
     '最初 Windows 挂载盘上的全规模夹具构建在任何模拟远端启动前停止并留存 BUILD_RELOCATION.json；随后在本机 /tmp/cl286_amendment04_tests 完成。所有选定最终测试的完整证据已归档回 D:，不是在 241 上运行。',
     '覆盖率只纳入最终生产源码 SHA 匹配的跟踪；每条未观测行及证据限制列于 COVERAGE.md。强制退出可能来不及写 trace，未观测不等于确认未执行；没有声称全部分支均已覆盖。全部最终断言与其文件摘要在 ACCEPTANCE.json。','',
     '修订 03 运行编号 `20261119T235215-1795103535043575700` 的本机最新状态快照：',
     '```json',json.dumps(progress,ensure_ascii=False,indent=2),'```','',
     '该旧运行未由修订 04 停止或重启。新派发要求的独立复审尚未发生，所以未生成修订 04 冻结、部署包或 v3 绑定；也没有修订 04 正式 a–j 预检结果。T8 中 v3 的逐项绑定复核及两份依据的 241 复制核对须在后续已授权冻结部署阶段完成。',
     '与原“只改版本字样”测试条款的差异仅为本会话批准的上述传输/范围调整，以及 T8 要求的依据元数据；没有修改分析、计数、门槛、15 次预算、一次打开、容量或运行中 30 分钟的原断言。','']
report=TASK/'REPORT_CL286_AMENDMENT_04_PRE_REVIEW.md';report.write_text('\n'.join(md),encoding='utf-8')
print(str(report));print(sha(report))
