from context6 import *
import ast,hashlib
def h(b):return hashlib.sha256(b).hexdigest()
def read(k):return json.loads(identify(k).read_bytes())
data=read('OB05')
ids=[l for l in doc('OB27') if l and l[0]!='#']
groups=read('OB26')['shards'];roots=data['roots']
assert sha(identify('OB27')) in row('WT01',20)
assert all(sha(identify(k)) in row('OB06',i) for k,i in zip(['OB15','OB16'],[7,8]))
assert ids==sorted(set(ids))==[x['root_id'][9:]for x in roots] and len(roots)==100
assert set(ids)=={x['shard']for x in groups} and len(groups)==100
assert data['total_h_count']==sum(r['h_count']for r in roots)==486484
rows=[('root_index','root_id','h5_dir','artifact_sha256','h_count','converted','identity_path','identity_original_sha256','root_record_line','aggregate_sha_line')]
aglines=doc('OB26');rline=doc('OB05')
for i,(s,r) in enumerate(zip(ids,roots)):
 a=next(a for a in groups if a['shard']==s)
 assert r['acceptance']['state']=='ACCEPTED' and r['acceptance']['basis']['sha256']==sha(identify('OB06'))
 assert r['h5_name']=='0.h5' and r['h5_dir']=='/tmp3/thsxw_wf/womd_v1/cache_lzf/training-'+s
 z=a['conversion']['raw_identity_sha256']
 assert a['converted']==a['conversion']['converted'] and len(z)==64
 rows.append((i,r['root_id'],r['h5_dir'],r['artifact_sha256'],r['h_count'],a['converted'],
     '/tmp3/thsxw_wf/womd_v1/converted/'+s+'/raw_identity.jsonl',z,
     next(n for n,l in enumerate(rline,1) if r['artifact_sha256'] in l),next(n for n,l in enumerate(aglines,1) if z in l)))
print('roots',len(rows)-1,'h_count',sum(r[4]for r in rows[1:]),'converted',sum(r[5] for r in rows[1:]),'shard count differences',sum(r['h_count']!=a['samples'] for r,a in zip(roots,sorted(groups,key=lambda a:a['shard']))))
pins=ast.literal_eval(ast.parse(identify('WT04').read_text('utf8')).body[1].value)
m=[('seed','manifest_sha','checkpoint','size','ckpt_sha','config','config_sha','source_files','source_sha','F','F_seal','WW18_line','config_origin','root_count','full_root_match')]
bind={}
for j,(mk,ck) in enumerate(zip(['OB17','OB18','OB19'],['OB29','OB30','OB28'])):
 man=read(mk);cfg=read(ck)['fields'];seed=20261006+j
 assert man['seed']==seed and len(man['files'])==len({x['name'] for x in man['files']})==33
 f=man['files'];model=f[0];c=f[1]
 source={x['name']:x['sha256'] for x in f if x['name'].startswith('source/')}
 s=h(json.dumps(source,sort_keys=True).encode())
 assert cfg['frozen_root_record']['value']['sha256']==sha(identify('OB05'))
 r=cfg['train_roots']['value'];assert len(r)==100 and all(all(x[k]==y[k]for k in ('h_count','artifact_sha256','root_id','h5_dir')) for x,y in zip(r,roots))
 assert sha(identify(ck))==c['sha256']
 n=5+j*4;loc,detail=row('WW18',n).split(' ',1);z=json.loads(detail)
 assert z['seed']==seed and z['stage']=='full_actions' and z['values']['model']['epoch']==150
 assert pins[seed]==dict(checkpoint=model['sha256'],config=c['sha256'],source=s,F_seal=z['receipt_sha256'])
 assert all(z['values']['model'][k+'_sha256']==pins[seed][k] for k in ('source','config','checkpoint'))
 assert any(model['sha256'] in x for x in doc('OB20')) if j==0 else True
 assert model['sha256'] in row('OB22',1) if j==2 else True
 m.append((seed,sha(identify(mk)),model['source'],model['bytes'],model['sha256'],c['source'],c['sha256'],len(source),s,loc.removesuffix('/HEADER.json'),z['receipt_sha256'],n,ck,len(r),True))
 bind[seed]=dict(sha=sha(identify(mk)),F=m[-1][9],model=model['source'],config=c['source'],source=cfg['unitraj_root']['value'])
print([x[7]for x in m[1:]],len(set(x[8]for x in m[1:])),[x[5] for x in m[1:]])
tab('wayformer/ROOTS.tsv',rows);tab('wayformer/MODELS.tsv',m)
out('wayformer/facts.py','ORIGINS='+repr(bind)+'\nROOTS_SHA='+repr(sha(R/'wayformer/ROOTS.tsv'))+'\n')
