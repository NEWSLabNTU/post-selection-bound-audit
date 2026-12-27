from put41 import q,t,seeds,sha,send
import json,zlib,base64
p=q/'inputs41/launch41.json'
assert sha(p.read_bytes())=='5df9d29aa77546e962ddfc89a95c584c5cc7213cdb330b293b4513f03c96757a'
cfg=json.loads(p.read_bytes())
raw=t/'cl471_wayformer_training/remote/ssh142_log/2829_10.2.15.142/stdout.txt'
with raw.open('rb') as f:lines=[f.readline() for _ in range(10)]
assert sha(b''.join(lines))=='d100f7bcc345b72863728f951eaf11fa0c7bf010ac8c60b5f34354499dc42b10'
pairs=[]
for i,r in enumerate(seeds):
 s=r['seed']
 data=zlib.decompress(base64.b64decode(lines[5+2*i].split()[1]))
 assert sha(data)==cfg['launch'][s]['sha256']
 dest=q/'inputs41'/(s+'.json')
 with dest.open('xb') as out:out.write(data)
 pairs.append(('bindings/'+s+'.json',dest,sha(data)))
 v={k:x['value'] for k,x in json.loads(data)['fields'].items()}
 if i:
  for k in ('entry_code_sha256','bound_source_sha256','bound_import_sha256','site_pth_bindings'):assert v[k]==v0[k]
  continue
 v0=v
 for k,base,d in [('bound_source_sha256',t/'cl471_wayformer_training/records/s11_fixtures/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch','source/'),('entry_code_sha256',t/'cl471_wayformer_training/entry','entry/')]:
  for rel,h in v[k].items():
   assert sha((base/rel).read_bytes())==h
   pairs.append((d+rel,base/rel,h))
p=q/'inputs41/packages41.json'
with p.open('xb') as f:f.write(json.dumps(cfg['packages'],sort_keys=True,separators=(',',':')).encode())
pairs.append(('bindings/packages.json',p,sha(p.read_bytes())))
print('all inputs',[(k,h) for k,p,h in pairs])
send('origin',pairs)
