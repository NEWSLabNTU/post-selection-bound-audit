from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"550":["cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r4.html","9c211d94134b76a6a09445cd596739dc2bec52d710e46f2d5e332f4daeff3fa8"],"551":["cl_mainline_coord_resume_20261226\\takeover\\check_board_aux28_r4.py","e807b38a8c73aa12b4a7bf2965ecf0608a6ee163c4d33b9caf81bd4111dcd808"],"560":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_STUDENT_AND_AUX_28C.md","a2d34fd0f0811bbeeb856e3ebdc9d4ab760c3852f95d787fa771aa0dbf172f73"],"561":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_STUDENT_AND_AUX_28C.txt","dce92cbd1ce14d5d1cf8f38eef21a44ecb5a67e73b06d1ca71f3b05ef0ea67d2"],"574":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md","d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"],"575":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt","5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"],"627":["cl_mainline_coord_resume_20261226\\takeover\\records\\finish_check_28d.txt","f737a6c35a0fb8c2e4ef873d4e8f91f6369373f8e9fdf84c088bb358c039bd17"],"628":["cl_mainline_coord_resume_20261226\\takeover\\records/distance_question_reply_28d.json","a3b352a7857272eab940dbd6fcff495e54d83d3702fa54451ca90580829bf799"],"629":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_DISTANCE_28D_01.md","bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b"],"630":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_DISTANCE_28D_01.txt","8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317"],"631":["cl_mainline_coord_resume_20261226\\takeover\\records/distance_order_reply_28d.json","a75ad41ac6add2101fb61645226580c3b5a2189030e25f66e18a6c14caec2a6d"],"636":["cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r5.html","ac54751ee8ea0179be1b28e951a94cc4b3765d7925a7bc3b3a2cf78fc49bf7f2"],"650":["cl1329_keyan11\\range_a04_28d_distance\\history_d1.py","7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"],"651":["cl1329_keyan11\\range_a04_28d_distance\\summary_d1.py","98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"],"652":["cl1329_keyan11\\range_a04_28d_distance\\cases_d1.py","c3cc53b9716df7a857d7a8a8837573fda1d7af5d5d76fef802e3a5a8382f9d16"],"653":["cl1329_keyan11\\range_a04_28d_distance\\verify_d1.py","1daaf491c0d384ad4febf797996c1cce3502e872726f4f304e1f0a0dc32cf971"],"654":["cl1329_keyan11\\range_a04_28d_distance\\PLAN_A04_DISTANCE_28D_01.md","4136b109cbdffc6af1e95a20df2fe30f8319673ac20fda6ffd7a7cf3bb4dc9d0"],"655":["cl1329_keyan11\\range_a04_28d_distance\\CLAIMS_PLAN_A04_DISTANCE_28D_01.txt","785ef853bcf922051485c337259f3fd959e3db2fb4b242182511d2127aa88590"],"656":["cl1329_keyan11\\range_a04_28d_distance\\records\\run_d1.txt","06e8698d8c2a622cd3916f1229f08c2f19b55228dfc447811bf53b2797f47582"],"657":["cl1329_keyan11\\range_a04_28d_distance\\records\\distance_d1.diff","2488bcca40738d7baa243294866d7e89f857bba1ec072ae1adc25b66899e9bd2"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for i in [560,574,629,654]:pair(i)

from collections import Counter
import subprocess
H=v[636]
orig=json.loads(v[550].split('id="source" type="application/json">')[1].split('</script>')[0])
m=re.findall(r'<script id="source" type="application/json">(.*?)</script>',H,re.S)
check('data',len(m),1)
obj=json.loads(m[0]);rows=obj['rows']
check('delta',[r[0] for r,r0 in zip(rows,orig['rows']) if r!=r0],["A04","P12"])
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
cells=re.findall(r'<article data-cell="([^"]+)">',H)
expected=['WOMD-'+m for m in ['AutoBot','Wayformer','MTR','DenseTNT','NDPNet']]+['nuPlan 开发-'+m for m in ['AutoBot','Wayformer','MTR']]
check("eight scopes",sorted(cells),sorted(expected))
check("heading", "12:49 台北 · r5" in H, True)
check("owners", H.count('class="owner28"'),8)
check("no shared metric","不跨集比较" in H and "固定锚点" in H and "同帧车距" in H,True)
check("no real data", "无实测读数" in H, True)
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
test('all',83);d.nav.click({target:{closest:()=>({dataset:{view:'recent'}})}});test('updated',2);assert.ok(d.body.innerHTML.includes('id="A04"'));assert.ok(d.body.innerHTML.includes('id="P12"'));d.clear.onclick();d.group.value='W';d.group.change();test('WOMD',25);
d.model.value='MTR';d.model.change();test('WOMD+MTR',5);
d.clear.onclick();test('reset',83);
d.q.value='N15 Q6';d.q.input();test('multiword',1);
d.q.value='AUX_NOT_FOUND';d.q.input();test('none',0);
d.nav.click({target:{closest:()=>({dataset:{view:'todo'}})}});test('open auxiliary',51);
doc.click({target:{closest:()=>({dataset:{sel:'W08 W09 W10 W11 W12 W13 A22'}})}});test('dense lane',7);doc.click({target:{closest:()=>({dataset:{sel:'A04 P12'}})}});test('routing',2);
d.clear.onclick();d.status.value='暂缓';d.status.change();test('deferred',3);
d.clear.onclick();d.owner.value='科研（11）';d.owner.change();assert.ok(d.body.innerHTML.includes('P10'));console.log('owner P10 observed true expected true');
"""
z=subprocess.run(['node','-e',js],input=H.encode('utf8'),stdout=subprocess.PIPE,stderr=subprocess.PIPE)
print(z.stdout.decode(),z.stderr.decode())
check('JS status',z.returncode,0)
check('post',sha(script.read_bytes()),sys.argv[1])
print('PASS. Offline render logic only, no station, experiment or visual acceptance.')
