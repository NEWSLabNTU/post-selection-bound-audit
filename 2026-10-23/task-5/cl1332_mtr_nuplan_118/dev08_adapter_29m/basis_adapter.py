"""Dev 08 29M item 2. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C7400": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_DEV08_ADAPTER_29M.md",
  "ee30113e8bb04fb744c20edeaaf7cdd1cc60b21e1e658de5ea2840e667fea876"
 ],
 "C7401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_DEV08_ADAPTER_29M.txt",
  "94d97aec453cb66951d69cf4423f0ee498612d7f95b8b00db5149d2046c67900"
 ],
 "C7402": [
  "cl1332_mtr_nuplan_118/dev08_29m/step0_adapter29m.py",
  "6379110a7acd1b12e8c5de2df583d2262820d9bf371ccd03199ebfbece1be06d"
 ],
 "C7403": [
  "cl1332_mtr_nuplan_118/dev08_29m/records/step0_adapter29m.txt",
  "94b45abca7ceec6b48dd2cc51bba138901e04d27079073d3bed9027f0a3160ce"
 ],
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "C5525": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "C5526": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_08_HELDOUT_29M.md",
  "7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff"
 ],
 "C5656": [
  "cl1332_mtr_nuplan_118/dev08_29m/ORDER_08.in.json",
  "0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c"
 ],
 "C5657": [
  "cl1332_mtr_nuplan_118/dev08_29m/PACKING_08.in.json",
  "6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db"
 ],
 "C5680": [
  "cl1332_mtr_nuplan_118/dev08_29m/HANDOFF_DEV08_29M.md",
  "41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705"
 ],
 "C5681": [
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_HANDOFF_DEV08_29M.txt",
  "69ca7b1e8818c1cc73cf354492cab3c2e957efbd0f7e47ea22d6843a11fb73d1"
 ],
 "C5682": [
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_F3_29M.md",
  "fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"
 ],
 "C5683": [
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_REQUEST_DEV08_F3_29M.txt",
  "53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd"
 ],
 "C5684": [
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_SCORE_29M.md",
  "75003758357b36e88a0f232158d3c1898324e096b5d567624ce900826d54f9ea"
 ],
 "C5685": [
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_REQUEST_DEV08_SCORE_29M.txt",
  "9c91fdfed85af6feba9ab73cdbe7759a1a3c9a9b8a593aaed410776036f5c148"
 ],
 "C5687": [
  "cl_mainline_coord_resume_20261226/takeover/records/accept_dev08_29m.txt",
  "e9c5884bd3c508dfdc7e0a0aaf9d84dec5eb3bbd1fdc43f74dd9ef5eb81188cb"
 ],
 "C7101": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt",
  "e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe"
 ],
 "C5521": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt",
  "facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69"
 ],
 "C7122": [
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/check_signed.py",
  "241fd8bd2b08ce1d443f0ebf0435f134417591f92f4ba5e349e8063d84c2fc28"
 ],
 "C7124": [
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/fill_signatures.py",
  "4b7fa869250958343acc70f6176a6745ecea713a4752555b8eb7a6bd1e136327"
 ],
 "C7134": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "C7135": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "C7136": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "C7137": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/packing_gate.py",
  "9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"
 ],
 "C7138": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/order_gate.py",
  "1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"
 ],
 "C7154": [
  "cl1332_mtr_nuplan_118/dev08_29m/build_29m.py",
  "cde3ebb7a260c1ab98510ecb43516a455c444a7520c8cb0df5e9de44b609c39d"
 ],
 "C7155": [
  "cl1332_mtr_nuplan_118/dev08_29m/readback_29m.py",
  "4aea5a681543c395c86463a3c5e1be2a3ddbbc3bbce7e090ea711a08c2151950"
 ],
 "C7162": [
  "cl1332_mtr_nuplan_118/dev08_29m/RECORD_DEV08_29M.txt",
  "97e273f838452bd70040e48b7e811f139f2d6d31b585e24365cc78b756aa63ab"
 ],
 "C7166": [
  "cl1332_mtr_nuplan_118/dev08_29m/records/readback_29m.txt",
  "c3b974ad4736fbe20582bc004b50a6601b7d5f7f132bad24cd02f3713a277efa"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/basis_adapter.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import ast
    me()
    doc=pair('C7400','C7401')
    raw('C7402')
    eq('step zero',lines('C7403')[-1],'RESULT: PASS')
    def declared(src):
        return {row.split(' | ')[0]:row.split(' | ')[2:] for row in src if ' | sha | ' in row}
    direct=declared(doc)
    eq('assignments',len(direct),15)
    for k,v in direct.items():
        eq('binding '+k,v,['T5\\'+pins[k][0].replace('/','\\'),pins[k][1]])
        raw(k)
    prev=pair('C5680','C5681')
    pair('C5682','C5683')
    pair('C5684','C5685')
    pair('C5526','C7101')
    pair('C5520','C5521')
    prior=declared(prev)
    for k in ('C7101','C5521','C7122','C7124','C7134','C7135','C7136','C7137','C7138','C7154','C7155','C7162','C7166'):
        eq('handoff '+k,prior[k],['T5\\'+pins[k][0].replace('/','\\'),pins[k][1]])
        raw(k)
    old=lines('C7166')
    eq('reuse without running',old[88],'negative count observed 48 expected 48')
    eq('original receipt',old[-1],'RESULT: PASS')
    log('coordinator administrative last lines',lines('C5687')[-2:])
    for k in ('C7122','C7124','C7134','C7135','C7136','C7137','C7138','C7154','C7155'):
        b=raw(k)
        t=ast.parse(b)
        log('definitions',k,[(n.name,n.lineno) for n in ast.walk(t) if isinstance(n,(ast.FunctionDef,ast.ClassDef))])
        for n,row in enumerate(b.decode('utf-8-sig').splitlines(),1):
            if (k in ('C7122','C7124') and n in (15,28,35,38)) or (k=='C7134' and n in (57,73,77)) or (k=='C7135' and n in (42,52,53)) or (k=='C7136' and n in (49,58,61,64,71,72,73)) or (k=='C7154' and n in (196,197,202,204)) or (k=='C7155' and n in (142,149)):
                log(k,n,row)
    for k in ('C5656','C5657'):
        data=json.loads(raw(k))
        log('excerpt',k,sorted(data),data['seed'],data['state'],data['authority'])
        for name,v in data.items():
            if name.endswith(('_RULING','_OWNER')):log('pending',name,sorted(key for key in v if v[key] is None))
    me()
    log('RESULT: PASS')
print('Local delivery identities and source inventory only.')
