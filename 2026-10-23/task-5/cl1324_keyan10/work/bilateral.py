from c24 import *
import hashlib,re
def admin(f):
 a=[json.loads(l[8:]) for l in t(f).splitlines() if l.startswith('ADMIN24 ')]
 assert len(a)==1
 return a[0]
r=dd/'cl1324_dense'
out=['CL1324 科研（10） independent bilateral administrative match only']
for host,role,obs,pair,stage in [('118','B3-source',*(rec/('cl1324_'+n) for n in ['observe','pair','r3stage'])),('241','B3-intake',*(src/(n+'_10.4.42.241')/'stdout.txt' for n in ['9681','9682','9685']))]:
 a,b,c=map(admin,(obs,pair,stage))
 for f in [obs,pair,stage]:
  if host=='241':
   m=json.loads(t(f.with_name('meta.json')))
   assert m['rc']==0 and m['stdout_sha256']==h(f)
  else:assert t(f).strip().endswith('EXIT 0')
 sh=h(r/('r3stage'+host+'.sh'))
 assert (sh==m['request_sha256'] if host=='241' else sh in t(stage))
 x=json.loads(t(r/('r3stage'+host+'.json')))
 assert x['review']==h(B/'DT24_review_r3.txt') and x['disposition']==h(B/'DT24_disposition.txt') and x['delta']==h(r/'r3/delta.json')
 assert c['permit']==hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
 assert a['role']==b['role']==c['role']==role and b['pair']==c['pair']==x['pair_pins'][role]
 assert all(c[k]==a[k] for k in ['parent','plan','command'])
 assert f"{c['pane']} {c['outer']}" in t(stage) and c['pid']!=c['outer']
 assert all(re.fullmatch('[0-9a-f]{64}',c[k]) for k in ['dossier','release'])
 out.append(' '.join([role,h(obs),h(pair),h(stage),c['dossier'],c['release'],c['pair']]))
out.append('PASS. First B3 only. No new claim, reader or recovery. Hold on discrepancy.')
with (B/'bilateral.txt').open('x',encoding='utf8') as f:f.write('\n'.join(out))
print(h(B/'bilateral.txt'))
