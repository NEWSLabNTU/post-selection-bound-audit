"""Only named ordinary program bodies and release references. No execution, real files or zip-member discovery."""
import ast
import hashlib
import json
import re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[4]
FILES={
 "16": [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 "41": [
  "cl1329_keyan11/deep_1225/deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 "68": [
  "cl436_womd_reader_implementation/k31_cl1027/wf/WF.md",
  "76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988"
 ],
 "78": [
  "cl1314_wf9/CHAIN.json",
  "8371d9e73282187f67ed197b65037c978024d66ea3d2bd556a74bf124dffa510"
 ],
 "80": [
  "cl250_womd_eval_ledger_forward/input_exclusion.py",
  "bfad0f2564eb7b16924c4812a53b1a4e49a60926dbe91316a6aba8a847d2bd2c"
 ],
 "81": [
  "cl250_womd_eval_ledger_forward/prepare_inputs_cl250.py",
  "9265474637ccda3cdd702de644c0b7108b54938a7cdd481488cc7f194c738da4"
 ],
 "83": [
  "cl250_womd_eval_ledger_forward/window_candidates_cl250.py",
  "2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a"
 ],
 "84": [
  "cl1314_wf_first/CHAIN.json",
  "c57d129b5d9eab28327570a104be62bdbb650b2f0dd0c57e61e4000cea24e69f"
 ],
 "87": [
  "cl1306_keyan10/wayformer/order.py",
  "6bb831479004d28767e19d98f6d7a6b0fbfa13a2e01792557db7a71b0b048b4c"
 ],
 "88": [
  "cl1307_wf_womd_origin/origin.py",
  "ee8c18bd9d31771118ab35bf8cd8c74acc6843c4c4adcd2f0b470179ba9df1db"
 ],
 "89": [
  "cl1306_keyan10/wayformer/archive.py",
  "a2b975de1e48b106cfb5c71ef8edec6de3abf50c53dad2094a53e4aa40f31c35"
 ],
 "90": [
  "cl1306_keyan10/wayformer/order_origin.py",
  "896c634d259e2fc41e96587e5601e5ba8090c023a57a8af27c123a1290acc133"
 ],
 "91": [
  "cl1306_keyan10/wayformer/site.py",
  "f476b1d8d33f15a2a0c48527260bfe8aa689fe40bb1058c4ad3805eff204da57"
 ],
 "92": [
  "cl1177_nine_excluded_windows_closed_and_mtr_read_release_text/check_nine.py",
  "c7a6329beaf4487e646cec7453aefafec8c8d5b929bd3d66c690d9cb9a2465cc"
 ],
 "93": [
  "cl1326_wf_origin/C2/COLD26C.sh",
  "4ec3d9c56c6e3ca866da2964ba023db917e81d9d716a81176d55626a22beb93e"
 ],
 "94": [
  "cl1327_wf_origin/r3/COLD27.sh",
  "08bd55753b10b07ef177b036914f8d6784d598d2421a1ed6f2217c96b1d2ab07"
 ]
}
def ck(label,want,got):
    print(label,'expected',want,'observed',got,'MATCH' if want==got else 'HOLD',file=out,flush=True)
    if want!=got:raise SystemExit(2)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(i):
    path,pin=FILES[str(i)]
    raw=(T/path).read_bytes()
    ck(str(i)+' ordinary software',pin,sha(raw))
    return raw.decode('utf-8-sig')
def cite(i,s,start,stop=None):
    for n,row in enumerate(s.splitlines(),1):
        if start<=n<=(stop or start):
            line=re.sub(r'/(?:home|mnt|root|data|srv|tmp|var|media|opt|vol)/[^\x22\x27\s]*','<location>',row)
            line=re.sub(r'[a-f0-9]{20,}','<id>',line)
            if len(line)<310 and line.strip():print(i,n,line,file=out)
def arguments(node):
    return tuple(k.arg for k in node.keywords)
def call(node,name):
    return isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id==name
def written(m):
    return [n for n in ast.walk(m) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute)
            and n.func.attr=='write' and isinstance(n.func.value,ast.Name)]
def run():
    s={int(i):read(i) for i in FILES}
    for i,j in [(83,84),(80,78),(81,78)]:
        name,pin=FILES[str(i)]
        ck('published program '+str(i)+' in '+str(j),1,
           len(re.findall(re.escape(json.dumps(name))+r'\s*:\s*'+re.escape(json.dumps(pin)),s[j])))
    a,b,c=[ast.parse(s[i]) for i in (83,81,80)]
    for i,first,last in [(83,47,51),(83,68,99),(83,118,131),(83,155,181),(81,11,12),
                         (81,100,112),(81,156,158),(81,170,180),(80,1,17),
                         (16,217,237),(41,715,724),(68,14,15),(68,21,21),(92,26,29)]:
        cite(i,s[i],first,last)
    def fields(tree,n):
        return [(arguments(k),len(k.args)) for k in ast.walk(tree) if call(k,'dict') and k.lineno==n]
    ck('whole stage row',[(tuple('scenario_id superset_index sdc_id N context_occupancy L context outside'.split()),0)],fields(a,179))
    ck('stage nested context and outside',[(tuple('track_id object_type rank current_valid current_distance sorting_distance history_valid_frames'.split()),0)],fields(a,96))
    ck('stage write positions',[181],[n.lineno for n in written(a) if n.func.value.id=='windows'])
    ck('exception args',[(('scenario_id','superset_index'),1)],fields(b,177))
    ck('sole excluded write',[177],[n.lineno for n in written(b) if n.func.value.id=='excluded'])
    ck('only diagnostic fields',[(('exception_type','message','file','line','function'),0)],fields(c,16))
    ck('non-null exception return lines',[16],sorted(n.lineno for n in ast.walk(c) if isinstance(n,ast.Return)
       and n.value is not None and not (isinstance(n.value,ast.Constant) and n.value.value is None)))
    # Static software bundles only. Never open the configuration or nested input archives.
    for i in (93,94):
        node=ast.parse(s[i].splitlines()[13]).body[0]
        ck(str(i)+' cold map','RAW',node.targets[0].id)
        sw=ast.literal_eval(node.value)
        for name in ('bind_pc.py','bridge26.py','receipts.py','server26.py','dispatch.sh'):
            pin,code=sw[name]
            data=bytes.fromhex(code)
            ck(str(i)+' '+name+' internal pin',True,pin==sha(data))
            x=data.decode('utf8')
            for n,row in enumerate(x.splitlines(),1):
                if re.search(r'F\.json|F_PIN|WF_O_ENTRY|def .*config|FILES\.json|build_F|config_F|wayformer\.facts',row):
                    cite(str(i)+'/'+name,x,n)
    for i in (87,88,89,90,91):
        for n,row in enumerate(s[i].splitlines(),1):
            if re.search(r'F\.json|F_PIN|wayformer\.facts|/ .?HEADER\.json|ledger_index_sha256|action_cache_index_sha256',row):cite(i,s[i],n)
    print('Scope: complete row constructors in named software only. No inspection of output bytes. No proof of historical execution inferred from a reader.',file=out)
    print('RESULT: PASS',file=out)
with (D/'records/writers.txt').open('x',encoding='utf8',newline='\n') as out:run()
