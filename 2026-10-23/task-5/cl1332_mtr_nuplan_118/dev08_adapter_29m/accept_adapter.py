"""Dev 08 29M item 2. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C7400": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_DEV08_ADAPTER_29M.md",
  "ee30113e8bb04fb744c20edeaaf7cdd1cc60b21e1e658de5ea2840e667fea876"
 ],
 "C7401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_DEV08_ADAPTER_29M.txt",
  "94d97aec453cb66951d69cf4423f0ee498612d7f95b8b00db5149d2046c67900"
 ],
 "C7404": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/basis_adapter.py",
  "7fb8ce9637d4aa191ed17b942786b0b85e5c49699d2a560ac3c8c7b1972e458e"
 ],
 "C7405": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/records/basis_adapter.txt",
  "3736d5bbb5cb6a278e76c9db660a85b0cd552fa7cf2cb1f96202a274c5d6a2e2"
 ],
 "C7406": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/adapter08.py",
  "bea468c64d979d9369a8507b3c1b8805517c7a4fdaea7b4ad38729394ad77db9"
 ],
 "C5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "C5521": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt",
  "facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69"
 ],
 "C5525": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "C5656": [
  "cl1332_mtr_nuplan_118/dev08_29m/ORDER_08.in.json",
  "0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c"
 ],
 "C5657": [
  "cl1332_mtr_nuplan_118/dev08_29m/PACKING_08.in.json",
  "6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db"
 ],
 "C5680": [
  "cl1332_mtr_nuplan_118/dev08_29m/HANDOFF_DEV08_29M.md",
  "41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705"
 ],
 "C5681": [
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_HANDOFF_DEV08_29M.txt",
  "69ca7b1e8818c1cc73cf354492cab3c2e957efbd0f7e47ea22d6843a11fb73d1"
 ],
 "C5682": [
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_F3_29M.md",
  "fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"
 ],
 "C5683": [
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_REQUEST_DEV08_F3_29M.txt",
  "53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd"
 ],
 "C5684": [
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_SCORE_29M.md",
  "75003758357b36e88a0f232158d3c1898324e096b5d567624ce900826d54f9ea"
 ],
 "C5685": [
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_REQUEST_DEV08_SCORE_29M.txt",
  "9c91fdfed85af6feba9ab73cdbe7759a1a3c9a9b8a593aaed410776036f5c148"
 ],
 "C7136": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "C7137": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/packing_gate.py",
  "9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"
 ],
 "C7138": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/order_gate.py",
  "1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"
 ],
 "C7166": [
  "cl1332_mtr_nuplan_118/dev08_29m/records/readback_29m.txt",
  "c3b974ad4736fbe20582bc004b50a6601b7d5f7f132bad24cd02f3713a277efa"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/accept_adapter.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    from copy import deepcopy
    from types import ModuleType
    me()
    for k,n,h in (('C7408','PLAN_ADAPTER_29M.md',sys.argv[2]),('C7409','CLAIMS_PLAN_ADAPTER_29M.txt',sys.argv[3])):
        pins[k]=[str((W/n).relative_to(T)),h]
    pair('C7408','C7409')
    pair('C7400','C7401')
    pair('C5680','C5681')
    pair('C5682','C5683')
    pair('C5684','C5685')
    original=pair('C5520','C5521')
    raw('C7404')
    eq('static scope',lines('C7405')[-1],'RESULT: PASS')
    eq('prior evidence only',lines('C7166')[-1],'RESULT: PASS')
    eq('owner scope',lines('C5525')[2],'签这两句不批读标签，08 的判定和评分仍各自报我。')
    ob,pb=raw('C5656'),raw('C5657')
    trial_src={'settled':raw('C7138'),'check_preconditions':raw('C7136'),'access_gate':raw('C7137')}
    a=ModuleType('pc_adapter08')
    exec(compile(raw('C7406'),pins['C7406'][0],'exec'),vars(a))
    MARK='PC08_SIMULATION_ONLY'
    SEED=20261008
    G='minimum_usability_gate'
    S='scoring'
    ONE=original[36][2:]
    TWO=original[40][2:]
    ROOT='/__PC08_IN_MEMORY_ONLY__/'
    MAIN=('formal','RANK','B10','order_investigation','order_owner','order_ruling')
    PLUS=('F3','certificate/INDEX.json','packing/DIFFERENCES.jsonl','packing/receipt',
          'packing_investigation','packing_owner','packing_ruling','disposition')
    both=(G,S)
    def enc(doc):
        return json.dumps(doc,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
    def token(slot):
        return sha((MARK+':'+slot).encode())
    def make(score,change=None):
        # Independent small graph. Each changed datum is applied before hashing,
        # so downstream references follow it, exposing semantic misbindings.
        record={}
        pins_for_pc={}
        edits=[]
        def put(role, payload):
            if change and change[0]==role:
                path,new=change[1:]
                item=payload
                for part in path[:-1]:item=item[part]
                if item[path[-1]]==new:raise RuntimeError('no change')
                item[path[-1]]=new
                edits.append(role)
            data=enc(payload)
            record[role]=data
            h=sha(data)
            pins_for_pc[role]=(MARK,SEED,role,h)
            return dict(path=ROOT+role,sha256=h)
        cp,cache,ws,code,ids=map(token,('checkpoint','cache','windows','producer','matched'))
        formal=put('formal',dict(seed=SEED,constructed=True,pc_windows=ws,pc_identities=ids,
                 pc_matched_count=1,pc_producer=code,
                 header=dict(packing='formal',model=dict(checkpoint_sha256=cp),cache_sha256=cache),
                 windows=[dict(actions=[dict(kind='PC_A'),dict(kind='PC_B')])]))['sha256']
        binding=dict(seed=SEED,checkpoint_sha256=cp,cache_sha256=cache,formal_sha256=formal,
                     input_window_set_sha256=ws,code_sha256=code)
        def receipt(gate,status,ev):
            return put(gate,dict(gate=gate,status=status,constructed=True,scope='production',
                        window_set_sha256=ws,binding=binding.copy(),evidence=ev))
        receipt('RANK','pass',dict(PC_A=1,PC_B=1))
        b=receipt('B10','over_line',dict(informative=1,raw_sha256=token('raw'),order_sha256=token('order')))['sha256']
        inv=put('order_investigation',dict(schema='cl1332-order-investigation-v1',b10_sha256=b,
                status='complete',seed=SEED,checkpoint_sha256=cp,cause_resolved=True,
                rules={'N1':True,'N2':True,'N3':True,'N4':True},
                judgement_sha256=token('dummy judgement'),geometry_sha256=token('dummy geometry'),
                forward_sha256=token('dummy forward'),cause_sha256=token('dummy cause')))
        person=MARK+'/owner'
        reviewer=MARK+'/reviewer'
        owner=put('order_owner',dict(owner=person,decision='include',pc_excerpt=sha(ob),
                  b10_sha256=b,investigation_sha256=inv['sha256']))
        put('order_ruling',dict(schema='cl1332-order-disposition-v1',decision='include',b10_sha256=b,
              owner=person,reviewer=reviewer,rationale=ONE,pc_excerpt=sha(ob),
              owner_disposition=owner,investigation=inv))
        if score:
            put('F3',dict(purpose=G,split='synthetic',passed=True,constructed=True,
                          rehearsal_list=False,formal_sha256=formal,identities_sha256=ids,read_windows=1))
            cert=put('certificate/INDEX.json',dict(seed=SEED,packing='certificate',constructed=True,
                         checkpoint=cp,cache=cache,pc_windows=ws))['sha256']
            diff=put('packing/DIFFERENCES.jsonl',{'constructed':True,'dummy':1})['sha256']
            pack=put('packing/receipt',dict(schema='cl787-packing-v1',formal_sha256=formal,
                     certificate_sha256=cert,actions=2,status='hold',max_xy_mm=2.0,differences_sha256=diff))['sha256']
            invp=put('packing_investigation',dict(status='complete',packing_sha256=pack,cause_resolved=True))
            ownerp=put('packing_owner',dict(owner=person,comparison='include',pc_excerpt=sha(pb),
                       packing_sha256=pack,investigation_sha256=invp['sha256']))
            dec=put('packing_ruling',dict(schema='cl788-packing-disposition-v1',packing_sha256=pack,
                      formal_sha256=formal,certificate_sha256=cert,differences_sha256=diff,
                      comparison='include',owner=person,reviewer=reviewer,rationale=TWO,pc_excerpt=sha(pb),
                      owner_disposition=ownerp,investigation=invp))
            # Independent expected document. Never ask the function under test to create it.
            put('disposition',dict(status='settled',comparison='include',
                                   decision_sha256=dec['sha256'],packing_sha256=pack))
        if len(edits)!=int(change is not None):raise RuntimeError('fixture edits')
        return dict(mark=MARK,seed=SEED,pins=pins_for_pc,blobs=record,
                    purposes={name:(MARK,SEED,name) for name in (both if score else (G,))})

    def run(score, trial, order=ob, pack=pb, sources=None):
        if sources is None:
            sources=trial_src if score else {k:trial_src[k] for k in ('settled','check_preconditions')}
        if score:return a.check_score(order,pack,trial=trial,source=sources)
        return a.check_f3(order,trial=trial,source=sources)
    common_reads=('formal','RANK','B10','order_ruling','order_owner')
    order_reads=('RANK','B10','order_ruling','order_investigation','order_owner')
    pre_score=('certificate/INDEX.json','F3','packing/receipt','packing_investigation','packing_ruling','packing_owner')
    score_reads=('certificate/INDEX.json','F3','packing/receipt','packing/DIFFERENCES.jsonl',
                 'packing_ruling','packing_investigation','packing_owner','disposition')
    for score,label in ((False,'F3'),(True,'SCORE')):
        absent=run(score,None)
        wanted=dict(stage='score' if score else 'f3',seed=SEED,authorized=False,executable=False,
                    real_parents=None,approvals={name:None for name in (both if score else (G,))},
                    required=MAIN+(PLUS if score else ()),state='MISSING_REAL_PARENTS',calls=(),lookups=())
        eq(label+' real parents absent',absent,wanted)
        trial=make(score)
        before=deepcopy(trial)
        got=run(score,trial)
        eq(label+' parents unchanged',trial==before,True)
        eq(label+' functions',got['calls'],('check_preconditions','settled')+(('access_gate',) if score else ()))
        eq(label+' lookup order',got['lookups'],common_reads+(pre_score if score else ())+order_reads+
           (score_reads if score else ()))
        eq(label+' exact result',got,dict(wanted,state='SIMULATED_VALIDATION_ONLY',
                                          calls=got['calls'],lookups=got['lookups']))
    rejected=[]
    def refuse(label,score,reason,*,trial=None,change=None,**kwargs):
        if trial is None:trial=make(score,change)
        try:run(score,trial,**kwargs)
        except ValueError as e:seen=str(e)
        else:seen='UNEXPECTED ACCEPT'
        eq(label,seen,reason)
        rejected.append(label)
    wrong=token('wrong')
    for score,label in ((False,'F3'),(True,'SCORE')):
        for role,path,value,why in (
            ('RANK',['binding','seed'],20261006,'RANK model/ledger binding differs'),
            ('B10',['binding','seed'],20261007,'the investigation does not resolve the cause of this receipt'),
            ('RANK',['evidence','PC_A'],2,'RANK action support differs'),
            ('B10',['evidence','informative'],0,'B10 lacks informative order evidence'),
            ('order_investigation',['rules','N2'],False,'the investigation does not resolve the cause of this receipt'),
            ('order_investigation',['checkpoint_sha256'],wrong,'the investigation does not resolve the cause of this receipt'),
            ('order_owner',['investigation_sha256'],wrong,'the owner disposition does not bind this receipt and investigation'),
            ('order_owner',['pc_excerpt'],sha(pb),'order citation'),
            ('order_ruling',['rationale'],TWO,'order quotation'),
            ('order_ruling',['b10_sha256'],wrong,'order receipt'),
            ('order_ruling',['investigation','path'],ROOT+'RANK','order parents')):
            refuse(label+' '+role+'/'+'.'.join(path),score,why,change=(role,path,value))
        t=make(score)
        t['purposes'].pop(G)
        refuse(label+' no gate purpose',score,'purpose set',trial=t)
        t=make(score)
        t['purposes'][G]=(MARK,20261006,G)
        refuse(label+' 06 purpose',score,'purpose '+G,trial=t)
        t=make(score)
        t['pins']['B10']=(MARK,20261007,'B10',t['pins']['B10'][-1])
        refuse(label+' 07 parent pin',score,'pin B10',trial=t)
    t=make(False)
    t['purposes'][S]=(MARK,SEED,S)
    refuse('F3 future scoring purpose',False,'purpose set',trial=t)
    t=make(False)
    future=make(True)
    for table in ('pins','blobs'):t[table]['F3']=future[table]['F3']
    refuse('F3 future result',False,'stage inputs',trial=t)
    refuse('F3 wrong excerpt role',False,'ORDER excerpt',order=pb)
    refuse('SCORE wrong excerpt role',True,'PACKING excerpt',pack=ob)
    t=make(True)
    t['purposes'].pop(S)
    refuse('SCORE no separate purpose',True,'purpose set',trial=t)
    t=make(True)
    t['purposes'][S]=t['purposes'][G]
    refuse('SCORE reusing gate purpose',True,'purpose '+S,trial=t)
    for role in ('F3','disposition'):
        t=make(True)
        for table in ('pins','blobs'):t[table].pop(role)
        refuse('SCORE missing '+role,True,'stage inputs',trial=t)
    for role,path,value,why in (
        ('F3',['passed'],False,'F3 pass, support or formal ledger binding differs'),
        ('F3',['formal_sha256'],wrong,'F3 pass, support or formal ledger binding differs'),
        ('F3',['identities_sha256'],wrong,'F3 pass, support or formal ledger binding differs'),
        ('F3',['purpose'],S,'F3 pass, support or formal ledger binding differs'),
        ('F3',['read_windows'],2,'F3 membership'),
        ('certificate/INDEX.json',['seed'],20261007,'certificate binding'),
        ('packing/receipt',['certificate_sha256'],wrong,'packing integrity receipt does not bind the two ledgers'),
        ('packing/receipt',['differences_sha256'],wrong,'packing integrity receipt does not bind the two ledgers'),
        ('packing_owner',['investigation_sha256'],wrong,'reviewer investigation and owner disposition do not bind this rule'),
        ('packing_investigation',['cause_resolved'],False,'packing cause'),
        ('packing_ruling',['pc_excerpt'],sha(ob),'packing citation'),
        ('packing_ruling',['rationale'],ONE,'packing quotation'),
        ('packing_ruling',['formal_sha256'],wrong,'ruling identity or ownership is incomplete'),
        ('disposition',['decision_sha256'],wrong,'packing disposition differs'),
        ('disposition',['comparison'],'exclude','packing disposition differs')):
        refuse('SCORE '+role+'/'+'.'.join(path),True,why,change=(role,path,value))
    altered=dict(trial_src,settled=trial_src['settled']+b'\n')
    refuse('F3 changed validator bytes',False,'validator bytes settled',sources=altered)
    eq('new refusal cases total and unique',(len(rejected),len(set(rejected))),(52,52))
    for k in ('C7406','C5656','C5657','C7138','C7137','C7136','C7166'):raw(k)
    me()
    log('RESULT: PASS')
print('29M adapter, local fixtures only.')
