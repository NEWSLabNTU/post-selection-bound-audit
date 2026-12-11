"""CL558 section 2: source-based scale facts only; do not edit or execute P14."""
from pathlib import Path
import ast,datetime,hashlib,json
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records'
T=B/'amendment04_revision09_candidate_r1/amendment04/cl286_truth.py'
D=B/'DESIGN_CL286_REVISION_09_FULL_SEQUENCE_CL540.md'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source=T.read_text(encoding='utf-8');lines=source.splitlines();tree=ast.parse(source)
nodes={n.name:n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))}
anchors={}
for needle in ["gains = np.concatenate",'np.savez(buffer','body = buffer.getbuffer()','needed = len(body)','available = shutil.disk_usage','if available - needed','target.parent.mkdir','with temporary.open','created = True','stream.write(body)','stream.flush()','os.fsync(stream.fileno())','os.rename(temporary, target)','except Exception as exc:','temporary.unlink(missing_ok=True)','except Exception as cleanup:',"receipt['raw_gains'] = persist_raw_gains",'receipt.update(status=\'stopped\', error=\'continuation payload persistence failed']:
    anchors[needle]=[i+1 for i,l in enumerate(lines) if needle in l and nodes['persist_raw_gains'].lineno<=i+1<=nodes['run_role'].end_lineno]
facts=dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),source=dict(path=str(T),sha256=sha(T)),design=dict(path=str(D),sha256=sha(D)),functions={n:dict(start=nodes[n].lineno,end=nodes[n].end_lineno) for n in ['persist_raw_gains','run_role']},anchors=anchors,memory_error_is_exception=issubclass(MemoryError,Exception),one_sequence_seconds=30161.337489,two_failure_sequences_hours=2*30161.337489/3600,scope='Static source facts and arithmetic from existing design, no fault execution, no measurement, no new reading of data.')
assert facts['design']['sha256']=='3a13062c782c6da1e5babc20d926d43ba6d87cf516e2aa3cedd60ddc13fc3a9c'
with (R/'P14_SCALE_FACTS.json').open('x',encoding='utf-8') as f:json.dump(facts,f,ensure_ascii=False,indent=2)
def link(needle):
    return '['+str(anchors[needle][0])+']('+T.as_posix()+':'+str(anchors[needle][0])+')'
body='''# CL558：P14 四种写入故障与规模的关系（源码事实，未演练）

写前读钟：{stamp}。原设计 SHA-256 `{designsha}`；候选 truth.py SHA-256 `{truthsha}`。原设计不修改，N 仍须全规模；F1/F2 的规模与时段留待审查方裁定。

共同行为：`run_role` 已完成 search、关闭访问并写完约简载荷，才调用可选 raw writer。writer 内普通 Exception（含 MemoryError）返回 not_written；只有这段可选写入失败不会主动把已 completed 的角色改为 stopped。随后原生产循环保存回执、等待应答并继续角色。这是代码路径事实，不是本轮已验证四种故障或后续 15 个角色全部通过。调用点见 {callline}；原设计对约简文件、报告科学字段、编号和后续角色的断言仍须执行。

| 故障 | 与规模有关的行为／本次可确定的事实 | 与规模无关的处理路径 | 小夹具注入可以证明与不能替代的内容 |
|---|---|---|---|
| 临时 write 抛 ENOSPC | `body` 已完整序列化在内存中；写入量随原始收益数组增长。真实大文件写至一部分时可能留下较大的临时文件；写、flush、fsync 的时间、I/O 及占用与字节量和文件系统状态有关。代码在打开成功后先置 created=True，所以 write 部分成功后再抛错会进入自己临时文件的清理。 | 捕获 OSError、记录原因、返回 not_written；created 且 temporary 非空时只 unlink 本次临时路径。unlink 本身是文件系统元数据／空间回收操作，不在 Python 中逐字节清空，但回收延迟可能随文件大小／系统状态变化。 | 小数据、同一生产循环可检验异常返回、真实残留临时文件的删除和后续角色继续。若注入在写第一字节前直接 raise，只证明空文件清理，不能声称已测“大文件写到一半”。不能由小夹具推出大文件 I/O 时间或空间回收峰值。 |
| concatenate 抛 MemoryError | `raw['shares']` 保留 chunks；np.concatenate 为合并数组分配内存，前面已完成的份额数组也仍存于 arrays。之后 np.savez 写 BytesIO，存在 chunks、合并数组和 ZIP 缓冲并存。数据量决定分配量、峰值 RSS、分配／释放成本；具体峰值要实测。 | MemoryError 属于 Exception；在 concatenate 处失败时 temporary 尚未建立、created=False，因此无临时文件可删，返回 not_written。合成 teacher 的访问和已完成约简不因这段异常自行重做。 | 定点 raise 可检验捕获、原因、约简保留及生产循环继续；不能证明真实大内存压力下分配能成功、进程存活或 RSS 足够。系统直接终止进程不会经过 Python except；本设计没有把这种终止列作普通 MemoryError 的等价测试。 |
| rename 抛 OSError | 到 rename 之前，完整 NPZ 已写入、flush、fsync；临时文件大小与数据量相关，失败后的清理需处理该大小的实际文件。 | rename 同目录临时文件到最终路径，不在 Python 中重写 payload；命名、异常捕获、只删除自己临时文件的逻辑不依赖窗数。 | 小文件可检验同一 rename 异常分支、目标不存在、只清自己的临时文件、回执与后续循环；不能替代失败前的全规模序列化／写入／fsync成本。N 全规模可测正常写入，但不是“大临时文件在 rename 失败时清理”的实测。 |
| 容量不足 | needed 为完整未压缩 NPZ 缓冲字节数，随 gains、offsets、ID 与元数据增长；检查发生在 concatenate、np.savez 之后，故不会提前避免这些内存分配。实际可用量取决于共享磁盘当时状态。 | 判定严格为 available−needed < cfg.free_bytes；相等允许继续。不足时直接返回 not_written，尚未创建目标父目录或临时文件。分支、原因字符串和后续控制流程与窗口数无关。 | 只在 writer 注入 disk_usage 的小夹具可证明比较方向、未写临时文件、后续循环；不能证明全规模 needed 的实际大小、当前共享磁盘余量，或规模下的 RSS。不得改 1 TB 生产门槛或让其他容量检查看到注入值。 |

清理的限制是源码事实：unlink 自己也可能抛 Exception，此时原因附加“temporary cleanup failed”后仍返回 not_written，而非保证临时文件必定消失。原设计要求注入案例目的地和临时文件清理成功，执行时仍必须逐个查看，不能仅因返回 not_written 就记为满足。

行锚点：拼接 {concat}；序列化 {savez}；容量判定 {capacity}；建立临时文件 {openline}；写入 {write}；fsync {sync}；rename {rename}；清理 {unlink}。完整函数边界与逐条锚点见 records/P14_SCALE_FACTS.json。

原设计单完整序列 30,161.337489 秒，F1+F2 两序列的基线合计 {hours:.6f} 小时（约 16.8 小时），由旧 h 实测拆项外推，不是本轮计时。小夹具走同一 15 角色／6 事务循环的实际耗时、可节省时数及全规模故障附加成本，本轮均未测；不能给出伪精确节省值。N 保持全规模可验证正常规模写成、严格切片重算和非空 P32；它不能自动覆盖四个故障下的资源峰值。

这份分析只区分覆盖范围，不变更 F1/F2 方案，不启动 P14，不把先前约 69 的负载当作当前读数；本次也没有新增服务器负载查询或判断 CL308/CL417 的实时进度。
'''.format(stamp=facts['at'],designsha=facts['design']['sha256'],truthsha=facts['source']['sha256'],callline=link("receipt['raw_gains'] = persist_raw_gains"),concat=link('gains = np.concatenate'),savez=link('np.savez(buffer'),capacity=link('if available - needed'),openline=link('with temporary.open'),write=link('stream.write(body)'),sync=link('os.fsync(stream.fileno())'),rename=link('os.rename(temporary, target)'),unlink=link('temporary.unlink(missing_ok=True)'),hours=facts['two_failure_sequences_hours'])
out=B/'NOTE_CL286_CL558_P14_SCALE_FACTS.md'
with out.open('x',encoding='utf-8',newline='\n') as f:f.write(body)
print(json.dumps(dict(path=str(out),sha256=sha(out),source_sha256=sha(T),design_unchanged=sha(D)==facts['design']['sha256'])))
