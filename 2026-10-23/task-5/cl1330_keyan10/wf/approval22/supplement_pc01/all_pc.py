"""Bound PC-only public fixtures. No actual inputs, station or network."""
from pathlib import Path
import hashlib,sys
home=Path(__file__).resolve().parent
p=home/'roundtrip_r3.py'
src=p.read_bytes()
assert hashlib.sha256(src).hexdigest()=='08a2719f05dd2ac7867adcd3517a78f3878faff71e1bec94c32ceb656f46d848'
exec(compile(src.split(b"if __name__=='__main__':")[0],str(p),'exec'))
sys.path.insert(0,str(Q.parent))
from wf_k31_day_mt.secondary22 import secondary_r2 as sec
assert sha(Path(sec.__file__).read_bytes())=='674851b4ae8682205210cdbd7fb201e494c5f8b2be7a6815d8ef54322c656871'
transfer=ROOT/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/transfer7b_pc'
tr=load('transfer',transfer/'transfer7b_r3.py','3df4dbe17292d1779ce6f600757499533a2e831b96e01ac4fb6299289c15327e')
join=load('jt',transfer/'join_r2.py','925656842969a3f44a48854f88be8b81adb833bb3b0436d412179746fc5c2ed5')
donor=load('donorp',ROOT/'cl1328_wf_origin/nuplan_donor_pc22/donor_r5.py','31a20b6e6a163dcf1c5503614033391cb6d94d9b152ec1c8a9d5699b86bc98bf')
core=load('frozen_c',Q.parents[1]/'fit241/code/frozen/cl259/cl240_core.py','bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e')
link=load('links',HERE/'link.py','57ee345ea77774f83d2147d520272a532c47290f3e73fbe795e8b12e3cc167e5')
cap=post.Capture(u['p7'])
h=populate(cap)
with tempfile.TemporaryDirectory(prefix='WF_SYNTHETIC_') as t:
    original,sup=link.run(cap,h,post=post,six=arms,ret=ret,donor=donor,core=core,transfer=tr,join=join,
        sec=sec,scale=None,open_new=lambda n:(Path(t)/n).open('x+b'),package_sha='a'*64,
        primary_sha=lambda x:x,adapter=u['host'].adapter,choice=choice,commit=commit,predictions=pr,after_host=after)
print('fixture main and joint',original[0][0],sha(encode(original)))
print('PC only',[(k,(x.get('stage'),x.get('reason')) if isinstance(x,dict) else x if type(x)==int else type(x).__name__) for k,x in sup.items()])
assert original[0][0]=='65d3c2c3c33b81608d55bca9661000ee76d0f1fa2c132839a8b5b80ba4ec3b3b'
assert sha(encode(original))=='55aaf345465e5fa307c9d8359b8780bcd764102776e5251f63ce1f8337d9bc6f'
assert not cap.rows and not cap.metrics and not sup['capture']
assert all(x['status']=='verified' for x in sup['retention'].values())
assert len(sup['donor_support'])==3 and all(sup['donor_support'][s]['scored']==101 for s in pk)
assert 'a' in sup['secondary'] and 'b' in sup['secondary']
assert len(sup['transfer']['directions'])==6 and len(sup['transfer']['T'])==3 and len(sup['transfer']['self_checks'])==3
assert sup['transfer']['m_mm'] is None and not sup['transfer']['missing_directions']
print('PASS same Host 3x101, four scalar files, donors, secondary metrics, six transfers and 3 T. m unavailable fixture. bundles',len(sup['draws']))
