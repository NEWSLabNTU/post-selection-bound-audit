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
 "8524": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "8530": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py",
  "120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"
 ],
 "8543": [
  "cl1329_keyan11/range_a04_28h/adapt_h.py",
  "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"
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
 "9720": [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "9725": [
  "cl250_womd_eval_ledger_forward/prepare_inputs_cl250.py",
  "9265474637ccda3cdd702de644c0b7108b54938a7cdd481488cc7f194c738da4"
 ],
 "9726": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/ab_a04_source_30g.py",
  "44add640e907ed744f13aecf73b07ca0b2134e366e911b4ac69f73de3926b1e2"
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


import json
verified(9700,9701)
ab=verified(9035,9036)
ck('writer origin',cites(ab)[15]==ref['9725'],True)
def relevant(s):
    if isinstance(s,str):
        if s.strip().startswith(('[' ,'{')):
            try: relevant(json.loads(s))
            except ValueError:pass
        elif len(s)<120 and ('答复' in s or '确认' in s or '同意' in s):print('decision',clean(s))
        elif 'A04' in s:print('mentions A04',clean(s)[:140])
    if type(s) is dict:
        for v in s.values():relevant(v)
    if type(s) is list:
        for v in s:relevant(v)
relevant(json.loads('\n'.join(raw(9038))))
cfg=json.loads('\n'.join(raw(9715)))
print('config role names only',sorted(k for k in cfg if 'cache' in k or 'population' in k or 'history' in k or 'fold' in k or 'receipt' in k))
for i,pattern in [(9725,r'^def |N_w|n_w|trunc|SDC|sdc|history_only|n_occ|cand_ids|slot_ids|outside|selected|non.?ego|context|pool|roster|superset_index'),(9734,r'^def digest|sha256_bytes'), (9716,r'read_csv_rows|check_sha|DictReader|^from '),(9726,r'full_pool|roster|def |superset_index|Contract|precut|self\.|fold'),(8530,r'^(def |class )|[aA]ll_windows|\.all|\.reuse|reused|_basis|full_pool|count\.|\.receipt'),(8543,r'contract|roster|check|full_pool|selected|ego')]:
    view(i,pattern)
view(9720,'',43,80)
view(9717,'',207,221)
view(9716,'',18,28)
lines=verified(9735,9736)
for n,l in enumerate(lines,1):
    if l.startswith(chr(96)*3+'claims'):break
    if n in (10,30):
        print('terminal source',n,re.sub(r'(?i)(?<!c)\d+(?:[.]\d+)?','n',clean(l))[:500])
print('No actual identity product, release credential, label, history input or membership read.')
print('RESULT: PASS')
