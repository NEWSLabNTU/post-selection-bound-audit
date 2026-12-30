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
 "8283": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A24_29M.md",
  "2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27"
 ],
 "8511": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/bridge_q5.py",
  "7cf7d4777c28f25a28c0b111eeea27ac6bf22680d17d43355093043df948fad3"
 ],
 "8521": [
  "cl1329_keyan11/range_a04_28d_distance/history_d1.py",
  "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"
 ],
 "8522": [
  "cl1329_keyan11/range_a04_28d_distance/summary_d1.py",
  "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"
 ],
 "8523": [
  "cl1329_keyan11/range_a04_28e/counts_e.py",
  "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"
 ],
 "8524": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "8530": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py",
  "120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"
 ],
 "8531": [
  "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md",
  "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
 ],
 "8543": [
  "cl1329_keyan11/range_a04_28h/adapt_h.py",
  "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"
 ],
 "8548": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/bind_q7.py",
  "fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298"
 ],
 "8706": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 "9000": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_PRODUCE_30G.md",
  "5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2"
 ],
 "9006": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md",
  "d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"
 ],
 "9008": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md",
  "bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f"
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

root=T/'cl1329_keyan11'
a=cites(raw(9000))
for k,j in ((8381,9010),(8382,9011)):
    install(j,a[k])
    print('designated ordinary owner',k,Path(a[k][0]).name)
    for n,l in enumerate(raw(j),1):
        if re.search(r'批准|重算|汇总|原域|A04|A25|A26|A27|A32|三格|原岗|保护|打印|授权',l):
            print('permission',j,n,clean(l)[:500])
old=cites(raw(8531))
for k,j in ((1313,9012),(1314,9013),(1323,9014),(1324,9015),(1325,9016),(1326,9017)):
    if k in old:install(j,old[k])
for j,p in [(9018,'aux_29l_site/records/HANDOFF_ND01.md'),(9020,'aux_29l_site/HANDOFF_AB01_29M.md'),(9022,'aux_29l_site/HANDOFF_WF01_29M.md'),(9024,'four_tables_28g/records/HANDOFF_W28G_RESUME01.md'),(9026,'four_tables_28g_print/records/HANDOFF_PRINT_ONCE.md')]:
    f=root/p
    local(j,f)
    local(j+1,f.with_name('CLAIMS_'+f.stem+'.txt'))
    docs=verified(j,j+1)
    desc(j,docs,lambda l:bool(re.search(r'汇总|准|受理|保护|留缺|保存|缺项|回传|A25|A26|A27|打印|受限|不取|实退|核收|原域|传出|缺列',l)))
for j in (9012,):
    desc(j,raw(j),lambda l:bool(re.search('计数|批准|保存|保护|复用|三格|交集|打印',l)))
for j,lo,hi in [(8524,1,200),(8530,434,522),(8548,1,164),(9014,35,138),(9016,70,122),(8706,198,301)]:view(j,'',lo,hi)
for j in (8521,8522,8523,8543,8511,9017):
    view(j,r'^(def |class |import |from |[A-Z_]+ *=)|\.choose\(|\.prior\(')
for name in ('four_tables_28g','aux_29l','aux_29l_site'):
    for file in {'four_tables_28g':('job_g_wf.py','cells_g.py'),'aux_29l':('entry29l.py',),'aux_29l_site':('receive_nd_v2.py','bind_abwf_l.py')}[name]:
        j=9028+['job_g_wf.py','cells_g.py','entry29l.py','receive_nd_v2.py','bind_abwf_l.py'].index(file)
        local(j,root/name/file)
        view(j,r'^(def |class )|A25|A26|A27|counts\(|additional|overall|receipt|control|admit|hold|denied')
print('RESULT: PASS')
