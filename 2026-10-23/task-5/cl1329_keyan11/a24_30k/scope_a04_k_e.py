from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "8531": [
  "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md",
  "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
 ],
 "8532": [
  "cl1329_keyan11/range_a04_28h/CLAIMS_HANDOFF_ROUTE_H.txt",
  "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c"
 ],
 "8548": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/bind_q7.py",
  "fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298"
 ],
 "8973": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/read_ab_a04_all_30j.py",
  "d5e76f083409cb4f05fb982a1f0180430fa66795b0e4dec36b528b63ba3f1a22"
 ],
 "9035": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/REQUEST_AB_A04_SOURCE_30J_r4.md",
  "d0c0224988f0d5be60a1a3ed6f3419e62ba1e709505bc4e58c2dbca1529e62a4"
 ],
 "9036": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/CLAIMS_REQUEST_AB_A04_SOURCE_30J_r4.txt",
  "3f3ea24544b427b24f3d8d0d3e6d970c45b429e61e98b862921140dc3cd4888f"
 ],
 "9038": [
  "cl_mainline_coord_resume_20261226/takeover/records/OWNER_W06_AB_30K.json",
  "f4d832f5750652c5aef8a55907a86e127f7196e9f43b97873a782c739eb111b5"
 ],
 "9053": [
  "cl1329_keyan11/aux_30g/request_ab_g.py",
  "fadd6c13ecf0049648b611ef490108b6e20ad789514f22bbd6a7fbe83fd0be84"
 ],
 "9700": [
  "cl_mainline_coord_resume_20261226/takeover/W06_A24_SCOPE_30K.md",
  "de6a79293f3f1634d5f86fba0830c895df00d1ebcc802978dd4d9b43c19b2286"
 ],
 "9701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_W06_A24_SCOPE_30K.txt",
  "a678119637d77796246dbcb543d766fb2cdc8c61f7ab816d9350a48ef04d8bb9"
 ],
 "9713": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/REQUEST_AB_A04_ORIGIN_INTAKE_30G.md",
  "e6f445d66aeb678be6086e74b553eac671517f352d85deb3b45ad8c45f9ea96b"
 ],
 "9715": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/config.json",
  "1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1"
 ],
 "9716": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/inputs.py",
  "9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99"
 ],
 "9717": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py",
  "c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a"
 ],
 "9718": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/adapters.py",
  "3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481"
 ],
 "9719": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/features.py",
  "3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3"
 ],
 "9720": [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "9721": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "9726": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/ab_a04_source_30g.py",
  "44add640e907ed744f13aecf73b07ca0b2134e366e911b4ac69f73de3926b1e2"
 ],
 "9728": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/read_ab_a04_all_30j.py",
  "d5e76f083409cb4f05fb982a1f0180430fa66795b0e4dec36b528b63ba3f1a22"
 ],
 "9733": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md",
  "d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"
 ],
 "9734": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/census.py",
  "aaa31d297b64d1b306852f1ee4e8e5d8da7f06b5f561acc4759e66ccf75384e7"
 ],
 "9735": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_presign/REPORT_CL436_FORMAL_TERMINAL_241.md",
  "7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a"
 ],
 "9736": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_presign/CLAIMS_REPORT_CL436_FORMAL_TERMINAL_241.txt",
  "10b4fb3582312b14ad7b29fe7265ebd2056cb9bc72388817a7b86568fe3643ef"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
def clean(s):
    return re.sub(r'(?i)\b[a-f0-9]{24,}\b|(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|(?:[a-z0-9_.\-]+[\\/]){3,}[\w./\\\-]+','<held>',s)
def cites(doc):
    return {int(v[0][1:]):[v[2].replace(chr(92),'/').removeprefix('T5/'),v[3]] for l in doc if ' | sha | ' in l and l.startswith('C') for v in [l.split(' | ')]}
def install(i,pair):
    ref[str(i)]=pair
    print('bind',i,pair[0],pair[1])
def desc(i,doc,show=lambda s:True):
    for n,l in enumerate(doc,1):
        if l.startswith(chr(96)*3+'claims'):break
        if l and show(l):print('note',i,n,clean(l))
    print('pointers',i,[(k,Path(p).name) for k,(p,h) in cites(doc).items() if p.endswith(('.md','.py','.tsv','.sh','.ps1'))])

def local(i,p):
    ck('named '+p.name,p.is_file(),True)
    install(i,[p.relative_to(T).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()])
def line(i,n,l):print('line',i,n,clean(l)[:390])
def view(i,pattern='',start=1,stop=5000):
    for n,l in enumerate(raw(i),1):
        if n>=start and n<=stop and l.strip() and re.search(pattern,l):line(i,n,l)


import json,ast
doc=verified(9700,9701)
q=verified(9035,9036)
for n in (3,5,6,7,8,9,10,11,16,18,23,24,25,26):
    ck('original administrative pointer '+str(n),cites(q).get(n)==ref[str(9710+n)],True)
ck('same reader',ref['8973']==ref['9728'],True)
def answers(x):
    if isinstance(x,str) and x.lstrip().startswith(('[','{')):
        try:x=json.loads(x)
        except ValueError:return
    if isinstance(x,list):
        for item in x:answers(item)
    if isinstance(x,dict):
        for k,v in x.items():
            if k in ('answers','answer','response','text','result','content','input','questions','question','message','raw') or isinstance(v,(list,dict)):answers(v)
    elif isinstance(x,str):
        for l in x.splitlines():
            if 'A04' in l or '原三包' in l or '仅取定位' in l:print('decision scope',clean(l)[:340])
answers(json.loads('\n'.join(raw(9038))))
cfg=json.loads('\n'.join(raw(9715)))
def literal(k):return ast.literal_eval(next(z.value for z in ast.parse('\n'.join(raw(8973))).body if isinstance(z,ast.Assign) and z.targets[0].id==k))
ck('official config matches reader',literal('CONFIG_SHA')==ref['9715'][1],True)
for k in ('history','folds'):
    p,pin=cfg[k]
    ck('source '+k,p.rsplit('/',1)[-1],literal(k.upper()+'_LEAF'))
    ck('original format '+k,bool(re.fullmatch('[0-9a-f]{64}',pin)),True)
print('admin config only, relevant names',sorted(k for k in cfg if re.search('axis|fold|census|commit|index|identity|keys|order|count|superset|scenario|final|history',k,re.I)))
for i,rx in [(9716,r'^def |scenario_id|fold|superset|ordered|history|\.read\('),(9717,r'^def |scenario_id|ids|fold|census|ordered|history|index|commit'),(9718,r'^def |[Nn]_w|v0|scenario_id|fold|history|object_count|selected|outside|full_pool'),(9719,r'^def |[Nn]_w|v0|fold|scenario_id|ego|outside|history'),(9734,r'^def |index|scenario_id|fold|history|census|sorted'),(9720,'^def |AXES'),(9721,r'^def |[Pp]roof|full_pool|_windows|scope|absent|legal|reuse|ordered|anchor|_source|count\.'),(8548,'^def |[Pp]roof|full_pool|_windows|scope|absent|legal|reuse|ordered|anchor|_source|count\.'),(9053,r'^def |proof|offers|accept|port\.')]:
    view(i,rx)
for i,j in [(8531,8532),(9735,9736)]:
    t=verified(i,j)
    for n,l in enumerate(t,1):
        if l.startswith(chr(96)*3+'claims'):break
        if i==8531 and any(w in l for w in ('全窗','全池','原序','资格','AutoBot','原证')):line(i,n,l)
        if i==9735:
            tags=re.findall(r'(?i)manifest|final_ids|census|fold|original order|ordered|history|核准|签署|原序|清单|折序|同批|轴',l)
            if tags:print('terminal admin tags only',i,n,tags[:12])
for i in (9713,9733):
    for n,l in enumerate(raw(i),1):
        if l.startswith(chr(96)*3+'claims'):break
        if re.search(r'全池|原序|全窗|截断|签收|独立|[Cc]ontract|[Rr]oster|[Pp]ool|[Aa]xis|[Ww]indow',l):line(i,n,l)
print('RESULT: PASS')
