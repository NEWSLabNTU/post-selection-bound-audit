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

import csv,subprocess,traceback
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
refs={"1514":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"1621":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"],"1644":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\mock_visit.py","b76a1e8bf323dba627907df5f32a169f16816907e05f0bdf39f66be61882416c"],"1675":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"1676":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"1677":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resource.py","7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4"],"1725":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\verify_cpu_entry.txt","977b0a5c6e712bd03688d5de0c86c82080642fa08fd2b837c7c0b26811bd84e9"],"1726":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_files_bound.tsv","65d5713fc17610992491ecb240bb513cd6b6f823d797c0f44d7902a04d0ee7f6"],"1830":["cl_mainline_coord_resume_20261226\\takeover\\DECISION_MTR_PC_INSPECT_COUNT_20261227.md","9f4f5212d04fd428e5803c273e9c3e6dbbe03595b5cb304b7026be5b671423bf"],"1860":["cl_mainline_coord_resume_20261226\\takeover\\RECOVERY_MTR_SCG_12747_PC_20261227.md","228f9cef35bec4649197fe8ff7b4d5ac569fff1fcafb50b2bef30ae56ae90007"],"1861":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECOVERY_MTR_SCG_12747_PC_20261227.txt","fd4c2b31c52e58def41d3ff1423b1f5ae02fdd64ebf1d1ab112c70f627741e93"],"1868":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resume.py","3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5"],"1869":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resume_leaf.diff","2c96cd04bdd85ea9aa87df36ca5a74cc85d421201cfdfcb005e848c8709040d0"],"1870":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\replay_resume_frames.py","298e6b3c79b9df918e878a17dd8baf0316c812e771813fae8b1888004f8bab33"]}
def path(n):return root/refs[str(n)][0]
def pin(n):return refs[str(n)][1]
def digest(p):return sha(p.read_bytes())
plan=home/'PLAN_RESUME_LEAF_27.md'
sign=home/('CLAIMS_'+plan.stem+'.txt')
def pins(stage):
    for k,(file,h) in refs.items():ck(stage+' '+k,digest(root/file),h)
    ck(stage+' plan',digest(plan),sys.argv[2])
    ck(stage+' stamp',digest(sign),sys.argv[3])
pins('before')
v=sign.read_text(encoding='utf-8-sig').splitlines()
ck('signed',(v[-1],any(sys.argv[2] in x.lower() for x in v)),('RESULT: PASS',True))
sys.path.insert(0,str(home))
import visit_receive_resume as R
old='mtr_womd_sc_visit_1227'
leaf='mtr_womd_sc_resume_1227'
def single_delta(new):
    return (new.count(leaf.encode())==1 and old.encode() not in new
        and new.replace(leaf.encode(),old.encode())==path(1677).read_bytes())
ck('entry path',R.HERE,path(1868))
new=R.checked(R.HERE,pin(1868))
ck('self checked',sha(new),pin(1868))
ck('single_delta',single_delta(new),True)
ck('reject altered leaf',single_delta(new.replace(leaf.encode(),(leaf[:-1]+'8').encode(),1)),False)
bad=('0' if pin(1868)[0]!='0' else '1')+pin(1868)[1:]
try:R.checked(R.HERE,bad)
except ValueError as e:ck('reject altered self-pin',str(e),'pin')
else:ck('reject altered self-pin','not refused','pin')
pc,w,c=R.components()
ck('contract self-pin',R.CONTRACT_PIN,pin(1676))
ck('bindings',[c['request'],c['script'],c['receiver_base']],[pin(1675),pin(1514),pin(1621)])
ck('config and request paths',[R.CONFIG,R.REQUEST],[path(1676),path(1675)])
ck('reference binding',pc.RP,c['reference'])
ck('wrapper path',pc.WRAPPER,path(1514))
real_parent=pc.PRIVATE
real_target=pc.TARGET
ck('target position',(real_parent,real_target),(root/'cl_mainline_private_20261226',real_parent/leaf))
def parent(stage):
    paths=(real_parent,)
    count=pc.inspect(*paths)
    ck(stage+' parent type',type(count) is int,True)
    ck(stage+' parent ACL count',count,len(paths))
    ck(stage+' parent directory',real_parent.is_dir(),True)
    ck(stage+' real target occupied',os.path.lexists(real_target),False)
parent('before')
archive=rec/'resource_standins_bound/positive/custody/packet'
with path(1726).open(encoding='utf-8-sig') as f:
    lookup={home/row[2]:row[4] for row in list(csv.reader(f,delimiter='\t'))[1:]}
frozen={"first.json":"3daf1c194f91f078e5bf7281d620d7b2dd5eaf1149c3609cb0890505c7aad09c","first.proof.json":"e04adfae4beaebdbde8699ffe20abb6371c49de9433e6decc7382ab947526d59","stdout.txt":"c28b5940fd50c99124ccd04e36e52f6374f64665b1eb848d09fc8d2b718c669a","tail.json":"9819c3aba5758f7372dba84ef85990b947b4d4f0f95520637960fae99994bb52"}
for k,h in frozen.items():
    ck('manifest '+k,lookup[archive/k],h)
    ck('archive '+k,digest(archive/k),h)
prior=json.loads((archive/'first.proof.json').read_bytes())
policy=dict(n=16,main=prior['custody']['main'],listing=prior['custody']['holds'])
base=rec/'resume_capture_01'
base.mkdir()
events=[]
procs=[]
def isolated(check):
    check.PRIVATE=base/'private'
    check.PUBLIC=base/'public'
    check.TARGET=check.PRIVATE/real_target.name
    def inspect(*paths):
        for p in paths:
            if p.resolve(strict=True)!=p or (p!=check.PRIVATE and check.PRIVATE not in p.parents):raise RuntimeError('scope')
            check.verify_acl(dict(owner=check.SID,me=check.SID,aces=[dict(who=check.SID,type=0,right=2032127,prop=0,inherit=3 if p.is_dir() else 0)]),p.is_dir())
        return len(paths)
    check.inspect=inspect
def spawn(unused,**kw):
    if procs or kw['shell'] is not False:raise RuntimeError('duplicate or shell')
    child=subprocess.Popen([sys.executable,'-IB','-X','utf8',str(path(1870)),pin(1870)],**kw)
    procs.append(child)
    return child
def emit(*args):events.append(args)
test,wrapper,config=R.components()
isolated(test)
test.PRIVATE.mkdir()
test.PUBLIC.mkdir()
target=test.TARGET
ck('isolated leaf',target,base/'private'/leaf)
ck('prior target',os.path.lexists(target),False)
receiver=R.Receiver(test,config,policy,emit)
rc=receiver.execute(wrapper,spawn)
ck('complete receipt',(len(procs),procs[0].poll(),receiver.rc,rc),(1,0,0,0))
ck('sequence',[e[0] for e in events],['first','complete'])
ticket='0001_'+test.HOST
reg=test.PUBLIC/ticket
ck('receipt ticket',events[0][1],ticket)
ck('public',sorted(x.name for x in reg.iterdir()),['meta.json','request.txt'])
ck('packet',sorted(x.name for x in target.iterdir()),sorted(['first.json','first.proof.json','tail.json','complete.json','stderr.txt','stdout.txt']))
for k in ('first.json','tail.json','stdout.txt'):ck(k,digest(target/k),frozen[k])
ck('stderr',digest(target/'stderr.txt'),sha(b''))
one=json.loads((target/'first.proof.json').read_bytes())
prior['receiver']=pin(1868)
ck('proof differs only by receiver',one==prior,True)
end=json.loads((target/'complete.json').read_bytes())
ck('first receipt',events[0],('first',ticket,frozen['first.json'],digest(target/'first.proof.json')))
ck('terminal receipt',events[1],('complete',ticket,0,digest(reg/'meta.json'),frozen['tail.json'],digest(target/'complete.json')))
ck('chain',(end['first'],end['tail'],end['verified_frames'],end['ssh_rc'],end['wrapper_rc'],end['overdue'],one['process']['rc'],end['process']['rc']),
   (digest(target/'first.proof.json'),frozen['tail.json'],2,0,0,False,0,0))
def snapshot():
    return {str(p.relative_to(base)):digest(p) for p in sorted(base.rglob('*')) if p.is_file()}
saved=snapshot()
other,port,contract=R.components()
isolated(other)
try:R.Receiver(other,contract,policy,emit).execute(port,spawn)
except FileExistsError as e:ck('occupied refused',Path(e.filename),target)
else:ck('occupied refused',False,True)
ck('no second process, ticket or changed byte',(len(procs),len(events),snapshot()==saved),(1,2,True))
idx=rec/'resume_capture_index.tsv'
with idx.open('x',encoding='utf8') as f:
    for rel,h in saved.items():print('前提','3',str((base/rel).relative_to(home)),h,sep='\t',file=f)
say('archive index',digest(idx))
parent('after')
pins('after')
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
