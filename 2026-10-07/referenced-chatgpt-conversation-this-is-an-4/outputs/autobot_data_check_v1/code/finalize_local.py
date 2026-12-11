from pathlib import Path
import tarfile,json,hashlib
L=Path(__file__).resolve().parents[1]
for host in ['52950','48329']:
 archive=L/'relay'/('evidence_'+host+'.tgz')
 dest=L/'evidence'/host;dest.mkdir(parents=True,exist_ok=True)
 with tarfile.open(archive) as t:
  for member in t.getmembers():
   assert member.isfile() and not member.issym() and not member.islnk()
   target=(dest/member.name).resolve();assert target.is_relative_to(dest.resolve())
  t.extractall(dest)
snapshot=json.loads((L/'evidence/48329/snapshots/comparison.json').read_text())
assert all(x['path'].startswith('/root/autodl-tmp/autobot_prep_v1/') for x in snapshot['changed_existing'])
assert all(x['path'].startswith('/root/autodl-tmp/autobot_prep_v1/') for x in snapshot['other_files_added'])
a=json.loads((L/'evidence/48329/item7/index_48329_A2.json').read_text());b=json.loads((L/'evidence/48329/item7/index_48329_B.json').read_text())
for k in ['dataset_train','dataset_validation','epochs','wrapper_sha256']:assert a[k]==b[k]
print('FINAL_LOCAL_EVIDENCE_PASS',len(a['dataset_train']),len(a['dataset_validation']))
print('ORDER_HASHES',json.dumps({k:a[k] for k in ['dataset_train_sha256','dataset_validation_sha256']}))
print('SAMPLER',json.dumps([{k:e[k] for k in ['epoch','sampler','indices_sha256','sample_ids_sha256']} for e in a['epochs']]))
