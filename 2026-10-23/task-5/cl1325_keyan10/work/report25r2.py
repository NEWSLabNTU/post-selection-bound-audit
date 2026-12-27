from base25 import *
import re,datetime
wf=T/'cl1325_wf_origin'
K=Y/'dense'
keys={'G':G,'V':V,'MT':X/'mt25.txt','MO':mt/'cl1312_139/c1312015_139.out','MS':mt/'cl1325_mt/supply25.py',
'WP':X/'wfpass25.txt','WR':X/'wf25.txt','WS':Y/'coord/registrar.py','WB':wf/'bridge25.py','WJ':Y/'coord/LAYOUT.json',
'HP':X/'cl253r2.txt','HR':X/'holder25.txt','HC':Y/'coord_r2/hp25.py','HB':T/'cl1324_hp_origin/budget24/amounts.tsv',
'K':K/'k6r3/capture19.py','B':K/'closed_k6_25.py','OR':K/'oracle/coverage24.py','NM':K/'NUMERIC_OVERLAY.json','VR':X/'verify25_01.txt','VV':X/'verify25.py','CR':X/'cross25_01.txt','CS':X/'cross25.py','DR':X/'dreview25.txt','BA':X/'bind25_01.txt','BP':X/'bind25.py','RT':U/'runtime24.py','PA':U/'k6r3/k6_pairs18.py','EC':U/'k6r3/orthogonal19.py','GT':next(U.rglob('items18.py')),'TE':D/'t1_prepared/entry24_isolated.py','TR':D/'t1_prepared/registrar24_isolated.py','AD':d/'cl1325_terminal241.sh'}
keys.update({'Q'+str(i):g(i) for i in range(1,30)})
keys.update({'L'+str(n):log(n) for n in (9683,9705,9729,9731,9732,9733,9734,9735)})
used={}
def ref(m):
 z=''
 for i in m[1].split():
  f=keys[i].resolve()
  z+='['+used.setdefault(f,'C%03d'%(len(used)+1))+']'
 return z
body=t(X/'prose25r2.txt')
s=re.sub(r'\{([A-Z0-9 ]+)\}',ref,'# CL1325 · 五模型实收与交卡安排 {G V}\nTier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.\nAction: none\n\n科研（10） · '+datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M')+' 台北 · CL635 research-core 与 research-analysis · v6 {Q28 Q29}\n\n'+body)
assert 'AutoBot WOMD 单次替换 S 相对同信息输出修正 N6 的 W2' in s
s+='\n\n'+chr(96)*3+'claims\n'+'\n'.join(f'{v} | sha | T5\\{f.relative_to(T)} | {h(f)}' for f,v in used.items())+'\n'+chr(96)*3+'\n'
out=Y/('SUMMARY_CL1325_'+sys.argv[1]+'.md')
put(out,s)
print('draft',out.name,h(out))
code=run([sys.executable,'-B','cl958_reviewer_tools_v6/r3/gate_all.py',str(out),'--t5',str(T),'--expect-sha',h(out)]).returncode
if code:sys.exit(code)
fullcheck(out)
print('receipt',h(out.with_name('CLAIMS_'+out.stem+'.txt')))
