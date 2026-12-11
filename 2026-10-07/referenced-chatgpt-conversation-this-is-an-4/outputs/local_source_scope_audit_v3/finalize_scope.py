"""Verify recording exclusion against an author-attested upper bound, no data reads."""
import csv,datetime,hashlib,json,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent/'data_expansion_audit_v1'
OLD=ROOT.parent/'source_provenance_followup_v2'
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,d):Path(p).write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')

def main():
 now=datetime.datetime.now(datetime.timezone.utc).isoformat()
 declaration=dict(UTC_recorded=now,source='direct human reply in this research conversation',
  exact_reply='三者都只使用过 mini',
  question_scope=['Original WF training','VAE training','z-statistics generation'],
  asserted_dataset_scope='nuPlan-mini only; no other val/full-train recordings',
  original_training_location='local computer; renamed or WSL migrated, per prior human clarification',
  evidence_type='AUTHOR_ATTESTATION; not an independently recovered contemporaneous training manifest')
 write(ROOT/'AUTHOR_MINI_ONLY_ATTESTATION.json',declaration)
 p=read(BASE/'NEW_DATA_PARTITION.json');inventory=read(BASE/'inventory_usage_audit.json')
 wf=read(BASE/'WF_CACHE_TOKEN_AUDIT.json');vae=read(OLD/'HISTORICAL_INPUT_BINDING.json')
 sf=read(BASE/'source_history/SF_data_manifest.json')
 mini=set(inventory['known_mini52']);assert len(mini)==52
 official=read(ROOT/'OFFICIAL_MINI_CATALOG.json')
 assert official['same_as_audited_mini52'] and set(official['recordings'])==mini and official['DB_members']==64 and not official['raw_members_opened']
 new={r['group'] for r in p['rows']};assert len(new)==100
 wf_groups=set().union(*(set(g) for g in wf['group_scope'].values()))
 vae_groups=set(vae['summary']['possible_recordings'])
 sf_groups=set(sf['parent_roles']['train'])|set(sf['parent_roles']['dev'])
 assert wf_groups <= mini and vae_groups <= mini and sf_groups <= mini
 assert len(wf_groups)==43 and len(vae_groups)==43 and len(sf_groups)==42
 assert vae['summary']['matched_rows']==vae['summary']['npy_rows']==1460
 assert not new.intersection(mini)
 assert not new.intersection(p['all_existing_groups_excluded'])
 assert not {r['vehicle_day'] for r in p['rows']}.intersection(p['all_existing_vehicle_days_excluded'])
 assert len({r['vehicle_day'] for r in p['rows']})==100
 assert len(p['development_groups'])==80 and len(p['sealed_confirmation_groups'])==20
 assert set(p['development_groups']).isdisjoint(p['sealed_confirmation_groups'])
 assert sha(BASE/'NEW_DATA_PARTITION.json')==read(BASE/'PRE_PAYLOAD_REGISTRATION.json')['partition_sha256']
 parent=read(ROOT/'PARENT_ARCHIVE_SOURCE_AUDIT.json');downloads=read(ROOT/'DOWNLOADS_ARCHIVE_SOURCE_AUDIT.json')
 assert len(parent['archives'])==2 and len(downloads['archives'])==10
 assert not any(a['errors'] for a in parent['archives']+downloads['archives'])
 recipes=['Exact WF historical cache version-to-checkpoint binding not recovered',
          'Exact VAE input snapshot-to-best-weight binding not recovered',
          'z-statistics generating script, exact input and encoder version not recovered']
 evidence_files=[ROOT/'AUTHOR_MINI_ONLY_ATTESTATION.json',ROOT/'OFFICIAL_MINI_CATALOG.json',ROOT/'EXPLICIT_LOCAL_PROJECT_AUDIT.json',ROOT/'PARENT_ARCHIVE_SOURCE_AUDIT.json',ROOT/'DOWNLOADS_ARCHIVE_SOURCE_AUDIT.json',BASE/'inventory_usage_audit.json',BASE/'WF_CACHE_TOKEN_AUDIT.json',OLD/'HISTORICAL_INPUT_BINDING.json',BASE/'source_history/SF_data_manifest.json',BASE/'NEW_DATA_PARTITION.json']
 status=dict(schema=3,UTC=now,data_scope_gate='SUPPORTED_PASS_WITH_EXPLICIT_AUTHOR_ATTESTATION',
  evidence_grade='Author-attested training upper bound plus independently audited recording disjointness',
  source_attestation_not_misrepresented_as_independent_file_proof=True,
  upper_bound_recordings=sorted(mini),upper_bound_size=52,
  official_mini_v1_1_complete_DB_directory_matched=True,official_directory_DBs=64,
  WF_recovered_cache_recordings=sorted(wf_groups),VAE_recovered_current_input_recordings=sorted(vae_groups),
  controlled_SF_direct_train_dev_recordings=sorted(sf_groups),
  new_recordings=100,ordinary_development=80,sealed_confirmation=20,overlap_with_mini52=0,
  overlap_with_all_known_prior_recordings=0,overlap_with_all_prior_vehicle_days=0,
  recording_independence_supported_under_attested_scope=True,complete_historical_recipe_recovered=False,
  remaining_reproducibility_gaps=recipes,
  broad_mini_exclusion_used_instead_of_only_recovered_43_or_42=True,
  recording_partition_unchanged_and_pre_label_registration_verified=True,
  raw_DB_access_this_audit=False,sealed_file_access_this_audit=False,model_forward=False,training=False,
  retraining_required_solely_for_independent_new_recording_evaluation=False,
  next_stage='Prepare limited value-audit protocol on ordinary development; confirmation stays sealed',
  evaluation_execution_started=False,evidence_SHA256={str(f):sha(f) for f in evidence_files})
 write(ROOT/'SOURCE_SCOPE_AUDIT.json',status)
 rows=[]
 for r in p['rows']:
  rows.append(dict(recording=r['group'],city=r['city'],vehicle_day=r['vehicle_day'],partition=r['partition'],
   in_attested_mini52_training_upper_bound=r['group'] in mini,
   in_known_prior_recording_scope=r['group'] in p['all_existing_groups_excluded'],
   in_WF_recovered_cache=r['group'] in wf_groups,in_VAE_recovered_inputs=r['group'] in vae_groups,
   in_controlled_SF_direct_train_dev=r['group'] in sf_groups,
   recording_independence_supported_under_author_attestation=True,
   evidence_grade='AUTHOR_ATTESTED_SCOPE_PLUS_VERIFIED_DISJOINTNESS',
   exact_training_recipe_recovered=False,sealed_confirmation=r['partition']=='sealed_confirmation',
   current_audit_authorizes_model_execution=False))
 with (ROOT/'100_recordings_source_scope.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 gate=read(BASE/'PROVENANCE_GATE.json')
 for key in ['upstream_unseen_certified','all_three_certified','unresolved','model_audit_sha256','recording_table_sha256','provenance_status_sha256','recording_scope_table_SHA256','source_scope_audit_SHA256']:
  gate.pop(key,None)
 gate.update(schema=3,UTC=now,status='DATA_SCOPE_SUPPORTED_PASS_EXECUTION_NOT_STARTED',
  data_scope_gate_passed_under_author_attestation=True,
  complete_training_recipe_recovered=False,exact_recipe_gaps_do_not_alone_require_retraining=True,
  evidence_grade=status['evidence_grade'],author_attestation_SHA256=sha(ROOT/'AUTHOR_MINI_ONLY_ATTESTATION.json'),
  authoritative_source_audit='local_source_scope_audit_v3/SOURCE_SCOPE_AUDIT.json',
  source_scope_audit_SHA256=sha(ROOT/'SOURCE_SCOPE_AUDIT.json'),
  recording_scope_table_SHA256=sha(ROOT/'100_recordings_source_scope.csv'),
  previous_history_binding_gate_superseded=True,
  all_three_data_scopes_resolved_under_author_attestation=True,
  strict_user_lock=True,development_only_uncertainty_bypass_allowed=False,
  unlock_conditions=['For a subsequent explicit execution task, check source-scope audit hashes and author-attested bounds; freeze development-only value-audit protocol; sealed confirmation remains inaccessible'],
  remaining_reproducibility_gaps=recipes,
  sealed_confirmation_policy='No raw reads, preprocessing, evaluation or repartition; keep the original 20 recordings sealed')
 # Scope certification does not turn this file-search task into model execution.
 for op in ['scene_eligibility','feature_extraction','model_forward','gain_generation','headroom_evaluation','selector_evaluation','selector_training','risk_training','backbone_training','motion_training','VAE_training','z_statistics_recompute','confirmation_label_access','sealed_file_read','sealed_file_stat','sealed_integrity_recheck','sealed_metadata_change']:
  gate['allowed_operations'][op]=False
 write(ROOT/'PROVENANCE_GATE.json',gate)
 # Retain old evidence; add a new active gate and a separately named current scope table.
 if not (ROOT/'PRIOR_ACTIVE_PROVENANCE_GATE.json').exists():(ROOT/'PRIOR_ACTIVE_PROVENANCE_GATE.json').write_bytes((BASE/'PROVENANCE_GATE.json').read_bytes())
 for name in ['PROVENANCE_GATE.json','100_recordings_source_scope.csv','SOURCE_SCOPE_AUDIT.json']:(BASE/name).write_bytes((ROOT/name).read_bytes())
 report='''训练来源范围审计：支持新数据 recording 隔离，暂不需要重训

用户明确确认原始WF训练、VAE训练、z统计生成均只使用nuPlan-mini；原始训练在本机，同一电脑曾改名/迁移WSL。此确认作为作者声明单独保存，不冒充已恢复的原始训练manifest。

结合两个用户指定完整工程目录、2份父目录归档、Downloads全部10份旧实验归档，以及既有本机token/输入匹配证据：

|核验项|结果|
|---|---|
|保守上游排除范围|整个mini：52个recordings；不缩减为现存缓存的43个|
|官方mini目录交叉核验|官方nuPlan v1.1 mini ZIP的64个DB、52个recordings与本机排除表完全一致；仅读取8959字节目录元数据，没有打开数据库成员|
|WF现存训练/验证缓存|合计43个recordings，全部在mini范围内|
|VAE现存1460条输入|与原SF train+val缓存multiset完全一致，来源43个recordings，全部在mini内|
|当前受控SF的直接训练/开发|42个recordings，已有数据manifest/训练合同绑定，全部在mini内|
|新100与mini52交集|0|
|新100与全部已知历史recording/vehicle-day范围交集|0|
|开发/封存分池|80/20不变，名单在标签/模型结果之前冻结|

结论：在作者确认的mini-only训练范围下，recording层面的数据独立性得到支持，原先要求“复原每个精确训练缓存版本才能继续”的门槛已修正。无需仅因历史文件级绑定不完整就重训WF/SF；继续沿用现有冻结模型，避免引入新的模型变量。

仍未恢复：WF当时的确切缓存版本；VAE输入快照到权重的精确绑定；z生成脚本、具体输入/编码器版本。这些属于历史复现谱系缺口，应如实披露。作者声明支持训练来源的保守上界，不等于这些缺口已由文件独立验证，也不构成无条件的绝对泄漏证明。若之后发现超出mini的原始上游来源，应重新关闭相应数据范围门槛并复查。

旧64场景的限制不撤回：其中61落在mini排除范围内，仍不能被重新宣称为全链条未见的独立确认数据。旧100场景反复参与方法设计，仍只是开发材料。

本轮只完成来源/名单核验，没有forward、gain/headroom或训练，没有打开/重新hash任何新raw DB，20封存recordings未碰。数据范围通过并不表示样本量或危险episode数已经充分；每个recording只下载一个DB分片，可用scene/episode数量尚未统计。下一阶段另行固定ordinary development上的有限价值审计协议，封存测试继续不参与开发。
'''
 (ROOT/'训练来源范围审计.md').write_text(report,encoding='utf-8')
 check=dict(recordings_verified=100,mini_upper_bound_verified=52,official_mini_DB_directory_verified=64,intersection=0,partition_80_20_verified=True,pre_payload_partition_SHA_verified=True,attestation_evidence_grade_explicit=True,no_model_execution=True,sealed_raw_data_untouched=True)
 write(ROOT/'VERIFICATION.json',check)
 packet=ROOT.parent/'local_source_scope_audit_v3.zip';manifest={}
 with zipfile.ZipFile(packet,'w',zipfile.ZIP_DEFLATED) as z:
  for f in sorted(ROOT.rglob('*')):
   if not f.is_file() or '__pycache__' in f.parts or f.name=='DELIVERY.json':continue
   name=f.relative_to(ROOT).as_posix();manifest[name]=sha(f);z.write(f,name)
  z.writestr('DELIVERY_MANIFEST.json',json.dumps(manifest))
 with zipfile.ZipFile(packet) as z:
  assert z.testzip() is None
  for name,h in manifest.items():assert hashlib.sha256(z.read(name)).hexdigest()==h
 write(ROOT/'DELIVERY.json',dict(packet=str(packet),SHA256=sha(packet),bytes=packet.stat().st_size,members=len(manifest)+1,all_member_hashes_verified=True,raw_databases_not_in_packet=True))
 print('SCOPE_AUDIT_SUPPORTED_PASS','mini52_vs_new100_overlap=0','author_attestation_separately_documented','80/20_unchanged','model_execution=NONE')

if __name__=='__main__':main()
