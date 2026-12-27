"""Offline packaging only after receipt of an explicit production-only decision."""
from pathlib import Path
import hashlib,difflib,sys,re
old=Path(__file__).resolve().parent
w=old.parent/'link08prod'
sha=lambda b:hashlib.sha256(b).hexdigest()
mt=w.parents[3]/'cl1330_keyan10/mt'
decision='bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb'
approved,ownername=sys.argv[1:]
assert re.fullmatch('[0-9a-f]{64}',approved) and Path(ownername).name==ownername
assert sha((mt/'DECISION_07B.md').read_bytes())==decision and sha((mt/ownername).read_bytes())==approved
assert sha((mt/'REVIEW08WD.txt').read_bytes())=='42c551d2e8b0f8573a1b238781f6ef3e9eb2498f585d7999b6b55873c2d9e136'
delta='4fd50078b50369b5ba4d5b82012defab04f55a017a49308291d3fa067a05b42c'
package='a5e0d35b357fb2d4f35f60a0c9470a83af845e6388c85c7d93fdcfa834ff5b55'
def table(rel,pin,sep):
 b=(old/rel).read_bytes();assert sha(b)==pin
 t={n:h for h,n in [l.split(sep) for l in b.decode().splitlines()]}
 for n,h in t.items():
  p=old/Path(rel).parent/n
  if not p.exists():p=w.parents[1]/'cl1311_mtr139_r2'/n
  assert sha(p.read_bytes())==h
 return t
a=table('overlay/PACKAGE.sha256',package,'  ')
b=table('auto139/DELTA.tsv',delta,'\t')
w.mkdir()
o=w/'overlay';d=w/'auto139'
o.mkdir();d.mkdir()
out=[]
def save(p,s):
 with p.open('xb') as f:f.write(s.encode())
 return sha(s.encode())
def adapt(s):
 return (s.replace('COMMON_CLEAR','UNRESOLVED').replace("science07='PASS'","science07='NOT_ACCEPTED'")
  .replace("['science07']=='PASS'","['science07']=='NOT_ACCEPTED'")
  .replace("EXCEPTION_07B_ONLY","PRODUCTION_ONLY_PENDING_CAUSE")
  .replace("CL1311_EARLY_PRODUCTION_ONLY","CL1330_RISK_ACCEPTED_PRODUCTION_ONLY")
  .replace("common_clearance","common_record"))
def update(p,s):
 src=adapt(s)
 rel=p.relative_to(w)
 before=(old/rel).read_text()
 out.extend(difflib.unified_diff(before.splitlines(True),src.splitlines(True),'wd/'+str(rel),'production/'+str(rel)))
 compile(src,str(p),'exec')
 return save(p,src)
guard=f"""    ruling='{approved}'
    request08='{decision}'
    need(sha(read(BASE/'owner08'))==ruling and sha(read(BASE/'request08'))==request08)
    return dict(review=dict(closed=supplement,basis='PRODUCTION_ONLY_PENDING_CAUSE',science07='NOT_ACCEPTED',
        common='UNRESOLVED',production_only=True,ruling=ruling,request08=request08,C_end='UNKNOWN',C_exit=1,"""
terminal=(old/'auto139/terminal07.py').read_text().replace("    return dict(review=dict(closed=supplement,basis='EXCEPTION_07B',C_end='UNKNOWN',C_exit=1,",guard)
assert guard in terminal
for f in (old/'overlay').glob('*.py'):
 s=terminal if f.name=='terminal07.py' else f.read_text()
 if f.name=='control.py':
  s=s.replace("    need(rel['common_stop']", """    need(rel['exception']['science07']=='NOT_ACCEPTED' and rel['exception']['common']=='UNRESOLVED')
    need(rel['exception']['production_only'] is True and rel['scientific_release'] is False)
    need(rel['common_stop']""")
  s=s.replace("arms=dict(formal=f,certificate=c),diagnostics=diagnostics,","arms=dict(formal=f,certificate=c),exception=release['exception'],diagnostics=diagnostics,")
 a[f.name]=update(o/f.name,s)
new=save(o/'PACKAGE.sha256',''.join(h+'  '+n+'\n' for n,h in a.items()))
for n in b:
 src=terminal if n=='terminal07.py' else (old/'auto139'/n).read_text().replace(package,new)
 if n=='builder.py':src=src.replace('common_stop=False','common_stop=False,scientific_release=False')
 b[n]=update(d/n,src)
newdelta=save(d/'DELTA.tsv',''.join(h+'\t'+n+'\n' for n,h in b.items()))
print('package',new,'delta',newdelta)
for name in ('contact08.py','prepare08.py'):
 src=(old/name).read_text().replace(package,new).replace(delta,newdelta)
 if name=='prepare08.py':
  src=src.replace(" files['review08']=get(x.parents[1]/'cl1330_keyan10/mt/REVIEW08WD.txt',reviewsha)",f""" mt=x.parents[1]/'cl1330_keyan10/mt'
 get(mt/'REVIEW08WD.txt','42c551d2e8b0f8573a1b238781f6ef3e9eb2498f585d7999b6b55873c2d9e136')
 files['request08']=get(mt/'DECISION_07B.md','{decision}')
 files['owner08']=get(mt/'{ownername}','{approved}')
 files['review08']=get(mt/'REVIEW08P.txt',reviewsha)""")
 update(w/name,src)
print('diff',save(w/'changes.diff',''.join(out)))
s=adapt((old/'testwd2.py').read_text().replace('link08wd_pc','link08prod_pc'))
s=s.replace("u=sha(b'fixture')","""u=sha(b'fixture')
mt=x.parents[1]/'cl1330_keyan10/mt'
put(base/'request08',(mt/'DECISION_07B.md').read_bytes())
put(base/'owner08',(mt/""" +repr(ownername)+""").read_bytes())""")
s=s.replace(' C.receive(records,',""" for k0,k1,err in (('science07','science07','PASS'),('facts06','common','COMMON_CLEAR'),('common','common','COMMON_CLEAR')):
  wrong=dict(records);wrong[k0]=enc(dict(json.loads(wrong[k0]),**{k1:err}))
  reject(lambda:C.clearance(enc({k:json.loads(v) for k,v in wrong.items()}),enc({k:sha(v) for k,v in wrong.items()}),msg))
 assert challenge['exception']['production_only'] is True
 assert challenge['exception']['common']=='UNRESOLVED'
 C.receive(records,""")
s=s.replace(" assert rel['exception']['C_end']=='UNKNOWN'",""" assert rel['exception']['C_end']=='UNKNOWN'
 assert rel['exception']['science07']=='NOT_ACCEPTED' and rel['scientific_release'] is False
 print('production only: rejected PASS and COMMON_CLEAR, preserved failed C and science hold')""")
print('test',save(w/'testprod.py',s))
