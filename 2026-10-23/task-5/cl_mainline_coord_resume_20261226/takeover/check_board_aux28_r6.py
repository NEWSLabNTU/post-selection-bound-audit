from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"636":["cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r5.html","ac54751ee8ea0179be1b28e951a94cc4b3765d7925a7bc3b3a2cf78fc49bf7f2"],"675":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md","4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e"],"676":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt","d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4"],"680":["cl_mainline_coord_resume_20261226\\takeover\\records/owner_28e.json","ba7a10376cba9fe000901bf6dd950619cbf56454c770175af843183f7c8d0d12"],"681":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md","bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f"],"682":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt","74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4"],"683":["cl1329_keyan11\\b2_1226\\pc_fields_four_1227\\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md","23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358"],"684":["cl1329_keyan11\\b2_1226\\pc_fields_four_1227\\CLAIMS_HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.txt","39404c34845d77ace4414c72caef5e519cef1f2461586b5843adeffce66f5285"],"689":["cl_mainline_coord_resume_20261226\\takeover\\records\\check_predecessors_28e.txt","c1428878474b100aeaea9e33cf527e26fad35afdf5be77cf8969b1f9be7fccd1"],"690":["cl1329_keyan11\\range_a04_28e\\counts_e.py","b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"],"691":["cl1329_keyan11\\range_a04_28e\\cases_e.py","593f7f659a15c10c107a370bc1b331130c4ef129fc5284b37dc907b51914e629"],"692":["cl1329_keyan11\\range_a04_28e\\verify_e.py","7eebce2ed6ffd903fae3ea37eb87a4442efc3b0a70b101928375587fe1071d2d"],"695":["cl1329_keyan11\\range_a04_28e\\PLAN_A04_COUNTS_28E.md","e859fca9943a5ecfc36a63b5d753433cf26f418e9e66c87f3069d46d8fabf5ea"],"696":["cl1329_keyan11\\range_a04_28e\\CLAIMS_PLAN_A04_COUNTS_28E.txt","7dc4155a8628cd3322678f951817966a07693b29a55b2bc14f903f4df971a5bb"],"697":["cl1329_keyan11\\range_a04_28e\\run_e.py","58abba93a28f12fc33166cb3dacf97e19908bbd50bbee7a63ee8677b02687f9a"],"698":["cl1329_keyan11\\range_a04_28e\\records\\run_e.txt","11dbaba0f340a20f6a538d42ef4dd68630556b80592505fe336ba0ab5c781a49"],"702":["cl1329_keyan11\\range_a04_28e\\CONDITIONAL_REGISTER_28E.md","2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328"],"703":["cl1329_keyan11\\range_a04_28e\\CLAIMS_CONDITIONAL_REGISTER_28E.txt","3317776fca300010a95ddb9c623a09b99d5007520d05a6647d2f2eac87c858dd"],"710":["cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r6.html","21bb498cabdcbab2879bcd206fb46799623d30378ba6a9f52229531bc37bbe37"],"724":["cl_mainline_coord_resume_20261226\\takeover\\records\\check_synthetic_e_e1.txt","99f72dee07b4802c3ef31b8bd1371cb1af4c1df6b93e4a45af41dabae6d5db5a"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for i in (675,681,683,695,702):pair(i)

from collections import Counter
import subprocess
H=v[710]
orig=json.loads(v[636].split('id="source" type="application/json">')[1].split('</script>')[0])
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
check("no real data", "无实测读数" in H, True)
check('four lines',len(obj['lanes']),4)
for name,_,__,sel in obj['lanes']: check('ids '+name,set(sel.split())<=set(expids),True)
check('offline',re.findall('(?i)(?:https?:|<iframe|<script src|fetch\\s*\\(|XMLHttpRequest|WebSocket)',H),[])
check('rerun warning',('30.38' in H and '已闭合' in H and '未核' in H),True)
check('scope link',[(r[0],r[4]) for r in rows if r[0] in ("A04","P12")],[("A04","待核证"),("P12","待前序")])
check('script unchanged',H.split('<script>')[1],v[636].split('<script>')[1])
check("unchanged eight cells", re.findall(r'<article data-cell=.*?</article>',H,re.S),re.findall(r'<article data-cell=.*?</article>',v[636],re.S))
scope=H.split('<section class="area28"')[1].split('</section>')[0]
for label in ('≤14、15–31、&gt;31','32–44、45–64、≥65','[0, 0.5)、[0.5, 5)、≥5 m/s','缺速单列','开发集','实际对象数','同帧车距','固定锚点','F0-29','共用原锚和模拟目标','每颗和合并','分母非正','MTR 另案'):
    check(label,label in scope,True)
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
test('all',83);d.nav.click({target:{closest:()=>({dataset:{view:'recent'}})}});test('updated',2);d.q.value='45–64';d.q.input();test('split',1);d.q.value='F0-29';d.q.input();test('view',1);d.q.value='';d.q.input();assert.ok(d.body.innerHTML.includes('id="A04"'));assert.ok(d.body.innerHTML.includes('id="P12"'));d.clear.onclick();d.group.value='W';d.group.change();test('WOMD',25);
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
