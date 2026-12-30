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
 ],
 "1622": [
  "cl1329_keyan11/aux_28i/links_i.py",
  "b5637b71d0e60d4a4ac7c5f03bb8ffbfa2549923df8fd961f5f5ac8fba182f94"
 ],
 "1623": [
  "cl1329_keyan11/aux_28i/records/links_i.txt",
  "072ed716b83fee0326b588af367cb847b369f50ee011ba99c9946c461f3262f6"
 ],
 "1624": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "1625": [
  "cl1329_keyan11/four_tables_28g/bridge_g.py",
  "77ec3d2d53de9786bd6173608dde22a78d345fa4e1f869f8b6a158289a617465"
 ],
 "1626": [
  "cl1329_keyan11/four_tables_28g/old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 "1627": [
  "cl1329_keyan11/four_tables_28g/additions_g.py",
  "6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"
 ],
 "1628": [
  "cl162_policy_pipeline_code/code/cl162/features_v1.py",
  "aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5"
 ],
 "1629": [
  "cl1329_keyan11/ruler_1225/t2_01.py",
  "003ff1d2220dc8cdf1d991cf58d08220a45e1e7c9e78ab133244d7fb6cced5fc"
 ],
 "1630": [
  "cl1329_keyan11/b2_1226/null_core.py",
  "0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6"
 ],
 "1631": [
  "cl1329_keyan11/b2_1226/b2_sec2_01.py",
  "91014508b0067aa1f3616b367db0b20c947aeaab8a25c98002dc0655bc3923b4"
 ],
 "1632": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl298_core.py",
  "9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"
 ],
 "1633": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl259_core.py",
  "cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae"
 ],
 "1634": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl244_core.py",
  "97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"
 ],
 "1635": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl243_core.py",
  "ffe00148341ee8612e986268d5478116f0e4bbe630a3517702bbe8092921a8f6"
 ],
 "1636": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl248_core.py",
  "2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de"
 ],
 "1637": [
  "cl1329_keyan11/aux_28i/writer_i.py",
  "b14b41af26a5f3cf7050e64033ff78017730fcd35718f3803f722fb8b6a8930c"
 ],
 "1638": [
  "cl1329_keyan11/aux_28i/records/writer_i.txt",
  "f5aa004f621e02c98128884edf392adba77d3938ef6b87800d8c881f95871a1f"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import re
for n,ranges in [(1624,[(82,114),(125,161),(188,235)]),(1626,[(51,78),(89,95)]),(1630,[(81,100),(122,141)]),(1632,[(118,141),(184,191),(216,236),(257,304),(348,377),(437,445)]),(1633,[(243,257)]),(1636,[(42,56)]),(1619,[(144,171),(655,690)])]:
    src=raw(n)
    for a,b in ranges:
        for i in range(a,min(b,len(src))+1):
            s=src[i-1].strip()
            if s and not re.search(r'(?i)dense|mtr|[a-f0-9]{24}|/mnt/|/home/|[A-Z]:\\|\.npz|\.pkl|\.json|\.npy|restricted|sealed|\.bin|\.tsv|\.csv',s):
                print(n,i,s)
print('RESULT: PASS')
