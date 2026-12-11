"""Read-only evidence verification and manifest/report delivery; no scene labels."""
import json,hashlib,zipfile,time,csv,os
from pathlib import Path
from collections import Counter
from range_archive import ROOT,write
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def main():
 inventory=read(ROOT/'inventory_usage_audit.json');partition=read(ROOT/'NEW_DATA_PARTITION.json');done=read(ROOT/'download_complete.json');correction=read(ROOT/'PROVENANCE_CORRECTION.json');reg=read(ROOT/'PRE_PAYLOAD_REGISTRATION.json')
 assert done['passed'] and done['recordings']==100 and done['ordinary_development']==80 and done['sealed_confirmation']==20 and done['SQLite_queries']==0 and not done['label_fields_read'] and not done['model_forward']
 assert sha(ROOT/'NEW_DATA_PARTITION.json')==done['partition_sha256']==reg['partition_sha256']
 for n,h in reg['source_SHA256'].items():assert sha(ROOT/n)==h
 for n,h in partition['source_SHA256'].items():assert sha(ROOT/n)==h
 for n,h in partition['catalog_SHA256'].items():assert sha(ROOT/'archive_catalogs'/n)==h
 for n,h in inventory['source_file_SHA256'].items():assert sha(ROOT/n)==h
 rows=done['rows'];assert sorted(x['row']['group'] for x in rows)==sorted(x['group'] for x in partition['rows']);assert {x['row']['vehicle_day'] for x in rows}.isdisjoint(partition['all_existing_vehicle_days_excluded'])
 crc_errors=[];complete_files=[]
 # SHA recheck only; mechanical binary integrity of sealed files is permitted.
 for x in rows:
  f=Path(x['path']);assert f.stat().st_size==x['row']['bytes']==x['uncompressed_bytes'];assert sha(f)==x['sha256'];assert x['CRC32']==x['row']['CRC32'] and x['SQL_queries']==0 and not x['label_fields_read']
  if x['row']['partition']=='sealed_confirmation':assert f.stat().st_mode&0o222==0
  complete_files.append(dict(group=x['row']['group'],city=x['row']['city'],partition=x['row']['partition'],vehicle_day=x['row']['vehicle_day'],file=str(f),bytes=f.stat().st_size,sha256=x['sha256'],CRC32=x['CRC32']))
 with (ROOT/'new_data_manifest.csv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(complete_files[0]));w.writeheader();w.writerows(complete_files)
 gate=read(ROOT/'PROVENANCE_GATE.json');provenance=read(ROOT/'MODEL_PROVENANCE_AUDIT.json')
 assert gate['status']=='CLOSED_PENDING_UPSTREAM_PROVENANCE' and not gate['upstream_unseen_certified']
 assert sha(ROOT/'100_recordings_historical_usage.csv')==gate['recording_table_sha256']
 assert sha(ROOT/'MODEL_PROVENANCE_AUDIT.json')==gate['model_audit_sha256']
 audit=dict(data_integrity_passed=True,scientific_provenance_gate_passed=False,overall_experiment_ready=False,downloaded_DBs=100,distinct_recordings=100,distinct_vehicle_days=100,development_recordings=80,sealed_new_recordings=20,existing_sealed_recordings=3,city_counts=dict(Counter(x['row']['city'] for x in rows)),archive_snapshot_ETag_verified=True,all_CRC32_verified=True,all100_SHA256_independently_rechecked=True,source_registration_partition_all_SHA_verified=True,known_historical_recording_and_vehicle_day_overlap=0,complete_upstream_training_overlap_unknown=True,raw_DB_SQL_queries=0,future_GT_label_access=False,new_model_training=False,GPU_used=False,SQLite_open_never_called=True,data_shards_not_full_recordings=True,sample_count_and_risk_event_count_not_yet_known=True,existing_validation_archives_and_confirmation_unchanged=True,phase='inventory_and_data_preparation_only',UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()));write(ROOT/'FINAL_AUDIT.json',audit)
 report=['本轮：数据清单、使用记录核验与普通数据扩量','', '目的：为fixed-budget downstream-conditioned agent selection提供新的独立开发/确认数据。此阶段仅数据准备，没有模型forward、gain生成、selector/risk训练或GPU计算。','', '|位置|nuPlan DB分片|recordings|说明|','|---|---:|---:|---|','|旧服务器|1388|147|val1381分片/142 recordings；mini7分片/7 recordings，与val有2个recording重叠|','|新服务器扩量前|66|12|旧val分片的副本，不能算新数据|','|本机D盘|64|52|D:/Wayformer-Nuplan-dataset/nuplan-v1.1/mini|','', f"去重后原始数据共{inventory['union_recordings']}个recordings。原100、已评估20、旧D12、完整mini52历史范围及旧封存3的并集覆盖所有现有recordings；没有新的严格未使用recording。多数原始候选未forward并不意味着来源独立。",'', '重要来源修正：1195-sample缓存来自42个recordings，但历史mini/VAE/z/训练开发排除协议覆盖52个。42缓存不是历史训练全清单；曾用42进行排除的声明过强。旧D12中3个recordings落在该52范围；最近64场景中61场景属于这3个recordings，只有3场景/3recordings不在已知mini范围内。因此64场景以及其中4个dangerous scenes/2episodes不可作为已认证完整前端隔离的独立确认/危险监督。个体训练泄漏没有被直接证明，预测数值不变；原始报告/zip保留，附加明确来源修正。原100与52列表无recording交集，但仍是反复开发数据，不是新的confirmation。','', '扩量名单在raw DB下载前冻结：','', '|官方nuPlan v1.1来源|普通开发recordings|封存测试recordings|','|---|---:|---:|']
 for x in partition['city_stats']:report.append(f"|{x['city']}|{x['development']}|{x['sealed']}|")
 report+=['', '新增100个recordings，各下载1个SHA预选DB分片，来自100个不同vehicle-day。排除全部已知历史recording及同车同日；SHA选择不使用D、危险标签、future GT或model输出。四城市均衡是预定开发采样，不能称自然城市频率。新20个测试recordings只做字节级下载/CRC/SHA完整性校验，未SQLite查询、未预处理、未读取语义labels或forward；文件设为只读。旧3个封存recordings保持原样。','', f"下载压缩payload {done['compressed_payload_bytes']/1e9:.3f}GB，落盘数据库 {done['uncompressed_bytes']/1e9:.3f}GB；按HTTP byte range取官方ZIP内已固定成员，未下载全部约258GB归档，也未下载sensor blobs。实际路径：/root/autodl-tmp/data_expansion_audit_v1/new_data/ordinary_development 与 sealed_confirmation。原有maps保持不变。",'', '完成核验：100个文件CRC32与SHA256、来源object ETag、partition及code注册SHA、历史来源隔离、recording和vehicle-day去重、测试集只读权限通过。普通场景数量、native agent eligibility、headroom以及危险事件数量尚未计算；100 recordings不是100 scenes，也不是100危险events，不代表已经满足数据消融的功效门槛。','', '下一阶段应在ordinary development上另行冻结场景采样/模型接入与headroom审计协议；封存测试继续不参与方法、budget、threshold或stopping设计。此任务没有启动下一阶段。','', '本机常见目录与D盘inventory存在非数据相关依赖/回收站目录访问失败，完整记录保留；不能把这些访问失败当作全机完全无其他数据的证明。现有可访问nuPlan原始文件已纳入。']
 report[2]='目的：为fixed-budget downstream-conditioned agent selection准备按recording预先分池的数据。本轮下载/完整性已通过，上游完整来源认证尚未通过；没有forward、gain/headroom评估、selector/risk训练或GPU计算。不能把“新持有”写成“所有上游均未见”。'
 report=[line.replace('历史来源隔离、recording和vehicle-day去重','与已知来源的recording和vehicle-day去重') for line in report]
 report+=['','上游历史使用审计（100行详表：100_recordings_historical_usage.csv）：','','|组件|查到的证据|新100 recordings的结论|','|---|---|---|','|SF直接backbone训练|冻结checkpoint实际SHA、内嵌训练合同、完成记录与数据清单相互绑定；33训练+9开发recordings|直接拟合/开发无交集；继承VAE/z历史仍未完整认证|','|WF backbone|本机与服务器checkpoint SHA一致；现存1195训练/265验证缓存token解析到43/42 recordings；与训练steps相符|现存缓存无交集，但未找到该checkpoint训练时缓存版本的完整绑定；历史未知|','|VAE/front-end、z统计|权重SHA一致；当前训练脚本、轨迹文件和mini52排除范围|已知mini范围无交集；完整历史源、CLI输入/缓存版本与权重绑定缺失|','|Motion donors|5个权重实际SHA及train scene/recording清单验证|直接拟合无交集；继承前端历史未知|','|A/B selectors|60个冻结权重实际SHA及80场景训练清单验证|直接拟合无交集；stopping/normalization沿用旧100协议；继承依赖历史未知|','|Risk|R0/R-sham/R1共90个outer训练元数据和权重SHA验证|train/validation限定旧100，无新100；继承依赖历史未知|','','硬门槛：PROVENANCE_GATE.json保持CLOSED_PENDING_UPSTREAM_PROVENANCE。禁止新数据的scene eligibility、feature extraction、forward、gain/headroom、selector性能评估与risk训练。20个sealed confirmation不读取标签、不预处理、不做“好不好用”的检查。只有补齐checkpoint绑定的完整来源，或用户明确接受带来源不确定性的development-only用途后，才能另行讨论继续；后一种情况也不解除sealed confirmation。训练包split名称本身既不能证明这些模型见过，也不能证明没见过。','','进一步澄清旧64场景修正：WF现存缓存与这64场景的tokens和recordings均无交集。因此61/64落在mini52排除范围，指完整VAE/z/前端来源尚未认证，不等于证明WF backbone训练见过61场景。原始数值保留；严格全链条未见数据的声明撤回。','','尚需的具体证据：WF原训练cache版本/来源清单与checkpoint绑定；VAE训练及验证轨迹来源与权重绑定；z统计使用的轨迹来源/生成记录。未找到这些证据是unknown，不是已证实overlap，也不是clean。']
 (ROOT/'数据清单与扩量报告.md').write_text('\n'.join(report),encoding='utf-8')
 packet=ROOT.parent/'data_expansion_audit_v1.zip';files=[p for p in ROOT.rglob('*') if p.is_file() and 'new_data' not in p.parts and '__pycache__' not in p.parts and p.suffix!='.log' and p.name not in ['DELIVERY.json','download_progress.json']];manifest={}
 with zipfile.ZipFile(packet,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for p in files:
   n=p.relative_to(ROOT).as_posix();manifest[n]=sha(p);z.write(p,n)
  z.writestr('DELIVERY_MANIFEST.json',json.dumps(manifest))
 write(ROOT/'DELIVERY.json',dict(packet=str(packet),bytes=packet.stat().st_size,sha256=sha(packet),members=len(files)+1,raw_DBs_on_server_not_in_packet=True,all_member_SHA256_in_packet=True,partition_before_payload=True));print('DATA_PREPARATION_COMPLETE',audit,packet.stat().st_size,flush=True)
if __name__=='__main__':main()
