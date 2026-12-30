# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"1925":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"3187":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\admin_once.sh","600d584fde48b2378b70ff16a5f892e81bebf3a963129b0ad21a7376866f3622"],"3206":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\records\\isolation.txt","04ce772cbe87150239e22659fe8bba8fc2ad1cfb469ef7f732935f006229f952"],"3219":["cl_mainline_coord_resume_20261226\\takeover\\READ_WF241_IDENTITY_ONLY_20261228.md","0ec370c5693a7482af12d3784235279cce3dee4a4ec561b977cf43f001884ad9"],"3220":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_READ_WF241_IDENTITY_ONLY_20261228.txt","762147641c4d378ff667c3047876a4a6d39baee2da40fd1c50a832097d4e1546"],"3235":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\records\\identity_live.txt","d230bb1f3171155262db0e5af52519dee28726be88a404df120f6e2bca8a9659"],"3236":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\identity_live.py","5e3d03c1cb6361bb675eacd41f589eef570d9e28af7ee514e26c091e0b25e666"],"3237":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\identity_plan.txt","2a7c9153723ea4ab5b16a5ce06fb1d267edff6924bd6ed84bbaef8773a32b437"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)

rc(3219)
mark(1925,41,'n = len([p for p in LOG.iterdir() if p.is_dir()]) + 1')
check('old stop',lines(3235)[-1],'old order contiguous expected True observed False')
check('stop before slot before remote',buf[3236].index(b"check('old order contiguous'") < buf[3236].index(b"mark(rec/'identity_slot.json'") < buf[3236].index(b'res=subprocess.run(cmd'),True)
import os
work=Path(pins['3236'][0]).parent/'records'
check('first marker exists',os.path.lexists(work/'identity_claim.json'),True)
check('no first slot',os.path.lexists(work/'identity_slot.json'),False)
log=Path(pins['1925'][0]).parent/'ssh_log'
folders=[p.name.partition('_')[0] for p in log.iterdir() if p.is_dir()]
n=len(folders)+1
print('wrapper number at sample',n)
print('numeric prefix coverage',sum(t.isdecimal() for t in folders),len(folders))
print('same number already used',any(t.isdecimal() and int(t)==n for t in folders))
print('241 exact target occupied',os.path.lexists(log/('%04d_10.4.42.241'%n)))
print('snapshot, no reservation')
check('after',own(),sys.argv[1])
print('RESULT: PASS')
