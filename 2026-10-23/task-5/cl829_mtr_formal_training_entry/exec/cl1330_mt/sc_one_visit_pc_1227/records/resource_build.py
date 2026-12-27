from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
refs={"1513":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],"1514":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"1641":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit.sh","1d7501bbdf8a6174caf4fab98becd8ce9fe6d6472d8eb1d0289b10674665fa10"],"1642":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract.json","071010cd7b3d97d00609d508e7bd5c7616f4d10e1bb11ec5ac4ea4dacbdacca8"],"1643":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive.py","53c521d031193d04ef8ea1c8ffd0bed2a17b3c39627a80c1841259f905c323ca"]}
def source(k):
    path,digest=refs[str(k)]
    b=(root/path).read_bytes()
    ck('input '+str(k),sha(b),digest)
    return b.decode('utf8')
def save(p,s):
    b=s.encode('utf8')
    with (home/p).open('xb') as g:g.write(b)
    ck('output '+p,sha((home/p).read_bytes()),sha(b))
    say('saved',p,len(b),sha(b))
import ast,types,difflib,traceback
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def replace(s,x,y):
    ck('one location '+x[:36],s.count(x),1)
    return s.replace(x,y)
old=source(1641)
cfg=source(1642)
ticket=json.loads(cfg)
pc=source(1643)
release=json.loads(source(1513))
ck('original release',ticket['release'],refs['1513'][1])
ck('original request',ticket['request'],sha(old.encode()))
guard=replace("# Executed once in the original interpreter. No access to the store or alternate paths.\nEXPECTED_EXECUTABLE='@@PIN@@'\ndef resource_entry():\n    try:\n        actual=hashlib.sha256()\n        with open('/proc/self/exe','rb') as f:\n            for chunk in iter(lambda:f.read(1024*1024),b''):\n                actual.update(chunk)\n        if actual.hexdigest()!=EXPECTED_EXECUTABLE:return 91\n    except BaseException:\n        return 91\n    try:\n        with open('/proc/meminfo','rb') as f:\n            fields=[line for line in f if line.startswith(b'MemAvailable:')]\n        if len(fields)!=1:return 92\n        field=re.fullmatch(rb'MemAvailable:[ \\t]+([0-9]+)[ \\t]+kB[ \\t]*\\n?',fields[0])\n        if not field or int(field[1])<2*1024*1024:return 92\n    except BaseException:\n        return 92\n    try:\n        if len(os.sched_getaffinity(0))<1:return 93\n    except BaseException:\n        return 93\n    return station()\n",'@@PIN@@',release['interpreter']['sha256'])
save('resource27.py',guard)
marker="if __name__=='__main__':\n    try:status=station()\n"
call="if __name__=='__main__':\n    try:status=resource_entry()\n"
slot=guard+call
parent=ticket['contract']
bound=sha(json.dumps([parent,sha(slot.encode())],separators=(',',':')).encode())
new=replace(replace(old,marker,slot),'CONTRACT='+repr(parent),'CONTRACT='+repr(bound))
ck('remove injection restores original bytes',sha(new.replace(slot,marker).replace(bound,parent).encode()),ticket['request'])
ck('original top',new.splitlines()[:4],old.splitlines()[:4])
body=new.split("<<'SC_VISIT_27'\n",1)[1][:-len("SC_VISIT_27\n")]
mods=next(ast.literal_eval(n.value) for n in ast.parse(body).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='PROGRAMS')
ck('programs unchanged',{k:sha(v.encode()) for k,v in mods.items()},ticket['programs'])
w=types.ModuleType('original_deny')
w.__file__=refs['1514'][0]
exec(source(1514),w.__dict__)
ck('unchanged guard word and path checks',not w.DENY.search(new) and not w.RM.findall(new),True)
save('one_visit_resource.sh',new)
newcfg=json.dumps(dict(ticket,request=sha(new.encode()),contract=bound),sort_keys=True,separators=(',',':'))+'\n'
save('contract_resource.json',newcfg)
receiver=replace(replace(replace(pc,sha(cfg.encode()),sha(newcfg.encode())),"HOME/'one_visit.sh'","HOME/'one_visit_resource.sh'"),"HOME/'contract.json'","HOME/'contract_resource.json'")
ast.parse(receiver)
save('visit_receive_resource.py',receiver)
patch=''
for oldname,newname,a,b in [('one_visit.sh','one_visit_resource.sh',old,new),('contract.json','contract_resource.json',cfg,newcfg),('visit_receive.py','visit_receive_resource.py',pc,receiver)]:
    patch+=''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=oldname,tofile=newname,n=0))
save('records/resource_delta.diff',patch)
for k in (1641,1642,1643):source(k)

ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
