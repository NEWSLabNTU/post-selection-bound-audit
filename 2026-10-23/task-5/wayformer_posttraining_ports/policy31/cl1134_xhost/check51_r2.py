"""CL1151. Never turn absent production evidence into a match or a one-sided row."""
import base64,csv,hashlib,json,os,posixpath,re,sys,zlib
from pathlib import Path
from collections import Counter,defaultdict
q=Path(__file__).resolve().parent
t=q.parents[2]
r=q/'records'
def sha(x):return hashlib.sha256(x).hexdigest()
def table(name,headers,lines):
 with (r/name).open('x',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(headers.split())
  w.writerows(lines)
def kind(p):
 if re.search(r'\.so(?:\.|$)',p):return 'shared'
 if '.dist-info/' in p or '.egg-info/' in p:return 'metadata'
 if '/bin/' in p:return 'entry'
 if p.endswith(('.py','.pyi')):return 'python'
 if p.endswith(('.pyc','.pyo')):return 'bytecode'
 return 'other'
def diff(prod,obs):
 for p in sorted(set(prod or {})|set(obs)):
  mode=('unknown' if prod is None else '243_only' if p not in prod else 'production_only' if p not in obs else 'changed' if prod[p]!=obs[p] else 'same')
  if mode!='same':yield [p[0],kind(p[0]),mode,*(prod or {}).get(p,('','')),*obs.get(p,('',''))]
def cmp(a,b):
 return 'unknown' if not a or not b else 'same' if a==b else 'different'
def test(x,y):
 print('expected',y,'observed',x)
 if x!=y:raise ValueError('unexpected')
def hexd(h):
 if not h.startswith('sha256='):return ''
 return base64.urlsafe_b64decode(h[7:]+'==').hex()
def main():
 s='a'*64
 f={('a.so',1):('sha256='+'A'*43,'1')}
 test(list(diff(f,f)),[])
 test(list(diff({('a.so',1):('sha256=B'+'A'*42,'1')},f))[0][:3],['a.so','shared','changed'])
 test([cmp(s,s),cmp('b'+s[1:],s),cmp(None,s)],['same','different','unknown'])
 test([cmp(s,s),cmp(s,'b'+s[1:])],['same','different'])
 if len(sys.argv)==1:return
 d=t/'cl131_post_seed2_tools/phase_b/ssh_log'/(sys.argv[1]+'_10.4.42.243')
 m=json.loads((d/'meta.json').read_bytes())
 print('remote',m['start'],m['end'])
 test(m['rc'],0)
 for k in ('request','stdout','stderr'):
  b=(d/(k+'.txt')).read_bytes()
  if k=='request':b=b.replace(b'\r\n',b'\n')
  test(sha(b),m[k+'_sha256'])
  if k=='request':test(sha(b),sha((q/'probe51.sh').read_bytes()))
  print(k,1,len(b.splitlines()))
 lines=(d/'stdout.txt').read_text('utf-8').splitlines()
 raw=zlib.decompress(base64.b64decode(next(l[5:] for l in lines if l.startswith('BLOB '))))
 test(sha(raw),next(l.split()[1] for l in lines if l.startswith('DATA ')))
 j=json.loads(raw)
 pin=t/'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json'
 test(sha(pin.read_bytes()),'d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac')
 v=json.loads(pin.read_bytes())
 pro=v['distributions']
 known=v['launch'][j['seed']]['bound_import_sha256']
 print('production fields',sorted(pro['torch']),len(known),sorted(pro))
 prev={x['package']:x for x in csv.DictReader((q/'RECORD41.tsv').read_text().splitlines(),delimiter='\t')}
 test(sorted(j['records']),sorted(pro))
 site=j['site']
 tables={}; owners={};identical=set()
 for k,txt in sorted(j['records'].items()):
  test(sha(txt.encode()),prev[k]['observed_sha256'])
  tab={};occ=Counter()
  for p,h,n in csv.reader(txt.splitlines()):
   occ[p]+=1
   tab[p,occ[p]]=(h,n)
   owners[posixpath.normpath(site+'/'+p)]=(k,hexd(h))
  tables[k]=tab
  if sha(txt.encode())==pro[k]['record_sha256']:identical.add(k)
  print('W1',k,len(tab),'same RECORD',k in identical)
 print('W3 torch.cuda',j['cuda'],'production CUDA dist entries',sorted(set(j['gpu'])&set(pro)))
 table('cuda51.tsv','package version243 record243 versionCL788 recordCL788',([k,u,h,pro.get(k,{}).get('version','unknown'),pro.get(k,{}).get('record_sha256','unknown')] for k,(u,h) in sorted(j['gpu'].items())))
 table('modules51.tsv','module file',sorted(j['modules'].items()))
 table('maps51.tsv','mapped_path',([p] for p in j['maps']))
 group={'PIL':'pillow','pillow.libs':'pillow','hydra':'hydra-core','pytorch_lightning':'pytorch-lightning','mpl_toolkits':'matplotlib','metadrive':'metadrive-simulator'}
 result=[];counts=defaultdict(Counter)
 for p in sorted((set(j['modules'].values())|set(j['maps']))-{''}):
  rel=p.removeprefix(site+'/')
  root=rel.split('/')[0]
  fallback=group.get(root,root.removesuffix('.libs'))
  if '/repos/MetaDrive/' in p:fallback='metadrive-simulator'
  if '/repos/ScenarioNet/' in p:fallback='scenarionet'
  k,h=owners.get(p,(fallback if fallback in pro else 'outside15',''))
  got=j['files'].get(p,'')
  ref=known.get(rel,'')
  source='bound_import' if ref else ''
  if not ref and k in identical and h:ref=h;source='identical_RECORD'
  verdict=cmp(ref,got) if k in pro else 'outside15'
  result.append([k,p,got,h,cmp(h,got),ref,source,verdict])
  counts[k][verdict]+=1
 table('loaded51.tsv','package path sha243 row243 local_check production_sha basis status',result)
 print('W2 modules',len(j['modules']),'with path',sum(bool(x) for x in j['modules'].values()),'maps',len(j['maps']),'unique paths',len(result))
 for k in sorted(pro):print(k,dict(counts[k]))
 print('W2',Counter(x[-1] for x in result),'243 file vs row',Counter(x[4] for x in result if x[0] in pro))
 for k in sorted(set(pro)-identical):
  table('W1_51_'+k+'.tsv','path class status prod_digest prod_size digest243 size243',diff(None,tables[k]))
 print('W1 pending production RECORD for',len(pro)-len(identical),'W2 requires all in-scope files same')
if __name__=='__main__':main()
