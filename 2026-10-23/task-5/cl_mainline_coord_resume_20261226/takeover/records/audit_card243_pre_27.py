# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"1925":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"2002":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_cards_bytes27.json","cf03f1734c296e9f5b86554185a0319675f26ae47e2fd8540b90dcf6bef6614f"],"2011":["cl_mainline_coord_resume_20261226\\takeover\\PREP_CARDS_AND_NONLABEL_ID_20261227.md","7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2"],"2012":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_CARDS_AND_NONLABEL_ID_20261227.txt","c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22"],"2090":["cl_mainline_coord_resume_20261226\\takeover\\records\\role243_scope27.json","988a498de1c543b06d1b3629b1506eb12e0c25cb40cf3b0254548358378fa02c"],"2094":["cl_mainline_coord_resume_20261226\\takeover\\CARD27_AND_BYTE27_NDP_ORIGIN_20261227.md","040c0d82fb8ef188f88445a824d10eb99f2c8002a26bc54e8d0c1ff7d0278acb"],"2095":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CARD27_AND_BYTE27_NDP_ORIGIN_20261227.txt","5554f9540b1dec88c52c3f7478f0f372fe771166d258c904319cd41c1fd1d45a"],"2096":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_CARD27_AND_BYTE27_NDP_ORIGIN_20261227.json","6b18adce5d120ed0e8bf3bcd71502236ada20c5b6984ef4ca9dc0ab7ebc0a6f5"],"2097":["cl1329_keyan11\\b2_1226\\pc_byte27_1227\\HANDOFF_BYTE27_CARD243_PC_20261227.md","3cc3373972aa4c0aa4cf89003dbb8cb9c13baa0390f6399e202ac912bc13def3"],"2098":["cl1329_keyan11\\b2_1226\\pc_byte27_1227\\CLAIMS_HANDOFF_BYTE27_CARD243_PC_20261227.txt","e733b6c7f3ab1e805a5cf0003731f762c6a5bf107f33b4ee0055effc59f48e13"],"2160":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\card27_byte27_origin_20261227\\CARD27_243.request.txt","e65a6b410b1440cb96a8c3ccf15588754633a4ea12c707e405e96b036e30419a"],"2161":["cl_mainline_coord_resume_20261226\\takeover\\records\\ndp243_request27.json","8b6aacb41ff95698afe6cfeb9cc9a670270ff82178ee2ebc474bfc3fdf07ebf4"]}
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

for z in (2011,2094,2097):rc(z)
mark(1925,9,'10.4.42.243')
mark(1925,33,'remote = ')
mark(1925,41,'LOG.iterdir()')
check('single query',len(lines(2160)),7)
mark(2160,1,"nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu")
mark(2160,5,"df -B1 --output=avail,iavail -- /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203")
mark(2160,7,"df -B1 --output=avail,iavail -- /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210")
check('sequence',[s.split()[0] for s in lines(2160)],['nvidia-smi','set','export','printf','df','printf','df'])
check('no proc, auth or listing',[s for s in ['proc/','apps','password','ssh','ls ','find ','hash','grep','sudo'] if s in buf[2160].decode()],[])
check('after',own(),sys.argv[1])
print('RESULT: PASS')
