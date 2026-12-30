# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"1925":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"3088":["cl_mainline_coord_resume_20261226\\takeover\\OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.md","31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd"],"3089":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.txt","1fc6862dd1b6852c0cb9561023542144d5ceb00f218df8aa804e5e5f9c9cb5c4"],"3155":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\ack28.py","d6f934176c943c73ec7fe71483088f54bae3cf6905e655ed8c163916d26a97f0"],"3191":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\layers_a5_01\\records\\outer_only.post","80335465bfa54fe19a3eaa463895a379ae3eb7f10d6e1567baa3d1af92c539a8"],"3231":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\render28.py","b3f1e515c9d9a5e383a147716abc0890b90604df9b0d8949b9d4379659d1e7f4"],"3232":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\receipt28.py","000ae3effb1fc6da2e4e8be04089b04cd176eae8fc2d8feabcddc9b9c7df2b04"],"3233":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\once28.py","e06829645ea370b09c607445b4fd3db6a40d15b9b6edaaa14d8ac8705a2b099e"],"3234":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\port28.py","4f29acbe4671ce3f2d2396447a43ca50af298c189be8a1692bbb659da47414b8"],"3246":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\REQUEST_ADMIN28.txt","4eab36211ec56800d9e50b68ae46229caa836c50c6542a0aca3c61fc0b06846c"],"3279":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\DENSE_LINKS_1228_r4.md","fbfa520320f59e88619e3f4cabdc895c8203fc7951b22bca79e1bf4582e6f433"],"3280":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\CLAIMS_DENSE_LINKS_1228_r4.txt","6f81dde80f4a3b66c8149e6d3a7062a2d7ed4f1d3a0631eb60ed74916d44eceb"]}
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

rc(3088);rc(3279)
expected=lines(3246)[7].split()[-1]
check('receipt SHA pinned', '72acf611b21181e43c17f640969d9d8654d98bb58e6a7581c6729bbcac52d628',expected)
f=Path("cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1330_dense\\join30\\event30\\records\\PC28_build_links\\ACK28_once.sh")
check('total',f.stat().st_size,4982)
h=hashlib.sha256()
with f.open('rb') as src:
    for block in iter(lambda:src.read(65536),b''):h.update(block)
check('only digest',h.hexdigest(),expected)
check('receipt covers request',any('C4414 sha' in s and expected in s and s.endswith('MATCH') for s in lines(3280)),True)
check('order signed', "ORDER='"+pins['3088'][1]+"'" in lines(3233),True)
check('verify active',sum(' | MATCH' in s for s in lines(3280)),99)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
