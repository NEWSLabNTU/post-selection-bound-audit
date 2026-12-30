from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"173":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md","1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba"],"174":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_AUX_FOUR_PC_EVIDENCE_20261228.txt","511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c"],"189":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md","a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"],"190":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.txt","6f86d153b9863742abc0a16bd24df571361928c950e37106b2e0189234b25b1f"],"203":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_AUX_NUPLAN_DEV_INDEX_20261228.md","9a54bd49a04d012526c36e33b6114721ef1e7b29d10de4c9ce230d22b0f045c7"],"204":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_AUX_NUPLAN_DEV_INDEX_20261228.txt","07e029c1c37a874dc38e6870f77377f180153b5b509731c28062e78ef1d8a389"],"213":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_ENGINEERING_WOMD_28A.md","c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4"],"214":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_ENGINEERING_WOMD_28A.txt","53e929b323500cb2eb1a9582db95bcf45ad298e3b788e2136b6c1caa579932ad"],"227":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_RECEIPT_CHECK_28B.md","89f9ca488ff25ebc3fafd6839763c7249b3c70a6f616b5e477b5e56fb31e96b2"],"228":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_RECEIPT_CHECK_28B.txt","ca76cfe49feb6c675cb4b9ca1503634796e72a85e934fa5787e19be50c988a03"],"236":["cl1328_wf_origin\\aux_aw2_pc28\\HANDOFF_AW2_W05_PC28.md","cc8b0fd6801ef6e1f660d9f2211bcd6b8c0ff067b0a24b532ebd2d8a25e1d02e"],"237":["cl1328_wf_origin\\aux_aw2_pc28\\CLAIMS_HANDOFF_AW2_W05_PC28.txt","30d3cbfa4a78f32c6792ce6be1dfa39139e3f5c0e8780da3536f9ac3aa0c43e3"],"238":["cl1328_wf_origin\\custody_pc41\\HANDOFF_WF241_PC41_AM28_r2.md","eee77fd32509dac80cfd5e96c02a89165523c90c6d420a6ac3cf16ed387cfe6b"],"239":["cl1328_wf_origin\\custody_pc41\\CLAIMS_HANDOFF_WF241_PC41_AM28_r2.txt","aa9e8aa4e56eafc5c3aed345c15a7525e7a359284b47c6b4fbb7a53d80d1a987"],"240":["cl_mainline_coord_resume_20261226\\takeover\\WF_PC41_ENGINEERING_RECEIPT_NEXT_28.md","e25def3a53751ebc46db575b5b0734614cb265a13e1b70ee074901df384766f9"],"241":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_WF_PC41_ENGINEERING_RECEIPT_NEXT_28.txt","27b4e2f2220d264c5a0a929ef31b1a49bad6390edc98e978cf2a782eec367cdb"],"246":["cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r2.html","879e2cc098c0d8230ad857510367429e62efb5405edaf00ff2c38cbf5688a4a3"]}
def read(k):
    p,h=pins[str(k)]
    b=Path(p).read_bytes()
    check("C"+str(k),sha(b),h)
    return b.decode("utf-8-sig").replace("\r\n","\n")
v={int(k):read(k) for k in pins}

from collections import Counter
import subprocess
H=v[246]
for k in [213,227,236,238,240,189,173,203]:
    lines=v[k+1].strip().splitlines()
    check('C'+str(k)+' fill',lines[1],'draft sha256 after fill: '+pins[str(k)][1])
    check('C'+str(k)+' receipt',lines[-1],'RESULT: PASS')
m=re.findall(r'<script id="source" type="application/json">(.*?)</script>',H,re.S)
check('data',len(m),1)
obj=json.loads(m[0]);rows=obj['rows']
check('row lengths',set(len(x) for x in rows),{9})
check('not blank',all(s.strip() for row in rows for s in row),True)
expids=[prefix+('%02d'%i) for prefix,n in [('W',25),('N',16),('A',30),('P',12)] for i in range(1,n+1)]
check('group counts',dict(Counter(x[0][0] for x in rows)),dict(W=25,N=16,A=30,P=12))
check('ordered id series',list(r[0] for r in rows)==expids,True)
check('WOMD models',sorted({r[1] for r in rows[:25]}),sorted(['AutoBot','Wayformer','NDPNet','DenseTNT','MTR']))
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
test('all',83);d.group.value='W';d.group.change();test('WOMD',25);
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
