from pathlib import Path
from hashlib import sha256
import csv,io,json,math
from statistics import mean
P={"mpans":["cl_mainline_private_20261226/menu_signal_20261226/ANSWER.md","5150bdfa9a21bacbea7a7d3def2dadd3f1bf8d6e9cae43a507c056d39b8f1367"],"mpusage":["cl_mainline_private_20261226/menu_signal_20261226/records/usage.json","284e04b57e96cacc268a16500d8266bc7e232216f90113506abbf7822f2fb13b"],"mpcall":["cl_mainline_private_20261226/menu_signal_20261226/records/call01.txt","5222c5b03d30d58a03d812cbb558232b823d630cd1a0ab6c03108e7cc471a399"],"mpreq":["cl_mainline_private_20261226/menu_signal_20261226/records/request.json","c71aa73e0c7818c30c1bac39ad0c23801a44fe5eca9275501fe87f0481241888"],"quest":["cl_mainline_private_20261226/menu_signal_20261226/QUESTION.md","ab8999361561882c59d8e8ee918495401322482f24de47963fc817db48376b9c"],"api":["cl_mainline_private_20261226/menu_signal_20261226/consult.py","c698d18a36c5fd4cfc8f83b67b80207a3970e1e8567ce2c167979a39ffebe996"],"mpso":["cl_mainline_private_20261226/menu_signal_20261226/records/science.txt","5fda926c66886652d0768fb2d5dbbfa07c6c3f51de8dfbf94ca71c27dd2e31c9"],"c891json":["cl891_gain_by_flip_cell/exec/RESULTS_CL891.json","5e5639ec78d06b3e4bfbed3e45ddb5bc8d867f0aebcb93cf81ce59464a9afa0a"],"ran0":["cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T2_B2.csv","82b526d2c28ee9d31424c8203ba229e7009fdc2f39fc7f261d9021243aa9ef42"],"ran1":["cl152_seed2_oracle_descriptives/results/out/T2_B2.csv","4c3d96c354419cffbc4b7a37e913fd2f67228943d20457fb4e2cc6ca96535994"],"ran2":["cl167_seed3_scoring_and_descriptives/results/out/T2_B2.csv","ff8b9a16f6c7965b8aa06b4dcfdf59398e7a0d2215c0828889c259b3e85fe75a"],"seedout":["cl_mainline_private_20261226/hq_policy_20261226/records/seed_average.txt","d410c5868598ffe5e1bcb0bc8aa85b50aa2713960c26b3f864dbd855cadfd8d6"],"avout":["cl_mainline_private_20261226/hq_policy_20261226/records/available_actions.txt","1081f48a90dd95b20411a1ed2f17c15aeaecdd2f71b899e58f9d523f2d9a3415"],"mpeo":["cl_mainline_private_20261226/menu_signal_20261226/records/matching.txt","440c832837cd540cb360d07b22b6bed46120c35d7081f33c4375ea5fc1fd4aa2"]}
def check(k,x,r):
    print('check',k,'observed',x,'expected',r)
    if x!=r:raise ValueError(k)
d={}
for k,(p,h) in P.items():
    b=Path(p).read_bytes();check(k,sha256(b).hexdigest(),h)
    d[k]=b.decode('utf-8-sig')
req=json.loads(d['mpreq']);u=json.loads(d['mpusage'])
for desc,root in [('request',req),('response',u)]:
    check(desc,(root['model'],root['reasoning']['effort'],root['max_output_tokens'],root['store']),('gpt-6.3-astra','max',120000,False))
check('HTTP responses',d['mpcall'].count('HTTP 200'),1)
check('status',u['status'],'completed')
print('usage from return',u['usage'])
print('Question & visible answer lines',len(d['quest'].splitlines()),len(d['mpans'].splitlines()))
seeds=['06','07','08']
U=json.loads(d['c891json'])['systems']
def vals(k,s):
    return [a.split() for a in d[k].splitlines() if a.startswith(s)]
bounds=[];full=[];same=[]
for i,t in enumerate(seeds):
    vs=vals('mpso','VETO ')
    rr=vals('seedout','metric '+t+' ')
    check('rows '+t,len(rr),3)
    h,hs=[float(x) for x in rr[0][2:4]]
    raw=list(csv.DictReader(io.StringIO(d['ran'+str(i)])))
    rs=[x for x in raw if x['item']=='random swap E_a[D_w(a)]' and x['metric']=='Top-1 ADE' and x['stratum']=='all' and x['stat']=='day-equal mean']
    check('one random mean '+t,len(rs),1)
    random=float(rs[0]['value'])
    caps=[];pstay=[]
    for z,label in enumerate(['S-PI-med','S-PI-mean']):
        row=U['202610'+t][label]
        g=row['total_U'];nm=row['acted_n']
        if nm==2455: print('ALL_ACTED',label,t,'G,uniform,selection gain',g,random,g-random)
        v=vs[i+3*z]
        check('veto key',v[1:3],[label,t])
        cap=float(v[-3]);caps.append(cap)
        print('UNRECOVERABLE full regret fraction',label,t,(h-cap)/(h-g))
        val=float(rr[1+z][9])*hs
        check('restricted upper <= full upper',0<=val<=cap,True)
        pstay.append(val)
    print('TWO',t,'H Hsame, joint cap, full diff, Hsame minus joint, restricted cap, clipped restricted diff',h,hs,sum(caps),h-sum(caps),hs-sum(caps),sum(pstay),max(0,hs-sum(pstay)))
    full.append(h-sum(caps));bounds.append(hs-sum(caps));same.append(max(0,hs-sum(pstay)))
print('MEAN two full gap >=, mean Hsame minus joint >=, restricted gap >=',mean(full),mean(bounds),mean(same))
for r in vals('mpeo','ORDER '):
    if r[2]!='全部':continue
    s,o,g,a=map(float,r[9:13])
    v=next(float(q[-2]) for q in vals('mpeo','UNIFORM ') if q[1:3]==r[1:3])
    print('ONE RANDOM perfect veto bound',r[1],s,o,g,a,v,'S-V, outgoing-V, nonnegative-RG upper',s-v,o-v,s)
print('RESULT: PASS')