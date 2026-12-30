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
 "5395": [
  "cl1329_keyan11/aux_30d/records/admin_d.txt",
  "75d3c227667f59d68927febc2776b257babc951f2d60ba5dde7c95f06fef90bc"
 ],
 "5402": [
  "cl1329_keyan11/aux_30d/records/ports_d2.txt",
  "461c27a304144572a634d8fe9ddb3d1f3c0d2a1c601b41dc3eaf79ef0300d244"
 ],
 "5404": [
  "cl1329_keyan11/aux_30d/records/forms_d.txt",
  "bb6c8d0a601ccc6272e6212dee1d7608172569ad5d05c2797cf9a7e37c20b046"
 ],
 "5412": [
  "cl1329_keyan11/aux_30d/HANDOFF_D.md",
  "0f76c9ae0ae31433064b3e3567fb40553af45f771c70e8926b83f4e2ad15b48e"
 ],
 "5413": [
  "cl1329_keyan11/aux_30d/CLAIMS_HANDOFF_D.txt",
  "49586bcca1da87de2d74f9c04b0d48e202caf64fdfe26ae995391f53dd28c76a"
 ],
 "8800": [
  "cl_mainline_coord_resume_20261226/takeover/DIRECT_30E.md",
  "a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7"
 ],
 "8801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DIRECT_30E.txt",
  "40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

# Use already delivered, ordinary 30D records only, not the underlying documents or any stored input.
import csv,io
order=verified(8800,8801)
ck('current item', 'A04 只汇回各格已有允许的汇总和现成依据' in order[6],True)
handoff=verified(5412,5413)
notes,table,roles=map(raw,(5395,5402,5404))
def take(doc,tag):
    hits=[v[len(tag):] for v in doc if v.startswith(tag)]
    ck('source row '+tag,len(hits),1)
    return hits[0]
intro=take(notes,'note 8277 4 ')
ck('old evidence scope','conditional on an independently authorized source batch' in intro,True)
ck('unsigned descriptor is not value','Unchecked reuse is not numerical confirmation' in take(notes,'note 8277 12 '),True)
ck('same version common interface',any('p.prior(base=base, increment=increment)' in t for t in handoff),True)
ck('old status',any('不能据此认定获准原序' in t for t in handoff),True)
macros=[
('WOMD','AutoBot','CL436 与科研十一',8531,30,'只收表一对象分档与四态速度向量的定义。全窗原序、原池与同批独立签收待核。'),
('WOMD','NDPNet','T1 写端与科研十一',8531,30,'只收表一对象分档与四态速度向量的定义。原序、外池与真实可换资格的同批签收待核。'),
('WOMD','Wayformer','241 原保管岗',8533,20,'已交掩码及菜单资格对接。该交件没有调用距离、汇总或增量统计。'),
('WOMD','MTR','241 原保管岗',8539,5,'已交内存联接。独立同批签收与槽外纯历史坐标覆盖仍缺证。'),
('WOMD','DenseTNT','正式 B 保管岗',8541,24,'已交正式 B 汇总和去重规则。原序、同批投影与替换见证仍由原岗核。'),
('nuPlan_dev','AutoBot','CL286 与科研十一',8531,32,'已交开发集对象数、记录与车日分列口径。缺同批开发全窗及菜单签收。'),
('nuPlan_dev','Wayformer','142 原保管岗',8535,5,'已交全窗三元组接口。原件明确未出实际范围表。'),
('nuPlan_dev','MTR','118 原保管岗',8537,7,'已交双掩码与动作结构。实际范围和原域凭据未验证。')]
hdr=['数据集','模型','原保管岗','现有可交内容与边界','原交件及行号（30D 编号）','30D 交件定位','28D01 原基表','28E 增量','独立签收的数值']
out=[hdr]
for n,(domain,name,keeper,source,refline,summary) in enumerate(macros,2):
    tab=take(table,'table 8549 '+str(n)+' ').split('\t')
    ck('cell order '+str(n),tab[:2],[domain,name])
    ck('status '+str(n),tab[-1].startswith('handoff-ready for certified input'),True)
    role=take(roles,'role %d %d '%(source,refline))
    print('basis',domain,name,source,refline,role[:110])
    hit=[i for i,t in enumerate(handoff,1) if t.startswith('| '+('WOMD' if domain=='WOMD' else 'nuPlan 开发')+' '+name+' ')]
    ck('30D scope '+str(n),len(hit),1)
    out.append([domain,name,keeper,summary,'C%d L%d | C8549 L%d'%(source,refline,n),'HANDOFF_D.md L%d'%hit[0],'本批交件未附','本批交件未附','本批无可核回件'])
for ln in (27,29,31):
    print('table-one definition only',take(roles,'role 8531 %d '%ln))
ck('unique cell count',len({tuple(r[:2]) for r in out[1:]}),8)
p=R/'a04_held_e.tsv'
with p.open('x',encoding='utf-8-sig',newline='') as f:
    csv.writer(f,delimiter='\t',lineterminator='\n').writerows(out)
with p.open('r',encoding='utf-8-sig',newline='') as f:
    ck('exact administrative readback',list(csv.reader(f,delimiter='\t'))==out,True)
print('a04 held',len(out)-1,hashlib.sha256(p.read_bytes()).hexdigest())
print('No new material retrieved. No statement about whether any custodian has a separate result.')
print('RESULT: PASS')
