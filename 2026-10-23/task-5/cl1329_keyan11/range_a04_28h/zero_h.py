from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
catalog=[
 [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_RANGE_AND_SOURCES_28H.md",
  "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt",
  "35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_resume_28h.json",
  "29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_A04_COUNTS_AND_VIEWS_28E.md",
  "3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt",
  "c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md",
  "4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt",
  "d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4"
 ],
 [
  "cl1329_keyan11/range_a04_28d/HANDOFF_A04_28D.md",
  "66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec"
 ],
 [
  "cl1329_keyan11/range_a04_28d/CLAIMS_HANDOFF_A04_28D.txt",
  "42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693"
 ],
 [
  "cl1329_keyan11/range_a04_28d_distance/HANDOFF_A04_DISTANCE_28D_01.md",
  "ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c"
 ],
 [
  "cl1329_keyan11/range_a04_28d_distance/CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt",
  "3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e"
 ],
 [
  "cl1329_keyan11/range_a04_28e/HANDOFF_COUNTS_28E.md",
  "2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae"
 ],
 [
  "cl1329_keyan11/range_a04_28e/CLAIMS_HANDOFF_COUNTS_28E.txt",
  "ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
  "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt",
  "6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c"
 ],
 [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ]
]
def single(k):
    p,h=catalog[k]
    return read(T/p,h)
def bound(k):
    p,h=catalog[k]
    return pair(T/p,h,catalog[k+1][1])
doc=bound(0)
for i,s in enumerate(doc,1):
    if s.startswith('```claims'):break
    print('order',i,s)
single(15)
for i,s in enumerate(single(2),1):
    if 'text' in s:print('owner',i,s)
for k in [3,5,7,9,11,13]:
    for i,s in enumerate(bound(k),1):
        if s.startswith('```claims'):break
        if k in [7,9,11] or any(x in s for x in ('共用','科研（11）','A32','A03','A05','三格','两格','结构','缺口','粗档','可换')):
            print('body',k,i,s)
    if k in [7,9,11,13]:
        for i,s in enumerate((T/catalog[k][0]).read_text(encoding='utf-8-sig').splitlines(),1):
            if ' | sha | ' in s and ('.py |' in s or '.sh |' in s) and 'cl1329_keyan11' in s:print('program',k,i,s)
print('RESULT: PASS')
