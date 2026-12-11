import hashlib,json
from datetime import datetime,timezone,timedelta
from pathlib import Path
R=Path(__file__).resolve().parent;W=R.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,o):
    with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')
capture=json.loads((R/'REC0_AUX_METADATA.json').read_text());d=capture['data']
baseline=[json.loads(s) for s in (W/'task_D_v0_33_index_recovery_integration/readonly_evidence/metadata.jsonl').read_text().splitlines()]
rec=next(x for x in baseline if x['kind']=='recording' and x['position']==0)
cur={x['relative_path']:x for x in d['current_aux_and_directory_inventory']}
checks=[]
for name,field in [('production_manifest.json','manifest_sha256'),('dataset_summary.pkl','summary_sha256'),('dataset_mapping.pkl','mapping_sha256')]:
    checks.append({'path':name,'previous_post_exit_sha256':rec[field],'current_sha256':cur[name]['sha256'],
        'post_exit_hash_match':rec[field]==cur[name]['sha256'],
        'original_commit_per_file_sha256':None,'original_commit_per_file_size':None})
assert all(x['post_exit_hash_match'] for x in checks)
original=[x for x in d['selected_events'] if x['kind']=='reservation_committed'][0]
mapping=[x for x in d['selected_events'] if x['sequence']==39823][0]
summary=[x for x in d['selected_events'] if x['sequence']==39821][0]
before_summary=[x for x in d['selected_events'] if x['sequence']==39819][0]
after_manifest=[x for x in d['selected_events'] if x['sequence']==39825][0]
val=lambda e:json.loads(e['payload_json'])['actual_written_bytes']
increments={'dataset_summary.pkl':val(summary)-val(before_summary),'dataset_mapping.pkl':val(mapping)-val(summary),'production_manifest.json':val(after_manifest)-val(mapping)}
assert all(increments[k]==cur[k]['allocated_bytes'] for k in increments)
exitdoc=next(x['object'] for x in d['logs'] if x['path'].endswith('dispatch.exit.json'))
commit_ns=original['unix_ns'];tmp_ns=cur['.runtime/tmp']['mtime_ns'];exit_ns=exitdoc['finished_unix_ns']
assert commit_ns<tmp_ns<exit_ns
missing={'original_aux_relative_paths':'NOT_RECORDED','original_aux_file_sizes_sha_mtime':'NOT_RECORDED',
 'filesystem_action_log':'NO_MATCH in existing dispatch stdout/stderr',
 'exact_changed_removed_file':'NOT_IDENTIFIABLE from aggregate sum/tree hash',
 'cause':'runtime temporary cleanup is a hypothesis only, not proven by directory mtime'}
result={'schema':'task-d-rec0-aux-readonly-v0.35','status':'BOUNDED_EVIDENCE_COMPLETE_EXACT_ORIGINAL_AUX_DIFF_UNRECOVERABLE_FROM_AVAILABLE_RECORDS',
 'capture':{'path':'REC0_AUX_METADATA.json','sha256':sha(R/'REC0_AUX_METADATA.json')},
 'recording_id':d['recording_id'],'original_commit_allocated':d['artifact']['actual_allocated_bytes'],
 'current_allocated':d['current_tree_allocated_bytes'],'allocated_difference':d['artifact']['actual_allocated_bytes']-d['current_tree_allocated_bytes'],
 'original_commit_tree_sha256':d['artifact']['sha256'],
 'current_tree_sha256_from_v0_34':'afa2b0fe28684895d55c2640b39e70072b77267ca55abf2051a1ab0f0d5f472c',
 'new_whole_tree_hash_computed':False,'scene_content_files_read_this_turn':0,
 'manifest_scope':{'published_entries':len(d['current_production_manifest']['published']),
   'published_fields':list(d['current_production_manifest']['published'][0]),'auxiliary_file_manifest':False,
   'summary_mapping_hashes_in_original_manifest':False},
 'existing_metadata_file_checks':checks,'historical_allocation_increments_match_current_files':increments,
 'timeline':{'commit':original['time_plus08'],'tmp_directory_mtime_ctime':cur['.runtime/tmp']['mtime_plus08'],
   'dispatcher_exit_record':datetime.fromtimestamp(exit_ns/1e9,timezone(timedelta(hours=8))).isoformat(),
   'tmp_change_after_commit_seconds':(tmp_ns-commit_ns)/1e9,'exit_record_after_tmp_change_seconds':(exit_ns-tmp_ns)/1e9},
 'ledger_events_for_recording':d['event_kinds'],'ledger_events_after_commit':d['events_after_commit_count'],
 'evidence_limits':missing,'C_contract_evidence_available':['original commit row/artifact/event','current auxiliary inventory hashes/stat','published scene hashes complete v0.33','current metadata order/semantics verified separately'],
 'cannot_conclude':['which missing auxiliary path or old content changed','all delta is benign cleanup','original auxiliary files unchanged','source guard may be skipped'],
 'production_operations':False,'isolated_index_tests_resumed':False,'budget_draft_changed':False}
save(R/'COMPARISON_RESULT.json',result)
rows=[]
for x in d['current_aux_and_directory_inventory']:
    if x['type']=='file':rows.append(f"| `{x['relative_path']}` | {x['logical_bytes']:,} | {x['allocated_bytes']:,} | {x['mtime_plus08']} | `{x['sha256']}` |")
report='''# Recording 0 辅助树最小只读补证

结论：已定位到提交后 `.runtime/tmp` 目录元数据变化，但**不能恢复原缺失/变化辅助文件的具体相对路径及原字节/hash/mtime**。原提交没有这类逐文件证据，整树总量和整树哈希无法反演它。index-only 仍暂停；未放宽 C 检查。

## 当前可证

- 原提交：937,721,856 B；当前：937,713,664 B；差 8,192 B。
- 原整树 SHA `153e6d76ec5f51b11248f7184b372a5d1b0a68eaad713ed8404497abe3c0848f`。
- v0.34 实测整树 SHA `afa2b0fe28684895d55c2640b39e70072b77267ca55abf2051a1ab0f0d5f472c`。本轮未重算整树哈希，也未读取任何场景内容。
- recording manifest `published` 只登记 213 个场景的身份、export_name、scenario_id、SHA；没有辅助文件列表/大小/hash/mtime，也没有 summary/mapping 的提交时单文件哈希。ledger artifact 保存整树哈希、总分配量；commit event 保存 token、artifact ID 和总量，不保存逐文件清单。
- 当前 summary、mapping、production_manifest 的 SHA 与 v0.33 **退出后**观测值一致；不能把该基线误称为提交时逐文件快照。
- ledger 在三个 metadata 写入后记录的分配量增量分别是 1,454,080／12,288／69,632 B，恰与当前这三个文件的分配量一致。这只是分配增量吻合，不证明提交时内容 SHA 相等。

## 当前四个非场景文件（原对应字段未登记）

| 相对路径 | logical B | allocated B | 当前 mtime (+08) | 当前 SHA-256 |
|---|---:|---:|---|---|
'''+ '\n'.join(rows)+'''

所有目录的 inode、logical/allocated、mtime/ctime 以及当前文件读取前后 stat 稳定性见 `REC0_AUX_METADATA.json`。`.runtime/tmp` 当前为空；其当前分配为 4096 B。不能从“空目录+8192 差额”推造先前的文件名、数量或大小。

## 时间线（均服务器时钟，未混用本机取证时钟）

1. 19:23:02.944344：rec0 reservation created。
2. 19:23:08.150781：当前 fontlist 的 mtime/ctime，早于 commit。
3. 19:25:55.182784～19:25:55.399784：当前 summary/mapping/manifest 的 mtime，早于 commit。
4. 19:25:55.911494：rec0 COMMITTED（event 39827）。
5. 20:09:58.348830：`.runtime/tmp` 当前 mtime/ctime，比 commit 晚约 2642.437336 秒。
6. 20:10:12.160649：dispatcher exit_code=1 的记录时间，比 tmp 目录变化晚约 13.811820 秒。

该目录变化时序与退出阶段清理的假说相容，但日志无 `TemporaryDirectory/ResourceWarning/cleanup/remote_module/tmp` 文件动作匹配，现有源码也未记录逐项辅助文件删除时间，因此不能断言具体清理动作或责任进程。mtime 是文件系统元数据，不是文件操作审计日志，也不证明持续无修改。

rec0 现存事件为 created 1 条、write_authorized 434 条、committed 1 条；该 task 的 commit 后事件 0 条。账本没有新事件不等于文件系统没有变化。

## 给 C 的契约证据与缺口

可提供：原完整 commit/row/artifact/event 绑定、当前 4 个非场景文件及 7 个目录元数据、v0.33 213/3532 个发布场景逐文件 SHA、当前 metadata 的已验证语义与顺序。不可提供：提交时辅助文件逐文件清单和文件动作日志。因此无法做严格的原辅助树逐路径 diff；不能把场景 SHA 完整代替辅助树一致，不能仅把 allocated equality 改成 <=。

是否采用新的显式可复用内容绑定，须由根/C 决定并在隔离环境验收。本轮不新写恢复入口、不运行测试、不改 C、生产代码/计划/账本/HELD；v0.34 四道预算硬闸草案原样保留，生产仍未批准。
'''
with (R/'REPORT.md').open('x',encoding='utf-8') as f:f.write(report)
files=[{'path':p.name,'sha256':sha(p)} for p in sorted(R.iterdir()) if p.is_file()]
save(R/'VERSION_MANIFEST.json',{'files':files,'excludes':['VERSION_MANIFEST.json','HANDOFF.json']})
save(R/'HANDOFF.json',{'task':'D','version':'v0.35','ready_state':result['status'],'report':{'path':'REPORT.md','sha256':sha(R/'REPORT.md')},
 'comparison':{'path':'COMPARISON_RESULT.json','sha256':sha(R/'COMPARISON_RESULT.json')},'manifest_sha256':sha(R/'VERSION_MANIFEST.json'),
 'server_read_only':True,'scene_content_reads':0,'production_operations':False,'index_only_paused':True,
 'exact_aux_diff':'MISSING_ORIGINAL_PER_FILE_MANIFEST','budget_draft_unchanged_sha256':'04fc6e9330929b96840119f729f6e65b72f5ecb2f2cd24bb849758158b4bfde8'})
print(json.dumps({'timeline':result['timeline'],'handoff_sha256':sha(R/'HANDOFF.json'),'report_sha256':sha(R/'REPORT.md'),'file_count':len(files)+2}))
