"""Finalize historical-source evidence only; never inspect staged raw databases."""
import collections,csv,datetime,hashlib,json,zipfile
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
PRIOR=ROOT.parent/'data_expansion_audit_v1'
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,d):Path(p).write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')

def main():
 g=read(ROOT/'GITHUB_SOURCE_EVIDENCE.json');b=read(ROOT/'HISTORICAL_INPUT_BINDING.json');ev=read(ROOT/'HISTORICAL_EVENT_AUDIT.json');partition=read(PRIOR/'NEW_DATA_PARTITION.json')
 assert len(g['source_texts'])==62
 for s in g['source_texts']:
  raw=s['text'].encode('utf-8');assert len(raw)==s['bytes']
  assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()==s['sha']
 # Independent numerical-array reader validates the static NPY parser's payload hashes.
 npy=np.load(ROOT/'received/VAE_ego_trajs.npy',allow_pickle=False)
 assert npy.shape==(1460,30,2) and npy.dtype==np.float32
 expected=[hashlib.sha256(np.ascontiguousarray(x).tobytes()).hexdigest() for x in npy]
 assert expected==[x['XY_SHA256'] for x in b['npy_cache_matches']]
 target=collections.Counter(expected);comparisons=[]
 for prefix in ['/home/thsxw/real-Skillformer','/home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master']:
  source_rows=[x for c in b['cache_metadata'] if c['path'].startswith(prefix+'/config/') for x in c['records']]
  counter=collections.Counter(x['XY_SHA256'] for x in source_rows)
  comparisons.append(dict(project=prefix,exact_multiset_equal=counter==target,unmatched_npy_rows=sum((target-counter).values()),unused_cache_rows=sum((counter-target).values()),same_order=[x['XY_SHA256'] for x in source_rows]==expected))
 assert comparisons[0]['exact_multiset_equal']
 assert b['summary']['matched_rows']==1460 and b['summary']['unambiguous_recording_rows']==1460
 input_groups=set(b['summary']['possible_recordings']);assert len(input_groups)==43
 new_groups={x['group'] for x in partition['rows']};assert len(new_groups)==100 and not input_groups.intersection(new_groups)
 wsl=read(PRIOR/'WSL_TRAINING_EVIDENCE.json')
 github_matches=[]
 for repo,label in [('Real-Skillformer-Master','VAE'),('Wayformer-NuPlan-Reproduction','WF')]:
  for filename in ['train_VAE.py','train_wf.py','Wayformer/wf_dataset.py','Wayformer/wayformer_config.py']:
   if filename not in wsl['evidence'][label]['files']:continue
   local_sha=wsl['evidence'][label]['files'][filename]['sha256']
   hits=[s for s in g['source_texts'] if s['repo']==repo and s['path']==filename and hashlib.sha256(s['text'].encode()).hexdigest()==local_sha]
   github_matches.append(dict(repo=repo,path=filename,current_local_SHA256=local_sha,matching_published_versions=[v for s in hits for v in s['versions']]))
 assert any(x['path']=='train_VAE.py' and x['matching_published_versions'] for x in github_matches)
 z=b['z_statistics'];assert not z['source_provenance_field_present']
 now=datetime.datetime.now(datetime.timezone.utc).isoformat()
 component_status={
  'WF':dict(certified=False,evidence_grade='original_checkpoint_and_run_logs_correlated_current_cache_recovered',remaining='No checkpoint-bound historical cache SHA/version or contemporaneous input manifest; timestamps and matching update count do not prove no replacement'),
  'VAE':dict(certified=False,evidence_grade='all1460_current_input_rows_match_SF_train_plus_val_cache_exact_multiset',remaining='Current NPY source is recovered; no historical weight-to-actual-input SHA/manifest binding. Plain state_dict and loss CSV do not contain it'),
  'z_statistics':dict(certified=False,evidence_grade='same_file_SHA_across_projects_and_servers_two_numeric_vectors_only',remaining='No generating script/run/input/encoding-model SHA found in searched local projects, servers or published repository revisions')}
 evidence_names=['HISTORICAL_SOURCE_PROBE.json','HISTORICAL_INPUT_BINDING.json','HISTORICAL_EVENT_AUDIT.json','GITHUB_SOURCE_EVIDENCE.json','SERVER_NEW_HISTORICAL_SOURCE_PROBE.json','SERVER_OLD_HISTORICAL_SOURCE_PROBE.json','LOCAL_WSL_TRAINING_HISTORY.json','LOCAL_WINDOWS_TRAINING_HISTORY.json','LOCAL_MIGRATION_INVENTORY.json','LOCAL_OLD_BACKUP_PROBE.json','LOCAL_WSL_EDITOR_STATE.json','LOCAL_WINDOWS_EDITOR_STATE.json']
 status=dict(UTC=now,components=component_status,github_commits_inspected={r['repo']:len(r['commits']) for r in g['catalog']['repos']},github_unique_text_blobs_SHA_verified=62,
  published_SF_all_six_revision_trees_read=True,published_WF_training_Python_unchanged_after_initial_commit=True,
  VAE_input_recordings=sorted(input_groups),current_input_cache_comparisons=comparisons,github_source_matches=github_matches,
  upstream_training_overlap_with_new100='not_certified; no overlap in recovered current scopes',
  new_database_access_this_followup=False,sealed_database_or_label_access_this_followup=False,new_scene_processing=False,model_forward=False,training=False,
  evidence_SHA256={n:sha(ROOT/n) for n in evidence_names},
  user_cannot_recall_original_commands=True,no_retrospective_manifest_misrepresented_as_contemporaneous=True)
 status['user_confirmed_original_training_location']='Original SF/WF trained on the local computer using GPU/CPU, not the servers; the computer was renamed or WSL migrated. Human-provided fact; does not certify exact historical training inputs.'
 status['source_search_priority']='LOCAL original artifacts, histories and migration records; server copies are secondary only'
 status['original_and_controlled_SF_lineages_distinguished']=True
 status['local_search_results']=dict(WSL_registry=read(ROOT/'LOCAL_MIGRATION_INVENTORY.json')['WSL_registry'],old_home_test_present=False,related_original_history_commands_found=True,
  Windows_IPython_related_training_commands_found=False,latent_statistics_generator_recovered=False,old_backup_archives_inspected=4,backups_contain_evaluation_fingerprints_not_original_training_input_manifests=True)
 write(ROOT/'HISTORICAL_PROVENANCE_STATUS.json',status)
 # Preserve the earlier gate and table as historical evidence before superseding them.
 for name in ['PROVENANCE_GATE.json','100_recordings_historical_usage.csv','数据清单与扩量报告.md']:
  saved=ROOT/('PREVIOUS_'+name)
  if not saved.exists():saved.write_bytes((PRIOR/name).read_bytes())
 with (ROOT/'PREVIOUS_100_recordings_historical_usage.csv').open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
 assert [x['recording'] for x in rows]==[x['group'] for x in partition['rows']]
 for x in rows:
  x['VAE_current_NPY_input_scope']='1460_inputs_43_recordings_disjoint_weight_binding_unresolved'
  x['strict_user_provenance_lock']='True';x['complete_upstream_unseen_certified']='False';x['gain_headroom_or_performance_evaluation_allowed']='False'
 with (ROOT/'100_recordings_historical_usage.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 gate=read(ROOT/'PREVIOUS_PROVENANCE_GATE.json');gate.update(schema=2,UTC=now,status='CLOSED_PENDING_ALL_THREE_UPSTREAM_ORIGINS',strict_user_lock=True,
  provenance_status_sha256=sha(ROOT/'HISTORICAL_PROVENANCE_STATUS.json'),recording_table_sha256=sha(ROOT/'100_recordings_historical_usage.csv'),
  authoritative_source_audit='source_provenance_followup_v2/HISTORICAL_PROVENANCE_STATUS.json',
  unlock_conditions=['WF, VAE and z-statistics historical origins all resolved and disjointness certified; 80/20 recording partition remains frozen'],
  development_only_uncertainty_bypass_allowed=False,all_three_certified=False,
  sealed_confirmation_policy='Do not open, stat, rehash, preprocess, relabel, repartition or evaluate these 20 raw recordings; existing staged files untouched')
 gate['allowed_operations'].update(historical_source_fetch=True,read_historical_training_artifacts=True,
  selector_training=False,backbone_training=False,motion_training=False,VAE_training=False,z_statistics_recompute=False,
  sealed_file_read=False,sealed_file_stat=False,sealed_integrity_recheck=False,sealed_metadata_change=False)
 write(ROOT/'PROVENANCE_GATE.json',gate)
 for name in ['PROVENANCE_GATE.json','100_recordings_historical_usage.csv']:(PRIOR/name).write_bytes((ROOT/name).read_bytes())
 # No prior download finalizer is called: it would rehash sealed raw DBs.
 report='''上游来源追查：门槛仍关闭

本机优先复核补充：用户确认原始SF/WF均在同一台本机GPU/CPU训练，后来改名或迁移WSL。两组hostname不再解释为两台电脑。原始训练来源以本机为一手证据，服务器仅是后续副本；本实验当前使用的受控重训SF另有训练合同，不能混写原始模型与受控模型两条谱系。

已只读核验本机Windows/WSL的shell/Python/IPython历史、conda位置、编辑器历史/终端状态、研究备份和WSL注册/迁移元数据。当前注册Ubuntu-22.04位于D:/WSL/Ubuntu-22.04，原/home/test未在现用WSL中找到；只有现用ext4.vhdx，已查位置没有发现旧WSL完整备份，不挂载或恢复磁盘。找到了本机train_wf.py调用及后续模型使用记录；四份旧研究备份确认了WF/VAE/z指纹，但保存的是后续评估来源，而非最初训练输入记录。未恢复VAE训练调用及z生成过程；这不是“服务器找不到所以本机没有”，而是本机相关已查范围内也未恢复。

已查本机原项目、两台服务器相关历史资料、两个GitHub仓库的10次提交记录。SF全部6个版本树及WF当前源码/提交记录已核对；62个去重文本blob内容通过Git SHA校验。没有执行任何项目代码、forward或训练。20个sealed recording的原始文件没有打开、查询、重新hash或改权限；80/20名单保持不变。

|项目|本轮新增事实|尚缺什么|
|---|---|---|
|WF|原checkpoint SHA一致；5395条历史事件记录CRC32C验证通过，日志70 epochs、每epoch 74 updates，与1195训练样本及batch16一致；现存缓存时间早于训练|训练时实际cache版本/内容与checkpoint的绑定；文件时间与更新数不能证明期间未被替换|
|VAE|现存ego_trajs.npy全部1460条、包括重复次数，与原SF train+val缓存完全一致；映射43 recordings，与新100无交集；训练代码与公开GitHub版本一致|这份NPY是否就是生成当前best.pth时的输入，缺训练命令/运行日志中的输入SHA或来源清单；400行loss CSV不包含这些信息|
|z统计|各项目/服务器文件SHA一致；文件只存mean/std两个向量；公开仓库能找到加载代码|生成脚本、运行命令、输入数据和编码模型来源；已查范围内没有恢复|

VAE当前NPY并非与WF当前缓存一一等同：与SF缓存multiset完全相同，与WF缓存有742条对应差异。不能混写两套历史来源。匹配到了当前输入文件，不等于恢复了历史训练事实。

来源链接：[SF训练代码](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py)、[SF忽略清单](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/.gitignore)、[WF训练代码](https://github.com/YatmingLuk/Wayformer-NuPlan-Reproduction/blob/e23d8d9a2dfe99f73c923e250e34c6e903093f0c/train_wf.py)。公开源码支持训练流程复核；源码/README不是特定权重的历史输入证明。仓库未包含的旧缓存、权重、轨迹文件及训练输出不能靠GitHub恢复。

当前执行状态：三项均未达到完整认证；无gain、headroom、forward、selector/risk训练。最新PROVENANCE_GATE.json已取消以“接受不确定性、仅开发使用”绕过门槛的选项，按本轮用户要求，必须先查清三项。更新后的100行使用表每一行均保持未认证、禁止模型操作。

若原始记录已丢失，不能事后补写一份“历史manifest”当作证明。剩余路径只有继续找原训练机器/备份中的原始记录，或另行制定可审计的上游重建方案；本轮不启动重建、不重新计算z、不运行任何模型。也不能因此宣称已有权重必然见过新100，只能报告unknown。

本轮状态区分：资料搜索与现存输入溯源已完成；完整历史来源认证尚未完成。原数据准备ZIP保留为上一阶段快照；新门槛/使用表以本次补充包为准。搜查仅覆盖可访问项目与明确排除原始/封存数据的服务器目录，不宣称找遍所有原训练机器或备份。
'''
 (ROOT/'上游来源追查报告.md').write_text(report,encoding='utf-8')
 previous_report=(ROOT/'PREVIOUS_数据清单与扩量报告.md').read_text(encoding='utf-8')
 (PRIOR/'数据清单与扩量报告.md').write_text('2026-10-11 来源追查补充：三项完整历史来源仍未认证。按用户最新要求，取消带不确定性的development-only放行选项；不得forward/gain/headroom/训练，20个封存raw recordings完全不触碰。以 outputs/source_provenance_followup_v2/上游来源追查报告.md 与最新PROVENANCE_GATE.json为准。下文及上一阶段ZIP保留为历史快照。\n\n'+previous_report,encoding='utf-8')
 verification=dict(UTC=now,Git_blob_content_SHA1_passed=62,static_NPY_parser_independently_verified_by_numpy=True,VAE_current_input_to_SF_cache_multiset_verified=True,new_recording_known_scope_overlap=0,strict_gate_closed=True,sealed_raw_data_untouched=True)
 write(ROOT/'VERIFICATION.json',verification)
 packet=ROOT.parent/'source_provenance_followup_v2.zip';manifest={}
 with zipfile.ZipFile(packet,'w',zipfile.ZIP_DEFLATED) as zf:
  for p in sorted(ROOT.rglob('*')):
   if not p.is_file() or '__pycache__' in p.parts or p.name=='DELIVERY.json':continue
   name=p.relative_to(ROOT).as_posix();manifest[name]=sha(p);zf.write(p,name)
  zf.writestr('DELIVERY_MANIFEST.json',json.dumps(manifest))
 with zipfile.ZipFile(packet) as zf:
  assert zf.testzip() is None
  for name,h in manifest.items():assert hashlib.sha256(zf.read(name)).hexdigest()==h
 write(ROOT/'DELIVERY.json',dict(packet=str(packet),SHA256=sha(packet),bytes=packet.stat().st_size,members=len(manifest)+1,all_member_hashes_verified=True,new_or_sealed_DB_not_in_packet=True))
 print('SOURCE_AUDIT_COMPLETE','current_VAE_inputs_bound_to_SF_cache=1460/1460','historical_training_origins=UNRESOLVED','strict_gate=CLOSED','20sealed=UNTOUCHED')

if __name__=='__main__':main()
