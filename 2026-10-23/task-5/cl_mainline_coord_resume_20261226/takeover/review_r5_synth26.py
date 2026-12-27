"""Administrative receipts and paper fixtures only, no imports from the implementation."""
import hashlib,re,ast
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
pin={"C01":["cl1329_keyan11\\b2_1226\\pc_r5_gate_1226\\four_01\\PLAN_R5_FOUR_PC_20261226.md","c3f00ed7b6c48b6fb69c6d952b283ee83fbc646e67913dfebf0eb8d8f24fc380"],"C02":["cl1329_keyan11\\b2_1226\\pc_r5_gate_1226\\four_01\\CLAIMS_PLAN_R5_FOUR_PC_20261226.txt","a59aea1e691f18071f0bea64df71ca03a8c6a49fe6831827e48e64ea5b397248"],"C03":["cl1329_keyan11\\b2_1226\\pc_r5_gate_1226\\four_01\\records\\run_four.txt","18341b7e5ee6fb109505a9deadb334c97af3c9173eb9ba6b74e75e3bbdbbb8ce"],"C04":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26203606.txt","e81ee12c649dff0a851d458b8d8df619c28eec11a79f7f636a00d6e2dbfed955"],"C05":["cl1329_keyan11\\b2_1226\\pc_r5_gate_1226\\four_01\\REPORT_R5_FOUR_PC_20261226.md","46f759f4614f08db3fde6728cf231db334b90784b132a3deb7a54772500048af"],"C06":["cl1329_keyan11\\b2_1226\\pc_r5_gate_1226\\four_01\\CLAIMS_REPORT_R5_FOUR_PC_20261226.txt","e98ae6e04f316e275a237745277680cb4e6f8e07a6186f59c3bc74b568ea6bec"]}
def ck(tag,x,y):
    print(tag,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(tag)
def read(k,p,h):
    b=Path(p).read_bytes()
    ck(k,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8')
doc={k:read(k,*v) for k,v in pin.items()}
for a,b in [('C01','C02'),('C05','C06')]:
    ck(a+' hdr','draft sha256 after fill: '+pin[a][1] in doc[b],True)
    ck(a+' tail',doc[b].strip().splitlines()[-1],'RESULT: PASS')
obs=doc['C03'].splitlines()
ck('end',obs[-1],'exit observed 0 expected 0')
found=Counter()
seen=set()
for line in obs:
    if not line.startswith('VERDICT '):continue
    _,prop,name,tag,verdict,expect,want=line.split()
    ck(prop+' '+name,(tag,expect,verdict,(prop,name) in seen),('observed','expected',want,False))
    seen.add((prop,name))
    found[prop,verdict.split(':')[0]]+=1
for prop,counts in [('02',(6,5)),('03',(6,6)),('04',(4,14)),('15',(6,11))]:
    ck(prop,(found[prop,'pass'],found[prop,'reject']),counts)
ck('verdict count',len(seen),58)
for k,(path,h) in {"C36":["cl1329_keyan11\\b2_1226\\pc_r5_gate_1226\\four_01\\cases.py","2f9537d153072017e6c5529ebf98d3b53909807089d1a07bee202b941bda049c"],"C37":["cl1329_keyan11\\b2_1226\\pc_r5_gate_1226\\four_01\\answers.py","80f4381c4e1c532d9af6b456637330fd55c7048534946fb375269105af7367c2"],"C38":["cl1329_keyan11\\b2_1226\\pc_r5_gate_1226\\four_01\\mini.py","bbfd5a121aa367275d5bf308076459609843c8cff5e9d83fec49f276a80faa40"],"C39":["cl1329_keyan11\\b2_1226\\pc_r5_gate_1226\\four_01\\checks\\p02.py","58930c9e36194647e5dd71ff6a456cf480942999f76ccc7e5138d2c9f1d22966"],"C40":["cl1329_keyan11\\b2_1226\\pc_r5_gate_1226\\four_01\\checks\\p03.py","adae550110df93056a190d28d2cced798d46bfd5143e3a4cf9af034792f59d86"],"C41":["cl1329_keyan11\\b2_1226\\pc_r5_gate_1226\\four_01\\checks\\p04.py","8d34ae0044e85dade87cd61b885d947626ce06c9b51a3db679368a52bcd384ba"],"C42":["cl1329_keyan11\\b2_1226\\pc_r5_gate_1226\\four_01\\checks\\p15.py","c661a6ee267d02f66c6242aecf4d56717f39f831a45a4fd68919d7e536886427"],"C43":["cl1329_keyan11\\b2_1226\\pc_r5_gate_1226\\four_01\\run_four.py","f135c5726e8cd5671cd4112e7073c121af3ca76df440ac5313e255055bfcac85"]}.items():
    read(k,path,h)
    short=path.split('four_01\\')[1].replace('\\','/')
    if k!='C43':
        for mark in ['before','after']:
            ck(mark+short,obs.count(mark+' '+short+' observed '+h+' expected '+h),1)
for name,pS,menu in [('old',5,[3,5]),('甲',7,[4,7]),('乙',6,[4,6]),('丙',5,[2,5]),('丁',5,[3,5])]:
    # Paper cases only: u=2, G=1, err=1. S-field selects pS from those two moves.
    q=pS-1
    low=min(dx-1 for dx in menu)
    gap=q-low
    delta=1-abs(2-pS)
    for key,num in [('q',q),('low',low),('gap',gap),('delta',delta),('hits',(low>2,gap>2,low>2 and gap>2))]:
        prefix='15 '+name+'_full '+key+' observed '
        vals=[ast.literal_eval(s[len(prefix):].split(' expected ')[0]) for s in obs if s.startswith(prefix)]
        ck(name+' '+key,vals,[num])
ck('lookup mismatch','VERDICT 04 wrong_lookup observed reject:10.actual expected reject:10.actual' in obs,True)
ck('trailer118',doc['C04'].splitlines()[-2],'SSH_EXIT 0')
ck('run118',all(s in doc['C04'] for s in ['PART_08 try 0','1285000 ','diag_full_s08.py','PC_END 2026-12-26T20:36:16']),True)
print('Scoped check complete, no research input or launch.')
