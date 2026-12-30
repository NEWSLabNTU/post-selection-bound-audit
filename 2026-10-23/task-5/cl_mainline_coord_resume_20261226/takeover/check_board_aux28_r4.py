from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"272":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md","12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d"],"273":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.txt","b363e19dac743b8636aa6e1ed9826af70551a0a60ea040253d9d56ca1a0e8a51"],"274":["cl_mainline_coord_resume_20261226\\takeover\\AUX_REGISTER_20261228_r3.md","7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001"],"275":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_AUX_REGISTER_20261228_r3.txt","e7868b1bd9464116ce487c827ac6ca1779ffe16f875383aa990ca2b1c567928c"],"286":["cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r3.html","efcc1b9bb3500dba0d8b97ae9227d863863957a89a6704a1e77b775c0714dced"],"287":["cl_mainline_coord_resume_20261226\\takeover\\check_board_aux28_r3.py","6692b3dab8fa28d3cf921ce4e481faa5d467afe3c218387abd2e2ad7827d0834"],"292":["cl_mainline_coord_resume_20261226\\takeover\\AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.md","2173305f373f695e0f54a9685136ed38abace126abee1765c4664a7a9e3d861e"],"293":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.txt","19c31ecf9b932a93f9d22aa526828b3e520fab196d71b10a20b14f890e1ba7d6"],"520":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\HANDOFF_STUDENT_28C.md","f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975"],"521":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\CLAIMS_HANDOFF_STUDENT_28C.txt","8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69"],"534":["cl1328_wf_origin\\aux_parent_direct28\\HANDOFF_A23_DIRECT_28C.md","2bece67f6a7d257e0d12d94951cb240c779f54c65b7eff58a7d8219bac8e5f4b"],"535":["cl1328_wf_origin\\aux_parent_direct28\\CLAIMS_HANDOFF_A23_DIRECT_28C.txt","f10f8d93b0478e47f4cd7270c8b0c019eaf7d9c09159c33758f64b6483e951ee"],"550":["cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r4.html","9c211d94134b76a6a09445cd596739dc2bec52d710e46f2d5e332f4daeff3fa8"],"564":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\W09_W12_HANDOFF_28C_r3.md","aa3d37ff3ceec5c1c82b0d05024c4d5495d91100c2073fef1a048622c53a81ca"],"565":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\CLAIMS_W09_W12_HANDOFF_28C_r3.txt","25586006f5414f86766c5f615fd526c513680a296062c91f829134970f6affd3"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')
for i in [274,272,292]:pair(i)
from collections import Counter
import subprocess
H=v[550]
orig=json.loads(v[286].split('id="source" type="application/json">')[1].split('</script>')[0])
m=re.findall(r'<script id="source" type="application/json">(.*?)</script>',H,re.S)
check('data',len(m),1)
obj=json.loads(m[0]);rows=obj['rows']
check('delta',[r[0] for r,r0 in zip(rows,orig['rows']) if r!=r0],["W05","W09","W10","W12","A23","P10","P11"])
check('old source names',all(obj['src'].get(i)==title for i,title in orig['src'].items()),True)
check('no personal execution',all(not re.search(r'[A-Za-z]:[\\/]|ssh_log|@10\.',x) for x in obj['src'].values()),True)
check('row lengths',set(len(x) for x in rows),{9})
check('not blank',all(s.strip() for row in rows for s in row),True)
expids=[prefix+('%02d'%i) for prefix,n in [('W',25),('N',16),('A',30),('P',12)] for i in range(1,n+1)]
check('group counts',dict(Counter(x[0][0] for x in rows)),dict(W=25,N=16,A=30,P=12))
check('ordered id series',list(r[0] for r in rows)==expids,True)
check('WOMD models',sorted({r[1] for r in rows[:25]}),sorted(['AutoBot','Wayformer','NDPNet','DenseTNT','MTR']))
check('status distribution',dict(Counter(x[4] for x in rows[:71])),{"已收":20,"待实现":2,"待前序":19,"待核证":20,"硬停":6,"暂缓":3,"待本人":1})
check('receipt boundary',sum(x[4]=='已收' for x in rows[:71]),20)
check('linked source names',set(obj['src'])=={n for row in rows for n in row[-1].split()},True)
check('referenced tasks',sorted(set(re.findall(r'\b[WNAP]\d\d\b','\n'.join(x[5] for x in rows))) - set(expids)),[])
check('four lines',len(obj['lanes']),4)
for name,_,__,sel in obj['lanes']: check('ids '+name,set(sel.split())<=set(expids),True)
check('offline',re.findall('(?i)(?:https?:|<iframe|<script src|fetch\\s*\\(|XMLHttpRequest|WebSocket)',H),[])
check('rerun warning',('30.38' in H and '已闭合' in H and '未核' in H),True)
js=r"""
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync(0,'utf8'),d={};
for(const [,id] of html.matchAll(/ id="(\w+)"/g)) d[id]={value:'',innerHTML:'',textContent:'',addEventListener(k,fn){this[k]=fn},scrollIntoView(){}};
d.source.textContent=html.split('id="source" type="application/json">')[1].split('</script>')[0];
let doc={getElementById(id){return d[id]},addEventListener(k,fn){this[k]=fn}};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document:doc},{timeout:3000});
function test(k,n) {
 const got=[...d.body.innerHTML.matchAll(/<tr id="(\w+)"/g)].length;
 console.log(k,'observed',got,'expected',n);assert.strictEqual(got,n)
}
test('all',83);d.nav.click({target:{closest:()=>({dataset:{view:'recent'}})}});test('updated',7);d.clear.onclick();d.group.value='W';d.group.change();test('WOMD',25);
d.model.value='MTR';d.model.change();test('WOMD+MTR',5);
d.clear.onclick();test('reset',83);
d.q.value='N15 Q6';d.q.input();test('multiword',1);
d.q.value='AUX_NOT_FOUND';d.q.input();test('none',0);
d.nav.click({target:{closest:()=>({dataset:{view:'todo'}})}});test('open auxiliary',51);
doc.click({target:{closest:()=>({dataset:{sel:'W08 W09 W10 W11 W12 W13 A22'}})}});test('dense lane',7);
d.clear.onclick();d.status.value='暂缓';d.status.change();test('deferred',3);
d.clear.onclick();d.owner.value='科研（11）';d.owner.change();assert.ok(d.body.innerHTML.includes('P10'));console.log('owner P10 observed true expected true');
"""
z=subprocess.run(['node','-e',js],input=H.encode('utf8'),stdout=subprocess.PIPE,stderr=subprocess.PIPE)
print(z.stdout.decode(),z.stderr.decode())
check('JS status',z.returncode,0)
check('post',sha(script.read_bytes()),sys.argv[1])
print('PASS. Offline render logic only, no station, experiment or visual acceptance.')
