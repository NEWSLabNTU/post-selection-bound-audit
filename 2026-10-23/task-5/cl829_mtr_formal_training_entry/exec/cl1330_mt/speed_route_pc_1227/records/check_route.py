from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

# Only the new pure path resolver. Parse the candidate, never execute any wrapper or loader.
import ast
from copy import deepcopy
candidate=home/'join_route27.py'
raw=candidate.read_bytes()
pin='530648fe458c794d691cef6cb0e0bcb5f40fb20bf21abfe22b9337e785fb2841'
ck("candidate",sha(raw),pin)
tree=ast.parse(raw,filename=str(candidate))
selected=[node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name=='_route_files']
ck('one path function',len(selected),1)
scope={}
exec(compile(ast.Module(body=selected,type_ignores=[]),str(candidate),'exec'),scope)
resolve=scope['_route_files']
say("lines observed",selected[0].lineno,selected[0].end_lineno,"expected only _route_files")
def H(x):
    return sha(json.dumps(x,ensure_ascii=False,separators=(',',':')).encode('utf8'))
role="synthetic"
main="/mock/R1"
spare="/mirror/R1"
seeds=(101,102,103)
arms=("F_statistics","F_acted","F_product")
a1="/mock/R1/records_101/stage_01"
a2="/mock/R1/records_102/stage_01"
b2="/mock/R1/records_102/finish_03"
a3="/mock/R1/records_103/stage_02"
b3="/mirror/R1/records_103/finish_01_of_02"
# Hand specified expected members, independent of the checked resolver.
cases=(
 (101,[a1],[(arms[0],a1),(arms[1],a1),("F_product_2",a1)]),
 (102,[a2,b2],[(arms[0],a2),("F_acted_2",b2),(arms[2],a2)]),
 (103,[a3,b3],[("F_statistics_10",b3),(arms[1],a3),("F_product_3",b3)]))
batch=[role,main,H("fake release"),H("fake administration")]
approved=H(["spare-v1",batch,"/mirror","R1"])
owners={}
entries=[]
expected={}
for seed,folders,parts in cases:
    r={}
    last={}
    evidence=H(["synthetic handoff",seed])
    facts=[]
    for arm,(name,place) in zip(arms,parts):
        digest=H(["nonexistent",seed,name])
        if name!=arm:r[arm]=H(["earlier",seed,arm])
        if name=="F_statistics_10":r["F_statistics_9"]=H("earlier nine")
        r[name]=digest
        last[arm]=dict(name=name,folder=place,sha256=digest,copies=1)
        facts.append([arm,name,digest,place,1])
        expected[seed,arm]=(name,place+'/'+name,digest)
    entries.append(dict(seed=seed,evidence=evidence,folders=folders,latest_complete=True,
                        handed=dict(seed=seed,receipts=r),final=last))
    if len(folders)>1:
        owners[str(seed)]=H(["members-v1",batch,seed,evidence,folders,facts])
admin=dict(role=role,root=main,release=batch[2],administrative=batch[3],entries=entries,
           approved_spare=spare,spare_root="/mirror",run="R1")
def fake_fetch(stage,owner_pins,spare_pin,log):
    # As in projection, the entire mapping is produced before even the first fetch.
    files=resolve(stage,role,main,seeds,owner_pins,spare_pin)
    for seed in seeds:
        for arm in ("F_acted","F_statistics","F_product"):
            name,path,digest=files[seed,arm]
            log.append(((role,seed,name),path,digest))
    return files
requests=[]
got=fake_fetch(admin,owners,approved,requests)
ck("field set",sorted(got),sorted(expected))
for key in sorted(expected):ck("exact path and digest "+str(key),got[key],expected[key])
ck("request paths", [q[1] for q in requests],
   [expected[s,a][1] for s in seeds for a in ("F_acted","F_statistics","F_product")])
ck("unique paths",len(set(q[1] for q in requests)),9)
def counterexample(label,field,changed,reason):
    obj=deepcopy(dict(adm=admin,own=owners,approval=approved))
    parent=obj
    for k in field[:-1]:parent=parent[k]
    parent[field[-1]]=changed
    log=[]
    observed="unexpected success"
    try:fake_fetch(obj['adm'],obj['own'],obj['approval'],log)
    except ValueError as e:observed=str(e)
    ck("negative "+label,(observed,len(log)),(reason,0))
end=("adm","entries",2)
product=end+("final","F_product")
counterexample("last member, unhanded stage",product+("folder",),
               "/mock/R1/records_103/stage_03","not-handed")
counterexample("last member, handed but wrong",product+("folder",),a3,"ownership")
counterexample("parent only",("adm","entries",0,"folders",0),"/mock/R1/records_101","stage")
counterexample("different seed",end+("folders",0),"/mock/R1/records_102/stage_02","stage")
counterexample("other stage suffix",end+("folders",1),
               "/mirror/R1/records_103/finish_01_of_03","finish-stage")
counterexample("missing stage suffix",end+("folders",1),
               "/mirror/R1/records_103/finish_01","finish-stage")
counterexample("duplicate folder",end+("folders",1),a3,"folders")
counterexample("missing ownership",("own","103"),None,"ownership")
counterexample("spare authorization of other batch",("approval",),
               H(["spare-v1",[role,main,H("other release"),batch[3]],"/mirror","R1"]),"spare")
counterexample("same name different digest",product+("sha256",),H("different"),"member")
counterexample("ambiguous copy count",product+("copies",),2,"member")
counterexample("old member",end+("final","F_statistics","name"),"F_statistics_9","member")
ck('candidate after',sha(candidate.read_bytes()),pin)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
