# Before first use: the original v6 receipt states the filled digest at line 2, PASS on the final line.
# The unused review_wf_join26.py draft assumed a one-line receipt. Both original tests retained.
"""Administrative review of only the named PC synthetic records. No candidate import."""
import hashlib,math,pathlib,re
root=pathlib.Path(__file__).resolve().parents[2]
def ck(name,a,b):
    print(name,'observed',repr(a),'expected',repr(b))
    if a!=b: raise AssertionError(name)
def near(name,a,b):
    print(name,'observed',a,'expected',b,'abs tolerance 1e-9')
    if not abs(a-b)<=1e-9: raise AssertionError(name)
def read(p,h):
    raw=(root/p).read_bytes()
    ck(p,hashlib.sha256(raw).hexdigest(),h)
    return raw.decode('utf-8-sig').splitlines()
files={
 "C01": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WF_NUPLAN_JOIN_PC_20261226.md",
  "583690c9b2fdc02d4b3b46cabec27392f5b57c155ae33a593d2c243cc6364b89"
 ],
 "C02": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WF_NUPLAN_JOIN_PC_20261226.txt",
  "703aaf10f514bd0d3409e56a2b6d10023b4fe25d09f5f5265019422915c09ae9"
 ],
 "C10": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\ACCEPTANCE.md",
  "a814f9cb0d3b9070b36061eac867184e45aa11e545aa5b61edfb12e40aa9c057"
 ],
 "C11": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\synthetic_join.py",
  "64ab709c68b3cb16c8658136149299813bfbe2008c8a006c9b6771f01bd1bd21"
 ],
 "C12": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\join_pc.py",
  "a44187c54d678792514b9aa8e7c8dc1feba4e94e70b849764474b0e0c04d8554"
 ],
 "C13": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\pins.tsv",
  "17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019"
 ],
 "C14": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\changes.diff",
  "3eec38e4f3a185e34a7bb28229f89a4c24b924a376fbfbe3d5604b05ba6ec390"
 ],
 "C15": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\records\\synthetic.txt",
  "ae9c672decbe376753c8dee54b6f743001add2a1378766493efc5ef0f95ee219"
 ],
 "C16": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\records\\source.txt",
  "21959b1f42e27b5fc8178ed25d5d9a3b58f645ed4530633951b093800c1114e8"
 ],
 "C17": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\three_join.py",
  "4b69b0cfbbcc6bb1247853e83fbe1ff589d9f7ecc30571c47cb06bc8817741f0"
 ],
 "C18": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\final_join.py",
  "e2f2310e9eda70d1fed791adba352b3d8a554ad7d7b7ff2ad62ea2454f6cc18f"
 ],
 "C19": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\transfer_join.py",
  "de9f4c3278981875c0f1bbf4c9e9a6c180014198badce0d060a35732dd91860d"
 ],
 "C20": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\cosine_join.py",
  "bd8a1b67344e7ac1233dec681a98d821d783ffc0b36d46ad42ca5a8f7d0ff707"
 ],
 "C21": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\SCAN_CORRECTION.md",
  "55383958ea67710dddc0adebc6cb16843f50a6628307618ab450b68f6f8fd6a4"
 ],
 "C22": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\records\\scan.txt",
  "a743258f9c8c0df3e231589943de0427a73cb3fc21b4c6ce1a1e8f3bba5b1f5b"
 ],
 "C23": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\records\\scan_values.txt",
  "f3f5dbf845cf10ece7121d07396a4e94366812d9fc7ae6c9d0a65857c31bda62"
 ],
 "C24": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\records\\scan02.txt",
  "c9ca9d9341aaa92e47f6f4745d53d38054d85b634cc3a7f805b3c2efeee90a3b"
 ],
 "C25": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\scan_pc02.diff",
  "92a15b30125146de30d4e99ae60096fd5eaaf49c1b9152a4e77910e7974983fe"
 ]
}
a={k:read(*v) for k,v in files.items()}
ck('approval',a['C02'][-1]=='RESULT: PASS' and a['C02'][1]=='draft sha256 after fill: '+files['C01'][1],True)
ck('source pins',len(a['C13']),29)
pins={}
for row in a['C13']:
    alias,p,h=row.split('\t')
    ck('root',p[:3],'T5\\')
    read(p[3:],h)
    pins[alias]=h
ck('scan1','End line 17216 tool calls 52 destructive/remote head matches observed 27 expected 0' in a['C22'],True)
ck('scan2','End line 17216 tool calls 52 destructive/remote head matches observed 0 expected 0' in a['C24'],True)
log=a['C15']
ck('output lines',len(log),96)
ck('finish',log[-1],'PASS SYNTHETIC ONLY / SAME PROCESS / NO INPUT SERVICE')
d={}
for ix,line in enumerate(log[:-1],1):
    key,both=line.split(' observed ',1)
    got,exp=both.split(' expected ',1)
    got=re.sub(r'np\.int64\(([0-9]+)\)',r'\1',got)
    if exp.endswith(' absolute tolerance 1e-9'):
        v=float(got)
        near(key,v,float(exp.split()[0]))
    else:
        ck(key,got,exp)
        v=got
    if ix<=23:
        if key=='pinned imports':h=files['C13'][1]
        elif key=='pcwire':h=files['C12'][1]
        else:h=pins[key]
        ck('loaded '+key,v,h)
    d[key]=v
ck('draw data',d['once per nonempty pool and true row excluded'],"{'draws': 180, 'windows': 186, 'wrong': 0}")
ck('commit order',d['sequence'],"['primary', 'private', 'verified', 'predictions', 'draws', 'old done', 'new totals']")
ck('day match',d['original paired indices unchanged'],d['old day index SHA'])
for k in ['forced','bilateral']:
    ck(k+' isolation',d[k+' arithmetic isolate'],"({'status': 'unavailable', 'error': 'ArithmeticError'}, True, True)")
for key,why in [('equal-size index mutation','day identity'),('shifted winner at equal length','selected order'),('true row retained','pseudo only'),('changed donor index','donor order'),('no second entry','already consumed')]:
    ck(key+' cause',d[key],repr(('Conflict',why)))
for s in ('20261006','20261007','20261008','shared3'):
    ck('support '+s,d[s+' supports'],'[62, 61, 60]')
pairs=['(20261006, 20261007)','(20261006, 20261008)','(20261007, 20261008)']
for mode in ['equal_count','fixed']:
    for pair in pairs:
        near('sum '+pair+mode,math.fsum(d[pair+mode+' '+k] for k in ['D_e','D_delta']),d[pair+' restored R'])
    for k in ['D_e','D_delta']:
        near('pooled '+mode+k,math.fsum(d[p+mode+' '+k] for p in pairs)/3,d['same day pooled '+k])
        ck('bands '+k,d['both registered bands '+k],'True')
print('PC ONLY: 95 emitted comparisons, 29 listed identities, 6 pair-sums, 4 pooled checks. No scoring or site access.')
