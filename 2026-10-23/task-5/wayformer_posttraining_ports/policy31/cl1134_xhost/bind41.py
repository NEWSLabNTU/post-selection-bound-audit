from put41 import q,t,seeds,sha
import tarfile,json,base64,zlib
raw=t/'cl471_wayformer_training/remote/ssh142_log/2829_10.2.15.142/stdout.txt'
with raw.open('rb') as f:lines=[f.readline() for _ in range(10)]
assert sha(b''.join(lines))=='d100f7bcc345b72863728f951eaf11fa0c7bf010ac8c60b5f34354499dc42b10'
archive=t/'cl788_wayformer_ledger_stage_b/records/full02_r6_package/CL788_FULL02_R6.tar'
assert sha(archive.read_bytes())=='6934865bbc312877016188100590bf1b928591e6e5b2bfd2e211f690f6c2ee71'
with tarfile.open(archive) as tar:
 data=tar.extractfile('cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json').read()
 print('production bindings',sha(data))
 b=json.loads(data)
dest=q/'inputs41'
bundle={'packages':b['distributions'],'launch':{}}
for i,r in enumerate(seeds):
 s=r['seed']
 rec=lines[4+2*i].decode().split()
 raw=zlib.decompress(base64.b64decode(lines[5+2*i].split()[1]))
 launch=b['launch'][s]
 print('launch',s,sha(raw),rec[3],launch['sha256'])
 assert sha(raw)==rec[3]==launch['sha256']
 v={k:x['value'] for k,x in json.loads(raw)['fields'].items()}
 assert all(v[k]==x for k,x in launch.items() if k not in ('path','sha256'))
 bundle['launch'][s]={'sha256':sha(raw),'config':json.loads(raw)}
 if i:continue
 for group,base in [('bound_source_sha256',t/'cl471_wayformer_training/records/s11_fixtures/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch'),('entry_code_sha256',t/'cl471_wayformer_training/entry')]:
  for rel,h in v[group].items():
   p=base/rel
   print('candidate',rel,h,sha(p.read_bytes()) if p.is_file() else 'absent')
 print('required yaml',v['upstream_config_yaml'],v['method_yaml'])
 print('environment',v['interpreter_path'],v['site_pth_bindings']['purelib'])
p=dest/'launch41.json'
with p.open('x',encoding='utf8') as f:json.dump(bundle,f)
print('bundle',sha(p.read_bytes()))
