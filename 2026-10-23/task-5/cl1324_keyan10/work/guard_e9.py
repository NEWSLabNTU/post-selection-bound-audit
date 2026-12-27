from checkdoc24 import *
import hashlib,time,secrets
e=d/'e9';event=e/'event'
wire=lambda v:json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
ident=lambda v:hashlib.sha256(wire(v)).hexdigest()
num=P/'dense/numeric_r3';ora=mt/'cl1324_mt/oracle_r3'
def pins():
 for path,want in [(num,'015fab4cb523f511109137cb02e68b8b61acb82eabb9dbf1df0da35f38e48ae0'),(ora,'a439cb4e0c0cd2c93d6e8976a7163dc5995c087eb2c70ca206e64255844891d2')]:
  assert h(path/'FILES.json')==want
  for n,v in json.loads(t(path/'FILES.json')).items():assert h(path/n)==v
 for line in t(P/'dense/LINKS.tsv').splitlines():
  role,n,dig,path=line.split('\t');assert h(T/path)==dig
 for n,v in json.loads(t(d/'KIT24.json')).items():
  assert len(v)==64
 code={n+'.py':h(e/(n+'.py')) for n in 'worker24 pair24 dependencies24 admin24 leg24 activation24 custody24 pc24'.split()}
 return ident(code)
def get(p):
 v=json.loads(p.read_bytes());assert wire(v)==p.read_bytes();return v
def save(n,v):
 f=P/('dense/'+n+'.json')
 with f.open('xb') as o:o.write(wire(v))
 assert get(f)==v
 print(f.relative_to(P),h(f))
if __name__=='__main__':
 mode=sys.argv[1];z=pins()
 if mode=='stage':
  verdict,bundle=sys.argv[2:]
  assert z==bundle and not event.exists() and bundle in t(P/verdict)
  assert h(P/'OWNER_E9_24.txt')=='cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c'
  assert h(P/'REQUEST_DENSE_CL1324.md')=='618d2362278b5def271313d58e067619b38c0e3c59490024efe0c9a544c8a036'
  now=int(time.time())
  for n in [9697,9700]:
   m=json.loads(t(log(n,'meta.json')));assert m['rc']==0 and h(log(n))==m['stdout_sha256']
  v=dict(owner=h(P/'OWNER_E9_24.txt'),request=h(P/'REQUEST_DENSE_CL1324.md'),scope='E9',
    B5=t(log(9697)).split('B5_EVIDENCE_ONLY ')[1].split()[0],activation=t(log(9700)).split('ACTIVATED_ONLY ')[1].split()[0],
    links=h(P/'dense/LINKS.tsv'),numeric=h(num/'FILES.json'),coverage_code=h(ora/'FILES.json'),
    verdict=verdict,review=h(P/verdict),bundle=z,attempt='DenseTNT-CL1324-E9-a01',
    pairs={str(k):secrets.token_hex(32) for k in range(20261006,20261009)},seconds=7200,
    issue_by=now+1800,handoff_by=now+3600,terminal_by=now+259200)
  save('stage_e9',v)
 else:
  v=get(P/'dense/stage_e9.json')
  assert v==get(event/'permit.json') and v['bundle']==z and time.time()<v['issue_by']
  hosts=['118','241'];facts={};sess={}
  for host in hosts:
   ses=get(event/('stage'+host+'.json'));f=get(event/('start'+host+'.json'))
   assert all(ses[k]==c for k,c in v.items()) and f['host']==ses['host']==host and f['session']==ident(ses)
   assert all(f[k]==ses[k] for k in ('entry','environment','host_identity','attempt','seconds','pairs','activation','code'))
   assert sorted(f['offers'])==sorted(v['pairs']) and f['pid']>1 and f['issued_at']+v['seconds']>=v['handoff_by']
   facts[host]=ident(f);sess[host]=ident(ses)
  one=get(event/'start118.json');two=get(event/'start241.json')
  assert ident(two['event'])==v['activation']
  for k,o in one['rows'].items():
   a=two['event']['binding']['seeds'][k]
   assert o['grant']['build']==a['build'] and all(o[x]==a[x] for x in ('B2_admin','ack','anchor'))
  if mode=='grant':
   refs=h(next(num.rglob('train_refs.json')));assert refs=='4e9f6b40aadf9dcd3c115b975b289f64f4d1136d9b6e62786b22bd967fc781bb'
   g=dict(v,ruling=v['owner'],prior='unspent',cpus=list(range(24)),reserve_ram=24<<30,refs=refs,
     expires_ns=time.time_ns()+172800*10**9,sessions=sess,facts=facts)
   save('grant_e9',g)
  elif mode=='go':
   g=get(P/'dense/grant_e9.json');assert g['facts']==facts and g['sessions']==sess
   a=get(event/'bind241.json');assert a==get(event/'bind118.json') and a['authorization']==ident(g) and a['sessions']==sess
   assert len(set(a['plans']))==3 and not (event/'issue.json').exists()
   go=get(event/'proposed.json')
   assert go['prepared']==ident(a) and go['grant']==ident(g) and go['both']==hosts and go['deadline']==v['handoff_by']
   assert sorted(go['argv'])==hosts and len(set(go['argv'].values()))==2
   print('proposed',ident(go),'configuration',a['configuration'])
