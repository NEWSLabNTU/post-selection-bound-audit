"""Static science review. No import of any candidate. No contact with stations."""
import ast,json,hashlib
from datetime import datetime
from pathlib import Path
def check(label,actual,expected):
    print(label,'observed',actual,'expected',expected)
    if actual!=expected: raise ValueError(label)
def digest(b):
    return hashlib.sha256(b).hexdigest()
pins={"WB":["cl1332_mtr_nuplan_118/exec/score_gates/writeback_mtr_r2.py","851afc9fa19e50cdafa9bdd4e1173a4aa20028276df99fb641c2702c9ca2de32"],"OBS":["cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_readwb_01.txt","a4addc0c3bd052247a8aecd96a954311cd625b227556ee05e20c0df764850732"],"B29":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/PACK.sha256","f80b622ab370cdd77d05e7a06dac8767324d86f925b50b9ee7408c208ed13793"],"C01":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py","74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"],"C02":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/compose.py","1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd"],"C05":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in","bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"],"C06":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in","1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"],"C07":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/02_s06_score.in","3eaa20fe31f7d8427a13c71bd51a6514def9e57832aebc5e1812ad06d5f3a4a3"],"C08":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/03_s07_f3.in","0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f"],"C09":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/04_s07_score.in","9fef3fea3afaf7ce1befdb73ba51161e55e6b4adf9db93ed7207cf692355dd76"],"C11":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/records/single01.txt","546b44f2af523cdf608515d69bc373c9860905ae10f03f8914ab53e31328ad81"],"A26":["cl131_post_seed2_tools/phase_b/ssh_log/12695_10.4.42.241/stdout.txt","d56f9d6421ad85b0a72e39f67943c3d5107fe7d5267a5f179678a1f62c5524e0"],"C47":["cl131_post_seed2_tools/phase_b/ssh_log/12697_10.4.42.241/meta.json","fad10c3bf307b3d47daf646613690f2d8ac6eb7690de14014e5d92d293efc7d7"],"C48":["cl131_post_seed2_tools/phase_b/ssh_log/12697_10.4.42.241/stdout.txt","d8f582c7db66ff7d87f65a22443c40d4262dc20c1ff02fb18efbfb9ad6910839"],"C49":["cl131_post_seed2_tools/phase_b/ssh_log/12697_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"]}
files={}
for k,(p,h) in pins.items():
    b=Path(p).read_bytes()
    check('pinned '+k,digest(b),h)
    files[k]=b
def data(k): return json.loads(files[k])
def lines(k): return files[k].decode('utf-8-sig').splitlines()
meta=data('C47')
check('query # + rc and output pins',(meta['n'],meta['rc'],meta['stdout_sha256'],meta['stderr_sha256']),(12697,0,digest(files['C48']),digest(files['C49'])))
starts=lines('A26')[1:7]
check('seed/time/role',[(z.split()[0],z.split()[1],z.split()[2]) for z in starts],[('prelabel_2026100'+str(i),'2026-12-26T15:28:44+0800',r) for i in [6,7,8] for r in ('parent','child')])
check('unique parent and distinct children',(len({x.split()[3] for x in starts[::2]}),len({x.split()[3] for x in starts[1::2]})),(1,3))
check('reported still there, not success',lines('C48')[2:6],['step '+s.split()[0]+'_01 started '+s.split()[1]+', no EXIT; its process: there' for s in starts[::2]]+['the parent: there'])
print('Duration from stated launch to observation in seconds',int((datetime.fromisoformat(meta['end'])-datetime.strptime(starts[0].split()[1],'%Y-%m-%dT%H:%M:%S%z')).total_seconds()))
root=Path(pins['B29'][0]).parent/'review'
oldpins={z.split()[1]:z.split()[0] for z in lines('B29')}
adapter=data('C05')
check('adapter pin',digest(adapter['UNISSUED_ADAPTER'].encode()),adapter['decoded_sha256'])
check('same adapter source',adapter['UNISSUED_ADAPTER'].startswith(files['C01'].decode().rstrip()),True)
def roles(w):
    q=[]
    for z in w.splitlines():
        if '@REQUEST_SHA@' not in z: continue
        role='file' if z.startswith('printf ') and 'sha256sum -c' in z else 'probe' if './start_probe.py' in z else 'entry' if '/scoring_entries.py ' in z else 'exit' if '> attempt/EXIT' in z else 'unclassified'
        q.extend([role]*z.count('@REQUEST_SHA@'))
    return q
for k,tag in zip(['C06','C07','C08','C09'],['01_s06_f3','02_s06_score','03_s07_f3','04_s07_score']):
    print('Candidate',tag)
    doc=data(k)
    check('tag, state, adapter',(doc['step'],doc['status'],doc['outer']),(tag,'PC_UNISSUED',pins['C05'][1]))
    subset={p:h for p,h in oldpins.items() if p.startswith(tag+'.')}
    check('binding to all prior templates',doc['base']==subset and len(subset)==4,True)
    orig={}
    for name,h in subset.items():
        raw=(root/name).read_bytes()
        check('old '+name,digest(raw),h)
        orig[name.split('.')[1]]=json.loads(raw)
    q=orig['request']['UNISSUED_TEMPLATE']
    b=orig['bindings']['fixed']
    spec=doc['spec_template']
    check('spec scope',spec==dict(issue='@ISSUE@',step=tag,mode=tag.split('_')[-1],seed=b['seed'],control=q['run_root'],request='@REQUEST_SHA@',formal=q['formal'],split='dev',bundle=b['bundle'],manifest=b['manifest'],members=b['members'],expected_runtime='@REVIEWED_RUNTIME@'),True)
    check('same seed and original support',(spec['seed'],q['split'],len(b['members'])),(int('202610'+tag.split('_')[1][1:]),'dev',24))
    old=orig['worker']['UNISSUED_SCRIPT']
    new=doc['worker_template']
    check('standalone launch unchanged and separate hash', (doc['launch_template']==orig['launch']['UNISSUED_SCRIPT'],roles(doc['launch_template'])),(True,['file']))
    head,tail=old.split('set +e\n')
    check('unmodified prefix, entry and exit',(new.startswith(head),new.endswith('set +e\n'+tail)),(True,True))
    check('original roles',roles(old),['file','entry','exit'])
    check('updated roles',roles(new),['file','probe','entry','exit'])
    command=[z for z in new.splitlines(keepends=True) if 'scoring_entries.py ' in z]
    check('exact one primary call',len(command),1)
    check('call hash',digest(command[0].encode()),doc['primary_call_sha256'])
    check('role and resource prefix',(command[0].split('scoring_entries.py ')[1].split()[0],new.split(' ./start_probe.py')[0].splitlines()[-1]),(spec['mode'],command[0].split(' '+b['bundle']+'/scoring_entries.py')[0]))
for i,z in enumerate(lines('C11')[:27],1):
    a,e=z.split(' observed ',1)[1].split(' expected ',1)
    if i==23:a,e=ast.literal_eval(a),ast.literal_eval(e)
    check('record '+str(i),a,e)
check('paper mock status',lines('C11')[27],'PASS startup evidence only; no entry or site')
L=lines('OBS')[20:36]
a,b=[json.loads(z.split(' ',2)[-1]) for z in L[:2]]
check('WB07 repeated totals except elapsed time',{k:v for k,v in a.items() if k!='seconds'}=={k:v for k,v in b.items() if k!='seconds'},True)
check('WB07 scope', [a[x] for x in ['labels_read','complete','windows','replacements','top1_changes','unchanged_inputs','unchanged_inputs_max_mm']],[False,True,100,143158,22,7818,0.0])
val={}
for z in L[3:]:
    _,k,v=z.split(' ',2)
    val[k]=json.loads(v)
s,u,allw,nw=[val[k] for k in ('switched_mm','not_switched_mm','window_max_all_mm','window_max_without_switched_mm')]
n=val['windows_with_replacements']
p=val['windows_with_switch']
check('switched and still masses',(s['n']+u['n'],s['n'],s['over_10mm'],u['over_10mm']),(a['replacements'],a['top1_changes'],s['n'],0))
check('window checks',(n,allw['n'],nw['n'],p,allw['over_10mm'],nw['over_10mm']),(100,100,100,8,p,0))
check('exact count identity',s['n']/a['replacements'],val['switched_share'])
over=allw['over_1mm']
over_u=nw['over_1mm']
intersect=p+over_u-over
groups=n-over,over-p,over-over_u,intersect
check('neither, still only, switched only, both; cutoff 1mm for top-1 distances',groups,(85,7,5,3))
check('partition',sum(groups),n)
print('maxima (top scored, unswitched, any raw trajectory frame)',allw['max'],u['max'],a['max_xy_mm'])
print('actions >1mm, scored vs any; switch percent; windows >100mm',s['over_1mm']+u['over_1mm'],a['over_1mm'],val['switched_share']*100,allw['over_100mm'])
print('Theory examples; synthetic collinear repeated frames, unchanged native. No label-based score computed.')
for e,dist,switch,alts,expected in [
    ([20,49],[15,0],[True,False],[[5,49],[35,49]],(30,1,15,45,[45,15])),
    ([20,49],[0,40],[False,True],[[20,9],[20,89]],(30,30,30,41,[41,30]))]:
    h=lambda x:50-min([50]+x)
    for row in alts:check('distance feasible',[abs(a-b) for a,b in zip(e,row)],dist)
    check('original, filtered, lower, upper, alternatives',(h(e),h([x for x,m in zip(e,switch) if not m]),h([x+y for x,y in zip(e,dist)]),h([abs(x-y) for x,y in zip(e,dist)]),[h(x) for x in alts]),expected)
print('PASS static comparisons, public summary calculations and synthetic counterexamples only.')