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
 "8530": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py",
  "120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"
 ],
 "8628": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/AB_A04_INPUTS_Q7.tsv",
  "984d728ef17eb1292482c98d0e93a461de6eb32076815077c6e9cc7f03fe7a74"
 ],
 "8973": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/read_ab_a04_all_30j.py",
  "d5e76f083409cb4f05fb982a1f0180430fa66795b0e4dec36b528b63ba3f1a22"
 ],
 "9015": [
  "cl1329_keyan11/four_tables_28f/table2.py",
  "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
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
 "9706": [
  "cl1329_keyan11/a24_30k/scope_a04_k.py",
  "220e448f40901e98c0f0d2bb6ff9f898d4839dd2e5a8f8aa03ecb6999f7e87b6"
 ],
 "9707": [
  "cl1329_keyan11/a24_30k/records/scope_a04_k.txt",
  "a4f0322202dc4ac036bb70022543330092234735dee680232410f451bd76f3a7"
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
 "9721": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "9725": [
  "cl250_womd_eval_ledger_forward/prepare_inputs_cl250.py",
  "9265474637ccda3cdd702de644c0b7108b54938a7cdd481488cc7f194c738da4"
 ],
 "9734": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/census.py",
  "aaa31d297b64d1b306852f1ee4e8e5d8da7f06b5f561acc4759e66ccf75384e7"
 ],
 "9742": [
  "cl1329_keyan11/a24_30k/scope_a04_k.diff",
  "70782f8f77e219d3c99498622df473e1c2050259d42642c5bbaa7aeef67a1df9"
 ],
 "9743": [
  "cl1329_keyan11/a24_30k/scope_a04_k_e.py",
  "357bbc5eeade05971d4a94881b7eaabe58cc2e25c59cc2377c1321ef6af585a7"
 ],
 "9744": [
  "cl1329_keyan11/a24_30k/records/scope_a04_k_e.txt",
  "7e1dcbde84051926c2718fc86eea58dae85f818499e25defc977a058dd1df570"
 ],
 "9747": [
  "cl250_womd_eval_ledger_forward/window_candidates_cl250.py",
  "2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a"
 ],
 "9748": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/common.py",
  "01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4"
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


import json,ast,difflib
verified(9700,9701)
def get_answers(a):
    if isinstance(a,str):
        try:c=json.loads(a)
        except ValueError:return
        if isinstance(c,(dict,list)):get_answers(c)
    elif isinstance(a,list):
        for x in a:get_answers(x)
    elif isinstance(a,dict):
        if 'answer' in a:
            print('original answer',clean(str(a['answer']))[:70],'A04 in its question', 'A04' in str(a.get('question','')))
        for v in a.values():get_answers(v)
get_answers(json.loads('\n'.join(raw(9038)))['userMessage']['content'])
before=raw(9706);after=raw(9743);raw(9742)
ck('first tool error retained',raw(9707)[-1],'exit observed 1 expected 0')
ck('revised local reader',raw(9744)[-1],'exit observed 0 expected 0')
dif=[x for x in difflib.ndiff(before,after) if x[0] in '+-']
ck('alias only',([v[0] for v in dif],dif[0].endswith('"9728": [')),(['+']*4,True))
ck('all executable logic unchanged',ast.dump(ast.parse('\n'.join(before)).body[-1]),ast.dump(ast.parse('\n'.join(after)).body[-1]))
ck('exact comparison section',before[before.index('import json,ast'):]==after[after.index('import json,ast'):],True)
for i,j in [(9725,'from window_candidates_cl250 import'),(9716,'from .common import'),(9734,'window_candidates_cl250.py')]:ck('original writer or dependency '+str(i),any(j in l for l in raw(i)),True)
view(9747,'',51,110)
view(9748,r'^def |fold|digest|return int\(|sha256\(|read\(')
view(8628)
view(9734,'',60,72)
view(9719,'',23,37)
view(9717,'',201,212)
view(9718,'',290,302)
view(9716,'',116,119)
view(9721,'',110,127)
view(8973,'',44,68)
view(9015,'^def finite|^import |^from ')
view(9053,'^def |^    (need|saved|choice|return)')
view(8530,'',373,406)
print('RESULT: PASS')
