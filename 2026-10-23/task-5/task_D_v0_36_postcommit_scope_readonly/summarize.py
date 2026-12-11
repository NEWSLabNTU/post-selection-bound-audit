import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,o):
    with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2,sort_keys=True);f.write('\n')
data=[json.loads(l) for l in (R/'SERVER_EVIDENCE.jsonl').read_text().splitlines()]
assert data[-1]['kind']=='final' and data[-1]['status']=='READ_ONLY_COMPLETE'
test=[r for r in data if r['kind']=='isolation_recording'];prod=[r for r in data if r['kind']=='production_first_recording']
b6=next(r for r in data if r['kind']=='batch6_metadata_only');source=next(r for r in data if r['kind']=='source_path_evidence')
assert len(test)==2 and len(prod)==4 and test[0]['committed_minus_current']==8192 and test[0]['tree_sha_equal'] is False
assert test[1]['committed_minus_current']==0 and test[1]['tree_sha_equal'] is True
assert all(r['committed_minus_current']==8192 and r['tree_sha_equal'] is False for r in prod)
assert all(r['stable_during_reads'] for r in test+prod+[b6])
assert all([x['path'] for x in r['post_commit_ctime_candidates']]==['.runtime/tmp'] for r in [test[0],*prod,b6])
rows=[]
for r in test+prod+[b6]:
    label=('isolated-tiny-01/rec'+str(r['ordinal'])) if r['kind']=='isolation_recording' else r.get('batch_id','train-s02-batch-0006')+'/rec0'
    candidates=r['post_commit_ctime_candidates']
    rows.append({'label':label,'committed_bytes':r['ledger_committed_bytes'],'current_allocated_bytes':r['current_allocated_bytes'],
       'committed_minus_current':r['committed_minus_current'],'tree_sha_equal':r['tree_sha_equal'],
       'original_tree_sha256':r['original_tree_sha256'],'current_tree_sha256':r['current_tree_sha256'],
       'committed_unix_ns':r['committed_unix_ns'],'commit_plus08':r['commit_plus08'],
       'post_commit_ctime_candidates':candidates,'scene_files_hashed_this_probe':r['scene_files_hashed_this_probe']})
summary={'schema':'task-d-postcommit-scope-readonly-v0.36','status':'POSTCOMMIT_FIRST_RECORDING_DRIFT_CONFIRMED_CAUSAL_MODULE_UNPROVEN',
 'server_header_time':data[0]['server_date'],'local_capture':json.loads((R/'CAPTURE.json').read_text()),'comparisons':rows,
 'observed_pattern':'isolated rec0 and production batch2-6 rec0 lose 8192 allocated bytes; rec0 whole-tree SHA differs where measured; isolated rec1 stable',
 'metadata_candidates':'only .runtime/tmp has ctime later than commit among current non-scene files/directories in every changed root',
 'source_proof':{'production_entry':{k:source['production_entry'][k] for k in ('path','sha256')},
   'dispatcher':{k:source['dispatcher'][k] for k in ('path','sha256')},'tempfile':{k:source['tempfile_cache'][k] for k in ('path','sha256')}},
 'source_semantics':['configure_process points all task temp/cache environment variables inside the recording commit tree',
   'recording dispatcher executes converter synchronously within one process and restores only os.environ after each recording',
   'Python 3.9 tempfile.gettempdir caches first selected path in module-global tempdir; later environment restoration alone does not reset it'],
 'not_proven':['which specific module created/deleted the original temporary files','original names/sizes/hashes of absent auxiliary entries',
   'that cache reuse rather than another process caused the change','that directory ctime proves a file-content write',
   'all published scene or metadata contents are unchanged across batch2-5'],
 'scope_limits':'two finished test recordings and production batch2-5 first recordings only; batch6 metadata reused/refreshed, no batch6 scene rehash',
 'scope_consequence':'v0.34 ordinary CLI completion PASS remains true, but cannot imply post-exit whole recording commit-tree immutability',
 'production_mutations':0,'conversion_runs':0,'new_server_files':0,'index_only_paused':True,'budget_draft_changed':False}
save(R/'SCOPE_RESULT.json',summary)
table=[]
for r in rows:
    mark='未重算（v0.34已不同）' if r['tree_sha_equal'] is None else '相同' if r['tree_sha_equal'] else '不同'
    table.append(f"| {r['label']} | {r['committed_bytes']:,} | {r['current_allocated_bytes']:,} | {r['committed_minus_current']:,} | {mark} |")
timing=[]
for r in rows:
    if r['post_commit_ctime_candidates']:
        timing.append(f"| {r['label']} | {r['commit_plus08']} | {r['post_commit_ctime_candidates'][0]['ctime_plus08']} |")
report='''# D v0.36：提交后首 recording 辅助树变化的范围

## 已证实结果

先核已结束的真实两-recording 微批，没有新转换。首 recording 少 8192 B 且整树 SHA 不同；第二 recording 的占用及整树 SHA 均相同。随后按批准的条件，仅核生产批 2–5 各第一个 recording，全部出现相同的 8192 B 差额与整树 SHA 不同。批 6 不重新读取场景内容，只补当前辅助元数据。

| 范围 | 原提交 B | 当前 allocated B | 差额 B | 整树 SHA |
|---|---:|---:|---:|---|
'''+ '\n'.join(table)+'''

这证明并非仅 batch6 个别提交存在“退出后整树不再等于提交值”。v0.34 普通 CLI 转换/索引完成的 PASS 仍属实，但不能延伸为源 recording 整树在进程退出后保持不可变。

## 相同的辅助目录时间模式

每个变化根的当前非场景文件/目录中，ctime 晚于 artifact.committed_unix_ns 的候选**只有 `.runtime/tmp` 目录**。该目录当前 logical=allocated=4096 B、为空。不存在可指认的原被删除文件；目录 ctime/mtime 是元数据变化证据，不是具体文件内容写入或删除的审计证据。

| 范围 | artifact 提交时间（服务器 +08） | `.runtime/tmp` 当前 ctime=mtime（服务器 +08） |
|---|---|---|
'''+ '\n'.join(timing)+'''

时间比较全部使用服务器纳秒时间；不把本机取证时间混入提交/目录时序。原始 capture 另存本机起止时间。本轮未调整时钟。

## 与实际代码路径的对应

1. 实际 v1.8 `production_entry.py:32–40` 把 TMPDIR/TMP/TEMP、XDG_CACHE_HOME、MPLCONFIGDIR、NUMBA_CACHE_DIR 放入当前 recording 的 `.runtime`。第 100–113 行先设置它们，再调用真实 converter，提交将 `.runtime` 包含在同一树。
2. 实际 `recording_dispatcher.py` 在一个进程顺序调用 `convert_scenarios()`；每 recording 后只 `os.environ.clear(); os.environ.update(saved_env)`，没有重建解释器或卸载已导入模块。
3. 同一 deployed Python 3.9 的 `tempfile.py:298–310` 使用模块级 `tempdir` 缓存；首次为空才 `_get_default_tempdir()`，以后直接返回。只恢复环境变量不能重置这个缓存。本次只读取该源文件，没有调用 gettempdir 或生成临时文件。

因此，代码确实容许首 recording 初始化的临时路径/模块状态跨 recording 延续。实测“首个变化、第二个稳定、多个批次首个重复变化”与该机制相容，是比单次目录 mtime 更强的支持证据；**仍未证明当时哪个模块调用了它、原临时文件是什么或由哪个回调清理**，不能升级为完整因果证明。

## C 可用证据及仍缺项

`SERVER_EVIDENCE.jsonl` 包含每个受检根的完整原/current整树 SHA、总占用、非场景文件逐路径 logical/allocated/SHA/mtime/ctime、当前目录列表、原提交纳秒时间及实际代码行/完整 SHA。批 2–5 只各读首 recording 一次（96/47/59/91 场景），未扩成全批场景审计；隔离样本两场景各一次；批 6 场景内容读取为 0。

原提交不含辅助文件 per-file manifest，仍无法列出原消失/变化项的确切路径、原 logical/allocated/hash/mtime。现有证据不足以判定整个 8192 B 差额必然无害；也不能把发布场景 SHA 一致当作辅助文件一致。未据此修改 C 或 source guard。

index-only 继续暂停，等待根/C 明确安全复用绑定；没有生产写入、关闭 HELD、新转换、测试续跑、H5 或服务操作。v0.34 四道预算硬闸草案保持原哈希。
'''
with (R/'REPORT.md').open('x',encoding='utf-8') as f:f.write(report)
files=[{'path':p.name,'sha256':sha(p)} for p in sorted(R.iterdir()) if p.is_file()]
save(R/'VERSION_MANIFEST.json',{'files':files,'excludes':['VERSION_MANIFEST.json','HANDOFF.json']})
save(R/'HANDOFF.json',{'task':'D','version':'v0.36','ready_state':summary['status'],
 'report':{'path':'REPORT.md','sha256':sha(R/'REPORT.md')},'result':{'path':'SCOPE_RESULT.json','sha256':sha(R/'SCOPE_RESULT.json')},
 'manifest_sha256':sha(R/'VERSION_MANIFEST.json'),'production_mutations':0,'index_only_paused':True,
 'source_guard_changed':False,'specific_aux_causal_module':'UNPROVEN','new_conversion_runs':0})
print(json.dumps({'report_sha256':sha(R/'REPORT.md'),'handoff_sha256':sha(R/'HANDOFF.json'),'files':len(files)+2,'status':summary['status']}))
