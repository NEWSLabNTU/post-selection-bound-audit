from context7 import *
import json,ast,hashlib,sys
t=sys.argv[1] if len(sys.argv)>1 else ""
def constants(p,which):
 return {n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(p.read_bytes()).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None) in which}
port=identify('A27').parents[1]
d=T/'cl1307_hp_heldout'
a=constants(d/'pins.py',['PINS','CORE','DEPS','COMMON'])
q=constants(R/'hp/ledger.py',['KEYS','PACKAGES','GRANT'])
assert q['KEYS'] in row("A27",817) and q['GRANT']==sha(identify('ZH02'))
paths={}
for group,names in (('cl1307_hp_heldout','__init__ parent_r2 pins sources weights'),('cl1307_hp_combo','combo origin_r5'),('cl1307_keyan10/hp','join controller dispatch workers receipt ledger')):
 for n in names.split():
  p=T/group/(n+'.py');paths[p.relative_to(T).as_posix()]=p
paths['entry.py']=R/'hp/entry.py'
paths['bound_seed2.json']=T/'cl131_post_seed2_tools/phase_b/bound_seed2.json'
assert sha(paths['bound_seed2.json']) in (d/'weights.py').read_text('utf8')
for rel,h in a['CORE'].items():
 p=R6/'auto'/rel;assert sha(p)==h
 paths[p.relative_to(T).as_posix()]=p
for rel,h in a['DEPS'].items():
 p=port/'ref/server/cl999_ho7b_decision/code_r3'/rel;assert sha(p)==h
 paths[rel]=p
for n in ('ho_core.py','ho_common.py','cl1005_core.py'):
 p=port/'code/v1'/n; assert sha(p) in '\n'.join(doc('A27'));paths[n]=p
for k,p in paths.items():
 if k.endswith('.py'):compile(p.read_bytes(),k,'exec',dont_inherit=True)
files={k:sha(p)for k,p in sorted(paths.items())}
tab('hp/CODE'+t+'.tsv',[('member','sha256','local')]+[(k,h,str(paths[k].relative_to(T)))for k,h in files.items()])
out('hp/files'+t+'.json',json.dumps(files,sort_keys=True,indent=1))
tree=hashlib.sha256((json.dumps(sorted(files.items()),separators=(',',':'))+'\n').encode()).hexdigest()
print('bound',len(files),'tree',tree,'manifest',sha(R/('hp/files'+t+'.json')))
if not t:
 pins=a['PINS'];p=pins[20261006]
 jobs=[('attributes',1,p['window_attributes_sha256']),('cache',9636,p['cache_header_sha256']+'+'+p['cache_windows_sha256']),('common',1,a['COMMON'])]
 for i,(s,p) in enumerate(sorted(pins.items())):
  h=q['PACKAGES'][i];assert row('A27',17+i).startswith(h)
  jobs.extend([('ledger_%d'%s,4819,p['ledger_header_sha256']+'+'+p['ledger_index_sha256']),('a1_%d'%s,1,p['a1']),('fit_%d'%s,1,p['fit']),('combo_%d'%s,1,h)])
 jobs.extend([('weight_%d'%s,1,p['checkpoint_sha256']) for s,p in sorted(pins.items())])
 tab('hp/PLAN.tsv',[('run','state','phase','item','members','historical_bindings')]+[('HP07-a01','NOT_SPENT','pair' if k.startswith('weight')else'H',k,n,h) for k,n,h in jobs])
 print('items',len(jobs),'members',sum(n for _,n,_ in jobs))
