"""CL578 required stop report. No repair, test rerun, approval, SSH or N entry."""
from pathlib import Path
import datetime,difflib,hashlib,json,re
C=Path(__file__).resolve().parent;B=C.parent;O=B/'amendment04_revision09_cl568_n_r1';R=C/'records'
REPORT=B/'REPORT_CL286_CL578_N_R2_STOP_STAGE_ORDER.md';SUMS=B/'SHA256SUMS_CL286_CL578_N_R2_STOP.txt'
LOG=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl');BOUNDARY='9cfb6ec443e12cb7edb17f2907e49d482d8525b32a51dccad81a17d5cadc6d48'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
load=lambda p:json.loads(Path(p).read_bytes())
def write(p,s):
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(s)
def save(p,v):write(p,json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def block(v):return '```json\n'+json.dumps(v,ensure_ascii=False,indent=2)+'\n```'
def link(p):p=Path(p);return '['+str(p)+']('+p.as_posix()+')'
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat();before=sha(__file__);save(R/'assembly.before.json',dict(at=stamp,script_sha256=before))
# Identity/compilation for the retained stopped artifacts only. No acceptance rerun.
oldrows=[]
for name,h in load(R/'R1_BASELINE.json').items():
    observed=sha(name);oldrows.append(dict(path=name,expected=h,observed=observed));assert observed==h
frozen=[]
for row in load(R/'FOUNDATION.json')['checks']:
    observed=sha(row['path']);assert observed==row['expected'];frozen.append(dict(row,observed=observed))
review=[]
for name,h in load(C/'REVIEW_IDENTITIES.json').items():
    observed=sha(C/name);assert observed==h;review.append(dict(path=name,expected=h,observed=observed))
save(R/'FINAL_PRESERVATION.json',dict(r1=oldrows,foundation=frozen,r2_review=review,unchanged=True))
compiled=[]
for p in sorted(C.rglob('*.py')):compile(p.read_bytes(),str(p),'exec');compiled.append(dict(path=str(p),sha256=sha(p)))
save(R/'STATIC_COMPILE_FINAL.json',dict(files=compiled,meaning='syntax only; failed restart test not rerun'))
outputs=(R/'resume_tests.supervisor.stdout.txt').read_text(encoding='utf-8');observations=[json.loads(line) for line in outputs.splitlines() if line.startswith('{')]
assert [r['case'] for r in observations]==list('abcdefgh')
first=(R/'resume_tests.supervisor.stderr.txt').read_text(encoding='utf-8');assert 'stage chain conflict' in first
raw=load(R/'STAGE_ORDER_RAW.json');stage=[dict(name=r['name'],sha256=r['sha256'],**json.loads(r['raw'])) for r in raw['lexical_order']]
duplicates={}
for row in stage:duplicates.setdefault(row['name'].split('_')[0],[]).append(row['event'])
duplicates={k:v for k,v in duplicates.items() if len(v)>1}
save(R/'FAILURE_EVIDENCE.json',dict(first_error=first,completed_cases=observations,raw_stage_order=stage,equal_timestamp_groups=duplicates,test_exit=load(R/'resume_tests.supervisor.after.json'),decision='STOP; no code change or test rerun'))
diffroot=R/'final_diffs';diffroot.mkdir();changes=[]
sources=sorted(p for p in C.rglob('*') if p.is_file() and not p.is_relative_to(R))
for p in sources:
    rel=p.relative_to(C);q=O/('approve_n_r1.py' if rel.as_posix()=='approve_n_r2.py' else rel)
    diff=diffroot/(rel.as_posix().replace('/','__')+'.diff')
    old=q.read_text(encoding='utf-8') if q.exists() else '';new=p.read_text(encoding='utf-8')
    write(diff,''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=str(q) if q.exists() else '/dev/null',tofile=str(p))))
    changes.append(dict(path=str(p),old_sha256=sha(q) if q.exists() else None,new_sha256=sha(p),equal=q.exists() and q.read_bytes()==p.read_bytes(),diff=str(diff)))
save(R/'SOURCE_DIFFS_FINAL.json',changes)
calls=[];bounds=[]
with LOG.open(encoding='utf-8') as f:
    for i,line in enumerate(f,1):
        row=json.loads(line);p=row.get('payload',{});assistant=(p.get('type')=='message' and p.get('role')=='assistant') or p.get('type')=='agent_message'
        msg=p.get('message') or ''.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
        if assistant and BOUNDARY in msg and msg.strip().startswith('已保存：'):bounds.append(i)
        if p.get('type') in ('function_call','custom_tool_call'):calls.append(dict(line=i,timestamp=row.get('timestamp'),payload=p))
assert bounds;start=bounds[-1];calls=[r for r in calls if r['line']>start];assert 'assemble_stop_report.py' in json.dumps(calls[-1])
pattern=re.compile(r'\b(?:rm|rmdir|mv|kill|taskkill|Stop-Process|Remove-Item|Move-Item|Set-Content|Out-File)\b|unlink|os\.(?:rename|replace|_exit)|write_(?:text|bytes)|apply_patch|exec_command|\.py\b',re.I)
matches=[r for r in calls if pattern.search(json.dumps(r['payload'],ensure_ascii=False))]
scope=dict(source=str(LOG),boundary_line=start,boundary_sha256=BOUNDARY,last_line=calls[-1]['line'],calls=len(calls),matches=len(matches),server_connections=0,subagents_used=False)
save(R/'TOOL_SCAN_CL578.json',dict(scope=scope,matches=matches));write(R/'ALL_TOOL_CALLS_CL578.jsonl',''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in calls))
body='# CL578：N r2 首次接续测试失败，已停下\n\n写前读钟：'+stamp+'（UTC+08:00）。\n\n'
body+='## 状态与请审查方裁定的事项\n\nN r2 **尚未通过验收，不可启动**。构建与静态编译完成，但第一次本机替身测试在 i 场景重建 Journal 时出现 stage chain conflict。按 CL578 §4、§5 保存首次输出并停下，没有改被测代码、测试预期或重跑。r1 原目录保持不变，本轮没有连接服务器、生成 N 批准文件、上传、准备或运行 N。\n\n'
body+='诊断确认：阶段文件名用 time.time_ns() 加随机 UUID，恢复时按文件名字典序读取；本机连续写出的 validated 与 negative1 获得相同时间戳。UUID 排序把后写的 negative1 放到 validated 前面，previous 摘要链于是冲突。这是 r2 的持久化实现问题，不只是测试解析问题，不能按“自己的测试工具出错”自行放宽。\n\n请审查方裁定后续修订：建议另存版本，使用可证明的链顺序（例如按 previous 摘要构成唯一完整链，并拒绝分叉/缺口；或独占的单调序号），保留所有记录、原测试十场景和三个负例不变。此次没有实施此建议，也未继续排查或修复其他实现细节。\n\n'
body+='## 基础与保留范围\n\nCL578 SHA-256 已按脚本核对：`e1185bafa6fadf8eae312455be15c49a9b80fdfa8bc04b7e97d212806500a98c`。基础检查为 58 项：派发 1、r1 REVIEW_IDENTITIES 37、点名驱动/批准脚本 2、候选 18。基础原始输出 '+link(R/'foundation.stdout.txt')+'。交付装配只重核保存的身份以证明没有改变旧包，并未重跑失败测试：'+link(R/'FINAL_PRESERVATION.json')+'。\n\n'
body+='新草稿目录：'+str(C)+'。规划远端根 `/home/thsxw/cl131/cl286_noise_controls_execution/cl578_p14_n_r2_01`，本机根 `'+str(B/'p14nc578_r2_01')+'`，运行记录目录 `n_resume_records`。这些只写在未执行的草稿中，未查询或创建远端根。r1 所有 n_sources、candidate 子树、production_config.json、production_binding.json、RAW_EXPECTATIONS.json 与锁持有器均复制原字节；详见文件对比。原候选 18 文件仍与 CL540 绑定相符。原收益与 NPZ 字节预期由 build_r2.py 从已接受 READONLY_RESULT.json（d65593bd22c39e8968b068459184fae77690602f6dd53df3e8c3001165a8b3c3）读取比较；输出 '+link(R/'build.stdout.txt')+'。\n\n'
body+='## 草稿设计及阶段判断依据（未完整验证）\n\n'
body+='| 阶段 | 依据 | 草稿动作 |\n|---|---|---|\n'
for a,b,c in [
 ('a 准备运行','prepare_N/intent、launch、worker；原控制模块 poll 返回 running','只轮询，不发 launch'),
 ('b 准备完成，本机未就绪','done.json、result_sha256，阶段 local_ready 不存在','fetch 校验每个文件与结果 SHA；在新 staging 完成并 fsync 后无覆盖发布 local root'),
 ('c 本机就绪，首代未启动','local_ready；远端 launches 为空且无 first_intent','检查窗口，持久化 first_intent，再生产控制端首次 launch'),
 ('d 第一代运行','launches/0001.json；没有同代终态','生产 --attach truth_run_01，仍只应答 sequence < 5'),
 ('e 第一代 ack_timeout、无 raw_before','第 1 代 terminal.status=ack_timeout','保存 timeout；采集 raw；再确认第 2 代未开始，然后 fsync raw_before'),
 ('f raw_before 已有、无第 2 代','raw_before 与无 continue_intent','fsync continue_intent，再生产 --continue truth_run_01 一次'),
 ('g 第二代运行','launches/0002.json；无同代终态','--attach，不再 continue'),
 ('h 第二代完成','terminal completed；controller_session.action、remote_final_status.launch.generation、C1 ack、唯一 publication.json','选完成会话，核前五回执、raw 前后、日志编号及唯一完整报告段；重建 through47；逐个反例一次'),
 ('i 比较运行','negative1/negative2 已落盘；comparison/prepare_N 的原 poll 返回 running','只轮询；本次在加载本地阶段链时失败，尚未执行该动作'),
 ('j 比较完成','comparison/prepare_N/done.json 绑定 result.json','取回并核摘要，fsync completed，再写 NATIVE_RESULT.json')]:body+='| '+a+' | '+b+' | '+c+' |\n'
body+='\n不确定或冲突状态一律停：已有本地一次性意图而远端结果无法确认，不重发；第 2 代已有而 raw_before 缺失则停；反例 intent 已有但结果未完成则停；比较没有完成且进程已不在则停。截断阶段 JSON 保留原文件，另存新诊断名后停；不会猜测丢失的转换。此路径的额外测试尚未运行。\n\n'
body+='through47 草稿调用原 CT.inspect_journal(recover=True)，按原日志副本的字节匹配找到第 48 条起点，并用 CT.existing_receipt 验证第 47 条及其 before/after 摘要，输出偏移和前后两段 SHA；没有另写日志恢复。该行为尚未运行验证。发布检查允许 append_success 已完成而 publication 尚未落盘的接管会话记录 appended=False，但要求唯一 publication、完成第 2 代且 C1 已应答，并验证任务 REPORT 中完整段和摘要恰好一次；这不是只检查一个布尔值，仍待审查。\n\n'
body+='## 比较脱离终端与批准脚本\n\n比较目录复制了 r1 的 p14_prepare_control.py、p14_detached_worker.py 原字节；没有新写 Popen/setsid 等脱离终端机制。新增任务体仅调用未改的 p14_compare.py 并把结果送给原 worker；比较许可适配器在已完成第 2 代后调用原 approval(starting=False)，保留其他约束。故按 §4 不运行新 241 探针。本轮 0 次 SSH，未验证真实远端比较运行。\n\n'
body+='approve_n_r2.py 另存并绑定 r2 驱动、上传器、锁持有器、payload 与本地辅助清单；CL568 F4 六项要求和原正式日志 SHA/编号 46 保留，窗口仍来自未来 --hours。脚本只静态编译，未执行；本轮没有读取或列举正式日志、真实 H5/HDF5、确认集或封存集。\n\n'
body+='## 首次测试范围与原始输出\n\n测试预期在 test_resume.py 执行前已保存。'+link(R/'resume_tests/EXPECTED.json')+'；'+link(R/'resume_tests.supervisor.stdout.txt')+'；'+link(R/'resume_tests.supervisor.stderr.txt')+'。a–h 的 observed 与 expected 相同，i 在重读阶段链时异常，未到其预期轮询动作；j、三个规定负例以及后面的时间窗/C1/fetch/截断 JSON 附加检查均未执行。不能写成 10/10 或 13/13。\n\n'
body+=block(observations)+'\n\n首次异常：\n\n```text\n'+first+'\n```\n\n'
body+='测试使用真实 execute_step、Journal 和 Driver.perform，但远端响应、控制端运行、物化和反例体均为替身。没有执行生产控制端或 N 的入口。测试与被测脚本运行前后 SHA 未变，记录 '+link(R/'resume_tests/before.json')+'、'+link(R/'resume_tests/after.json')+'。\n\n'
body+='## 只读诊断\n\n诊断脚本 diagnose_stage_order.py 只打印 i 的本地文件名字典序、原文与摘要；不修复，不重新判通过。'+link(R/'STAGE_ORDER_RAW.json')+'；'+link(R/'stage_order_diagnostic.supervisor.stdout.txt')+'。\n\n'+block(stage)+'\n\n相同时间戳组：\n\n'+block(duplicates)+'\n\n'
body+='## 静态编译、每个文件相对 r1 的差异\n\n静态 compile '+str(len(compiled))+' 个 Python 文件，只证明语法；不证明恢复正确。'+link(R/'STATIC_COMPILE_FINAL.json')+'。最终 diff 全部另存，包含相同文件的空 diff；未覆盖初次构建 diff。\n\n| 文件 | r1 SHA | r2 SHA | 相同 / diff |\n|---|---|---|---|\n'
for row in changes:body+='| '+link(row['path'])+' | `'+str(row['old_sha256'])+'` | `'+row['new_sha256']+'` | '+str(row['equal'])+' / '+link(row['diff'])+' |\n'
body+='\n## 工具范围及破坏性命令扫描\n\n'+block(scope)+'\n\n'+link(R/'ALL_TOOL_CALLS_CL578.jsonl')+'；'+link(R/'TOOL_SCAN_CL578.json')+'。范围仅为点名文件、本任务目录和本会话记录；无子代理。实际删除、移动覆盖、kill、已交付 r1 文件写入均 0。新源码含未来 staging 的不覆盖 MoveFileExW、进程启动及 SSH 字符串，未执行这些 N 路径。测试仅使用本机替身新目录。下面附全部词法/脚本命中原文；源码字符串出现不等于执行。\n\n'
files=sorted(p for p in C.rglob('*') if p.is_file());body+='## 文件摘要索引\n\n| 路径 | SHA-256 |\n|---|---|\n'
for p in files:body+='| '+link(p)+' | `'+sha(p)+'` |\n'
body+='\n索引为生成报告前快照；最终清单覆盖报告、assembly.after.json 与其余已完成文件。清单不含自身及含清单 SHA 的 DELIVERY_CL578.json，以免循环摘要。\n\n## 原始工具调用\n\n'
for row in matches:body+='日志行 '+str(row['line'])+'\n\n'+block(row)+'\n\n'
write(REPORT,body);assert sha(__file__)==before
save(R/'assembly.after.json',dict(script_sha256=before,unchanged=True,report_sha256=sha(REPORT),status='STOP_TEST_FAILED'))
paths=sorted(set(p for p in C.rglob('*') if p.is_file())|{REPORT});write(SUMS,''.join(sha(p)+'  '+p.as_posix()+'\n' for p in paths))
delivery=dict(report=dict(path=str(REPORT),sha256=sha(REPORT)),manifest=dict(path=str(SUMS),sha256=sha(SUMS),files=len(paths)),status='STOP: required case i stage chain conflict; no code repair or rerun; awaiting ruling')
save(R/'DELIVERY_CL578.json',delivery);print(json.dumps(delivery,ensure_ascii=True),flush=True)
