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
ref={
 "1600": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_28I.md",
  "545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7"
 ],
 "1601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_28I.txt",
  "6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c"
 ],
 "1602": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28H_r2.md",
  "e387d046e643b515263bd5f7622bf96a6e66f66ab7a11a8e4fcb46eff3a6a899"
 ],
 "1603": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28H_r2.txt",
  "ea42cc7232e3e47aa08c3c6d1a2e7a554d946a6d51f19ed463fc371c7291db50"
 ],
 "1604": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_BOARD_20261228_r11.html",
  "42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42"
 ],
 "1605": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_28i.json",
  "86636aace6cd0e95c5e64c4581c778e8724eac8490e4b810dfcf2b29fa299311"
 ],
 "1606": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1607": [
  "cl1329_keyan11/aux_28i/zero_i.py",
  "76d50e90df6f07bdd3c6e7e83130fedd60a04e8b490c667501d951289b8cea6b"
 ],
 "1608": [
  "cl1329_keyan11/aux_28i/records/zero_i.txt",
  "d15c41e40b19f85d74afdf5458f93496880399be6e1a0114de12ac82abb68d41"
 ],
 "1609": [
  "cl1329_keyan11/aux_b3_map_28h/HANDOFF_B3_STATIC_H.md",
  "ec40732a1a6885c48f4af7468315e1de71d19237059071368e490d6924b8165f"
 ],
 "1610": [
  "cl1329_keyan11/aux_b3_map_28h/CLAIMS_HANDOFF_B3_STATIC_H.txt",
  "26c95e6470c7efb1d4ff6fb0d6e91ac14b62f4512f0fb8ee38bdc7e308097a4f"
 ],
 "1611": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "1612": [
  "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md",
  "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
 ],
 "1613": [
  "cl1329_keyan11/range_a04_28h/CLAIMS_HANDOFF_ROUTE_H.txt",
  "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c"
 ],
 "1614": [
  "cl1329_keyan11/aux_28i/basis_i.py",
  "75b0d65e16a6a3166ae904c64117e3ff46656bf3781b2fc18f71d82524992f23"
 ],
 "1615": [
  "cl1329_keyan11/aux_28i/records/basis_i.txt",
  "00b2b6135bcf60d362699be94b05231a0db681008b998619c7357f9b07498a01"
 ],
 "1616": [
  "cl1329_keyan11/aux_28i/gate_i.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "1617": [
  "cl1329_keyan11/b2_1226/pc_handover_1226_01/B3_CROSSWALK_20261226.md",
  "e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0"
 ],
 "1618": [
  "cl1329_keyan11/b2_1226/pc_handover_1226_01/CLAIMS_B3_CROSSWALK_20261226.txt",
  "38cf11eff1ac90a3a45139218bed7e45c276b10978b335dd8577d89783d0e758"
 ],
 "1619": [
  "cl1329_keyan11/b2_1226/b2_item4_03.py",
  "890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"
 ],
 "1620": [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "1621": [
  "cl1329_keyan11/four_tables_28f/table2.py",
  "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import re
defs=doc(1617)
for i,s in enumerate(defs,1):
    if s.startswith('```'):break
    if '增' in s or '首步' in s or '分母' in s or '层' in s or 'D_I' in s or '双开' in s or '锁' in s or '贪心' in s:print('rule',i,s)
for n,pattern in [(1619,r'^def |first_donor|donor_idx|donor_map|gate|predict|inner_U|pre_score|features|pred_mag|K2|strict_band|draw_means|quantile|percentile'),(1620,r'raw|pool|eligible|\.uid|\.ids|speed|repl|anchor|main_view|view'),(1621,r'^def |order|eligible|pool|main_view|view|speed|repl|K2|first_donor|gate|pred_mag|feature|logit')]:
    src=raw(n)
    for i,s in enumerate(src,1):
        if not re.search(pattern,s,re.I) or re.search(r'(?i)dense|mtr|[a-f0-9]{24}|/mnt/|/home/|[A-Z]:\\|\.npz|\.pkl|\.json|\.npy',s) or s.strip().startswith('#'):continue
        print(n,i,s.strip())
print('RESULT: PASS')
